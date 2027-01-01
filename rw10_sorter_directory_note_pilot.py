"""Compare calibrated note-role classifiers against direct attribution."""

import json
import re
from collections import Counter
from functools import partial
from hashlib import sha256
from itertools import product

import torch
from torch import nn
from torch.nn import functional as F

from rw10_sorter_directory_note_audit import (
    CORPUS as DEVELOPMENT,
    NOTE_ROLES,
    PREVIOUS,
    annotated_reading,
    build_transfer,
    check_same_inputs,
    direct_attribution,
    evaluate,
    note_profiles,
    report,
    words,
)


CORPUS = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-notizenpilot.json")
ROLES = ("name", "condition", "none")
THRESHOLDS = (0.50, 0.60, 0.70, 0.80, 0.90, 0.95, 0.99, float("inf"))
QUOTE = re.compile(r"„([^„“]+)“")


def frame_tokens(note):
    return tuple(token for token in words(QUOTE.sub(" zitattoken ", note)) if token.isalpha())


def text_features(note):
    tokens = frame_tokens(note)
    return {(token,) for token in tokens} | set(zip(tokens, tokens[1:]))


def shape_features(note):
    return {("quotes", str(len(QUOTE.findall(note))))}


def design_rows(scenario, templates, count):
    assert set(templates) == set(ROLES)
    assert all(len(frames) == count for frames in templates.values())
    return [
        (role, frame.format(full=entry["aside"].removeprefix("laut "),
                            short=entry["short_name"], condition=entry["condition"]))
        for entry in scenario["contrasts"].values()
        for role, frames in templates.items()
        for frame in frames
    ]


def test_rows(scenarios):
    rows = []
    for scenario in scenarios:
        for kind, entry in scenario["contrasts"].items():
            aside = words(entry["aside"])
            spans = {aside[1:], words(entry["short_name"]), words(entry["condition"])}
            for label, role in NOTE_ROLES.items():
                note = entry["notes"][label]
                assert set(map(words, QUOTE.findall(note))) <= spans
                assert (direct_attribution(aside, note) is not None) == label.endswith("_direct")
                if label.endswith("_direct"):
                    continue
                if role is not None:
                    assert role_record(aside, note, role) == (
                        (aside[1:], ()) if role == "name"
                        else (words(entry["short_name"]), words(entry["condition"]))
                    )
                rows.append((scenario["name"], kind, label, role or "none", note))
    return rows


def encode(notes, features, vocabulary):
    matrix = torch.zeros(len(notes), len(vocabulary))
    for row, note in enumerate(notes):
        for feature in features(note):
            if feature in vocabulary:
                matrix[row, vocabulary[feature]] = 1
    return matrix


def fit(train, calibration, features):
    train_roles, train_notes = zip(*train, strict=True)
    calibration_roles, calibration_notes = zip(*calibration, strict=True)
    vocabulary = {feature: i for i, feature in enumerate(
        sorted(set().union(*(features(note) for note in train_notes)))
    )}
    inputs = encode(train_notes, features, vocabulary)
    targets = torch.tensor([ROLES.index(role) for role in train_roles])
    model = nn.Linear(len(vocabulary), len(ROLES))
    nn.init.zeros_(model.weight)
    nn.init.zeros_(model.bias)
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.03)
    for _ in range(100):
        optimizer.zero_grad()
        loss = F.cross_entropy(model(inputs), targets)
        loss.backward()
        optimizer.step()

    @torch.inference_mode()
    def predict(notes):
        results = model(encode(notes, features, vocabulary)).softmax(dim=1).max(dim=1)
        return [(ROLES[index], score) for index, score in zip(
            results.indices.tolist(), results.values.tolist(), strict=True
        )]

    cal_predictions = predict(calibration_notes)
    for threshold in THRESHOLDS:
        accepted = [(predicted, gold) for (predicted, score), gold
                    in zip(cal_predictions, calibration_roles, strict=True) if score >= threshold]
        if all(predicted == gold for predicted, gold in accepted):
            break
    train_correct = sum(predicted == gold for (predicted, _), gold
                        in zip(predict(train_notes), train_roles, strict=True))
    print(f"fit / {features.__name__}: features={len(vocabulary)} "
          f"parameters={sum(p.numel() for p in model.parameters())} train_correct={train_correct}/{len(train)} "
          f"threshold={threshold} cal_accepted={len(accepted)}/{len(calibration)}")
    return predict, threshold


def role_record(aside, note, role):
    spans = set(map(words, QUOTE.findall(note)))
    if role == "name":
        return (aside[1:], ()) if aside[1:] in spans else None
    assert role == "condition"
    candidates = {(name, condition) for name, condition in product(spans, repeat=2)
                  if ("laut", *name, *condition) == aside and "bei" in condition}
    return next(iter(candidates)) if len(candidates) == 1 else None


def hybrid_reading(aside, notes, *, predict, threshold):
    records = []
    for note in notes:
        record = direct_attribution(aside, note)
        if record is None:
            (role, score), = predict((note,))
            if score < threshold:
                return False
            if role == "none":
                continue
            record = role_record(aside, note, role)
            if record is None:
                return False
        records.append(record)
    return annotated_reading(aside, records)


def report_roles(label, predictions, threshold, rows):
    counts = Counter()
    for (scenario, kind, key, gold, _), (predicted, score) in zip(rows, predictions, strict=True):
        result = predicted if score >= threshold else "unknown"
        counts[gold, result] += 1
        print(f"role / {label} / {scenario} / {kind} / {key}: {result}/{gold} "
              f"argmax={predicted} score={score:.6f}")
    print(f"roles / {label}: {dict(sorted(counts.items()))}")


def main():
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    payloads = [path.read_bytes() for path in (CORPUS, DEVELOPMENT, PREVIOUS)]
    for path, payload in zip((CORPUS, DEVELOPMENT, PREVIOUS), payloads, strict=True):
        print(f"sha256 / {path.name}: {sha256(payload).hexdigest()}")
    corpus, development, previous = map(json.loads, payloads)
    train = design_rows(development[0], corpus["train"], 8)
    calibration = design_rows(development[1], corpus["calibration"], 4)
    scenarios = corpus["test"]
    held_out = test_rows(scenarios)
    test_notes = [row[-1] for row in held_out]
    split_notes = ([note for _, note in train], [note for _, note in calibration], test_notes)
    frame_sets = [set(map(frame_tokens, notes)) for notes in split_notes]
    assert [len(notes) for notes in split_notes] == [48, 24, 20]
    assert [len(frames) for frames in frame_sets] == [24, 12, 20]
    assert len(set.union(*frame_sets)) == sum(map(len, frame_sets))
    assert all(direct_attribution((), note) is None for notes in split_notes for note in notes)
    assert Counter(row[3] for row in held_out) == {"name": 4, "condition": 4, "none": 12}
    print("split_checks=passed")

    classifiers = {label: fit(train, calibration, features)
                   for label, features in (("role_text", text_features), ("role_quote_count", shape_features))}
    for label, (predict, threshold) in classifiers.items():
        report_roles(label, predict(test_notes), threshold, held_out)
    rules = {label: partial(hybrid_reading, predict=predict, threshold=threshold)
             for label, (predict, threshold) in classifiers.items()}
    groups, rows, gold, active = build_transfer(
        scenarios, previous + development, profile_builder=note_profiles, first_revision=88,
    )
    check_same_inputs(groups)
    statuses = evaluate(groups, rows, gold, active, {scenario["name"]: scenario for scenario in scenarios},
                        extra_rules=rules)
    report(groups, active, statuses, comparison="complete_attribution")


if __name__ == "__main__":
    main()
