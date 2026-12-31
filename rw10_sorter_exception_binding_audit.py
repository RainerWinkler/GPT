"""Audit exception referents with clause boundaries and context pairs supplied."""

import re
from collections import Counter, defaultdict
from collections.abc import Callable
from dataclasses import dataclass, replace
from hashlib import sha256
from itertools import product

from rw10_sorter_release_audit import PLAN_ORDERS
from rw10_sorter_release_lookup_audit import STATUSES
from rw10_sorter_source_revision_audit import score
from rw10_sorter_source_scope_audit import SCENARIOS, SOURCE_IDS, TARGETS_BY_SOURCE, Scope
from rw10_sorter_source_scope_text_audit import Case, Notice
from rw10_sorter_source_scope_text_rules import Applicability


TITLE = re.compile(r"„(\w+)“")
WORD = re.compile(r"\w+")
ORDINALS = (re.compile(r"\berstgenannt\w*\b"), re.compile(r"\bzuletzt genannt\w*\b"))
BOTH = frozenset((0, 1))


@dataclass(frozen=True)
class Family:
    titles: tuple[str, str]
    sorting: str
    checking: str
    exception: str
    positions: tuple[str, str]
    functions: tuple[str, str]
    open_reference: str


FAMILIES = {
    "operations": Family(
        ("Weichenordnung", "Befundordnung"),
        "Gemäß „{title}“ werden im Bereich {area} bei {mode} Sendungen zu den Zielbahnen geleitet.",
        "„{title}“ regelt die Sichtprüfung der fertig bearbeiteten Sendungen.",
        "Im Bereich {area} bei {mode} ist {reference} von der Anwendung ausgenommen.",
        ("die erstgenannte Vorschrift", "die zuletzt genannte Vorschrift"),
        ("die Vorgabe zur Verteilung auf die Zielbahnen", "die Regel für die abschließende Sichtkontrolle"),
        "die betreffende Vorschrift",
    ),
    "handover": Family(
        ("Verteilschema", "Messanweisung"),
        "Am Standortteil {area} steuert „{title}“ im Modus {mode} die Zuweisung zu den Ausläufen.",
        "Für die Maßkontrolle der Fracht sieht „{title}“ eine gesonderte Prüfung vor.",
        "Für den Standortteil {area} im Modus {mode} bleibt {reference} außer Kraft.",
        ("die vorangestellte Vorgabe", "die nachfolgend aufgeführte Vorgabe"),
        ("die Anweisung zur Verteilung auf die Ausläufe", "die Vorschrift zur Kontrolle der Frachtmaße"),
        "die gemeinte Anordnung",
    ),
}


@dataclass(frozen=True)
class Layout:
    name: str
    form: str
    referent: str
    restriction_here: bool
    exception_here: bool
    rival_here: bool
    gold_scope: Applicability
    gold_source: int | None


LAYOUTS = (
    Layout("plain", "none", "none", True, False, False, "applies", 0),
    Layout("title_sort", "title", "sort", True, True, True, "excluded", 1),
    Layout("title_check", "title", "check", True, True, False, "applies", 0),
    Layout("position_sort", "position", "sort", True, True, True, "excluded", 1),
    Layout("position_check", "position", "check", True, True, False, "applies", 0),
    Layout("function_sort", "function", "sort", True, True, True, "excluded", 1),
    Layout("function_check", "function", "check", True, True, False, "applies", 0),
    Layout("open_with_rival", "open", "either", True, True, True, "unknown", None),
    Layout("open_without_rival", "open", "either", True, True, False, "unknown", None),
    Layout("open_outside_exception", "open", "either", True, False, False, "applies", 0),
    Layout("open_outside_restriction", "open", "either", False, True, True, "excluded", 1),
)


@dataclass(frozen=True)
class Clauses:
    declarations: tuple[str, str]
    sorting_index: int
    restriction: Scope
    exception: str | None = None
    exception_scope: Scope | None = None

    def render(self) -> str:
        return " ".join((*self.declarations, self.exception) if self.exception else self.declarations)


@dataclass(frozen=True)
class Fixture:
    case: Case
    clauses: tuple[Clauses, Clauses]
    gold_bindings: tuple[frozenset[int], frozenset[int]]


def make_clauses(family: Family, restriction: Scope, sorting_index: int) -> Clauses:
    area, mode = restriction
    declarations = (
        family.sorting.format(title=family.titles[0], area=area, mode=mode),
        family.checking.format(title=family.titles[1]),
    )
    if sorting_index == 1:
        declarations = declarations[::-1]
    return Clauses(declarations, sorting_index, restriction)


def add_exception(
    family: Family, clauses: Clauses, layout: Layout, scope: Scope,
) -> tuple[Clauses, frozenset[int]]:
    if layout.form == "none":
        return clauses, frozenset()
    if layout.form == "open":
        reference = family.open_reference
        gold = BOTH
    else:
        role = ("sort", "check").index(layout.referent)
        position = (clauses.sorting_index, 1 - clauses.sorting_index)[role]
        reference = {
            "title": f"„{family.titles[role]}“",
            "position": family.positions[position],
            "function": family.functions[role],
        }[layout.form]
        gold = frozenset((position,))
    area, mode = scope
    text = family.exception.format(reference=reference, area=area, mode=mode)
    return replace(clauses, exception=text, exception_scope=scope), gold


def build_fixtures(family: Family, layouts: tuple[Layout, ...] = LAYOUTS) -> tuple[Fixture, ...]:
    fixtures = []
    for (scenario, context, other, signals), layout, sorting_index in product(SCENARIOS, layouts, (0, 1)):
        restriction = context if layout.restriction_here else other
        exception_scope = context if layout.exception_here else other
        subject, binding = add_exception(family, make_clauses(family, restriction, sorting_index),
                                         layout, exception_scope)
        rival = make_clauses(family, context if layout.rival_here else other, sorting_index)
        rival_scope = "applies" if layout.rival_here else "excluded"
        for swap_roles, swap_signals, swap_plans in product((False, True), repeat=3):
            clauses = (rival, subject) if swap_roles else (subject, rival)
            scopes = (rival_scope, layout.gold_scope) if swap_roles else (layout.gold_scope, rival_scope)
            bindings = (frozenset(), binding) if swap_roles else (binding, frozenset())
            assigned_signals = signals[::-1] if swap_signals else signals
            plans = PLAN_ORDERS[::-1] if swap_plans else PLAN_ORDERS
            first, second = (
                Notice(source, item.render(), signal, order)
                for source, item, signal, order in zip(SOURCE_IDS, clauses, assigned_signals, plans, strict=True)
            )
            notices = first, second
            gold_source = gold_signal = None
            gold_choices = dict.fromkeys(STATUSES)
            if layout.gold_source is not None:
                selected = notices[1 - layout.gold_source if swap_roles else layout.gold_source]
                gold_source, gold_signal = selected.source_id, selected.signal
                gold_choices["occurred"], gold_choices["excluded"] = TARGETS_BY_SOURCE[gold_source, swap_plans]
            case = Case(scenario, layout.name, context, notices, scopes, gold_source, gold_signal, gold_choices)
            fixtures.append(Fixture(case, clauses, bindings))
            reverse = replace(case, notices=notices[::-1], gold_scopes=scopes[::-1])
            fixtures.append(Fixture(reverse, clauses[::-1], bindings[::-1]))
    return tuple(fixtures)


def validate(pairs: tuple[Fixture, ...], counterparts: tuple[Fixture, ...]) -> None:
    assert len(pairs) == len({row.case.render() for row in pairs}) == 704
    strata = Counter((row.case.layout, row.case.scenario, row.clauses[0].sorting_index,
                      row.case.notices[0].source_id) for row in pairs)
    assert len(strata) == 88 and set(strata.values()) == {8}
    for first, second in zip(pairs[::2], pairs[1::2], strict=True):
        reverse = replace(first.case, notices=first.case.notices[::-1], gold_scopes=first.case.gold_scopes[::-1])
        assert Fixture(reverse, first.clauses[::-1], first.gold_bindings[::-1]) == second
        assert first.case.notices[0].signal != first.case.notices[1].signal
        assert first.case.notices[0].plans == first.case.notices[1].plans[::-1]
    for first, second in zip(pairs, counterparts, strict=True):
        assert first.gold_bindings == second.gold_bindings
        stripped = []
        for row in (first, second):
            assert tuple(item.render() for item in row.clauses) == tuple(n.text for n in row.case.notices)
            assert sum(item.exception is not None for item in row.clauses) == (row.case.layout != "plain")
            for item, gold in zip(row.clauses, row.gold_bindings, strict=True):
                assert bool(gold) == bool(item.exception) == bool(item.exception_scope)
                assert len({title for text in item.declarations for title in TITLE.findall(text)}) == 2
            left, right = (replace(n, text="") for n in row.case.notices)
            metadata = tuple((item.sorting_index, item.restriction, item.exception_scope) for item in row.clauses)
            stripped.append((replace(row.case, notices=(left, right)), metadata))
        assert stripped[0] == stripped[1]


def bind_by_text(clauses: Clauses) -> frozenset[int]:
    if clauses.exception is None:
        return frozenset()
    text = clauses.exception.casefold()
    words = set(WORD.findall(text))
    titles = frozenset(index for index, sentence in enumerate(clauses.declarations)
                       if words.intersection(TITLE.findall(sentence.casefold())))
    if titles:
        return titles
    positions = frozenset(index for index, pattern in enumerate(ORDINALS) if pattern.search(text))
    return positions or BOTH


def bind_to_sorting(clauses: Clauses) -> frozenset[int]:
    return frozenset() if clauses.exception is None else frozenset((clauses.sorting_index,))


def evaluate(clauses: Clauses, context: Scope, bindings: frozenset[int]) -> Applicability:
    if clauses.restriction != context:
        return "excluded"
    if clauses.exception_scope != context:
        return "applies"
    outcomes = {"excluded" if index == clauses.sorting_index else "applies" for index in bindings}
    return outcomes.pop() if len(outcomes) == 1 else "unknown"


def audit(
    fixtures: tuple[Fixture, ...], binder: Callable[[Clauses], frozenset[int]] | None = None,
) -> dict[str, Counter[str]]:
    results = defaultdict(Counter)
    for row in fixtures:
        bindings = row.gold_bindings if binder is None else tuple(binder(item) for item in row.clauses)
        first, second = (evaluate(item, row.case.context, candidates)
                         for item, candidates in zip(row.clauses, bindings, strict=True))
        scopes = first, second
        if binder is None:
            assert scopes == row.case.gold_scopes, row
        counts = results[row.case.layout]
        counts.update(score(row.case, scopes))
        for expected, actual in zip(row.case.gold_scopes, scopes, strict=True):
            if expected != actual:
                counts[f"scope_{expected}_as_{actual}"] += 1
        for gold, inferred in zip(row.gold_bindings, bindings, strict=True):
            if gold:
                counts["exact_bindings" if inferred == gold else "different_bindings"] += 1
    return results


def check_reference(results: dict[str, Counter[str]]) -> None:
    for layout in LAYOUTS:
        expected = (
            Counter(scope_abstention=64, correct_abstention=1024) if layout.gold_source is None
            else Counter(correct_query=64, supported_choice=512, correct_abstention=512)
        )
        if layout.form != "none":
            expected["exact_bindings"] = 64
        assert results[layout.name] == expected, (layout, results[layout.name])


def print_results(family: str, arm: str, results: dict[str, Counter[str]]) -> None:
    totals = Counter()
    for counts in results.values():
        totals.update(counts)
    print(f"{family}/{arm}: {dict(sorted(totals.items()))}")
    for layout in LAYOUTS:
        print(f"  {layout.name}: {dict(sorted(results[layout.name].items()))}")


def main() -> None:
    fixtures = {name: build_fixtures(family) for name, family in FAMILIES.items()}
    validate(fixtures["operations"], fixtures["handover"])
    validate(fixtures["handover"], fixtures["operations"])
    references = {family: audit(rows) for family, rows in fixtures.items()}
    for reference in references.values():
        check_reference(reference)
    print(f"cases_per_family=704 order_pairs_per_family=352 worlds_per_case={len(STATUSES) ** 2}")
    for family, rows in fixtures.items():
        digest = sha256("\n".join(map(repr, rows)).encode("utf-8"))
        print(f"{family}_sha256={digest.hexdigest()}")
        print_results(family, "annotated", references[family])
        print_results(family, "title_position", audit(rows, bind_by_text))
        print_results(family, "always_sort", audit(rows, bind_to_sorting))


if __name__ == "__main__":
    main()
