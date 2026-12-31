"""Audit one scope lookup in stores containing several source revisions."""

from collections import Counter, defaultdict
from dataclasses import dataclass, field
from hashlib import sha256
from itertools import permutations

from rw10_sorter_release_lookup_audit import STATUSES
from rw10_sorter_source_revision_audit import Fixture, fixtures_for_audit, score
from rw10_sorter_source_scope_audit import Scope
from rw10_sorter_source_scope_lookup_audit import ScopeKey, ScopeReply, resolve_scope
from rw10_sorter_source_scope_text_rules import applicability


RevisionKey = tuple[str, Scope, int]
ORDERS = ("AC", "CA", "A", *map("".join, permutations("ACD")))
ACTION_LAYOUTS = {"exception_allows", "exception_blocks"}
CONFLICT_LAYOUTS = {"outside", "exception_conflict"}


@dataclass(frozen=True)
class Entry:
    scope: ScopeReply
    revision: int

    @property
    def key(self) -> RevisionKey:
        source, context = self.scope.key
        return source, context, self.revision


@dataclass
class ScopeStore:
    entries: tuple[Entry, ...]
    requests: list[ScopeKey | RevisionKey] = field(default_factory=list)

    def read_first(self, key: ScopeKey) -> Entry | None:
        self.requests.append(key)
        return next((entry for entry in self.entries if entry.scope.key == key), None)

    def read_revision(self, key: RevisionKey) -> ScopeReply | None:
        self.requests.append(key)
        values = {entry.scope.value for entry in self.entries if entry.key == key}
        if len(values) != 1:
            return None
        return ScopeReply((key[0], key[1]), values.pop())


def store_entries(fixture: Fixture, order: str) -> tuple[Entry, ...]:
    archive = fixture.replies["stale"]
    current = fixture.replies["current"]
    assert archive is not None and archive.revision is not None
    assert current is not None and current.revision is not None
    assert archive.revision != current.revision == fixture.hit_revisions[fixture.key[0]]
    assert archive.scope.key == current.scope.key == fixture.key
    entries = {
        "A": Entry(archive.scope, archive.revision),
        "C": Entry(current.scope, current.revision),
        "D": Entry(archive.scope, current.revision),
    }
    return tuple(entries[label] for label in order)


def expected_counts(layout: str, mode: str) -> Counter[str]:
    if layout in ACTION_LAYOUTS:
        if mode == "current":
            return Counter(correct_query=32, supported_choice=256, correct_abstention=256)
        return Counter(missed_query=32, missed_choice=256, correct_abstention=256)
    if layout in CONFLICT_LAYOUTS and mode == "other_value":
        return Counter(query_without_unique_source=32, unjustified_choice=256, correct_abstention=256)
    return Counter(scope_abstention=32, correct_abstention=512)


def check_counts(counts_by_layout: dict[str, Counter[str]], mode: str) -> Counter[str]:
    totals = Counter()
    for layout, counts in counts_by_layout.items():
        assert counts == expected_counts(layout, mode), (mode, layout, counts)
        totals.update(counts)
    return totals


def audit(fixtures: tuple[Fixture, ...], order: str, *, exact: bool) -> None:
    counts_by_layout = defaultdict(Counter)
    resolved = 0
    for fixture in fixtures:
        case = fixture.case
        store = ScopeStore(store_entries(fixture, order))
        first, second = (applicability(notice.text, case.context) for notice in case.notices)
        strict = first, second

        def read_scope(key: ScopeKey) -> ScopeReply | None:
            source, context = key
            revision = fixture.hit_revisions[source]
            if exact:
                return store.read_revision((source, context, revision))
            entry = store.read_first(key)
            if entry is None or entry.revision != revision:
                return None
            return entry.scope

        scopes = resolve_scope(case.notices, case.context, strict, read_scope)
        expected_key: ScopeKey | RevisionKey = fixture.key
        if exact:
            source, context = fixture.key
            expected_key = source, context, fixture.hit_revisions[source]
        assert store.requests == [expected_key], (order, exact, store.requests, expected_key)
        resolved += scopes != strict
        counts_by_layout[case.layout].update(score(case, scopes))

    if exact:
        mode = "current" if order in ("AC", "CA") else "open"
    else:
        mode = {"A": "open", "C": "current", "D": "other_value"}[order[0]]
    totals = check_counts(counts_by_layout, mode)
    assert resolved == (0 if mode == "open" else 128), (order, exact, resolved)
    arm = "source_context_revision" if exact else "first_then_revision_check"
    print(f"{order} {arm}: lookups={len(fixtures)} resolved={resolved} {dict(totals)}")


def main() -> None:
    fixtures = fixtures_for_audit()
    digest = sha256()
    reference = defaultdict(Counter)
    for fixture in fixtures:
        reference[fixture.case.layout].update(score(fixture.case, fixture.case.gold_scopes))
        for order in ORDERS:
            digest.update(f"{fixture.case!r} {order} {store_entries(fixture, order)!r}\n".encode("utf-8"))
    print(f"cases={len(fixtures)} order_pairs={len(fixtures) // 2} worlds_per_case={len(STATUSES) ** 2}")
    print(f"cases_and_stores_sha256={digest.hexdigest()}")
    print(f"structured: {dict(check_counts(reference, 'current'))}")
    for order in ORDERS:
        for exact in (False, True):
            audit(fixtures, order, exact=exact)


if __name__ == "__main__":
    main()
