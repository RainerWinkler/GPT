"""Audit the scope of reported confirmations in directory notes."""

import json
import re
from collections import Counter
from functools import partial
from hashlib import sha256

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


CORPUS = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-notizaussagetraeger.json")
PILOT = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-notizenpilot.json")
NEGATION = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-notiznegation.json")
QUOTE = re.compile(r"„([^„“]+)“")
SENTENCES = re.compile(r'(?:„[^„“]+“|[^„“.!?;])+[.!?;]')
NAME_CLAUSE = re.compile(
    r'(?:Die|Der|Das) \w+ (?:bestätigt|führt) (?:(?P<negation>nicht|nie|keineswegs|keinesfalls) )?'
    r'„(?P<name>[^„“]+)“ als (?:amtlichen|gültigen|verbindlichen) (?:Namen|Titel|Quellennamen)'
    r'(?:, obwohl (?:der|die|das) \w+ nicht (?:vorliegt|lesbar ist))?'
)
REPORT_FRAME = re.compile(
    r'(?:Im|Auf dem) \w+ steht (?:der|ein) (?:Satz|Beispielsatz)|(?:Der|Die|Das) \w+ zitiert'
)


def named_clause(note, *, track_carrier):
    sentences = SENTENCES.findall(note)
    if "".join(sentences) != note or len(QUOTE.findall(note)) != 1:
        return None
    sentence = next(sentence.strip() for sentence in sentences if QUOTE.search(sentence))
    if not sentence.endswith("."):
        return None
    prefix, opening_quote, rest = sentence[:-1].partition("„")
    frame, separator, lead = prefix.partition(":")
    clause = (lead.lstrip() if separator else prefix) + opening_quote + rest
    match = NAME_CLAUSE.fullmatch(clause)
    if match is None:
        return None
    name = words(match["name"])
    if separator and track_carrier:
        return ("reported", name) if REPORT_FRAME.fullmatch(frame) else None
    return ("denied" if match["negation"] else "name"), name


def clause_role(aside, note, *, track_carrier):
    claim = named_clause(note, track_carrier=track_carrier)
    if claim is not None and claim[1] == aside[1:]:
        return claim[0]
    return "unknown"


def clause_reading(aside, notes, *, track_carrier, block_denial=False):
    records = []
    for note in notes:
        record = direct_attribution(aside, note)
        if record is None:
            role = clause_role(aside, note, track_carrier=track_carrier)
            if role == "unknown" or (block_denial and role == "denied"):
                return False
            if role in {"reported", "denied"}:
                continue
            record = aside[1:], ()
        records.append(record)
    return annotated_reading(aside, records)


def build_notes(scenarios):
    rows = []
    contrasts = set()
    gold_roles = {**NOTE_ROLES, "quote": "reported", "proposal": "proposal", "negation": "denied"}
    for scenario in scenarios:
        for kind, entry in scenario["contrasts"].items():
            aside = words(entry["aside"])
            claim = entry["claim"]
            notes, pair = entry["notes"], entry["pair"]
            assert notes.keys().isdisjoint(pair) and pair.keys() == {"name_paraphrase", "quote"}
            assert [pair[label]["carrier"] for label in ("name_paraphrase", "quote")] == [
                "Verzeichnis", "Mustertext",
            ]
            assert tuple(map(words, QUOTE.findall(claim))) == (aside[1:],)
            for label, annotation in pair.items():
                notes[label] = annotation["text"].format(claim=claim)
                assert notes[label].count(claim) == 1
                assert QUOTE.findall(notes[label]) == QUOTE.findall(claim)
            contrast = entry["contrast"]
            assert contrast not in contrasts
            contrasts.add(contrast)
            if contrast == "Punkt oder Doppelpunkt":
                assert notes["name_paraphrase"].replace(". ", ": ", 1) == notes["quote"]
            assert notes.keys() == gold_roles.keys() and len(set(notes.values())) == len(notes)
            for label, note in notes.items():
                assert (direct_attribution(aside, note) is not None) == label.endswith("_direct")
                if not label.endswith("_direct"):
                    rows.append((scenario["name"], kind, contrast, aside, label, gold_roles[label], note))
    assert len(contrasts) == 4 and len(rows) == 20
    print("contrast_checks=passed")
    return rows


def diagnose(rows, *, track_carrier):
    label = "carrier" if track_carrier else "clause_only"
    counts = Counter()
    for scenario, kind, contrast, aside, key, gold, note in rows:
        role = clause_role(aside, note, track_carrier=track_carrier)
        counts[gold, role] += 1
        if role == "name" and gold != "name":
            counts["unjustified_record"] += 1
        print(f"role / {label} / {scenario} / {kind} / {contrast} / {key}: {role}/{gold}")
    print(f"role_totals / {label}: {counts}")


def load(path):
    payload = path.read_bytes()
    print(f"sha256 / {path.name}: {sha256(payload).hexdigest()}")
    return json.loads(payload)


def main():
    scenarios = load(CORPUS)
    history = load(PREVIOUS) + load(DEVELOPMENT) + load(PILOT)["test"] + load(NEGATION)["test"]
    notes = build_notes(scenarios)
    groups, rows, gold, active = build_transfer(
        scenarios, history, profile_builder=note_profiles, first_revision=92,
    )
    check_same_inputs(groups)
    rules = {
        "clause_only": partial(clause_reading, track_carrier=False),
        "carrier": partial(clause_reading, track_carrier=True),
    }
    statuses = evaluate(groups, rows, gold, active, {scenario["name"]: scenario for scenario in scenarios},
                        extra_rules=rules)
    for track_carrier in (False, True):
        diagnose(notes, track_carrier=track_carrier)
    report(groups, active, statuses, comparison="complete_attribution")


if __name__ == "__main__":
    main()
