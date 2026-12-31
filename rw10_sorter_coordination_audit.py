"""Audit whether coordination cues distinguish alternative exception referents."""

import argparse
import re
from collections import Counter
from dataclasses import replace
from functools import partial
from hashlib import sha256

from rw10_sorter_exception_binding_audit import (
    BOTH, LAYOUTS, Clauses, Family, Fixture, audit, build_fixtures,
)
from rw10_sorter_function_binding_audit import (
    CASES_PER_CONTRAST, Contrast, bind_by_overlap, overlap_scores,
)
from rw10_sorter_release_lookup_audit import STATUSES


FAMILY = Family(
    ("Rutschenordnung", "Kantenordnung"),
    "„{title}“ weist in Zone {area} unter {mode} Fracht auf Rutschen zu und ermittelt die Fachnummer.",
    "„{title}“ untersucht Gehäusekanten und protokolliert Risse.",
    "Im Bereich {area} bei {mode} gilt die Ausnahme für {reference}.",
    ("", ""),
    ("", ""),
    "",
)
EXPLICIT_SORT = (
    "entweder die Vorgabe zur Zuweisung über Rutschen und Fachnummer "
    "oder die Vorschrift zur Kontrolle auf sichtbare Schäden"
)
EXPLICIT_CHECK = (
    "entweder die Vorschrift zur Kontrolle der Gehäusekanten und der Risse "
    "oder die Regel zum Verteilen auf Ausgänge"
)
CONTRASTS = (
    Contrast("explicit_sort", "open_with_rival", EXPLICIT_SORT, (2, 0)),
    Contrast("internal_sort", "function_sort",
             "die Vorgabe, die anhand von Rutschen und Fachnummer entweder zum linken "
             "oder zum rechten Abwurf leitet", (2, 0)),
    Contrast("explicit_check", "open_with_rival", EXPLICIT_CHECK, (0, 2)),
    Contrast("internal_check", "function_check",
             "die Vorschrift, die bei Gehäusekanten entweder Kerben oder Risse als Befund einträgt", (0, 2)),
    Contrast("elliptic", "open_with_rival",
             "entweder die Regel zu Rutschen und Fachnummer oder die zur Kontrolle auf sichtbare Schäden", (2, 0)),
    Contrast("paraphrased", "open_with_rival",
             "eine von zwei Vorgaben, wahlweise die zur Kontrolle der Gehäusekanten und der Risse, "
             "ersatzweise die zum Verteilen auf Ausgänge", (0, 2)),
    Contrast("embedded_heads", "function_sort",
             "die Vorgabe zur Zuweisung über Rutschen und Fachnummer, die als Verweis entweder "
             "die Regel für die Vorreinigung oder die Vorschrift zur Nachbearbeitung nennt", (2, 0)),
    Contrast("clear_check", "function_check",
             "die Regel zur Kontrolle der Gehäusekanten sowie zur Meldung der Risse", (0, 2)),
    Contrast("tied_sort", "function_sort",
             "die Vorgabe, die nach der Kontrolle der Gehäusekanten die Fachnummer für den Abwurf festlegt", (1, 1)),
    Contrast("outside_exception", "open_outside_exception", EXPLICIT_SORT, (2, 0)),
    Contrast("outside_restriction", "open_outside_restriction", EXPLICIT_CHECK, (0, 2)),
)
WITHOUT_RIVAL = tuple(
    replace(contrast, name=f"{contrast.name}_without_rival", layout="open_without_rival")
    for contrast in CONTRASTS if contrast.layout == "open_with_rival"
)
OR = re.compile(r"\boder\b", re.IGNORECASE)
HEAD = r"die (?:vorgabe|regel|vorschrift)\b"
COORDINATED_HEADS = re.compile(rf"\bentweder {HEAD}.*?\boder {HEAD}", re.IGNORECASE)


def bind_with_annotation(clauses: Clauses, *, alternatives: frozenset[str]) -> frozenset[int]:
    if clauses.exception in alternatives:
        return BOTH
    return bind_by_overlap(clauses, minimum_gap=1)


def bind_with_marker(clauses: Clauses, *, pattern: re.Pattern[str]) -> frozenset[int]:
    if clauses.exception is not None and pattern.search(clauses.exception):
        return BOTH
    return bind_by_overlap(clauses, minimum_gap=1)


def make_fixtures(contrasts: tuple[Contrast, ...]) -> tuple[Fixture, ...]:
    layouts = {layout.name: layout for layout in LAYOUTS}
    fixtures = []
    for contrast in contrasts:
        layout = replace(layouts[contrast.layout], name=contrast.name)
        family = replace(FAMILY, functions=(contrast.reference,) * 2, open_reference=contrast.reference)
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
        fixtures.extend(rows)
    assert len(fixtures) == len({row.case.render() for row in fixtures})
    return tuple(fixtures)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--without-rival-controls", action="store_true",
                        help="run the four open references with an inapplicable rival")
    args = parser.parse_args()
    contrasts = WITHOUT_RIVAL if args.without_rival_controls else CONTRASTS
    rows = make_fixtures(contrasts)
    reference = audit(rows)
    alternatives = frozenset(
        clauses.exception
        for row in rows
        for clauses, gold in zip(row.clauses, row.gold_bindings, strict=True)
        if clauses.exception is not None and gold == BOTH
    )
    for row in rows:
        for clauses, gold in zip(row.clauses, row.gold_bindings, strict=True):
            assert (clauses.exception in alternatives) == (gold == BOTH)
    assert reference.keys() == {contrast.name for contrast in contrasts}
    for contrast in contrasts:
        expected = (
            {"exact_bindings": 64, "scope_abstention": 64, "correct_abstention": 1024}
            if contrast.layout in {"open_with_rival", "open_without_rival"}
            else {"exact_bindings": 64, "correct_query": 64, "supported_choice": 512, "correct_abstention": 512}
        )
        assert reference[contrast.name] == expected, (contrast, reference[contrast.name])

    digest = sha256("\n".join(map(repr, rows)).encode("utf-8")).hexdigest()
    print(f"cases={len(rows)} order_pairs={len(rows) // 2} worlds_per_case={len(STATUSES) ** 2}")
    print(f"fixtures_sha256={digest}")
    for name, results in (
        ("annotated_candidates", reference),
        ("overlap_gap_1", audit(rows, partial(bind_by_overlap, minimum_gap=1))),
        ("annotated_level", audit(rows, partial(bind_with_annotation, alternatives=alternatives))),
        ("or_marker", audit(rows, partial(bind_with_marker, pattern=OR))),
        ("coordinated_heads", audit(rows, partial(bind_with_marker, pattern=COORDINATED_HEADS))),
    ):
        totals = Counter()
        for counts in results.values():
            totals.update(counts)
        print(f"{name}: {dict(sorted(totals.items()))}")
        for contrast in contrasts:
            print(f"  {contrast.name}: {dict(sorted(results[contrast.name].items()))}")


if __name__ == "__main__":
    main()
