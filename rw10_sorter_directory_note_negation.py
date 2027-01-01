"""Test note-level and sentence-level negation on new directory notes."""

import json
import re
from collections import Counter
from functools import partial
from hashlib import sha256

import torch

from rw10_sorter_directory_note_pilot import (
    CORPUS as PILOT,
    DEVELOPMENT,
    PREVIOUS,
    QUOTE,
    annotated_reading,
    build_transfer,
    check_same_inputs,
    design_rows,
    direct_attribution,
    evaluate,
    fit,
    frame_tokens,
    hybrid_reading,
    note_profiles,
    report,
    role_record,
    test_rows,
    text_features,
    words,
)


CORPUS = PILOT.with_name("2027-01-01-rw-10-sortierbahn-notiznegation.json")
NEGATORS = r"nicht|nie|keineswegs|keinesfalls"
NEGATION = re.compile(rf"\b(?:{NEGATORS})\b", re.IGNORECASE)
SENTENCES = re.compile(r'(?:„[^„“]+“|[^„.!?;])+')
NAME_FRAME = re.compile(
    rf'(?:Die|Der|Das) \w+ (?:bestätigt|führt) (?:(?P<negation>{NEGATORS}) )?'
    r'„(?P<name>[^„“]+)“ als (?:amtlichen|gültigen|verbindlichen) (?:Namen|Titel|Quellennamen)'
)
NEGATION_FEATURE = ("negation", "present")


def masked(note):
    return QUOTE.sub(" zitattoken ", note)


def quote_sentences(note):
    return [sentence.strip() for sentence in SENTENCES.findall(note) if QUOTE.search(sentence)]


def note_negation_features(note):
    features = text_features(note)
    if NEGATION.search(masked(note)):
        features.add(NEGATION_FEATURE)
    return features


def sentence_negation_features(note):
    features = text_features(note)
    if any(NEGATION.search(masked(sentence)) for sentence in quote_sentences(note)):
        features.add(NEGATION_FEATURE)
    return features


def lexical_role(aside, note):
    sentences = quote_sentences(note)
    if len(sentences) == 1 and (match := NAME_FRAME.fullmatch(sentences[0])):
        if words(match["name"]) == aside[1:]:
            return "none" if match["negation"] else "name"
    return "unknown"


def lexical_reading(aside, notes):
    records = []
    for note in notes:
        record = direct_attribution(aside, note)
        if record is None:
            role = lexical_role(aside, note)
            if role == "unknown":
                return False
            if role == "none":
                continue
            record = (aside[1:], ())
        records.append(record)
    return annotated_reading(aside, records)


def paired_rows(scenario, pairs):
    return [
        (role, pair["frame"].format(full=entry["aside"].removeprefix("laut "), neg=neg))
        for entry in scenario["contrasts"].values()
        for pair in pairs
        for role, neg in (("name", ""), ("none", pair["negator"] + " "))
    ]


def check_splits(train, calibration, held_out, entries, pilot):
    splits = ([note for _, note in train], [note for _, note in calibration], [row[-1] for row in held_out])
    frames = [set(map(frame_tokens, split)) for split in splits]
    assert [len(split) for split in splits] == [72, 36, 20]
    assert [len(split) for split in frames] == [36, 18, 20]
    assert len(set.union(*frames)) == sum(map(len, frames))
    old_frames = {frame_tokens(row[-1]) for row in test_rows(pilot["test"])}
    assert not old_frames.intersection(frames[-1])
    novel_negator = re.compile(r"\b(?:keineswegs|keinesfalls)\b ")
    assert not any(novel_negator.search(masked(note)) for split in splits[:2] for note in split)
    expected_presence = {
        "clean": (False, False), "other_sentence": (True, False),
        "inside_quote": (False, False), "same_sentence": (True, True),
    }
    assert Counter(entry["control"] for entry in entries.values()) == dict.fromkeys(expected_presence, 1)
    for entry in entries.values():
        name, denial = (entry["notes"][key] for key in ("name_paraphrase", "negation"))
        assert QUOTE.findall(name) == QUOTE.findall(denial)
        assert novel_negator.sub("", masked(denial)) == masked(name)
        assert (NEGATION_FEATURE in note_negation_features(name),
                NEGATION_FEATURE in sentence_negation_features(name)) == expected_presence[entry["control"]]
        assert NEGATION_FEATURE in note_negation_features(denial)
        assert NEGATION_FEATURE in sentence_negation_features(denial)
    print("split_and_contrast_checks=passed")


def diagnose(label, held_out, entries, predict, *, features=None, train=()):
    vocabulary = set().union(*(features(note) for _, note in train)) if features else set()
    counts = Counter()
    roles = {}
    for scenario, kind, key, gold, note in held_out:
        aside = words(entries[scenario, kind]["aside"])
        role = predict(aside, note)
        roles[scenario, kind, key] = role
        counts[gold, role] += 1
        if role in ("name", "condition"):
            record = role_record(aside, note, role)
            if record is not None and role != gold:
                counts["unjustified_record"] += 1
            if record is None:
                counts["rejected_span"] += 1
        print(f"role / {label} / {scenario} / {kind} / {key}: {role}/{gold}")
    for scope, entry in entries.items():
        name, denial = (entry["notes"][key] for key in ("name_paraphrase", "negation"))
        same = (features(name) & vocabulary == features(denial) & vocabulary) if features else "n/a"
        affirmed, negated = (roles[(*scope, key)] for key in ("name_paraphrase", "negation"))
        print(f"pair / {label} / {entry['control']}: same_vector={same} "
              f"roles={affirmed},{negated} both_correct={(affirmed, negated) == ('name', 'none')}")
    print(f"role_totals / {label}: {counts}")


def accepted_role(predict, threshold, _aside, note):
    (role, score), = predict((note,))
    return role if score >= threshold else "unknown"


def main():
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    inputs = []
    for path in (CORPUS, PILOT, DEVELOPMENT, PREVIOUS):
        payload = path.read_bytes()
        print(f"sha256 / {path.name}: {sha256(payload).hexdigest()}")
        inputs.append(json.loads(payload))
    corpus, pilot, development, previous = inputs
    train = design_rows(development[0], pilot["train"], 8) + paired_rows(development[0], corpus["train_pairs"])
    calibration = (design_rows(development[1], pilot["calibration"], 4)
                   + paired_rows(development[1], corpus["calibration_pairs"]))
    scenarios = corpus["test"]
    held_out = test_rows(scenarios)
    entries = {(scenario["name"], kind): entry for scenario in scenarios
               for kind, entry in scenario["contrasts"].items()}
    check_splits(train, calibration, held_out, entries, pilot)

    variants = {"role_text": text_features, "negation_note": note_negation_features,
                "negation_sentence": sentence_negation_features}
    classifiers = {label: fit(train, calibration, features) for label, features in variants.items()}
    rules = {"lexical": lexical_reading}
    diagnose("lexical", held_out, entries, lexical_role)
    for label, (predict, threshold) in classifiers.items():
        rules[label] = partial(hybrid_reading, predict=predict, threshold=threshold)
        diagnose(label, held_out, entries, partial(accepted_role, predict, threshold),
                 features=variants[label], train=train)
    groups, rows, gold, active = build_transfer(
        scenarios, previous + development + pilot["test"], profile_builder=note_profiles, first_revision=90,
    )
    check_same_inputs(groups)
    statuses = evaluate(groups, rows, gold, active, {scenario["name"]: scenario for scenario in scenarios},
                        extra_rules=rules)
    report(groups, active, statuses, comparison="complete_attribution")


if __name__ == "__main__":
    main()
