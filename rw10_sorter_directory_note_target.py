"""Audit denial targets using a local register of canonical names and aliases."""

from collections import Counter
from functools import partial

from rw10_sorter_directory_note_attribution import (
    CORPUS as ATTRIBUTION,
    DEVELOPMENT,
    NEGATION,
    PILOT,
    PREVIOUS,
    load,
    named_clause,
)
from rw10_sorter_directory_note_audit import build_transfer, check_same_inputs, note_profiles
from rw10_sorter_directory_note_conflict import CORPUS as CONFLICT, RULES, annotated_reading
from rw10_sorter_relation_extraction_audit import resolve, summarize
from rw10_sorter_relation_scope_audit import edges
from rw10_sorter_source_aside_audit import KNOWN_RESTRICTIONS
from rw10_sorter_source_directory_audit import KINDS, ambiguous, directory_assertion, score_profiles, words


CORPUS = CONFLICT.with_name("2027-01-01-rw-10-sortierbahn-notiznamensbezug.json")
VETO = RULES["scoped_veto"]
STATES = {
    "confirmation": (("confirmation", "name"),),
    "denial": (("same", "denied"),),
    "same": (("confirmation", "name"), ("same", "denied")),
    "other": (("confirmation", "name"), ("other", "other")),
    "alias_other": (("confirmation", "name"), ("alias", "other")),
    "alias_same": (("confirmation", "name"), ("alias", "denied")),
    "alias_ambiguous": (("confirmation", "name"), ("alias", "unknown")),
    "alias_unlisted": (("confirmation", "name"), ("alias", "unknown")),
    "reported": (("confirmation", "name"), ("reported", "reported")),
    "condition_conflict": (("confirmation", "name"), ("condition", "condition")),
    "missing": (),
}
CONFIRMED = {"confirmation", "other", "alias_other", "reported"}
TARGET_STATES = ("same", "other", "alias_other", "alias_same", "alias_ambiguous", "alias_unlisted")
ARMS = ("frozen_veto", "ignore_mismatch", "local_register", "structured_notes")


def register_target(catalog, accesses, requested, mentioned):
    entries = catalog.get(mentioned)
    if entries is None:
        accesses["miss"] += 1
        return "unknown"
    accesses["hit"] += 1
    if len(entries) != 1:
        return "unknown"
    return "denied" if entries == (requested,) else "other"


def target_reading(aside, notes, *, resolve_target, roles):
    relevant = []
    for note in notes:
        claim = named_clause(note, track_carrier=True)
        if claim is not None and claim[0] == "denied":
            mentioned = claim[1]
            role = "denied" if mentioned == aside[1:] else resolve_target(aside[1:], mentioned)
            roles[role] += 1
            if role == "other":
                continue
        relevant.append(note)
    return VETO(aside, relevant)


def build_stores(scenarios, scopes):
    stores = {}
    for scenario in scenarios:
        family = scenario["name"]
        source, revision, clause = scopes[family]
        assert tuple(scenario["contrasts"]) == KINDS
        for kind, entry in scenario["contrasts"].items():
            aside = words(entry["aside"])
            requested, other, alias = aside[1:], words(entry["other"]), words(entry["alias"])
            short, condition = words(entry["name"]), words(entry["condition"])
            assert ambiguous(aside) and requested == (*short, *condition) and aside.count("bei") == 1
            assert bool(KNOWN_RESTRICTIONS.intersection(zip(aside, aside[1:]))) == (kind == "cue")
            assert len({requested, other, alias}) == 3
            assert other[:len(short)] == alias[:len(short)] == short
            assert other[-len(condition):] == condition and len(other) == len(requested) + 1

            confirmation = f'Als Quellenname ist „{entry["aside"].removeprefix("laut ")}“ eingetragen.'
            template = f'{entry["lead"]} „{{}}“ {entry["ending"]}'
            preamble = entry.get("preamble", "")
            denial = template.format(entry["aside"].removeprefix("laut "))
            notes = {
                "confirmation": confirmation,
                "same": preamble + denial,
                "other": preamble + template.format(entry["other"]),
                "alias": preamble + template.format(entry["alias"]),
                "reported": f'{preamble}{entry["report"]} {denial}',
                "condition": (f'Die Quelle heißt „{entry["name"]}“. Für die Zeitangabe gilt der Zusatz '
                              f'„{entry["condition"]}“.'),
            }
            assert len(set(notes.values())) == len(notes)
            foreign = (source, revision, f"{clause}-fremd", aside)
            for state, annotations in STATES.items():
                texts, annotated, catalog = stores.setdefault((family, state), ({}, {}, {}))
                catalog[requested], catalog[other] = (requested,), (other,)
                alias_entries = {
                    "alias_other": (other,),
                    "alias_same": (requested,),
                    "alias_ambiguous": (requested, other),
                }.get(state)
                if alias_entries:
                    catalog[alias] = alias_entries
                texts[foreign], annotated[foreign] = (confirmation,), ("name",)
                if annotations:
                    key = (source, revision, clause, aside)
                    texts[key] = tuple(notes[label] for label, _ in annotations)
                    annotated[key] = tuple(role for _, role in annotations if role != "other")
    print("contrast_checks=passed")
    return stores


def evaluate(rows, gold, stores, scopes):
    statuses = {arm: {} for arm in ARMS}
    accesses = {arm: Counter() for arm in ARMS}
    name_accesses = Counter()
    matched_roles = 0
    for name, status, events, tokens, before, _ in rows:
        family, *profile = name.split("/")
        state = profile[-1]
        texts, annotated, catalog = stores.get((family, state), ({}, {}, {}))
        for arm in ARMS:
            calls, aliases, roles = Counter(), Counter(), Counter()
            reversed_calls, reversed_aliases, reversed_roles = Counter(), Counter(), Counter()
            store = annotated if arm == "structured_notes" else texts
            reversed_store = {key: notes[::-1] for key, notes in store.items()}

            def read(aside, notes, aliases, roles):
                if arm == "structured_notes":
                    return annotated_reading(aside, notes)
                if arm == "frozen_veto":
                    return VETO(aside, notes)
                if arm == "ignore_mismatch":
                    return target_reading(aside, notes, resolve_target=lambda _requested, _mentioned: "other",
                                          roles=roles)
                return target_reading(aside, notes, resolve_target=partial(register_target, catalog, aliases),
                                      roles=roles)

            forward_read = partial(read, aliases=aliases, roles=roles)
            observed = directory_assertion(tokens, store, scopes[family], calls, forward_read)
            reversed_read = partial(read, aliases=reversed_aliases, roles=reversed_roles)
            assert directory_assertion(tokens, reversed_store, scopes[family], reversed_calls, reversed_read) == observed
            assert (calls, aliases, roles) == (reversed_calls, reversed_aliases, reversed_roles)
            assert calls.total() == (state in STATES and profile[-2] == "assertion" and status != "revoked")
            accesses[arm].update(calls)
            statuses[arm][name, status] = resolve(events, edges(((observed, before),)))
            if arm == "local_register" and calls["hit"] and state in TARGET_STATES:
                expected_role = STATES[state][-1][1]
                matched_roles += roles == {expected_role: 1}
                print(f"target / {name}: roles={dict(sorted(roles.items()))} gold={expected_role} "
                      f"register={dict(sorted(aliases.items()))}")
            name_accesses.update(aliases)
    assert statuses["structured_notes"] == gold
    for arm, calls in accesses.items():
        assert calls == {"hit": 40, "miss": 4}
        print(f"directory_access / {arm}: {dict(sorted(calls.items()))}")
    assert name_accesses == {"hit": 16, "miss": 4}
    print(f"register_access / local_register: {dict(sorted(name_accesses.items()))}")
    return statuses, matched_roles


def report(groups, active, gold, statuses, matched_roles):
    reference = score_profiles("structured_status", groups, gold)
    assert len(reference) == 92
    for counts in reference.values():
        assert counts["raw_pairs"] == counts["decided_pairs"] == 32
        assert counts["unsupported_binding"] == counts["unjustified_choice"] == counts["omitted_choice"] == 0
    assert tuple(counts["decided_pairs"] for counts in summarize(reference, active)) == (576, 2368)
    print("status_reference_checks=passed")

    targets = [(name, status) for name, status in gold
               if status != "revoked" and name.endswith(tuple(f"/assertion/{state}" for state in TARGET_STATES))]
    assert len(targets) == 24
    totals, solved = {}, {}
    for arm, decisions in statuses.items():
        totals[arm] = summarize(score_profiles(arm, groups, decisions), active)
        solved[arm] = sum(decisions[key] == gold[key] for key in targets)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")
        print(f"targets_solved / {arm}: {solved[arm]}/24")

    counts = totals["local_register"]
    safe = all(row["unsupported_binding"] == row["unjustified_choice"] == 0 for row in counts)
    gained = sum(row["supported_choice"] for row in counts) - sum(
        row["supported_choice"] for row in totals["frozen_veto"])
    retained = all(statuses["local_register"][key] == status for key, status in gold.items()
                   if status == "asserted" and statuses["frozen_veto"][key] == status)
    print(f"criterion / local_register: gained={gained} retained={retained} safe={safe} "
          f"correct_roles={matched_roles}/24 "
          f"criterion_met={gained > 0 and retained and safe and matched_roles == solved['local_register'] == 24}")


def main():
    scenarios = load(CORPUS)
    history = (load(PREVIOUS) + load(DEVELOPMENT) + load(PILOT)["test"] + load(NEGATION)["test"]
               + load(ATTRIBUTION) + load(CONFLICT))
    profiles = partial(note_profiles, states=STATES, confirmed=CONFIRMED)
    groups, rows, gold, active = build_transfer(scenarios, history, profile_builder=profiles, first_revision=96)
    check_same_inputs(groups, states=STATES)
    scopes = {family["name"].split("/")[0]: (family["source"], family["revision"], family["clause"])
              for family, _ in groups}
    stores = build_stores(scenarios, scopes)
    statuses, matched_roles = evaluate(rows, gold, stores, scopes)
    report(groups, active, gold, statuses, matched_roles)


if __name__ == "__main__":
    main()
