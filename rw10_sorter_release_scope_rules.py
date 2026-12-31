"""Compare word distance and punctuation as cues to release scope."""

import re
from collections.abc import Callable

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, select_by_marker
from rw10_sorter_release_scope_audit import Case, make_family, score, structured_choice, validate_family
from rw10_sorter_release_scope_cases import DEVELOPMENT, HELD_OUT

WORD = re.compile(r"[^\W\d_]+")
BOUNDARY = re.compile(r"[.!?;:,]")
STATUS = {"freigabe", "freigegeben"}
NEGATION = {"nicht", "keine"}


def select_by_distance(text: str) -> Plan | None:
    words = WORD.findall(text)
    if words.count("A") != 1 or words.count("B") != 1:
        return None
    status_count = sum(word.casefold() in STATUS for word in words)
    negations = [index for index, word in enumerate(words) if word.casefold() in NEGATION]
    if status_count != 2 or len(negations) != 1:
        return None

    negative = negations[0]
    distance_a = abs(words.index("A") - negative)
    distance_b = abs(words.index("B") - negative)
    if distance_a == distance_b:
        return None
    return "A" if distance_a > distance_b else "B"


def select_by_boundary(text: str) -> Plan | None:
    sections = [words for part in BOUNDARY.split(text) if (words := WORD.findall(part))]
    if len(sections) != 2:
        return None

    mentioned = []
    released = []
    for words in sections:
        plans = [word for word in words if word in {"A", "B"}]
        folded = [word.casefold() for word in words]
        if len(plans) != 1 or sum(word in STATUS for word in folded) != 1:
            return None
        plan = plans[0]
        mentioned.append(plan)
        if NEGATION.isdisjoint(folded):
            released.append(plan)

    if set(mentioned) != {"A", "B"} or len(released) != 1:
        return None
    return "A" if released[0] == "A" else "B"


ARMS: dict[str, Callable[[Case], Plan | None]] = {
    "structured": structured_choice,
    "marker": lambda case: select_by_marker(case.text),
    "distance": lambda case: select_by_distance(case.text),
    "boundary": lambda case: select_by_boundary(case.text),
}
PERFECT_FAMILY = {"correct_choice": 4, "correct_abstention": 4}


def evaluate_family(cases: tuple[Case, ...], *, require_development_fit: bool = False) -> None:
    validate_family(cases)
    for name, predict in ARMS.items():
        predictions = tuple(predict(case) for case in cases)
        outcomes, pairs = score(cases, predictions)
        if name == "structured" or (require_development_fit and name in {"distance", "boundary"}):
            assert outcomes == PERFECT_FAMILY and pairs == len(PLAN_ORDERS), (name, outcomes, pairs)
        print(f"  {name} {dict(outcomes)} complete_pairs={pairs}/{len(PLAN_ORDERS)}")


def main() -> None:
    for stage, source in (("development", DEVELOPMENT), ("diagnostic", HELD_OUT)):
        for family, templates in source.items():
            print(f"{stage} {family}")
            evaluate_family(make_family(templates), require_development_fit=stage == "development")


if __name__ == "__main__":
    main()
