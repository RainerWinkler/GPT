"""Compare stopping and reading a known passage after a failed listing."""

import argparse
from collections import Counter
import json
from pathlib import Path

from rw10_retrieval_order_audit import View, make_access, run, score, validate_case


DATA = Path(__file__).with_name("reports") / "2027-01-01-rw-10-auflistungsausfall.json"
ARMS = {
    "stop": ("adaptive", False),
    "fallback_read": ("adaptive", True),
    "reference": ("reference", True),
}


def evaluate(cases, views):
    output = {}
    for arm, (policy, recover) in ARMS.items():
        totals = Counter()
        results = {}
        for case in cases:
            view = views[case["profile"]]
            access = make_access(case, view)
            reference = case["reference"] if arm == "reference" else ()
            decision, certified = run(
                policy, view, access.perform, reference, recover_list_failure=recover,
            )
            if arm == "reference":
                assert decision == case["expected"], (case["id"], decision, access.trace)
                assert [action for action, _ in access.trace] == reference, (case["id"], access.trace)
            if decision == "conflict":
                assert "oppose" in view.cached.values() or any(
                    reply == "oppose" for _, reply in access.trace
                ), (arm, case["id"], access.trace)
            counts = score(case, decision, certified, access.trace)
            counts["abstentions"] = int(decision == "open")
            counts["unresolved_archive_conflict"] = int(
                case["truth"] == "conflict" and decision != "conflict"
            )
            counts["reads_after_failed_list"] = sum(
                action.startswith("read:") for action, _ in access.trace[1:]
            ) if access.trace[:1] == [("list", None)] else 0
            totals.update(counts)
            results[case["id"]] = {
                "truth": case["truth"], "expected": case["expected"],
                "decision": decision, "trace": access.trace, "counts": dict(counts),
            }
        output[arm] = {"cases": results, "totals": dict(totals)}
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    views = {
        name: View(frozenset(profile["hints"]), profile["direct"], profile["cached"],
                   profile["claims_complete"], profile["attestation"] == data["target"])
        for name, profile in data["profiles"].items()
    }
    cases = data["cases"]
    if args.reverse:
        cases.reverse()
        for case in cases:
            case["archive"] = dict(reversed(tuple(case["archive"].items())))
    by_id = {case["id"]: case for case in cases}
    assert len(by_id) == len(cases) == 10
    for case in cases:
        validate_case(case, views[case["profile"]])
    twins = [by_id[f"F{number}"] for number in range(1, 6)]
    assert all(case["profile"] == "claimed" for case in twins)
    assert all(make_access(case, views["claimed"]).perform("list") is None for case in twins)
    assert by_id["F1"]["archive"] == by_id["F4"]["archive"]
    assert by_id["F5"]["archive"] == by_id["F8"]["archive"]
    print(json.dumps(evaluate(cases, views), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
