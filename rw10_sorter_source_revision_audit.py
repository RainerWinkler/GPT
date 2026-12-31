"""Compare scope lookups with and without a revision check against the search hits."""

from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from hashlib import sha256

from rw10_sorter_release_lookup_audit import STATUSES
from rw10_sorter_source_scope_audit import SCENARIOS
from rw10_sorter_source_scope_lookup_audit import (
    ScopeKey,
    ScopePair,
    ScopeReply,
    build_fixture as build_scope_fixture,
    count_decisions,
    resolve_scope,
)
from rw10_sorter_source_scope_text_audit import (
    PARAPHRASE,
    Case,
    build_cases,
    query_outcome,
    select_source,
    validate,
)
from rw10_sorter_source_scope_text_rules import applicability


CONDITIONS = ("current", "stale", "unversioned", "missing")
ARCHIVE_LAYOUT = {
    "exception_allows": "outside",
    "outside": "exception_allows",
    "exception_blocks": "exception_conflict",
    "exception_conflict": "exception_blocks",
    "missing_rival": "missing_rival",
    "missing_candidate": "missing_candidate",
}
# The catalog supplies the archived and current revision for each source.
SOURCE_REVISIONS = {"F2": (1, 2), "K7": (3, 4)}


@dataclass(frozen=True)
class VersionedReply:
    scope: ScopeReply
    revision: int | None


@dataclass(frozen=True)
class Fixture:
    case: Case
    key: ScopeKey
    hit_revisions: dict[str, int]
    replies: dict[str, VersionedReply | None]


def build_fixture(case: Case, archived: Case) -> Fixture:
    hit_revisions = {notice.source_id: SOURCE_REVISIONS[notice.source_id][1] for notice in case.notices}
    current_scope = build_scope_fixture(case).replies["matching"]
    archived_scope = build_scope_fixture(archived).replies["matching"]
    assert current_scope is not None and archived_scope is not None
    assert current_scope.key == archived_scope.key
    assert case.scenario == archived.scenario
    assert tuple(replace(notice, text="") for notice in case.notices) == tuple(
        replace(notice, text="") for notice in archived.notices
    )
    source_id, _ = current_scope.key
    for current_notice, archived_notice in zip(case.notices, archived.notices, strict=True):
        if current_notice.source_id != source_id:
            assert current_notice == archived_notice
        if case.layout != archived.layout and current_notice.source_id == source_id:
            assert current_notice.text != archived_notice.text
    if case.layout == archived.layout:
        assert current_scope.value == archived_scope.value == "unknown"
    else:
        assert {current_scope.value, archived_scope.value} == {"applies", "excluded"}
    previous_revision, active_revision = SOURCE_REVISIONS[source_id]
    return Fixture(case, current_scope.key, hit_revisions, {
        "current": VersionedReply(current_scope, active_revision),
        "stale": VersionedReply(archived_scope, previous_revision),
        "unversioned": VersionedReply(current_scope, None),
        "missing": None,
    })


def fixtures_for_audit() -> tuple[Fixture, ...]:
    cases = build_cases(PARAPHRASE, SCENARIOS)
    validate(cases)
    layouts = defaultdict(dict)
    for case in cases:
        if case.layout not in ARCHIVE_LAYOUT:
            continue
        key = build_scope_fixture(case).expected_key
        assert key is not None
        subject, _ = key
        # Compare the same search hits, ignoring only the revised notice text.
        hits = tuple(replace(notice, text="") if notice.source_id == subject else notice for notice in case.notices)
        signature = case.scenario, key, hits
        assert signature not in layouts[case.layout]
        layouts[case.layout][signature] = case
    for layout, archive_layout in ARCHIVE_LAYOUT.items():
        assert layouts[layout].keys() == layouts[archive_layout].keys()
    fixtures = tuple(
        build_fixture(case, layouts[archive_layout][signature])
        for layout, archive_layout in ARCHIVE_LAYOUT.items()
        for signature, case in layouts[layout].items()
    )
    assert Counter(fixture.case.layout for fixture in fixtures) == dict.fromkeys(ARCHIVE_LAYOUT, 32)
    for first, second in zip(fixtures[::2], fixtures[1::2], strict=True):
        assert first.case.notices == second.case.notices[::-1]
        assert replace(first, case=second.case) == second
    return fixtures


def resolve_versioned(
    fixture: Fixture, strict: ScopePair, reply: VersionedReply | None, *, check_revision: bool,
) -> ScopePair:
    requests: list[ScopeKey] = []

    def read_scope(key: ScopeKey) -> ScopeReply | None:
        requests.append(key)
        if reply is None:
            return None
        if check_revision and (reply.revision is None or fixture.hit_revisions.get(key[0]) != reply.revision):
            return None
        return reply.scope

    scopes = resolve_scope(fixture.case.notices, fixture.case.context, strict, read_scope)
    assert requests == [fixture.key], (fixture.case, requests)
    return scopes


def score(case: Case, scopes: ScopePair) -> Counter[str]:
    source = select_source(case.notices, scopes)
    request = query_outcome(case, source)
    counts = Counter({request: 1})
    count_decisions(case, source, request, counts)
    return counts


def audit(fixtures: tuple[Fixture, ...], condition: str, *, check_revision: bool) -> None:
    totals = Counter()
    layouts = defaultdict(Counter)
    resolved = 0
    for fixture in fixtures:
        case = fixture.case
        first, second = (applicability(notice.text, case.context) for notice in case.notices)
        strict = first, second
        scopes = resolve_versioned(fixture, strict, fixture.replies[condition], check_revision=check_revision)
        resolved += scopes != strict
        counts = score(case, scopes)
        totals.update(counts)
        layouts[case.layout].update(counts)

    arm = "revision_check" if check_revision else "source_and_context"
    print(f"{condition} {arm}: lookups={len(fixtures)} resolved={resolved} {dict(totals)}")
    for layout, counts in layouts.items():
        print(f"  {layout}: {dict(counts)}")


def main() -> None:
    fixtures = fixtures_for_audit()
    digest = sha256("\n".join(map(repr, fixtures)).encode("utf-8"))
    print(f"cases={len(fixtures)} order_pairs={len(fixtures) // 2} worlds_per_case={len(STATUSES) ** 2}")
    print(f"fixtures_sha256={digest.hexdigest()}")
    reference = Counter()
    for fixture in fixtures:
        reference.update(score(fixture.case, fixture.case.gold_scopes))
    assert reference == Counter(correct_query=64, scope_abstention=128, supported_choice=512,
                                correct_abstention=2560), reference
    print(f"structured: {dict(reference)}")
    for condition in CONDITIONS:
        audit(fixtures, condition, check_revision=False)
        audit(fixtures, condition, check_revision=True)


if __name__ == "__main__":
    main()
