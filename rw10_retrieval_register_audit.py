"""Compare existing register metadata for a fallback read after listing fails."""

import argparse
from collections import Counter
from functools import partial
import json
from pathlib import Path

from rw10_retrieval_last_read_audit import DATA as ARCHIVE_DATA, preferred_passage
from rw10_retrieval_order_audit import View, make_access, run, score, validate_case


DATA = Path(__file__).with_name("reports") / "2027-01-01-rw-10-registerabgleich.json"
ARMS = ("direct", "scoped_hint", "agreement", "independent_agreement", "reference")


def prioritize(arm, target, note, register, pending):
    hint = preferred_passage(target, note, pending)
    if arm == "scoped_hint":
        return hint
    if arm == "direct" or register is None:
        return None
    if arm == "independent_agreement" and register["origin"] != "separate_register":
        return None
    if preferred_passage(target, register["entry"], pending) == hint:
        return hint
    return None


def evaluate(cases, states, view, target):
    output = {}
    for arm in ARMS:
        totals = Counter()
        groups = {}
        for state, register in states:
            group_counts = Counter()
            results = {}
            for case in cases:
                context = (arm, state, case["id"])
                access = make_access(case, view)
                reference = case["reference"] if arm == "reference" else ()
                decision, certified = run(
                    "reference" if arm == "reference" else "adaptive",
                    view, access.perform, reference, recover_list_failure=True,
                    prioritize_fallback=partial(prioritize, arm, target, case["note"], register),
                )
                assert access.trace[:1] == [("list", None)] and len(access.trace) == 2, context
                if arm == "reference":
                    assert decision == case["expected"], (context, decision, access.trace)
                    assert [action for action, _ in access.trace] == reference, context
                if decision == "conflict":
                    assert access.trace[-1][1] == "oppose", context
                counts = score(case, decision, certified, access.trace)
                counts["abstentions"] = int(decision == "open")
                counts["unresolved_archive_conflict"] = int(
                    case["truth"] == "conflict" and decision != "conflict"
                )
                group_counts.update(counts)
                results[case["id"]] = {
                    "decision": decision, "trace": access.trace, "counts": dict(counts),
                }
            totals.update(group_counts)
            groups[state] = {"cases": results, "totals": dict(group_counts)}
        output[arm] = {"groups": groups, "totals": dict(totals)}

    direct_groups = output["direct"]["groups"]
    for arm in ARMS[1:-1]:
        switches, gains, losses = [], [], []
        for state, group in output[arm]["groups"].items():
            for case_id, result in group["cases"].items():
                baseline = direct_groups[state]["cases"][case_id]
                if result["trace"][-1][0] != baseline["trace"][-1][0]:
                    switches.append((state, case_id))
                delta = result["counts"]["observed_conflict"] - baseline["counts"]["observed_conflict"]
                if delta > 0:
                    gains.append((state, case_id))
                elif delta < 0:
                    losses.append((state, case_id))
        output[arm]["versus_direct"] = {
            "read_switches": sorted(switches), "gains": sorted(gains), "losses": sorted(losses),
        }
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    archive = json.loads(ARCHIVE_DATA.read_text(encoding="utf-8"))
    target = archive["target"]
    view = View(frozenset(archive["known_ids"]), archive["direct"], archive["cached"], True, False)
    by_id = {case["id"]: case for case in archive["cases"]}
    cases = [by_id[case_id] for case_id in data["archive_cases"]]
    states = list(data["register_states"].items())
    assert len(cases) == len({case["id"] for case in cases}) == 4 and len(states) == 5
    pending = view.hints - view.cached.keys()
    assert pending == {"p1", "p2"} and view.direct == "p1" and not view.verified
    for case in cases:
        validate_case(case, view)
        assert case["note"] == [*target, "p2"], case["id"]
        case["list_available"] = False
        if args.reverse:
            case["archive"] = dict(reversed(tuple(case["archive"].items())))
    if args.reverse:
        cases.reverse()
        states.reverse()
    print(json.dumps(evaluate(cases, states, view, target), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
