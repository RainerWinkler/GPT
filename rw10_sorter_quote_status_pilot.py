"""Measure whether local quote-status labels improve paired document decisions."""

import json
import re
from argparse import ArgumentParser
from collections import Counter, defaultdict
from dataclasses import replace
from hashlib import sha256
from itertools import product

import torch
from torch import nn
from torch.nn import functional as F

from rw10_sorter_clarification_evidence_audit import audit, stated_title, tally
from rw10_sorter_exception_binding_audit import BOTH
from rw10_sorter_quote_scope_audit import CITATION, HEADER, QUOTE, WORD, Sample
from rw10_sorter_quote_validity_audit import (
    CORPUS as VALIDITY_CORPUS,
    PROFILES as VALIDITY_PROFILES,
    classify_validity,
    transfer_pairs,
    validate,
)


CORPUS = VALIDITY_CORPUS.with_name("2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.json")
PROFILES = (*VALIDITY_PROFILES, ("open", "revoked"))
STATUSES = ("asserted", "reported", "open", "revoked")
OPEN = 2
SEEDS = (1729, 1730, 1731)
METRICS = (
    "raw_correct", "raw_pairs", "raw_open", "raw_wrong_quote", "decided_pairs",
    "supported_choice", "unjustified_choice", "wrong_choice",
    "unsupported_binding", "omitted_choice",
)


def target(statuses: tuple[str, str]) -> int:
    return statuses.index("asserted") if statuses.count("asserted") == 1 else OPEN


def tokenize(frame: str) -> tuple[str, ...]:
    return tuple(WORD.findall(frame.casefold()))


def passage_frames(passage: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    header, first, second = passage.splitlines()
    authority = header.removeprefix(HEADER)
    assert authority and header != authority
    authority_pattern = re.compile(rf"\b{re.escape(authority)}\b", re.IGNORECASE)
    return tuple(tokenize(authority_pattern.sub("stelletoken", QUOTE.sub("zitattoken", block)))
                 for block in (first, second))


def training_rows(families: dict) -> list:
    rows = []
    for family, profile, reverse in product(families.values(), PROFILES, (False, True)):
        statuses = profile[::-1] if reverse else profile
        frames = tuple(tokenize(family[status].format(authority="stelletoken") + " zitattoken")
                       for status in statuses)
        rows.append((frames, statuses))
    return rows


def encode(frames: list, vocabulary: dict[str, int]) -> torch.Tensor:
    matrix = torch.zeros((len(frames), 2, len(vocabulary)))
    for index, pair in enumerate(frames):
        for block, tokens in enumerate(pair):
            for token, count in Counter(tokens).items():
                if token in vocabulary:
                    matrix[index, block, vocabulary[token]] = count / len(tokens)
    return matrix


class Classifier(nn.Module):
    def __init__(self, vocabulary_size: int):
        super().__init__()
        self.encoder = nn.Linear(vocabulary_size, 32)
        self.quote = nn.Linear(32, 1)
        self.open = nn.Linear(32, 1)
        self.status = nn.Linear(32, len(STATUSES))

    def forward(self, inputs: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        blocks = self.encoder(inputs).tanh()
        quotes = self.quote(blocks).squeeze(-1)
        opened = self.open(blocks.mean(dim=1))
        return torch.cat((quotes, opened), dim=1), self.status(blocks)


def train(model: Classifier, data: tuple, auxiliary: bool) -> int:
    inputs, targets, status_labels = data
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.01)
    for _ in range(100):
        optimizer.zero_grad()
        decisions, statuses = model(inputs)
        loss = F.cross_entropy(decisions, targets)
        if auxiliary:
            loss = loss + F.cross_entropy(statuses.flatten(0, 1), status_labels.flatten())
        loss.backward()
        optimizer.step()
    with torch.inference_mode():
        decisions, _ = model(inputs)
        return int((decisions.argmax(dim=1) == targets).sum())


def score_sample(sample: Sample, prediction: int) -> Counter:
    row = sample.row
    cores = QUOTE.findall(sample.passage)
    statuses = tuple(status for status, _ in sample.annotations)
    gold = target(statuses)
    title = stated_title(cores[gold]) if gold != OPEN else None
    gold_binding = BOTH if title is None else {row.document.titles.index(title)}
    assert row.gold_binding == gold_binding
    expected_binding = title == row.reply.title
    expected = tally(row, row.gold_binding if expected_binding else BOTH)
    if prediction != OPEN:
        row = replace(row, document=replace(row.document, passages={CITATION: cores[prediction]}))
    counts = audit(row, "all_passages")
    assert counts["targeted_lookup"] == 1
    assert counts["unnecessary_lookup"] == counts["missed_lookup"] == 0
    verified = counts["correct_binding"] if expected_binding else (
        counts["correct_open"] if gold == OPEN else counts["missed_binding"]
    )
    counts["decided"] = verified
    counts["raw_correct"] = int(prediction == gold)
    counts["raw_open"] = int(prediction == OPEN)
    counts["raw_wrong_quote"] = int(prediction not in (OPEN, gold))
    counts["omitted_choice"] = expected["supported_choice"] - counts["supported_choice"]
    return counts


def evaluate(groups: list, decisions: dict[str, int]) -> dict:
    summary = defaultdict(Counter)
    for family, profile, pairs in groups:
        counts = Counter()
        for first, second in pairs:
            left = score_sample(first, decisions[first.passage])
            right = score_sample(second, decisions[second.passage])
            counts.update(left + right)
            counts["raw_pairs"] += left["raw_correct"] * right["raw_correct"]
            counts["decided_pairs"] += left["decided"] * right["decided"]
        kind = "active" if "asserted" in profile else "control"
        for key in (("profile", family["name"], "+".join(profile)),
                    ("family", family["name"], kind), ("kind", family["kind"], kind)):
            summary[key].update(counts)
    return summary


def display(arm: str, counts: dict) -> None:
    for key, values in counts.items():
        metrics = " ".join(f"{name}={values[name]}" for name in METRICS)
        print(f"{arm} / {' / '.join(key)}: {metrics}")


def frozen_decision(passage: str) -> int:
    statuses = tuple(status for status, _ in classify_validity(passage))
    return OPEN if len(statuses) != 2 or "unknown" in statuses else target(statuses)


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)

    payload = CORPUS.read_bytes()
    corpus = json.loads(payload)
    train_families, transfer_families = corpus["train"], corpus["transfer"]
    assert len(train_families) == 6 and len(transfer_families) == 4
    assert Counter(family["kind"] for family in transfer_families) == {"indirect": 3, "explicit": 1}
    train_texts = [frame for family in train_families.values() for frame in family.values()]
    transfer_texts = [frame.replace(family["authority"], "{authority}")
                      for family in transfer_families for frame in family["frames"].values()]
    assert len(set(train_texts + transfer_texts)) == 40
    assert len({*train_families, *(family["name"] for family in transfer_families)}) == 10
    for family in (*train_families.values(), *(family["frames"] for family in transfer_families)):
        assert set(family) == set(STATUSES)
    groups = [(family, profile, transfer_pairs(family, profile))
              for family, profile in product(transfer_families, PROFILES)]
    passages = {}
    for family, profile, pairs in groups:
        active = "asserted" in profile
        validate(pairs, active)
        for first, second in pairs:
            frames = passage_frames(first.passage), passage_frames(second.passage)
            assert Counter(frames[0][0] + frames[0][1]) == Counter(frames[1][0] + frames[1][1])
            for sample in (first, second):
                label = tuple(status for status, _ in sample.annotations)
                record = (family["name"], label)
                assert passages.setdefault(sample.passage, record) == record
        assert len(pairs) == 32
    assert len(passages) == 192
    print(f"corpus_sha256={sha256(payload).hexdigest()} transfer_passages={len(passages)}")
    gold = {passage: target(label) for passage, (_, label) in passages.items()}
    reference = evaluate(groups, gold)
    frozen = evaluate(groups, {passage: frozen_decision(passage) for passage in passages})
    for key, counts in reference.items():
        assert counts["raw_pairs"] == counts["decided_pairs"]
        assert counts["unjustified_choice"] == counts["unsupported_binding"] == counts["omitted_choice"] == 0
        if key[0] == "profile":
            assert counts["decided_pairs"] == 32
    display("reference", reference)
    display("validity", frozen)
    print("reference_checks=passed")
    if args.validate_only:
        return

    rows = training_rows(train_families)
    vocabulary = {word: index for index, word in
                  enumerate(sorted({token for frames, _ in rows for frame in frames for token in frame}))}
    assert len(rows) == 72
    assert Counter(target(label) for _, label in rows) == {0: 18, 1: 18, 2: 36}
    training = (
        encode([frames for frames, _ in rows], vocabulary),
        torch.tensor([target(label) for _, label in rows]),
        torch.tensor([[STATUSES.index(status) for status in label] for _, label in rows]),
    )
    frames = [passage_frames(passage) for passage in passages]
    transfer = encode(frames, vocabulary)
    coverage = defaultdict(Counter)
    for (name, _), pair in zip(passages.values(), frames, strict=True):
        tokens = pair[0] + pair[1]
        coverage[name].update(tokens=len(tokens), unseen=sum(token not in vocabulary for token in tokens))

    print(f"train_passages={len(rows)} vocabulary={len(vocabulary)} max_frame_tokens="
          f"{max(len(frame) for pair in frames for frame in pair)}")
    for name, counts in coverage.items():
        print(f"coverage / {name}: {counts['unseen']}/{counts['tokens']} unseen")
    gains = []
    for seed in SEEDS:
        results = {}
        for auxiliary in (False, True):
            arm = "target+status" if auxiliary else "target"
            torch.manual_seed(seed)
            model = Classifier(len(vocabulary))
            trained = train(model, training, auxiliary)
            with torch.inference_mode():
                outputs, status_logits = model(transfer)
            decisions = dict(zip(passages, outputs.argmax(dim=1).tolist(), strict=True))
            print(f"{seed} / {arm}: parameters={sum(p.numel() for p in model.parameters())} train_correct={trained}")
            results[auxiliary] = evaluate(groups, decisions)
            display(f"{seed} / {arm}", results[auxiliary])
            if auxiliary:
                confusion = defaultdict(Counter)
                for (name, label), preds in zip(passages.values(), status_logits.argmax(dim=2).tolist(), strict=True):
                    confusion[name].update(zip(label, (STATUSES[pred] for pred in preds), strict=True))
                for name, counts in confusion.items():
                    print(f"{seed} / status_confusion / {name}: {dict(sorted(counts.items()))}")
        key = ("kind", "indirect", "active")
        plain, aux = (results[flag][key]["decided_pairs"] for flag in (False, True))
        rule = frozen[key]["decided_pairs"]
        unsupported = sum(counts["unjustified_choice"] for key, counts in results[True].items()
                          if key[0] == "kind")
        gains.append((aux > plain, aux > plain and aux > rule and unsupported == 0))
        print(f"{seed} / criterion: target={plain} target_plus_status={aux} validity={rule} "
              f"aux_unjustified_choice={unsupported}")
    print(f"aux_gain_seeds={sum(gain for gain, _ in gains)}/{len(SEEDS)} "
          f"criterion_met={sum(success for _, success in gains) >= 2}")


if __name__ == "__main__":
    main()
