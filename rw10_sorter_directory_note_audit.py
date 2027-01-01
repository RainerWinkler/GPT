"""Audit evidence extracted from prose notes before scoring Sortierbahn decisions."""

import json
import re
from collections import Counter
from hashlib import sha256

from rw10_sorter_neutral_aside_audit import build_transfer, neutral_aside, profiles
from rw10_sorter_relation_extraction_audit import resolve, summarize
from rw10_sorter_relation_scope_audit import edges
from rw10_sorter_source_aside_audit import KNOWN_RESTRICTIONS
from rw10_sorter_source_directory_audit import (
    CORPUS as PREVIOUS,
    KINDS,
    ambiguous,
    asserted,
    directory_assertion,
    score_profiles,
    unique_reading,
    words,
)


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.json")
NOTE_ROLES = {
    "name_direct": "name",
    "condition_direct": "condition",
    "name_paraphrase": "name",
    "condition_paraphrase": "condition",
    "quote": None,
    "proposal": None,
    "negation": None,
}
STATES = {
    **{key: (key,) for key in NOTE_ROLES},
    "conflict": ("name_direct", "condition_direct"),
    "mixed_conflict": ("name_direct", "condition_paraphrase"),
    "name_plus_quote": ("name_direct", "quote"),
    "missing": (),
}
CONFIRMED = {"name_direct", "name_paraphrase", "name_plus_quote"}
ACTIVE_PAIRS, CONTROL_PAIRS = 448, 2496
NAME_FRAME = re.compile(r'Als Quellenname ist „([^„“]+)“ eingetragen\.')
CONDITION_FRAME = re.compile(r'Die Quelle heißt „([^„“]+)“\. Für die Zeitangabe gilt der Zusatz „([^„“]+)“\.')


def note_profiles(scenario, events, forward, *, states=STATES, confirmed=CONFIRMED):
    phrases = {kind: scenario["contrasts"][kind]["aside"] for kind in KINDS}
    for key, status, sentence, marked in profiles(
        {**scenario, **phrases}, events, forward, kinds=("plain", *KINDS), conditions=(), neutral_kinds=(),
    ):
        if key == "plain/question":
            continue
        if key.split("/")[0] not in KINDS:
            yield key, status, sentence, marked
            continue
        for state in states:
            expected = status if state in confirmed else "open"
            yield f"{key}/{state}", expected, sentence, marked


def make_stores(scenario, scope, state):
    texts, annotated = {}, {}
    source, revision, clause = scope
    assert set(scenario["contrasts"]) == set(KINDS)
    for kind, entry in scenario["contrasts"].items():
        aside = words(entry["aside"])
        short, condition = words(entry["short_name"]), words(entry["condition"])
        assert ambiguous(aside) and aside == ("laut", *short, *condition) and aside.count("bei") == 1
        assert bool(KNOWN_RESTRICTIONS.intersection(zip(aside, aside[1:]))) == (kind == "cue")
        notes = entry["notes"]
        assert notes.keys() == NOTE_ROLES.keys() and len(set(notes.values())) == len(NOTE_ROLES)
        records = {"name": (aside[1:], ()), "condition": (short, condition), None: None}
        foreign = (source, revision, f"{clause}-fremd", aside)
        texts[foreign] = (notes["name_direct"],)
        annotated[foreign] = (records["name"],)
        if STATES[state]:
            key = (*scope, aside)
            texts[key] = tuple(notes[note] for note in STATES[state])
            annotated[key] = tuple(records[NOTE_ROLES[note]] for note in STATES[state])
    return texts, annotated


def find_full_name(aside, note):
    name = aside[1:]
    tokens = words(note)
    if any(tokens[start:start + len(name)] == name for start in range(len(tokens) - len(name) + 1)):
        return name, ()
    return None


def direct_attribution(_aside, note):
    if match := NAME_FRAME.fullmatch(note):
        return words(match[1]), ()
    if match := CONDITION_FRAME.fullmatch(note):
        return words(match[1]), words(match[2])
    return None


def extracted_reading(aside, notes, extract, *, require_all=False):
    records = tuple(extract(aside, note) for note in notes)
    if require_all and None in records:
        return False
    return annotated_reading(aside, records)


def annotated_reading(aside, records):
    return unique_reading(aside, (record for record in records if record is not None))


def check_same_inputs(groups, *, states=STATES):
    visible = {}
    seen_states = {}
    for family, pairs in groups:
        context, _, state = family["name"].rpartition("/")
        if state not in states:
            continue
        inputs = tuple((sample.row.case.render(), sample.row.reply, sample.row.document, sample.passage)
                       for pair in pairs for sample in pair)
        assert visible.setdefault(context, inputs) == inputs, family["name"]
        seen_states.setdefault(context, set()).add(state)
    assert len(visible) == 8 and all(len(inputs) == 64 for inputs in visible.values())
    assert all(seen == set(states) for seen in seen_states.values())
    print(f"same_inputs=8 groups of 64 inputs across {len(states)} directory states")


def record_role(record):
    if record is None:
        return "none"
    return "condition" if record[1] else "name"


def score_notes(stores, scopes):
    counts = {arm: Counter() for arm in ("full_name", "attribution")}
    gold_counts = Counter()
    for (family, state), (texts, annotated) in stores.items():
        for key, notes in texts.items():
            if key[:-1] != scopes[family]:
                continue
            for label, note, gold in zip(STATES[state], notes, annotated[key], strict=True):
                role = record_role(gold)
                gold_counts[role] += 1
                for arm, extract in (("full_name", find_full_name), ("attribution", direct_attribution)):
                    record = extract(key[-1], note)
                    if record == gold:
                        counts[arm][f"correct_{role}"] += 1
                        continue
                    print(f"note_error / {arm} / {family} / {state} / {label}: {record_role(record)}/{role}")
                    if record is not None:
                        counts[arm]["false_accept"] += 1
                    if gold is not None:
                        counts[arm][f"missed_{role}"] += 1
    assert gold_counts == {"name": 20, "condition": 16, "none": 16}
    print(f"notes / gold: {dict(sorted(gold_counts.items()))}")
    for arm, result in counts.items():
        print(f"notes / {arm}: {dict(sorted(result.items()))}")


def evaluate(groups, rows, gold, active, scenarios, *, extra_rules=None):
    reference = score_profiles("structured_status", groups, gold)
    assert len(reference) == 92
    for counts in reference.values():
        assert counts["raw_pairs"] == counts["decided_pairs"] == 32
        assert counts["unsupported_binding"] == counts["unjustified_choice"] == counts["omitted_choice"] == 0
    assert tuple(counts["decided_pairs"] for counts in summarize(reference, active)) == (ACTIVE_PAIRS, CONTROL_PAIRS)
    print("status_reference_checks=passed")

    scopes = {family["name"].split("/")[0]: (family["source"], family["revision"], family["clause"])
              for family, _ in groups}
    stores = {(family, state): make_stores(scenario, scopes[family], state)
              for family, scenario in scenarios.items() for state in STATES}
    score_notes(stores, scopes)

    def full_name(aside, notes):
        return any(find_full_name(aside, note) is not None for note in notes)

    def attribution(aside, notes):
        return extracted_reading(aside, notes, direct_attribution)

    def complete_attribution(aside, notes):
        return extracted_reading(aside, notes, direct_attribution, require_all=True)

    rules = {"full_name": full_name, "attribution": attribution,
             "complete_attribution": complete_attribution, "structured_notes": annotated_reading}
    rules.update(extra_rules or {})
    statuses = {arm: {} for arm in ("baseline", *rules)}
    access = {arm: Counter() for arm in rules}
    for name, status, events, tokens, before, _ in rows:
        family, *profile = name.split("/")
        state = profile[-1]
        texts, annotated = stores.get((family, state), ({}, {}))
        observed = {"baseline": asserted(tokens, neutral_aside)}
        for arm, rule in rules.items():
            store = annotated if arm == "structured_notes" else texts
            calls = Counter()
            scope = scopes[family]
            observed[arm] = directory_assertion(tokens, store, scope, calls, rule)
            expected_lookup = state in STATES and profile[-2] == "assertion" and status != "revoked"
            assert calls.total() == expected_lookup
            reversed_store = {key: notes[::-1] for key, notes in store.items()}
            repeated_calls = Counter()
            assert directory_assertion(tokens, reversed_store, scope, repeated_calls, rule) == observed[arm]
            assert calls == repeated_calls
            access[arm].update(calls)
        for arm, decision in observed.items():
            resolved = resolve(events, edges(((decision, before),)))
            if resolved != status:
                print(f"status_error / {arm} / {name}: {resolved}/{status}")
            statuses[arm][name, status] = resolved
    assert statuses["structured_notes"] == gold
    for arm, counts in access.items():
        assert counts == {"hit": 40, "miss": 4}
        print(f"access / {arm}: {dict(sorted(counts.items()))}")
    return statuses


def report(groups, active, statuses, *, comparison="baseline"):
    totals = {}
    for arm, decisions in statuses.items():
        exact = sum(status == observed for (_, status), observed in decisions.items())
        print(f"frames / {arm}: exact={exact}/{len(decisions)}")
        by_profile = score_profiles(arm, groups, decisions)
        for state in STATES:
            counts = sum((counts for name, counts in by_profile.items()
                          if name.endswith(f"/assertion/{state}")), Counter())
            print(f"state / {arm} / {state}: pairs={counts['decided_pairs']}/128 "
                  f"supported_choice={counts['supported_choice']} unsupported_binding={counts['unsupported_binding']} "
                  f"unjustified_choice={counts['unjustified_choice']} omitted_choice={counts['omitted_choice']}")
        totals[arm] = summarize(by_profile, active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")

    for arm, (selected, controls) in totals.items():
        gain = selected["supported_choice"] - totals[comparison][0]["supported_choice"]
        safe = all(counts["unsupported_binding"] == counts["unjustified_choice"] == 0
                   for counts in (selected, controls))
        print(f"criterion / {arm}: choice_gain={gain} safe={safe} criterion_met={gain > 0 and safe}")


def main():
    payload, previous = CORPUS.read_bytes(), PREVIOUS.read_bytes()
    for path, data in ((CORPUS, payload), (PREVIOUS, previous)):
        print(f"sha256 / {path.name}: {sha256(data).hexdigest()}")
    corpus = json.loads(payload)
    groups, rows, gold, active = build_transfer(
        corpus, json.loads(previous), profile_builder=note_profiles, first_revision=86,
    )
    check_same_inputs(groups)
    statuses = evaluate(groups, rows, gold, active, {scenario["name"]: scenario for scenario in corpus})
    report(groups, active, statuses)


if __name__ == "__main__":
    main()
