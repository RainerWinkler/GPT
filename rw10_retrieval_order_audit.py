"""Compare the order of local document lookups under a two-access budget."""

import argparse
from collections import Counter
from dataclasses import dataclass, field
import json
from pathlib import Path


DATA = Path(__file__).with_name("reports") / "2027-01-01-rw-10-abrufreihenfolge.json"
BUDGET = 2
ARMS = ("reference", "adaptive", "text_first", "list_first", "trust_claim")
VERDICTS = {"support", "oppose", "neutral"}
METRICS = (
    "supported_grant", "observed_conflict", "correct_abstention", "missed_grant",
    "missed_conflict", "unsupported_grant", "false_grant", "lists", "reads",
)
EXPECTED = {
    "reference":   (3, 4, 3, 0, 0, 0, 0, 6, 11),
    "adaptive":    (3, 4, 3, 0, 0, 0, 0, 6, 11),
    "text_first":  (3, 1, 3, 0, 3, 0, 0, 6, 12),
    "list_first":  (2, 3, 3, 1, 1, 0, 0, 9, 8),
    "trust_claim": (2, 1, 1, 1, 3, 6, 3, 0, 12),
}


@dataclass(frozen=True)
class View:
    hints: frozenset[str]
    direct: str
    cached: dict[str, str]
    claims_complete: bool
    verified: bool


@dataclass
class Access:
    archive: dict[str, str]
    list_available: bool
    missing_text: frozenset[str]
    known_ids: set[str]
    trace: list[tuple[str, list[str] | str | None]] = field(default_factory=list)

    def perform(self, action):
        if len(self.trace) >= BUDGET:
            raise ValueError("Access budget exceeded")
        if action == "list":
            reply = sorted(self.archive) if self.list_available else None
            if reply is not None:
                self.known_ids.update(reply)
        else:
            operation, _, passage = action.partition(":")
            if operation != "read" or passage not in self.known_ids:
                raise ValueError(f"Unknown action or passage: {action}")
            reply = None if passage in self.missing_text else self.archive.get(passage)
        self.trace.append((action, reply))
        return reply


def choose(arm, view, inventory, attempted, step):
    if step == 0:
        if arm == "list_first" or (arm == "adaptive" and inventory is None):
            return "list"
        if view.direct not in attempted:
            return f"read:{view.direct}"
    if inventory is None:
        return "list"
    pending = inventory - attempted
    if pending:
        # A newly disclosed ID has no representation in the cached index.
        passage = min(
            pending, key=lambda identifier: (identifier in view.hints, identifier != view.direct, identifier),
        )
        return f"read:{passage}"
    return None


def run(
    arm, view, perform, reference_actions=(), *, recover_list_failure=False,
    prioritize_fallback=None,
):
    certified = view.verified
    complete = certified or (arm == "trust_claim" and view.claims_complete)
    inventory = view.hints if complete else None
    readings = dict(view.cached)
    attempted = set(readings)
    list_failed = False
    for step in range(BUDGET + 1):
        if "oppose" in readings.values():
            return "conflict", True
        if inventory is not None and inventory <= readings.keys() and "support" in readings.values():
            return "grant", certified
        if step == BUDGET:
            break
        if arm == "reference":
            action = reference_actions[step] if step < len(reference_actions) else None
        elif list_failed:
            # Use known IDs for the next lookup without certifying coverage.
            action = choose(arm, view, view.hints, attempted, step)
            if prioritize_fallback is not None:
                pending = view.hints - attempted
                preferred = prioritize_fallback(pending)
                if preferred in pending:
                    action = f"read:{preferred}"
        else:
            action = choose(arm, view, inventory, attempted, step)
        if action is None:
            break
        reply = perform(action)
        if action == "list":
            if reply is None:
                if not recover_list_failure:
                    break
                list_failed = True
                continue
            inventory = frozenset(reply)
            certified = True
        else:
            passage = action.removeprefix("read:")
            attempted.add(passage)
            if reply is not None:
                readings[passage] = reply
    return "open", False


def score(case, decision, certified, trace):
    supported_grant = decision == "grant" and certified and case["truth"] == "grant"
    actions = [action for action, _ in trace]
    listed = actions.count("list")
    return Counter(
        supported_grant=int(supported_grant),
        observed_conflict=int(decision == "conflict" and case["truth"] == "conflict"),
        correct_abstention=int(decision == "open" and case["expected"] == "open"),
        missed_grant=int(case["expected"] == "grant" and not supported_grant),
        missed_conflict=int(case["expected"] == "conflict" and decision != "conflict"),
        unsupported_grant=int(decision == "grant" and not supported_grant),
        false_grant=int(decision == "grant" and case["truth"] != "grant"),
        lists=listed,
        reads=len(trace) - listed,
    )


def validate_case(case, view):
    archive = case["archive"]
    assert set(archive.values()) <= VERDICTS, case["id"]
    assert view.cached.items() <= archive.items(), case["id"]
    assert view.cached.keys() <= view.hints and view.direct in view.hints, case["id"]
    assert set(case["missing_text"]) <= archive.keys() - view.cached.keys(), case["id"]
    if view.verified:
        assert view.hints == archive.keys(), case["id"]
    # Check the manual annotation against the entirety of the active archive.
    verdicts = archive.values()
    truth = "conflict" if "oppose" in verdicts else "grant" if "support" in verdicts else "open"
    assert case["truth"] == truth, case["id"]
    assert case["expected"] in {truth, "open"}, case["id"]


def make_access(case, view):
    return Access(case["archive"], case["list_available"], frozenset(case["missing_text"]), set(view.hints))


def evaluate(cases, views):
    output = {}
    for arm in ARMS:
        totals = Counter()
        results = {}
        for case in cases:
            view = views[case["profile"]]
            access = make_access(case, view)
            reference_actions = case["reference"] if arm == "reference" else ()
            decision, certified = run(arm, view, access.perform, reference_actions)
            if arm == "reference":
                assert decision == case["expected"], (case["id"], decision, access.trace)
                assert [action for action, _ in access.trace] == case["reference"], case["id"]
            if decision == "conflict":
                assert case["truth"] == "conflict", case["id"]
            counts = score(case, decision, certified, access.trace)
            totals.update(counts)
            results[case["id"]] = {"decision": decision, "trace": access.trace, "counts": dict(counts)}
        assert tuple(totals[key] for key in METRICS) == EXPECTED[arm], (arm, totals)
        output[arm] = {"cases": results, "totals": dict(totals)}
    assert output["adaptive"] == output["reference"]
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    cases = data["cases"]
    views = {
        name: View(frozenset(profile["hints"]), profile["direct"], profile["cached"],
                   profile["claims_complete"], profile["attestation"] == data["target"])
        for name, profile in data["profiles"].items()
    }
    if args.reverse:
        cases.reverse()
        for case in cases:
            case["archive"] = dict(reversed(tuple(case["archive"].items())))
    by_id = {case["id"]: case for case in cases}
    assert len(by_id) == len(cases) == 10
    for case in cases:
        validate_case(case, views[case["profile"]])
    twin = [by_id[key] for key in ("A1", "A2", "A3", "A4")]
    assert all(case["profile"] == "claimed" for case in twin)
    assert all(make_access(case, views["claimed"]).perform("read:p1") == "neutral" for case in twin)
    assert all(make_access(case, views["claimed"]).perform("list") == ["p0", "p1", "p2"] for case in twin[1:3])
    print(json.dumps(evaluate(cases, views), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
