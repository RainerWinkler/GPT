"""Check negation counterpairs before considering an RW-10 learning pilot."""

import re
from collections import Counter, defaultdict
from dataclasses import dataclass

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, decision_outcome, select_by_marker
from rw10_sorter_release_scope_cases import DEVELOPMENT, HELD_OUT, Template

WordBag = tuple[tuple[str, int], ...]
Choice = Plan | None


@dataclass(frozen=True)
class Case:
    text: str
    mentioned: tuple[Plan, Plan]
    released: tuple[Plan, ...]
    expected: Choice


def word_bag(text: str) -> WordBag:
    return tuple(sorted(Counter(re.findall(r"[^\W\d_]+", text.casefold())).items()))


def make_family(templates: tuple[Template, ...]) -> tuple[Case, ...]:
    cases = []
    for order in PLAN_ORDERS:
        for template in templates:
            text = template.text.format(first=order[0], second=order[1])
            mentioned = tuple(re.findall(r"\b[AB]\b", text))
            assert mentioned == order, text
            released = tuple(plan for plan, active in zip(order, template.released) if active)
            expected = order[template.expected_index] if template.expected_index is not None else None
            cases.append(Case(text, order, released, expected))
    return tuple(cases)


def validate_family(cases: tuple[Case, ...]) -> None:
    assert len({case.text for case in cases}) == len(cases) == 8
    assert Counter(case.expected for case in cases) == {"A": 2, "B": 2, None: 4}
    assert Counter(len(case.released) for case in cases if case.expected is None) == {0: 2, 2: 2}
    for order in PLAN_ORDERS:
        ordered = [case for case in cases if case.mentioned == order]
        assert Counter(len(case.released) for case in ordered) == {0: 1, 1: 2, 2: 1}
        valid = [case for case in ordered if case.expected is not None]
        assert {case.expected for case in valid} == {"A", "B"}
        assert word_bag(valid[0].text) == word_bag(valid[1].text), valid


def bag_labels(cases: tuple[Case, ...]) -> dict[WordBag, Counter[Choice]]:
    labels = defaultdict(Counter)
    for case in cases:
        labels[word_bag(case.text)][case.expected] += 1
    return dict(labels)


def bag_majority(counts: Counter[Choice]) -> Choice:
    leading = counts.most_common(2)
    if not leading or (len(leading) == 2 and leading[0][1] == leading[1][1]):
        return None
    return leading[0][0]


def structured_choice(case: Case) -> Choice:
    return case.released[0] if len(case.released) == 1 else None


def score(cases: tuple[Case, ...], predictions: tuple[Choice, ...]) -> tuple[Counter[str], int]:
    results = Counter(decision_outcome(case.expected, picked) for case, picked in zip(cases, predictions))
    valid_misses = {
        case.mentioned
        for case, picked in zip(cases, predictions)
        if case.expected is not None and case.expected != picked
    }
    return results, len(PLAN_ORDERS) - len(valid_misses)


def evaluate(cases: tuple[Case, ...], development_labels: dict[WordBag, Counter[Choice]]) -> None:
    predictions = {
        "structured": tuple(structured_choice(case) for case in cases),
        "first_mention": tuple(case.mentioned[0] for case in cases),
        "last_mention": tuple(case.mentioned[1] for case in cases),
        "marker": tuple(select_by_marker(case.text) for case in cases),
        "word_bag": tuple(bag_majority(development_labels.get(word_bag(case.text), Counter())) for case in cases),
    }
    for arm, choices in predictions.items():
        outcomes, complete_pairs = score(cases, choices)
        if arm == "structured":
            assert outcomes == {"correct_choice": 4, "correct_abstention": 4}
            assert complete_pairs == 2
        if arm in {"first_mention", "last_mention"}:
            assert outcomes == {"correct_choice": 2, "wrong_choice": 2, "unjustified_choice": 4}
            assert complete_pairs == 0
        print(f"  {arm} {dict(outcomes)} complete_pairs={complete_pairs}/2")


def main() -> None:
    assert DEVELOPMENT.keys().isdisjoint(HELD_OUT)
    splits = {
        split: {family: make_family(templates) for family, templates in source.items()}
        for split, source in (("development", DEVELOPMENT), ("held_out", HELD_OUT))
    }
    split_cases = {
        split: tuple(case for cases in families.values() for case in cases)
        for split, families in splits.items()
    }
    for cases in split_cases.values():
        assert len({case.text for case in cases}) == len(cases)
    assert {case.text for case in split_cases["development"]}.isdisjoint(
        case.text for case in split_cases["held_out"]
    )
    development_labels = bag_labels(split_cases["development"])
    assert development_labels.keys().isdisjoint(bag_labels(split_cases["held_out"]))
    for families in splits.values():
        for cases in families.values():
            validate_family(cases)

    for split, families in splits.items():
        cases = split_cases[split]
        valid = tuple(case for case in cases if case.expected is not None)
        upper_all = sum(max(counts.values()) for counts in bag_labels(cases).values())
        upper_valid = sum(max(counts.values()) for counts in bag_labels(valid).values())
        print(f"{split} cases={len(cases)} families={len(families)} "
              f"word_bag_upper_all={upper_all}/{len(cases)} word_bag_upper_valid={upper_valid}/{len(valid)}")
        for family, family_cases in families.items():
            print(f"{family} valid=4 none_released=2 both_released=2 pairs=2")
            evaluate(family_cases, development_labels)


if __name__ == "__main__":
    main()
