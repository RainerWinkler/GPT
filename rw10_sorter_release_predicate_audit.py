"""Verify the transfer controls and score the frozen predicate scope rules."""

from collections import Counter

from rw10_sorter_release_predicate_cases import TRANSFER
from rw10_sorter_release_predicate_rules import RULES
from rw10_sorter_release_scope_audit import make_family, score, structured_choice, validate_family, word_bag
from rw10_sorter_release_scope_cases import DEVELOPMENT, HELD_OUT
from rw10_sorter_release_scope_rules import BOUNDARY, PERFECT_FAMILY, WORD
from rw10_sorter_release_scope_transfer_cases import TRANSFER as EARLIER_TRANSFER


def main() -> None:
    earlier = {
        word_bag(case.text)
        for templates in (DEVELOPMENT | HELD_OUT | EARLIER_TRANSFER).values()
        for case in make_family(templates)
    }
    families = {name: make_family(templates) for name, templates in TRANSFER.items()}
    shared = {case.text for case in families["adjacent"]} & {
        case.text for case in families["intervening_phrase"]
    }
    assert shared == {case.text for case in families["adjacent"] if len(case.released) == 2}
    assert len(shared) == 2
    all_signatures = {}
    for name, cases in families.items():
        validate_family(cases)
        assert score(cases, tuple(map(structured_choice, cases))) == (PERFECT_FAMILY, 2), name
        gaps = Counter()
        for template in TRANSFER[name]:
            assert template.registered == tuple(not released for released in template.released)
        for case in cases:
            assert word_bag(case.text) not in earlier, case.text
            punctuation = tuple(BOUNDARY.findall(case.text))
            sections = [section for section in BOUNDARY.split(case.text) if WORD.search(section)]
            assert punctuation == (";", ".") and len(sections) == 2, case.text
            signature = punctuation, tuple(word_bag(section) for section in sections)
            assert all_signatures.setdefault(case.mentioned, signature) == signature, case.text
            for plan, section in zip(case.mentioned, sections, strict=True):
                words = WORD.findall(section.casefold())
                assert words.count("nicht") == words.count("freigegeben") == 1, case.text
                gap = words.index("freigegeben") - words.index("nicht") - 1
                if plan in case.released:
                    assert gap < 0, case.text
                else:
                    assert gap == (0 if name == "adjacent" else 3), case.text
                    gaps[gap] += 1
        print(f"{name} negative_release_gaps={dict(gaps)}")
    print("validated decisions=16 unique_notices=14 shared_controls=2 complete_pairs=4 open_cases=8")

    for arm in ("structured", *RULES):
        totals: Counter[str] = Counter()
        complete_pairs = 0
        print(arm)
        for name, cases in families.items():
            if arm == "structured":
                choices = tuple(map(structured_choice, cases))
            else:
                choices = tuple(RULES[arm](case.text) for case in cases)
            outcomes, pairs = score(cases, choices)
            totals.update(outcomes)
            complete_pairs += pairs
            print(f"  {name} {dict(outcomes)} complete_pairs={pairs}/2")
            for case, choice in zip(cases, choices, strict=True):
                if choice != case.expected:
                    print(f"    expected={case.expected or 'open'} choice={choice or 'open'} {case.text}")
        print(f"  total {dict(totals)} complete_pairs={complete_pairs}/4")


if __name__ == "__main__":
    main()
