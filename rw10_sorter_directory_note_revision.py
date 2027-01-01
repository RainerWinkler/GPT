"""Compare alias lookups with and without the active register revision."""

from collections import Counter, defaultdict
from functools import partial
from hashlib import sha256

from rw10_sorter_directory_note_attribution import (
    CORPUS as ATTRIBUTION, DEVELOPMENT, NEGATION, PILOT, PREVIOUS, load,
)
from rw10_sorter_directory_note_audit import build_transfer, check_same_inputs, note_profiles
from rw10_sorter_directory_note_conflict import CORPUS as CONFLICT, annotated_reading
from rw10_sorter_directory_note_target import CORPUS, VETO, build_stores, register_target, target_reading
from rw10_sorter_relation_extraction_audit import resolve, summarize
from rw10_sorter_relation_scope_audit import edges
from rw10_sorter_source_directory_audit import directory_assertion, score_profiles


# Each tuple specifies the active and archived destinations of the same alias.
ALIAS_REVISIONS = {
    "active_other": ("alias_other", None),
    "archived_other": (None, "alias_other"),
    "active_same_archived_other": ("alias_same", "alias_other"),
    "active_other_archived_same": ("alias_other", "alias_same"),
    "unlisted": (None, None),
}
GOLD_ROLES = {
    "active_other": "other",
    "archived_other": "unknown",
    "active_same_archived_other": "denied",
    "active_other_archived_same": "other",
    "unlisted": "unknown",
}
CONTROLS = ("confirmation", "reported", "condition_conflict", "missing")
STATES = (*ALIAS_REVISIONS, *CONTROLS)
CONFIRMED = {"active_other", "active_other_archived_same", "confirmation", "reported"}
ARMS = ("frozen_veto", "flat_register", "active_register", "structured_notes")


def register_view(rows, source, revision=None):
    entries = defaultdict(set)
    for row_source, row_revision, alias, target in rows:
        if row_source == source and (revision is None or row_revision == revision):
            entries[alias].add(target)
    return {alias: tuple(sorted(targets)) for alias, targets in entries.items()}


def build_revision_stores(scenarios, scopes):
    previous = build_stores(scenarios, scopes)
    stores = {}
    for family, (source, revision, _) in scopes.items():
        texts, base_annotations, canonical = previous[family, "alias_unlisted"]
        assert texts == previous[family, "alias_other"][0] == previous[family, "alias_same"][0]
        alias_links = {}
        for state in ("alias_other", "alias_same"):
            catalog = previous[family, state][2]
            alias_links[state] = tuple((alias, target) for alias, targets in catalog.items()
                                       if alias not in canonical for target in targets)
            assert len(alias_links[state]) == 2
        assert {alias for alias, _ in alias_links["alias_other"]} == {
            alias for alias, _ in alias_links["alias_same"]
        }

        for state, revisions in ALIAS_REVISIONS.items():
            rows = tuple((source, row_revision, alias, target)
                         for row_revision, links in zip((revision, revision - 1), revisions, strict=True)
                         for alias, target in alias_links.get(links, ()))
            annotations = dict(base_annotations)
            for key, roles in annotations.items():
                if key[:3] == scopes[family]:
                    assert roles == ("name", "unknown")
                    role = GOLD_ROLES[state]
                    annotations[key] = ("name",) if role == "other" else ("name", role)
            stores[family, state] = texts, annotations, rows
        for state in CONTROLS:
            texts, annotations, _ = previous[family, state]
            stores[family, state] = texts, annotations, ()
    print("revision_contrast_checks=passed")
    return stores


def evaluate(rows, gold, stores, scopes):
    statuses = {arm: {} for arm in ARMS}
    directory_access = {arm: Counter() for arm in ARMS}
    register_access = {arm: Counter() for arm in ARMS}
    matched_roles = Counter()
    for name, status, events, tokens, before, _ in rows:
        family, *profile = name.split("/")
        state = profile[-1]
        texts, annotations, records = stores.get((family, state), ({}, {}, ()))
        scope = scopes[family]
        source, revision, _ = scope
        for arm in ARMS:
            calls, aliases, roles = Counter(), Counter(), Counter()
            reversed_calls, reversed_aliases, reversed_roles = Counter(), Counter(), Counter()
            store = annotations if arm == "structured_notes" else texts

            def read_rule(records, aliases, roles):
                if arm == "structured_notes":
                    return annotated_reading
                if arm == "frozen_veto":
                    return VETO
                catalog = register_view(records, source, revision if arm == "active_register" else None)
                return partial(target_reading, resolve_target=partial(register_target, catalog, aliases), roles=roles)

            observed = directory_assertion(tokens, store, scope, calls, read_rule(records, aliases, roles))
            reversed_store = {key: notes[::-1] for key, notes in store.items()}
            reversed_read = read_rule(records[::-1], reversed_aliases, reversed_roles)
            assert directory_assertion(tokens, reversed_store, scope, reversed_calls, reversed_read) == observed
            assert (calls, aliases, roles) == (reversed_calls, reversed_aliases, reversed_roles)
            assert calls.total() == (state in STATES and profile[-2] == "assertion" and status != "revoked")
            directory_access[arm].update(calls)
            register_access[arm].update(aliases)
            result = resolve(events, edges(((observed, before),)))
            statuses[arm][name, status] = result
            if calls["hit"] and state in GOLD_ROLES and arm in ("flat_register", "active_register"):
                expected_role = GOLD_ROLES[state]
                matched_roles[arm] += roles == {expected_role: 1}
                print(f"alias / {arm} / {name}: roles={dict(sorted(roles.items()))} gold={expected_role} "
                      f"status={result}/{status} register={dict(sorted(aliases.items()))}")

    assert statuses["structured_notes"] == gold
    expected_register = {"flat_register": {"hit": 16, "miss": 4}, "active_register": {"hit": 12, "miss": 8}}
    for arm in ARMS:
        assert directory_access[arm] == {"hit": 32, "miss": 4}
        assert register_access[arm] == expected_register.get(arm, {})
        print(f"access / {arm}: directory={dict(sorted(directory_access[arm].items()))} "
              f"register={dict(sorted(register_access[arm].items()))}")
    return statuses, matched_roles


def report(groups, active, gold, statuses, matched_roles):
    reference = score_profiles("structured_status", groups, gold)
    assert len(reference) == 76
    for counts in reference.values():
        assert counts["raw_pairs"] == counts["decided_pairs"] == 32
        assert counts["unsupported_binding"] == counts["unjustified_choice"] == counts["omitted_choice"] == 0
    assert tuple(counts["decided_pairs"] for counts in summarize(reference, active)) == (576, 1856)
    print("status_reference_checks=passed")

    contrasts = [(name, status) for name, status in gold if status != "revoked"
                 and name.endswith(tuple(f"/assertion/{state}" for state in ALIAS_REVISIONS))]
    assert len(contrasts) == 20
    solved, totals = {}, {}
    for arm, decisions in statuses.items():
        solved[arm] = sum(decisions[key] == gold[key] for key in contrasts)
        totals[arm] = summarize(score_profiles(arm, groups, decisions), active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")
        print(f"contrasts_solved / {arm}: {solved[arm]}/20")

    arm = "active_register"
    safe = all(row["unsupported_binding"] == row["unjustified_choice"] == 0 for row in totals[arm])
    gained = sum(row["supported_choice"] for row in totals[arm]) - sum(
        row["supported_choice"] for row in totals["frozen_veto"])
    retained = all(statuses[arm][key] == status for key, status in gold.items()
                   if status == "asserted" and statuses["frozen_veto"][key] == status)
    criterion_met = safe and retained and gained > 0 and matched_roles[arm] == solved[arm] == 20
    print(f"criterion / {arm}: safe={safe} retained={retained} gained={gained} "
          f"correct_roles={matched_roles[arm]}/20 criterion_met={criterion_met}")


def main():
    print(f"sha256 / {CORPUS.name}: {sha256(CORPUS.read_bytes()).hexdigest()}")
    scenarios = load(CORPUS)
    history = (load(PREVIOUS) + load(DEVELOPMENT) + load(PILOT)["test"] + load(NEGATION)["test"]
               + load(ATTRIBUTION) + load(CONFLICT))
    profiles = partial(note_profiles, states=STATES, confirmed=CONFIRMED)
    groups, rows, gold, active = build_transfer(scenarios, history, profile_builder=profiles, first_revision=96)
    check_same_inputs(groups, states=STATES)
    scopes = {family["name"].split("/")[0]: (family["source"], family["revision"], family["clause"])
              for family, _ in groups}
    stores = build_revision_stores(scenarios, scopes)
    statuses, matched_roles = evaluate(rows, gold, stores, scopes)
    report(groups, active, gold, statuses, matched_roles)


if __name__ == "__main__":
    main()
