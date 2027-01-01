"""Compare source-directory evidence on identical relative-time passages."""

import json
from collections import Counter
from functools import partial
from hashlib import sha256

from rw10_sorter_neutral_aside_audit import aside_boundary, build_transfer, neutral_aside, profiles
from rw10_sorter_relation_extraction_audit import TOKEN, display, passage_decisions, resolve, summarize
from rw10_sorter_relation_scope_audit import edges
from rw10_sorter_source_aside_audit import KNOWN_RESTRICTIONS, cue_aside, longer_source
from rw10_sorter_source_span_audit import CORPUS as DEVELOPMENT
from rw10_sorter_temporal_coordination_audit import coordinated_filter


CORPUS = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-quellenverzeichnis.json")
KINDS = ("bare", "cue")
STATES = ("name", "condition", "missing", "conflict", "prefix_only")
ACTIVE_PAIRS, CONTROL_PAIRS = 192, 1216


def words(text):
    return tuple(TOKEN.findall(text.casefold()))


def base_profiles(scenario, events, forward):
    inputs = {**scenario, **{kind: scenario["contrasts"][kind]["aside"] for kind in KINDS}}
    for key, status, sentence, marked in profiles(
        inputs, events, forward, kinds=("plain", *KINDS), conditions=(), neutral_kinds=KINDS,
    ):
        if key == "plain/question":
            continue
        kind = key.split("/")[0]
        if kind not in KINDS:
            yield key, status, sentence, marked
            continue
        for state in STATES:
            expected = status if state == "name" else "open"
            yield f"{key}/{state}", expected, sentence, marked if state == "name" else ()


def make_directory(scenario, scope, state):
    directory = {}
    assert tuple(scenario["contrasts"]) == KINDS
    source, revision, clause = scope
    for kind, entry in scenario["contrasts"].items():
        aside = words(entry["aside"])
        name, condition = words(entry["short_name"]), words(entry["condition"])
        assert longer_source(aside) and aside == ("laut", *name, *condition)
        assert name and "bei" not in name and condition.count("bei") == 1
        assert bool(KNOWN_RESTRICTIONS.intersection(zip(aside, aside[1:]))) == (kind == "cue")
        full = (aside[1:], ())
        conditional = (name, condition)
        directory[source, revision, f"{clause}-fremd", aside] = (full,)
        if state != "missing":
            directory[(*scope, aside)] = {
                "name": (full,), "condition": (conditional,),
                "conflict": (full, conditional), "prefix_only": ((name, ()),),
            }[state]
    return directory


def asserted(tokens, neutral):
    return coordinated_filter(tokens, partial(aside_boundary, neutral=neutral))


def ambiguous(words):
    return "bei" in words and longer_source(words)


def name_match(aside, records):
    return (aside[1:], ()) in records


def unique_reading(aside, records):
    complete = {(name, condition) for name, condition in records if ("laut", *name, *condition) == aside}
    return complete == {(aside[1:], ())}


def directory_assertion(tokens, directory, scope, access, accepts):
    if not asserted(tokens, ambiguous):
        return asserted(tokens, neutral_aside)

    def corroborated(aside):
        if not ambiguous(aside):
            return neutral_aside(aside)
        records = directory.get((*scope, aside), ())
        access["hit" if records else "miss"] += 1
        return accepts(aside, records)

    return asserted(tokens, corroborated)


def check_same_inputs(groups):
    visible = {}
    for family, pairs in groups:
        name = family["name"]
        if name.split("/")[-1] not in STATES:
            continue
        context, _ = name.rsplit("/", 1)
        inputs = tuple((sample.row.case.render(), sample.row.reply, sample.row.document, sample.passage)
                       for pair in pairs for sample in pair)
        assert visible.setdefault(context, inputs) == inputs, name
    assert len(visible) == 8 and all(len(inputs) == 64 for inputs in visible.values())
    print("same_inputs=8 groups of 64 inputs across 5 directory states")


def score_profiles(arm, groups, statuses):
    counts = {}
    for group in groups:
        profile = [group]
        counts.update(display(arm, profile, passage_decisions(profile, statuses)))
    return counts


def main():
    payload, development = CORPUS.read_bytes(), DEVELOPMENT.read_bytes()
    for path, data in ((CORPUS, payload), (DEVELOPMENT, development)):
        print(f"sha256 / {path.name}: {sha256(data).hexdigest()}")
    corpus = json.loads(payload)
    groups, rows, gold, active = build_transfer(
        corpus, json.loads(development), profile_builder=base_profiles, first_revision=84,
    )
    check_same_inputs(groups)
    reference = score_profiles("structured", groups, gold)
    assert len(reference) == 44
    for counts in reference.values():
        assert counts["raw_pairs"] == counts["decided_pairs"] == 32
        assert counts["unsupported_binding"] == counts["unjustified_choice"] == counts["omitted_choice"] == 0
    assert tuple(counts["decided_pairs"] for counts in summarize(reference, active)) == (ACTIVE_PAIRS, CONTROL_PAIRS)
    print("reference_checks=passed")

    scopes = {family["name"].split("/")[0]: (family["source"], family["revision"], family["clause"])
              for family, _ in groups}
    scenarios = {scenario["name"]: scenario for scenario in corpus}
    stores = {(family, state): make_directory(scenario, scopes[family], state)
              for family, scenario in scenarios.items() for state in STATES}
    access = {arm: Counter() for arm in ("name_match", "directory")}
    statuses = {arm: {} for arm in ("baseline", "cue", "name_match", "directory", "marked")}
    for name, status, events, tokens, before, marked in rows:
        family, *profile = name.split("/")
        state = profile[-1]
        scope = scopes[family]
        store = stores.get((family, state), {})
        observed = {"baseline": asserted(tokens, neutral_aside), "cue": asserted(tokens, cue_aside),
                    "marked": asserted(tokens, marked.__eq__)}
        for arm, rule in (("name_match", name_match), ("directory", unique_reading)):
            call_counts = Counter()
            observed[arm] = directory_assertion(tokens, store, scope, call_counts, rule)
            access[arm].update(call_counts)
            reversed_store = {key: records[::-1] for key, records in store.items()}
            repeated_counts = Counter()
            assert directory_assertion(tokens, reversed_store, scope, repeated_counts, rule) == observed[arm]
            assert call_counts == repeated_counts
            expected_lookup = state in STATES and profile[-2] == "assertion" and status != "revoked"
            assert call_counts.total() == expected_lookup
        for arm, decision in observed.items():
            resolved = resolve(events, edges(((decision, before),)))
            if resolved != status:
                print(f"status_error / {arm} / {name}: {resolved}/{status}")
            statuses[arm][name, status] = resolved

    for arm, counts in access.items():
        assert counts == {"hit": 16, "miss": 4}
        print(f"access / {arm}: {dict(sorted(counts.items()))}")

    totals = {}
    for arm, decisions in statuses.items():
        exact = sum(status == observed for (_, status), observed in decisions.items())
        contrasts = sum(decisions[f"{family}/{kind}/assertion/name", "asserted"] == "asserted"
                        and decisions[f"{family}/{kind}/assertion/condition", "open"] == "open"
                        for family in scenarios for kind in KINDS)
        print(f"frames / {arm}: exact={exact}/{len(rows)} directory_contrasts={contrasts}/4")
        by_profile = score_profiles(arm, groups, decisions)
        for state in STATES:
            counts = sum((counts for name, counts in by_profile.items()
                          if name.endswith(f"/assertion/{state}")), Counter())
            print(f"state / {arm} / {state}: pairs={counts['decided_pairs']}/128 "
                  f"unsupported_binding={counts['unsupported_binding']} unjustified_choice={counts['unjustified_choice']}")
        totals[arm] = summarize(by_profile, active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")

    for arm in ("name_match", "directory", "marked"):
        selected, controls = totals[arm]
        gain = selected["supported_choice"] - totals["baseline"][0]["supported_choice"]
        complete = (selected["decided_pairs"], controls["decided_pairs"]) == (ACTIVE_PAIRS, CONTROL_PAIRS)
        safe = all(counts["unsupported_binding"] == counts["unjustified_choice"] == 0 for counts in totals[arm])
        print(f"criterion / {arm}: choice_gain={gain} safe={safe} complete={complete} "
              f"criterion_met={gain == 512 and safe and complete}")


if __name__ == "__main__":
    main()
