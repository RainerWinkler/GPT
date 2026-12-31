"""Audit lexical matching of functional exception references."""

from collections import Counter
from dataclasses import dataclass, replace
from functools import partial
from hashlib import sha256

from rw10_sorter_exception_binding_audit import (
    BOTH, LAYOUTS, TITLE, WORD, Clauses, Family, Fixture, audit, bind_by_text, build_fixtures,
)
from rw10_sorter_release_lookup_audit import STATUSES


FAMILY = Family(
    ("Ablaufordnung", "Abnahmeordnung"),
    "„{title}“ verteilt im Bereich {area} bei {mode} Sendungen auf die Zielbahnen und bestimmt die Auslaufnummer.",
    "„{title}“ regelt die Sichtprüfung der Sendungen und erfasst Oberflächenfehler.",
    "Im Bereich {area} bei {mode} gilt die Ausnahme für {reference}.",
    ("", ""),
    ("", ""),
    "",
)
STOP_WORDS = frozenset("auf aus bei das dem den der die eine entweder für im ist nach oder und von vor zu zur".split())
SKEWED_OPEN = ("eine der beiden Vorgaben, entweder die zu Zielbahnen und Auslaufnummer "
               "oder die zur Kontrolle auf sichtbare Schäden")
CASES_PER_CONTRAST = 64


@dataclass(frozen=True)
class Contrast:
    name: str
    layout: str
    reference: str
    expected_overlap: tuple[int, int]  # Sorting, then checking.


CONTRASTS = (
    Contrast("clear_sort", "function_sort", "die Vorgabe, die Zielbahnen und Auslaufnummer festlegt", (2, 0)),
    Contrast("clear_check", "function_check", "die Regel, die Sichtprüfung und Oberflächenfehler behandelt", (0, 2)),
    Contrast("distractor_sort", "function_sort",
             "die Vorgabe, die Fracht vor Sichtprüfung und Erfassung der Oberflächenfehler "
             "zu den vorgesehenen Abgängen leitet", (0, 2)),
    Contrast("distractor_check", "function_check",
             "die Vorgabe zur Kontrolle auf sichtbare Schäden nach dem Erreichen der Zielbahnen "
             "mit der passenden Auslaufnummer", (2, 0)),
    Contrast("tied_sort", "function_sort", "die Vorgabe, die Sendungen den vorgesehenen Abgängen zuweist", (1, 1)),
    Contrast("tied_check", "function_check", "die Vorgabe, die Sendungen nach sichtbaren Schäden untersucht", (1, 1)),
    Contrast("tied_open", "open_with_rival",
             "eine der beiden für die Bearbeitung der Sendungen eingeführten Vorgaben", (1, 1)),
    Contrast("skewed_open", "open_with_rival", SKEWED_OPEN, (2, 0)),
    Contrast("outside_exception", "open_outside_exception", SKEWED_OPEN, (2, 0)),
    Contrast("outside_restriction", "open_outside_restriction", SKEWED_OPEN, (2, 0)),
)


def overlap_scores(clauses: Clauses) -> tuple[int, int]:
    assert clauses.exception is not None and clauses.exception_scope is not None
    context_words = WORD.findall(" ".join((*clauses.restriction, *clauses.exception_scope)).casefold())
    excluded = STOP_WORDS.union(context_words)
    reference_words = set(WORD.findall(clauses.exception.casefold())) - excluded
    first, second = (
        len(reference_words.intersection(WORD.findall(TITLE.sub("", text).casefold())))
        for text in clauses.declarations
    )
    return first, second


def bind_by_overlap(clauses: Clauses, *, minimum_gap: int) -> frozenset[int]:
    if clauses.exception is None:
        return frozenset()
    first, second = overlap_scores(clauses)
    if abs(first - second) < minimum_gap:
        return BOTH
    return frozenset((0 if first > second else 1,))


def make_fixtures() -> tuple[Fixture, ...]:
    layouts = {layout.name: layout for layout in LAYOUTS}
    fixtures = []
    for contrast in CONTRASTS:
        layout = replace(layouts[contrast.layout], name=contrast.name)
        family = replace(FAMILY, functions=(contrast.reference, contrast.reference), open_reference=contrast.reference)
        rows = build_fixtures(family, (layout,))
        assert len(rows) == CASES_PER_CONTRAST
        for first, second in zip(rows[::2], rows[1::2], strict=True):
            reverse = replace(first.case, notices=first.case.notices[::-1], gold_scopes=first.case.gold_scopes[::-1])
            assert Fixture(reverse, first.clauses[::-1], first.gold_bindings[::-1]) == second
        for row in rows:
            subject, = (item for item in row.clauses if item.exception is not None)
            scores = overlap_scores(subject)
            expected = contrast.expected_overlap
            assert scores == (expected if subject.sorting_index == 0 else expected[::-1]), (subject, scores)
            assert bind_by_text(subject) == BOTH, subject
        fixtures.extend(rows)
    assert len(fixtures) == len({row.case.render() for row in fixtures})
    return tuple(fixtures)


def check_reference(results: dict[str, Counter[str]]) -> None:
    assert results.keys() == {contrast.name for contrast in CONTRASTS}
    for contrast in CONTRASTS:
        expected = (
            Counter(exact_bindings=64, scope_abstention=64, correct_abstention=1024)
            if contrast.layout == "open_with_rival"
            else Counter(exact_bindings=64, correct_query=64, supported_choice=512, correct_abstention=512)
        )
        assert results[contrast.name] == expected, (contrast, results[contrast.name])


def main() -> None:
    rows = make_fixtures()
    reference = audit(rows)
    check_reference(reference)
    digest = sha256("\n".join(map(repr, rows)).encode("utf-8")).hexdigest()
    print(f"cases={len(rows)} order_pairs={len(rows) // 2} worlds_per_case={len(STATUSES) ** 2}")
    print(f"fixtures_sha256={digest}")
    for name, results in (
        ("annotated", reference),
        ("title_position", audit(rows, bind_by_text)),
        ("overlap_gap_1", audit(rows, partial(bind_by_overlap, minimum_gap=1))),
        ("overlap_gap_3", audit(rows, partial(bind_by_overlap, minimum_gap=3))),
    ):
        totals = Counter()
        for counts in results.values():
            totals.update(counts)
        print(f"{name}: {dict(sorted(totals.items()))}")
        for contrast in CONTRASTS:
            print(f"  {contrast.name}: {dict(sorted(results[contrast.name].items()))}")


if __name__ == "__main__":
    main()
