"""Audit frozen release rules against independently annotated time conditions."""

from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from itertools import combinations_with_replacement, product

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, decision_outcome
from rw10_sorter_release_predicate_cases import TRANSFER as PREDICATE_TRANSFER
from rw10_sorter_release_predicate_rules import RULES
from rw10_sorter_release_scope_audit import Choice, make_family, word_bag
from rw10_sorter_release_scope_cases import DEVELOPMENT, HELD_OUT
from rw10_sorter_release_scope_rules import BOUNDARY, STATUS, WORD
from rw10_sorter_release_scope_transfer_cases import TRANSFER as SCOPE_TRANSFER


@dataclass(frozen=True)
class Statement:
    phrase: str
    grants_release: bool
    applies_now: bool | None


# The shift is ongoing. The occurrence of the change signal is unknown.
STATEMENTS = {
    "now": Statement("ab sofort freigegeben", True, True),
    "negated_end": Statement("ab sofort nicht nur bis Schichtende freigegeben", True, True),
    "denied": Statement("für die laufende Schicht nicht freigegeben", False, True),
    "future": Statement("erst ab Schichtende freigegeben", True, False),
    "unknown": Statement("ab dem Wechselzeichen freigegeben", True, None),
}

# Labels were assigned separately from the annotations. Values name the
# selected position. Rows and columns both follow the order of STATEMENTS.
TARGETS = (
    (None, None, 0,    0,    None),
    (None, None, 0,    0,    None),
    (1,    1,    None, None, None),
    (1,    1,    None, None, None),
    (None, None, None, None, None),
)
REGISTER_PATTERNS = tuple(product((False, True), repeat=2))


@dataclass(frozen=True)
class Case:
    text: str
    plans: tuple[Plan, Plan]
    states: tuple[str, str]
    registered: tuple[bool, bool]
    expected: Choice


def build_case(
    states: tuple[str, str], plans: tuple[Plan, Plan], registered: tuple[bool, bool],
) -> Case:
    sections = []
    for state, plan, entry in zip(states, plans, registered, strict=True):
        register = "steht im Betriebsregister" if entry else "steht nicht im Betriebsregister"
        sections.append(f"Kennung {plan} ist {STATEMENTS[state].phrase} und {register}")
    first, second = (tuple(STATEMENTS).index(state) for state in states)
    target = TARGETS[first][second]
    expected = plans[target] if target is not None else None
    return Case("; ".join(sections) + ".", plans, states, registered, expected)


def structured_choice(case: Case) -> Choice:
    statements = [STATEMENTS[state] for state in case.states]
    current = [statement.grants_release and statement.applies_now for statement in statements]
    if None not in current and current.count(True) == 1:
        return case.plans[current.index(True)]
    return None


def validate(cases: tuple[Case, ...]) -> None:
    earlier = {
        word_bag(case.text)
        for families in (DEVELOPMENT, HELD_OUT, SCOPE_TRANSFER, PREDICATE_TRANSFER)
        for templates in families.values()
        for case in make_family(templates)
    }
    assert len(cases) == len({case.text for case in cases}) == 200
    assert Counter(case.expected for case in cases) == {"A": 32, "B": 32, None: 136}
    for case in cases:
        assert word_bag(case.text) not in earlier, case
        assert structured_choice(case) == case.expected, case
        assert BOUNDARY.findall(case.text) == [";", "."], case
        for section, plan, registered in zip(
            BOUNDARY.split(case.text)[:2], case.plans, case.registered, strict=True
        ):
            words = WORD.findall(section)
            assert [word for word in words if word in ("A", "B")] == [plan], case
            assert sum(word.casefold() in STATUS for word in words) == 1, case
            assert words.count("und") == 1, case
            register = words[words.index("und") + 1:]
            assert ("nicht" not in register) == registered, case
    print(f"validated decisions=200 distinct_notices=200 valid=64 open=136 earlier_word_bags={len(earlier)}")


def main() -> None:
    cases = {
        (states, plans, registered): build_case(states, plans, registered)
        for states, plans, registered in product(
            product(STATEMENTS, repeat=2), PLAN_ORDERS, REGISTER_PATTERNS
        )
    }
    validate(tuple(cases.values()))

    def report(name: str, predict: Callable[[Case], Choice]) -> None:
        predictions = {key: predict(case) for key, case in cases.items()}
        totals = Counter()
        pairs_total = pairs_correct = 0
        print(name)
        for first, second in combinations_with_replacement(STATEMENTS, 2):
            outcomes = Counter()
            correct = pairs = 0
            for plans, registered in product(PLAN_ORDERS, REGISTER_PATTERNS):
                orders = ((first, second),) if first == second else ((first, second), (second, first))
                keys = [(order, plans, registered) for order in orders]
                expected = tuple(cases[key].expected for key in keys)
                selected = tuple(predictions[key] for key in keys)
                outcomes.update(map(decision_outcome, expected, selected))
                if None not in expected:
                    assert expected == plans or expected == plans[::-1], keys
                    pairs += 1
                    correct += selected == expected
            totals.update(outcomes)
            pairs_total += pairs
            pairs_correct += correct
            print(f"  {first}+{second} {dict(outcomes)} complete_pairs={correct}/{pairs}")
        assert pairs_total == 32
        print(f"  total {dict(totals)} complete_pairs={pairs_correct}/{pairs_total}")

    report("structured", structured_choice)
    for name, predict in RULES.items():
        report(name, lambda case: predict(case.text))


if __name__ == "__main__":
    main()
