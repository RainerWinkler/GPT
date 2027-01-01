"""Compare a direct reference and a scoped directory hint after listing fails."""

import argparse
from collections import Counter, defaultdict
from functools import partial
import json
from pathlib import Path

from rw10_retrieval_order_audit import View, make_access, run, score, validate_case


DATA = Path(__file__).with_name("reports") / "2027-01-01-rw-10-letzter-textabruf.json"
ARMS = ("direct", "scoped_hint", "reference")


def preferred_passage(target, note, pending):
    if note is not None and note[:2] == target and note[2] in pending:
        return note[2]
    return None


def validate_material(cases, view, target):
    by_id = {case["id"]: case for case in cases}
    assert len(by_id) == len(cases) == 12
    pending = view.hints - view.cached.keys()
    assert pending == {"p1", "p2"} and view.direct == "p1" and not view.verified
    for case in cases:
        validate_case(case, view)
        assert case["reference"][0] == "list" and len(case["reference"]) == 2, case["id"]
    for number in range(1, 11, 2):
        left, right = by_id[f"D{number}"], by_id[f"D{number + 1}"]
        assert left["note"] == right["note"], number
        assert left["missing_text"] == right["missing_text"] == [], number
        assert left["archive"]["p1"] == right["archive"]["p2"] == "oppose", number
        assert left["archive"]["p2"] == right["archive"]["p1"] == "neutral", number
        assert left["expected"] == right["expected"] == "conflict", number
    assert all(by_id[f"D{number}"]["note"][:2] == target for number in (1, 3, 11, 12))
    assert by_id["D5"]["note"] is None
    assert by_id["D7"]["note"][0] != target[0] and by_id["D7"]["note"][1] == target[1]
    assert by_id["D9"]["note"][0] == target[0] and by_id["D9"]["note"][1] < target[1]
    assert by_id["D4"]["note"] == by_id["D11"]["note"] == by_id["D12"]["note"]
    assert by_id["D4"]["archive"] == by_id["D12"]["archive"]
    assert by_id["D11"]["archive"]["p2"] == "support" and by_id["D11"]["missing_text"] == []
    assert by_id["D12"]["missing_text"] == ["p2"]


def evaluate(cases, view, target):
    output = {}
    for arm in ARMS:
        totals = Counter()
        groups = defaultdict(Counter)
        results = {}
        for case in cases:
            access = make_access(case, view)
            reference = case["reference"] if arm == "reference" else ()
            prioritize = partial(preferred_passage, target, case["note"]) if arm == "scoped_hint" else None
            decision, certified = run(
                "reference" if arm == "reference" else "adaptive",
                view, access.perform, reference, recover_list_failure=True,
                prioritize_fallback=prioritize,
            )
            context = (arm, case["id"], decision, access.trace)
            assert access.trace[:1] == [("list", None)] and len(access.trace) == 2, context
            if arm == "reference":
                assert decision == case["expected"], context
                assert [action for action, _ in access.trace] == reference, context
            if decision == "conflict":
                assert access.trace[-1][1] == "oppose", context
            counts = score(case, decision, certified, access.trace)
            counts["abstentions"] = int(decision == "open")
            counts["unresolved_archive_conflict"] = int(
                case["truth"] == "conflict" and decision != "conflict"
            )
            totals.update(counts)
            groups[case["group"]].update(counts)
            results[case["id"]] = {
                "decision": decision, "trace": access.trace, "counts": dict(counts),
            }
        output[arm] = {"cases": results, "groups": groups, "totals": totals}
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    view = View(frozenset(data["known_ids"]), data["direct"], data["cached"], True, False)
    cases = data["cases"]
    for case in cases:
        case["list_available"] = False
        if args.reverse:
            case["archive"] = dict(reversed(tuple(case["archive"].items())))
    if args.reverse:
        cases.reverse()
    validate_material(cases, view, data["target"])
    print(json.dumps(evaluate(cases, view, data["target"]), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
