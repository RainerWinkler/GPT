"""Conservative handbook grammar for the RW-10 practice worlds."""

import re

from rw10_sorter_method_cases import Channel

Assignment = tuple[Channel, Channel]
ASSIGNMENTS: tuple[Assignment, ...] = (("L", "R"), ("R", "L"))

FIELDS = re.compile(r"gleich=([lr]) verschieden=([lr])")
SAME = (
    r"bei (?:gleichen(?: meldungen)?|identischen sensorwerten|gleichstand)"
    r"|melden beide sensoren dasselbe|stimmen die meldungen überein"
)
DIFFERENT = r"bei (?:verschiedenen(?: meldungen)?|abweichenden sensorwerten|einer abweichung)"
CONDITION = rf"(?:(?P<same>{SAME})|(?P<different>{DIFFERENT})|(?P<otherwise>sonst|andernfalls))"
CHANNEL = r"(?:kanal )?(?P<channel>[lr])"
SEPARATOR = r"(?:[,.;] +(?=\S)|\.?\Z)"
AFTER_CONDITION = r"(?:, | )"
CLAUSES = tuple(
    (re.compile(pattern + SEPARATOR), excludes)
    for pattern, excludes in (
        (rf"{CONDITION}{AFTER_CONDITION}(?:gilt (?:laut handbuch )?)?{CHANNEL}", False),
        (rf"{CONDITION}{AFTER_CONDITION}ist {CHANNEL} zuständig", False),
        (rf"{CONDITION}{AFTER_CONDITION}scheidet {CHANNEL} aus", True),
        (rf"{CHANNEL} (?:(?:übernimmt|gilt) )?{CONDITION}", False),
    )
)
TEST_HISTORY = re.compile(rf"kanal [lr] wurde gestern getestet{SEPARATOR}")


def extract_assignments(line: str) -> tuple[Assignment, ...] | None:
    """Return possible assignments, or None when the line falls outside the grammar."""
    text = line.strip().casefold()
    fields = FIELDS.fullmatch(text)
    if fields:
        return tuple(pair for pair in ASSIGNMENTS if "".join(pair).lower() == "".join(fields.groups()))
    if not text:
        return None

    candidates = ASSIGNMENTS
    position = 0
    previous_condition = None
    while position < len(text):
        history = TEST_HISTORY.match(text, position)
        if history:
            previous_condition = None
            position = history.end()
            continue

        for pattern, excludes in CLAUSES:
            clause = pattern.match(text, position)
            if clause:
                break
        else:
            # An unknown fragment might limit or override an earlier assignment.
            return None

        if clause["otherwise"]:
            if previous_condition is None:
                return None
            condition = 1 - previous_condition
            previous_condition = None
        else:
            condition = 0 if clause["same"] else 1
            previous_condition = condition
        channel = clause["channel"].upper()
        candidates = tuple(
            pair for pair in candidates if (pair[condition] == channel) != excludes
        )
        position = clause.end()

    return candidates
