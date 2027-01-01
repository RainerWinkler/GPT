"""Compare how directory-note rules combine confirmations and denials."""

from collections import Counter
from functools import partial

from rw10_sorter_directory_note_attribution import (
    CORPUS as ATTRIBUTION,
    DEVELOPMENT,
    NEGATION,
    PILOT,
    PREVIOUS,
    QUOTE,
    clause_reading,
    clause_role,
    load,
)
from rw10_sorter_directory_note_audit import (
    build_transfer,
    check_same_inputs,
    direct_attribution,
    note_profiles,
)
from rw10_sorter_relation_extraction_audit import resolve, summarize
from rw10_sorter_relation_scope_audit import edges
from rw10_sorter_source_aside_audit import KNOWN_RESTRICTIONS
from rw10_sorter_source_directory_audit import KINDS, ambiguous, directory_assertion, score_profiles, words


CORPUS = ATTRIBUTION.with_name("2027-01-01-rw-10-sortierbahn-notizgegeninformation.json")
STATES = {
    "confirmation": ("confirmation",),
    "denial": ("direct",),
    "reported_denial": ("quoted",),
    "confirmation_with_denial": ("confirmation", "direct"),
    "confirmation_with_reported_denial": ("confirmation", "quoted"),
    "condition_conflict": ("confirmation", "condition"),
    "missing": (),
}
CONFIRMED = {"confirmation", "confirmation_with_reported_denial"}
CONTRAST_STATES = ("confirmation_with_denial", "confirmation_with_reported_denial")
RULES = {
    "carrier": partial(clause_reading, track_carrier=True),
    "scoped_veto": partial(clause_reading, track_carrier=True, block_denial=True),
    "unscoped_veto": partial(clause_reading, track_carrier=False, block_denial=True),
}


def build_notes(entry, kind):
    aside = words(entry["aside"])
    short, condition = words(entry["name"]), words(entry["condition"])
    assert ambiguous(aside) and aside == ("laut", *short, *condition) and aside.count("bei") == 1
    assert bool(KNOWN_RESTRICTIONS.intersection(zip(aside, aside[1:]))) == (kind == "cue")
    claim = entry["claim"]
    notes = {
        "confirmation": (entry["confirmation"], "name"),
        "condition": (f'Die Quelle heißt „{entry["name"]}“. Für die Zeitangabe gilt der Zusatz '
                      f'„{entry["condition"]}“.', "condition"),
    }
    for label in ("direct", "quoted"):
        annotation = entry[label]
        note = annotation["text"].format(claim=claim)
        assert note.count(claim) == 1 and tuple(map(words, QUOTE.findall(note))) == (aside[1:],)
        assert direct_attribution(aside, note) is None
        notes[label] = note, annotation["role"]

    direct, quoted = notes["direct"][0], notes["quoted"][0]
    assert direct != quoted and notes["direct"][1] == "denied" and notes["quoted"][1] == "reported"
    if entry["contrast"] == "Punkt oder Doppelpunkt":
        assert direct.replace(". ", ": ", 1) == quoted
    assert tuple(map(words, QUOTE.findall(entry["confirmation"]))) == (aside[1:],)
    return aside, notes


def build_stores(scenarios, scopes):
    stores = {}
    contrasts = set()
    for scenario in scenarios:
        family = scenario["name"]
        source, revision, clause = scopes[family]
        assert tuple(scenario["contrasts"]) == KINDS
        for kind, entry in scenario["contrasts"].items():
            aside, notes = build_notes(entry, kind)
            contrasts.add(entry["contrast"])
            for label in ("direct", "quoted"):
                note, gold = notes[label]
                scoped = clause_role(aside, note, track_carrier=True)
                unscoped = clause_role(aside, note, track_carrier=False)
                print(f"role / {family} / {kind} / {label}: scoped={scoped} unscoped={unscoped} gold={gold}")
            foreign = (source, revision, f"{clause}-fremd", aside)
            for state, labels in STATES.items():
                texts, annotated = stores.setdefault((family, state), ({}, {}))
                texts[foreign], annotated[foreign] = (notes["confirmation"][0],), ("name",)
                if labels:
                    key = (source, revision, clause, aside)
                    observations = [notes[label] for label in labels]
                    texts[key], annotated[key] = tuple(zip(*observations, strict=True))
    assert len(contrasts) == 4
    print("contrast_checks=passed")
    return stores


def annotated_reading(_aside, roles):
    return set(roles) - {"reported"} == {"name"}


def evaluate(groups, rows, gold, scenarios):
    scopes = {family["name"].split("/")[0]: (family["source"], family["revision"], family["clause"])
              for family, _ in groups}
    stores = build_stores(scenarios, scopes)
    rules = {**RULES, "structured_notes": annotated_reading}
    statuses = {arm: {} for arm in rules}
    access = {arm: Counter() for arm in rules}
    for name, status, events, tokens, before, _ in rows:
        family, *profile = name.split("/")
        state = profile[-1]
        texts, annotated = stores.get((family, state), ({}, {}))
        for arm, rule in rules.items():
            store = annotated if arm == "structured_notes" else texts
            calls, reversed_calls = Counter(), Counter()
            observed = directory_assertion(tokens, store, scopes[family], calls, rule)
            reversed_store = {key: notes[::-1] for key, notes in store.items()}
            assert directory_assertion(tokens, reversed_store, scopes[family], reversed_calls, rule) == observed
            assert calls == reversed_calls
            assert calls.total() == (state in STATES and profile[-2] == "assertion" and status != "revoked")
            access[arm].update(calls)
            statuses[arm][name, status] = resolve(events, edges(((observed, before),)))
    assert statuses["structured_notes"] == gold
    for arm, counts in access.items():
        assert counts == {"hit": 24, "miss": 4}
        print(f"access / {arm}: {dict(sorted(counts.items()))}")
    return statuses


def report(groups, active, statuses, reference):
    totals, solved = {}, {}
    conflicts = sorted(name for name, status in reference if status == "open"
                       and name.endswith(f"/assertion/{CONTRAST_STATES[0]}"))
    assert len(conflicts) == 4
    for arm, decisions in statuses.items():
        by_profile = score_profiles(arm, groups, decisions)
        solved[arm] = 0
        for name in conflicts:
            reported = name.removesuffix(CONTRAST_STATES[0]) + CONTRAST_STATES[1]
            outcomes = decisions[name, "open"], decisions[reported, "asserted"]
            solved[arm] += outcomes == ("open", "asserted")
            print(f"contrast / {arm} / {name.rsplit('/', 2)[0]}: direct={outcomes[0]} quoted={outcomes[1]}")
        totals[arm] = summarize(by_profile, active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")
        print(f"contrasts_solved / {arm}: {solved[arm]}/4")

    scoped = totals["scoped_veto"]
    safe = all(counts["unsupported_binding"] == counts["unjustified_choice"] == 0 for counts in scoped)
    retained = scoped[0]["supported_choice"] == totals["carrier"][0]["supported_choice"]
    print(f"criterion / scoped_veto: safe={safe} retained={retained} "
          f"criterion_met={solved['scoped_veto'] == 4 and safe and retained}")


def main():
    scenarios = load(CORPUS)
    history = load(PREVIOUS) + load(DEVELOPMENT) + load(PILOT)["test"] + load(NEGATION)["test"] + load(ATTRIBUTION)
    profiles = partial(note_profiles, states=STATES, confirmed=CONFIRMED)
    groups, rows, gold, active = build_transfer(scenarios, history, profile_builder=profiles, first_revision=94)
    check_same_inputs(groups, states=STATES)
    reference = score_profiles("structured_status", groups, gold)
    assert len(reference) == 60
    for counts in reference.values():
        assert counts["raw_pairs"] == counts["decided_pairs"] == 32
        assert counts["unsupported_binding"] == counts["unjustified_choice"] == counts["omitted_choice"] == 0
    assert tuple(counts["decided_pairs"] for counts in summarize(reference, active)) == (320, 1600)
    print("status_reference_checks=passed")
    report(groups, active, evaluate(groups, rows, gold, scenarios), gold)


if __name__ == "__main__":
    main()
