"""Audit quote decisions on word-matched adoption and revocation histories."""

import json
import re
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256

import torch

from rw10_sorter_quote_scope_audit import HEADER, QUOTE
from rw10_sorter_quote_status_pilot import (
    CORPUS as PILOT_CORPUS,
    METRICS,
    OPEN,
    SEEDS,
    STATUSES,
    Classifier,
    encode,
    frozen_decision,
    passage_frames,
    score_sample,
    target,
    train,
    training_rows,
)
from rw10_sorter_quote_validity_audit import sentence_status, transfer_pairs, validate


CORPUS = PILOT_CORPUS.with_name("2027-01-01-rw-10-sortierbahn-ereignisfolge.json")
CLOCK_PREFIX = re.compile(r"^Heute um ([01][0-9]|2[0-3]):([0-5][0-9]) Uhr\b")


def last_status(block: str, authority: re.Pattern) -> str:
    sentences = re.split(r"(?<=[.!?])\s+", QUOTE.sub("", block).strip())
    if len(sentences) != 2 or any(sentence.endswith("?") for sentence in sentences):
        return "open"
    statuses = tuple(sentence_status(sentence, authority) for sentence in sentences)
    if set(statuses) != {"asserted", "revoked"}:
        return "open"
    stamps = tuple(CLOCK_PREFIX.match(sentence) for sentence in sentences)
    if all(stamps):
        first, second = (match.groups() for match in stamps)
        if first == second:
            return "open"
        return statuses[0] if first > second else statuses[1]
    if any("uhr" in sentence.casefold().split() for sentence in sentences):
        return "open"
    return statuses[-1]


def last_decision(passage: str) -> int:
    header, *blocks = passage.splitlines()
    name = header.removeprefix(HEADER)
    authority = re.compile(rf"\b{re.escape(name)}\b", re.IGNORECASE)
    statuses = tuple(last_status(block, authority) for block in blocks)
    return OPEN if "open" in statuses else target(statuses)


def audit_pairs(pairs: tuple, decisions: dict[str, int]) -> Counter:
    totals = Counter()
    for pair in pairs:
        first, second = (score_sample(sample, decisions[sample.passage]) for sample in pair)
        totals.update(first + second)
        totals["raw_pairs"] += first["raw_correct"] * second["raw_correct"]
        totals["decided_pairs"] += first["decided"] * second["decided"]
    return totals


def display(arm: str, groups: list, decisions: dict[str, int]) -> dict[str, Counter]:
    totals = {}
    for family, pairs in groups:
        name = family["name"]
        counts = audit_pairs(pairs, decisions)
        totals[name] = counts
        assert counts["targeted_lookup"] == 2 * len(pairs)
        fields = (*METRICS, "correct_binding", "correct_open", "correct_abstention", "targeted_lookup")
        metrics = " ".join(f"{key}={counts[key]}" for key in fields)
        print(f"{arm} / {name}: {metrics}")
    return totals


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)

    payload = CORPUS.read_bytes()
    families = json.loads(payload)
    groups = [(family, transfer_pairs(family, tuple(family["profile"]))) for family in families]
    assert len({family["name"] for family in families}) == len(families) == 6
    print(f"corpus_sha256={sha256(payload).hexdigest()}")
    gold = {}
    for family, pairs in groups:
        active = "asserted" in family["profile"]
        validate(pairs, active)
        same_sequence = 0
        for first, second in pairs:
            left, right = passage_frames(first.passage), passage_frames(second.passage)
            same_sequence += left == right
            if active:
                for block_left, block_right in zip(first.passage.splitlines()[1:],
                                                  second.passage.splitlines()[1:], strict=True):
                    assert Counter(re.findall(r"\w+", block_left.casefold())) == Counter(
                        re.findall(r"\w+", block_right.casefold())
                    )
                assert tuple(map(Counter, left)) == tuple(map(Counter, right))
            for sample in (first, second):
                decision = target(tuple(status for status, _ in sample.annotations))
                assert gold.setdefault(sample.passage, decision) == decision
            assert (gold[first.passage] != gold[second.passage]) == active
        print(f"input / {family['name']}: pairs={len(pairs)} ordered_word_collisions={same_sequence}")

    reference = display("reference", groups, gold)
    for family, pairs in groups:
        counts = reference[family["name"]]
        assert counts["raw_pairs"] == counts["decided_pairs"] == len(pairs)
        assert counts["omitted_choice"] == counts["unsupported_binding"] == counts["unjustified_choice"] == 0
    print(f"reference_checks=passed distinct_passages={len(gold)}")
    if args.validate_only:
        return

    display("validity", groups, {passage: frozen_decision(passage) for passage in gold})
    last = display("last", groups, {passage: last_decision(passage) for passage in gold})
    supported = ("Weichenjournal", "Fachchronometer", "Sammelabschrift", "Doppelstempel")
    criterion = all(last[name]["decided_pairs"] == 32 for name in supported) and all(
        counts["unjustified_choice"] == 0 for counts in last.values()
    )
    print(f"last_rule_criterion_met={criterion}")

    pilot = PILOT_CORPUS.read_bytes()
    rows = training_rows(json.loads(pilot)["train"])
    words = sorted({word for frames, _ in rows for frame in frames for word in frame})
    vocabulary = {word: index for index, word in enumerate(words)}
    assert len(rows) == 72 and len(vocabulary) == 110
    training = (
        encode([frames for frames, _ in rows], vocabulary),
        torch.tensor([target(label) for _, label in rows]),
        torch.tensor([[STATUSES.index(status) for status in label] for _, label in rows]),
    )
    indices = {passage: index for index, passage in enumerate(gold)}
    inputs = encode([passage_frames(passage) for passage in gold], vocabulary)
    for family, pairs in groups:
        if "asserted" in family["profile"]:
            for first, second in pairs:
                assert torch.equal(inputs[indices[first.passage]], inputs[indices[second.passage]])
    print(f"tensor_checks=passed pilot_corpus_sha256={sha256(pilot).hexdigest()}")

    for seed in SEEDS:
        for auxiliary in (False, True):
            arm = "target+status" if auxiliary else "target"
            torch.manual_seed(seed)
            model = Classifier(len(vocabulary))
            trained = train(model, training, auxiliary)
            print(f"{seed} / {arm}: train_correct={trained}/{len(rows)}")
            with torch.inference_mode():
                logits, _ = model(inputs)
                decisions = dict(zip(gold, logits.argmax(dim=1).tolist(), strict=True))
            totals = display(f"{seed} / {arm}", groups, decisions)
            for family, _ in groups:
                if "asserted" in family["profile"]:
                    counts = totals[family["name"]]
                    assert counts["raw_correct"] <= 32
                    assert counts["raw_pairs"] == counts["decided_pairs"] == 0


if __name__ == "__main__":
    main()
