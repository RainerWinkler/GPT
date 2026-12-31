"""Check fresh release scope controls and compare the frozen rules."""

from collections import Counter

from rw10_sorter_release_audit import PLAN_ORDERS
from rw10_sorter_release_scope_audit import Case, make_family, score, structured_choice, validate_family, word_bag
from rw10_sorter_release_scope_cases import DEVELOPMENT, HELD_OUT
from rw10_sorter_release_scope_rules import ARMS, NEGATION, PERFECT_FAMILY, STATUS, WORD
from rw10_sorter_release_scope_transfer_cases import TRANSFER


def check_distance_controls(cases: tuple[Case, ...], nearer_index: int) -> None:
    for order in PLAN_ORDERS:
        pair = [case for case in cases if case.mentioned == order and case.expected is not None]
        for case in pair:
            words = WORD.findall(case.text.casefold())
            marks = [index for index, word in enumerate(words) if word in NEGATION]
            assert len(marks) == 1, case.text
            distances = [abs(marks[0] - words.index(plan.casefold())) for plan in order]
            assert distances[nearer_index] < distances[1 - nearer_index], (case.text, distances)
            print(f"  expected={case.expected} order={order} negation_distances={distances}")


def check_other_predicate_controls(cases: tuple[Case, ...]) -> None:
    for case in cases:
        counts = dict(word_bag(case.text))
        markers = {term: counts[term] for term in STATUS | NEGATION if term in counts}
        assert markers == {"freigegeben": 2, "nicht": 1}, case.text
    for order in PLAN_ORDERS:
        ordered = [case for case in cases if case.mentioned == order]
        valid_bags = {word_bag(case.text) for case in ordered if case.expected is not None}
        both_released = next(case for case in ordered if len(case.released) == 2)
        assert valid_bags == {word_bag(both_released.text)}, both_released.text


def main() -> None:
    assert TRANSFER.keys().isdisjoint(DEVELOPMENT.keys() | HELD_OUT.keys())
    old_cases = [case for templates in (DEVELOPMENT | HELD_OUT).values() for case in make_family(templates)]
    families = {name: make_family(templates) for name, templates in TRANSFER.items()}
    fresh_cases = [case for cases in families.values() for case in cases]
    assert len({case.text for case in fresh_cases}) == len(fresh_cases) == 24
    assert {word_bag(case.text) for case in old_cases}.isdisjoint(word_bag(case.text) for case in fresh_cases)

    for name, cases in families.items():
        validate_family(cases)
        assert score(cases, tuple(map(structured_choice, cases))) == (PERFECT_FAMILY, len(PLAN_ORDERS)), name
    print("sentence_final_negation")
    check_distance_controls(families["sentence_final_negation"], nearer_index=1)
    print("fronted_nominal_negation")
    check_distance_controls(families["fronted_nominal_negation"], nearer_index=0)
    check_other_predicate_controls(families["different_predicate_scope"])
    print("validated cases=24 families=3 complete_pairs=6 open_cases=12")

    for arm, predict in ARMS.items():
        totals: Counter[str] = Counter()
        complete_pairs = 0
        print(arm)
        for family, cases in families.items():
            choices = tuple(map(predict, cases))
            outcomes, pairs = score(cases, choices)
            totals.update(outcomes)
            complete_pairs += pairs
            print(f"  {family} {dict(outcomes)} complete_pairs={pairs}/{len(PLAN_ORDERS)}")
            for case, choice in zip(cases, choices, strict=True):
                if choice != case.expected:
                    print(f"    expected={case.expected or 'open'} choice={choice or 'open'} {case.text}")
        print(f"  total {dict(totals)} complete_pairs={complete_pairs}/6")


if __name__ == "__main__":
    main()
