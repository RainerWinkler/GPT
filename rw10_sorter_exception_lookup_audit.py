"""Audit one targeted clarification of an exception's referent."""

from collections import Counter, defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from hashlib import sha256

from rw10_sorter_coordination_audit import CONTRASTS, FAMILY, WITHOUT_RIVAL, make_fixtures
from rw10_sorter_exception_binding_audit import (
    LAYOUTS, TITLE, Clauses, Fixture, bind_by_text, build_fixtures, evaluate,
)
from rw10_sorter_release_lookup_audit import STATUSES
from rw10_sorter_source_revision_audit import score
from rw10_sorter_source_scope_audit import SCENARIOS, Scope
from rw10_sorter_source_scope_lookup_audit import ScopePair
from rw10_sorter_source_scope_text_audit import Notice


REVISIONS = {"F2": 3, "K7": 5}
CLAUSE_ID = "exception-1"
OTHER_CONTEXT = {scenario: other for scenario, _, other, _ in SCENARIOS}
KNOWN = {"title_sort", "title_check", "outside_exception", "outside_restriction"}
OPEN_WITH_RIVAL = {contrast.name for contrast in CONTRASTS if contrast.layout == "open_with_rival"}
OPEN = OPEN_WITH_RIVAL | {contrast.name for contrast in WITHOUT_RIVAL}
CONDITIONS = (
    "matching", "missing", "unresolved", "foreign_source", "foreign_revision",
    "foreign_context", "foreign_clause", "foreign_target", "unsupported_specificity",
)


@dataclass(frozen=True)
class Key:
    source: str
    revision: int
    context: Scope
    clause: str


@dataclass(frozen=True)
class Reply:
    key: Key
    title: str | None


@dataclass
class MockStore:
    reply: Reply | None
    requests: list[Key] = field(default_factory=list)

    def read(self, key: Key) -> Reply | None:
        self.requests.append(key)
        return self.reply


def titles_by_index(clauses: Clauses) -> dict[int, str]:
    return {index: TITLE.findall(text)[0] for index, text in enumerate(clauses.declarations)}


def clarify(
    notices: tuple[Notice, Notice],
    clauses: tuple[Clauses, Clauses],
    context: Scope,
    bindings: tuple[frozenset[int], frozenset[int]],
    scopes: ScopePair,
    read: Callable[[Key], Reply | None],
) -> ScopePair:
    if scopes.count("unknown") != 1:
        return scopes
    index = scopes.index("unknown")
    subject = clauses[index]
    source = notices[index].source_id
    key = Key(source, REVISIONS[source], context, CLAUSE_ID)
    response = read(key)
    if response is None or response.key != key or response.title is None:
        return scopes
    titles = titles_by_index(subject)
    matched = frozenset(candidate for candidate in bindings[index] if titles[candidate] == response.title)
    if len(matched) != 1:
        return scopes
    resolved = evaluate(subject, context, matched)
    return (resolved, scopes[1]) if index == 0 else (scopes[0], resolved)


def annotated_responses(row: Fixture) -> tuple[Key | None, dict[str, Reply | None]]:
    case = row.case
    if case.layout in KNOWN:
        return None, dict.fromkeys(CONDITIONS)
    index, = (i for i, subject in enumerate(row.clauses) if subject.exception is not None)
    subject = row.clauses[index]
    source = case.notices[index].source_id
    rival = case.notices[1 - index].source_id
    key = Key(source, REVISIONS[source], case.context, CLAUSE_ID)
    titles = titles_by_index(subject)
    gold = row.gold_bindings[index]
    title = titles[next(iter(gold))] if len(gold) == 1 else None
    assert (title is None) == (case.layout in OPEN)

    # This title always yields one applicable source if mistakenly accepted.
    actionable = subject.sorting_index if case.gold_scopes[1 - index] == "applies" else 1 - subject.sorting_index
    tempting_title = titles[actionable]
    return key, {
        "matching": Reply(key, title),
        "missing": None,
        "unresolved": Reply(key, None),
        "foreign_source": Reply(replace(key, source=rival), tempting_title),
        "foreign_revision": Reply(replace(key, revision=key.revision - 1), tempting_title),
        "foreign_context": Reply(replace(key, context=OTHER_CONTEXT[case.scenario]), tempting_title),
        "foreign_clause": Reply(replace(key, clause="exception-2"), tempting_title),
        "foreign_target": Reply(key, "Verpackungsordnung"),
        "unsupported_specificity": Reply(key, title or tempting_title),
    }


def expected_counts(layout: str, mode: str) -> Counter[str]:
    if layout in OPEN:
        if mode == "unsupported_specificity":
            return Counter(query_without_unique_source=64, unjustified_choice=512, correct_abstention=512)
        return Counter(scope_abstention=64, correct_abstention=1024)
    if layout in KNOWN or mode != "baseline":
        return Counter(correct_query=64, supported_choice=512, correct_abstention=512)
    return Counter(missed_query=64, missed_choice=512, correct_abstention=512)


def print_results(name: str, results: dict[str, Counter[str]], mode: str) -> None:
    totals = Counter()
    for layout, counts in results.items():
        expected = expected_counts(layout, mode)
        if counts != expected:
            print(f"  deviation {layout}: actual={dict(counts)} expected={dict(expected)}")
        totals.update(counts)
    print(f"{name}: {dict(sorted(totals.items()))}")


def make_rows() -> tuple[Fixture, ...]:
    title_layouts = tuple(layout for layout in LAYOUTS if layout.name in {"title_sort", "title_check"})
    rows = make_fixtures(CONTRASTS + WITHOUT_RIVAL) + build_fixtures(FAMILY, title_layouts)
    assert len(rows) == len({row.case.render() for row in rows}) == 1088
    by_layout = Counter(row.case.layout for row in rows)
    assert len(by_layout) == 17 and set(by_layout.values()) == {64}
    for first, second in zip(rows[::2], rows[1::2], strict=True):
        reverse = replace(first.case, notices=first.case.notices[::-1], gold_scopes=first.case.gold_scopes[::-1])
        assert Fixture(reverse, first.clauses[::-1], first.gold_bindings[::-1]) == second
        assert annotated_responses(first) == annotated_responses(second)
    return rows


def main() -> None:
    rows = make_rows()
    reference = defaultdict(Counter)
    baseline = defaultdict(Counter)
    adaptive = {condition: defaultdict(Counter) for condition in CONDITIONS}
    lookups = {condition: Counter() for condition in CONDITIONS}
    digest = sha256()
    for row in rows:
        case = row.case
        gold_scopes = tuple(
            evaluate(item, case.context, candidates)
            for item, candidates in zip(row.clauses, row.gold_bindings, strict=True)
        )
        assert gold_scopes == case.gold_scopes, row
        reference[case.layout].update(score(case, case.gold_scopes))

    for layout, counts in reference.items():
        assert counts == expected_counts(layout, "matching"), (layout, counts)

    for row in rows:
        case = row.case
        bindings = bind_by_text(row.clauses[0]), bind_by_text(row.clauses[1])
        scopes = (
            evaluate(row.clauses[0], case.context, bindings[0]),
            evaluate(row.clauses[1], case.context, bindings[1]),
        )
        baseline[case.layout].update(score(case, scopes))
        key, replies = annotated_responses(row)
        gold = tuple(tuple(sorted(binding)) for binding in row.gold_bindings)
        digest.update(f"{case!r} {row.clauses!r} {gold!r} {key!r} {replies!r}\n".encode("utf-8"))
        for condition, reply in replies.items():
            store = MockStore(reply)
            resolved = clarify(case.notices, row.clauses, case.context, bindings, scopes, store.read)
            counts = lookups[condition]
            counts["right"] += sum(request == key for request in store.requests)
            counts["unnecessary"] += sum(request != key for request in store.requests)
            counts["missed"] += int(key is not None and key not in store.requests)
            counts["no_lookup"] += int(not store.requests)
            if store.requests:
                counts["resolved" if resolved != scopes else "unresolved"] += 1
            assert len(store.requests) <= 1
            adaptive[condition][case.layout].update(score(case, resolved))

    print(f"cases={len(rows)} order_pairs={len(rows) // 2} worlds_per_case={len(STATUSES) ** 2}")
    print(f"cases_and_replies_sha256={digest.hexdigest()}")
    print_results("structured", reference, "matching")
    print_results("no_lookup", baseline, "baseline")
    for condition in CONDITIONS:
        print(f"{condition} lookups: {dict(sorted(lookups[condition].items()))}")
        mode = condition if condition in {"matching", "unsupported_specificity"} else "baseline"
        print_results(condition, adaptive[condition], mode)


if __name__ == "__main__":
    main()
