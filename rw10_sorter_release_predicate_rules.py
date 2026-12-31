"""Compare two local rules for binding negation to a release predicate."""

from collections.abc import Callable
from dataclasses import dataclass

from rw10_sorter_release_scope_audit import Choice, make_family, score, structured_choice
from rw10_sorter_release_scope_cases import DEVELOPMENT, Template
from rw10_sorter_release_scope_rules import BOUNDARY, NEGATION, STATUS, WORD, select_by_boundary
from rw10_sorter_release_scope_transfer_cases import TRANSFER


@dataclass(frozen=True)
class PredicateTemplate(Template):
    registered: tuple[bool | None, bool | None] = (None, None)


def adjacent_negation(words: list[str], status: int) -> bool:
    return status > 0 and words[status - 1] in NEGATION


def coordinated_negation(words: list[str], status: int) -> bool | None:
    if words.count("und") > 1:
        return None
    if "und" in words:
        conjunction = words.index("und")
        words = words[:conjunction] if status < conjunction else words[conjunction + 1:]
    return not NEGATION.isdisjoint(words)


def select_by_predicate(
    text: str, is_negated: Callable[[list[str], int], bool | None]
) -> Choice:
    sections = [words for part in BOUNDARY.split(text) if (words := WORD.findall(part))]
    if len(sections) != 2:
        return None

    mentioned = set()
    released = []
    for words in sections:
        plans = [word for word in words if word in {"A", "B"}]
        folded = [word.casefold() for word in words]
        statuses = [index for index, word in enumerate(folded) if word in STATUS]
        if len(plans) != 1 or len(statuses) != 1:
            return None
        negative = is_negated(folded, statuses[0])
        if negative is None:
            return None
        mentioned.add(plans[0])
        if not negative:
            released.append("A" if plans[0] == "A" else "B")

    if mentioned == {"A", "B"} and len(released) == 1:
        return released[0]
    return None


RULES: dict[str, Callable[[str], Choice]] = {
    "boundary": select_by_boundary,
    "adjacent": lambda text: select_by_predicate(text, adjacent_negation),
    "coordination": lambda text: select_by_predicate(text, coordinated_negation),
}


def main() -> None:
    register = TRANSFER["different_predicate_scope"]
    register_development = tuple(
        PredicateTemplate(template.text, template.released, template.expected_index, registered)
        for template, registered in zip(
            register[:3], ((True, None), (True, None), (False, None)), strict=True
        )
    )
    for family, templates in (DEVELOPMENT | {"register": register_development}).items():
        cases = make_family(templates)
        reference = tuple(map(structured_choice, cases))
        assert reference == tuple(case.expected for case in cases), family
        for name, predict in RULES.items():
            choices = tuple(predict(case.text) for case in cases)
            if name != "boundary":
                assert choices == reference, (family, name, choices)
            outcomes, pairs = score(cases, choices)
            print(f"{family} {name} {dict(outcomes)} complete_pairs={pairs}/2")

    quoted = make_family(register[3:])
    for name, predict in RULES.items():
        choices = tuple(predict(case.text) for case in quoted)
        assert choices == tuple(map(structured_choice, quoted)) == (None, None), name
        print(f"quoted_revocation {name} abstentions=2/2")


if __name__ == "__main__":
    main()
