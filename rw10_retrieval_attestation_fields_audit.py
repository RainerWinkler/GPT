"""Compare line-local attestation fields under a two-access budget."""

import argparse
import json

from rw10_retrieval_attestation_audit import (
    ATTESTATION, FORMULA, NOTES, bound_attestation, evaluate, load_cases,
)


FIELD_NOTES = NOTES.with_name("2027-01-01-rw-10-pruefzeilenfelder.json")
ISSUER_PREFIX = "Unabhängige Bestandsprüfung: "


def field_attestation(note, target):
    scope, revision = target
    expected_fields = {FORMULA, f"Geltungsbereich {scope}", f"Revision {revision}"}
    matching_lines = 0
    for line in note.splitlines():
        compact = ATTESTATION.fullmatch(line)
        if compact:
            matching_lines += [compact[1], int(compact[2])] == target
        elif line.startswith(ISSUER_PREFIX) and line.endswith("."):
            fields = line[len(ISSUER_PREFIX):-1].split(", ")
            matching_lines += len(fields) == len(expected_fields) and set(fields) == expected_fields
    return matching_lines == 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    cases, views, target = load_cases(args.reverse)
    compact = json.loads(NOTES.read_text(encoding="utf-8"))["compact"]
    field_notes = json.loads(FIELD_NOTES.read_text(encoding="utf-8"))
    assert field_notes.keys() == {"permuted", "active_header", "neighboring_lines"}
    layouts = {"compact": compact, **field_notes}
    if args.reverse:
        layouts = {
            layout: {profile: "\n".join(reversed(note.splitlines())) for profile, note in texts.items()}
            for layout, texts in reversed(tuple(layouts.items()))
        }
    arms = {"bound": bound_attestation, "line_fields": field_attestation}
    output = {}
    for layout, texts in layouts.items():
        assert texts.keys() == views.keys()
        output[layout] = evaluate(cases, views, texts, target, arms)
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
