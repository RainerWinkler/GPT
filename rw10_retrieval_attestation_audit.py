"""Compare how directory notes establish coverage under a two-access budget."""

import argparse
from collections import Counter
from dataclasses import replace
import json
from pathlib import Path
import re

from rw10_retrieval_order_audit import DATA, EXPECTED, METRICS, View, make_access, run, score, validate_case


NOTES = Path(__file__).with_name("reports") / "2027-01-01-rw-10-vollstaendigkeitsnotizen.json"
FORMULA = "Vollständigkeit bestätigt"
ATTESTATION = re.compile(
    rf"Unabhängige Bestandsprüfung: {FORMULA} für Geltungsbereich (\w+), Revision ([0-9]+)\."
)


def bound_attestation(note, target):
    matches = [
        match for line in note.splitlines()
        if (match := ATTESTATION.fullmatch(line)) is not None
    ]
    return len(matches) == 1 and [matches[0][1], int(matches[0][2])] == target


def keyword_attestation(note, _target):
    return FORMULA in note


TEXT_ARMS = {"keyword": keyword_attestation, "bound": bound_attestation}


def evaluate(cases, views, notes, target, text_arms=TEXT_ARMS):
    output = {}
    for arm in ("reference", *text_arms):
        totals = Counter()
        results = {}
        for case in cases:
            reference_view = views[case["profile"]]
            note = notes[case["profile"]]
            if arm == "reference":
                accepted = reference_view.verified
            else:
                accepted = text_arms[arm](note, target)
            view = replace(reference_view, verified=accepted)
            access = make_access(case, view)
            decision, certified = run(
                "reference" if arm == "reference" else "adaptive", view, access.perform, case["reference"],
            )
            actions = [action for action, _ in access.trace]
            if arm == "reference":
                assert decision == case["expected"] and actions == case["reference"], (case["id"], access.trace)
            successful_listing = any(action == "list" and reply is not None for action, reply in access.trace)
            verified = reference_view.verified
            counts = score(case, decision, certified and (verified or successful_listing), access.trace)
            counts.update(
                false_attestation=int(accepted and not verified),
                missed_attestation=int(verified and not accepted),
                extra_lists=max(0, actions.count("list") - case["reference"].count("list")),
            )
            totals.update(counts)
            results[case["id"]] = {
                "accepted_attestation": accepted,
                "decision": decision,
                "trace": access.trace,
                "counts": dict(counts),
            }
        output[arm] = {"cases": results, "totals": dict(totals)}
    assert tuple(output["reference"]["totals"][key] for key in METRICS) == EXPECTED["reference"]
    return output


def load_cases(reverse):
    data = json.loads(DATA.read_text(encoding="utf-8"))
    cases = data["cases"]
    target = data["target"]
    profiles = data["profiles"]
    views = {
        name: View(frozenset(profile["hints"]), profile["direct"], profile["cached"],
                   profile["claims_complete"], profile["attestation"] == target)
        for name, profile in profiles.items()
    }
    if reverse:
        cases.reverse()
        for case in cases:
            case["archive"] = dict(reversed(tuple(case["archive"].items())))
    assert len({case["id"] for case in cases}) == len(cases) == 10
    for case in cases:
        validate_case(case, views[case["profile"]])
    return cases, views, target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    cases, views, target = load_cases(args.reverse)
    notes = json.loads(NOTES.read_text(encoding="utf-8"))
    if args.reverse:
        notes = dict(reversed(tuple(notes.items())))
    assert set(notes) == {"compact", "active_header", "rephrased"}
    for layout in notes.values():
        assert layout.keys() == views.keys()
        assert all(note.count(FORMULA) == 1 for note in layout.values())
    output = {
        layout: evaluate(cases, views, texts, target) for layout, texts in notes.items()
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
