"""Audit one targeted source-scope lookup before consulting the signal log."""

from collections import Counter, defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field
from hashlib import sha256
from itertools import product

from rw10_sorter_release_audit import decision_outcome
from rw10_sorter_release_lookup_audit import STATUSES, lookup
from rw10_sorter_release_observation_audit import SignalStatus, choice_from_observation
from rw10_sorter_source_scope_audit import SCENARIOS, Scope
from rw10_sorter_source_scope_text_audit import (
    PARAPHRASE,
    TRANSFER,
    Case,
    Notice,
    build_cases,
    query_outcome,
    select_source,
    validate,
    validate_paraphrase,
)
from rw10_sorter_source_scope_text_rules import Applicability, applicability


ScopeKey = tuple[str, Scope]
ScopePair = tuple[Applicability, Applicability]
CONDITIONS = ("matching", "missing", "foreign_source", "foreign_context")
RECOVERED_LAYOUTS = ("exception_allows", "exception_blocks")

# Annotate the reply for the changed or absent notice independently of the extractor.
OPEN_SCOPE: dict[str, Applicability | None] = {
    "restricted_only": None,
    "exception_allows": "applies",
    "exception_blocks": "excluded",
    "exception_conflict": "applies",
    "missing_rival": "unknown",
    "missing_candidate": "unknown",
    "outside": "excluded",
}
OTHER_CONTEXT = {scenario: other for scenario, _, other, _ in SCENARIOS}


@dataclass(frozen=True)
class ScopeReply:
    key: ScopeKey
    value: Applicability


@dataclass(frozen=True)
class Fixture:
    expected_key: ScopeKey | None
    replies: dict[str, ScopeReply | None]


@dataclass
class MockScopeStore:
    reply: ScopeReply | None
    requests: list[ScopeKey] = field(default_factory=list)

    def read(self, key: ScopeKey) -> ScopeReply | None:
        self.requests.append(key)
        return self.reply


def resolve_scope(
    notices: tuple[Notice, Notice], context: Scope, scopes: ScopePair,
    read_scope: Callable[[ScopeKey], ScopeReply | None],
) -> ScopePair:
    if scopes.count("unknown") != 1:
        return scopes
    index = scopes.index("unknown")
    key = notices[index].source_id, context
    reply = read_scope(key)
    if reply is None or reply.key != key:
        return scopes
    if index == 0:
        return reply.value, scopes[1]
    return scopes[0], reply.value


def build_fixture(case: Case) -> Fixture:
    gold_scope = OPEN_SCOPE[case.layout]
    if gold_scope is None:
        return Fixture(None, dict.fromkeys(CONDITIONS))

    subject = next(notice for notice in case.notices if (
        " entfällt diese Vorschrift." in notice.text or notice.text == PARAPHRASE.missing
    ))
    index = case.notices.index(subject)
    rival = case.notices[1 - index]
    assert case.gold_scopes[index] == gold_scope
    assert (gold_scope == "unknown") == (subject.text == PARAPHRASE.missing)
    key = subject.source_id, case.context
    other_scope = "unknown" if gold_scope == "unknown" else "excluded"
    return Fixture(key, {
        "matching": ScopeReply(key, gold_scope),
        "missing": None,
        "foreign_source": ScopeReply((rival.source_id, case.context), case.gold_scopes[1 - index]),
        "foreign_context": ScopeReply((subject.source_id, OTHER_CONTEXT[case.scenario]), other_scope),
    })


def count_decisions(case: Case, source: Notice | None, request: str, counts: Counter[str]) -> None:
    signals = tuple(notice.signal for notice in case.notices)
    for values in product(STATUSES, repeat=2):
        log = dict(zip(signals, values, strict=True))
        target_status = log[case.gold_signal] if case.gold_signal is not None else "missing"
        expected = case.gold_choices[target_status]
        selected = None
        if source is not None:
            conditions = SignalStatus(source.signal, True), SignalStatus(source.signal, False)
            selected = choice_from_observation(source.plans, conditions, lookup(log, source.signal))
        outcome = decision_outcome(expected, selected)
        if outcome == "correct_choice":
            outcome = "supported_choice" if request == "correct_query" else "coincidental_choice"
        counts[outcome] += 1


def audit(cases: tuple[Case, ...], fixtures: tuple[Fixture, ...], condition: str) -> None:
    totals = defaultdict(Counter)
    layouts = defaultdict(Counter)
    metadata = Counter()
    for case, fixture in zip(cases, fixtures, strict=True):
        first, second = (applicability(notice.text, case.context) for notice in case.notices)
        strict = first, second
        store = MockScopeStore(fixture.replies[condition])
        adaptive = resolve_scope(case.notices, case.context, strict, store.read)
        expected_requests = [] if fixture.expected_key is None else [fixture.expected_key]
        assert store.requests == expected_requests, (case, store.requests)
        assert adaptive == (case.gold_scopes if condition == "matching" else strict), (case, condition, adaptive)
        metadata["unnecessary_lookup"] += sum(key != fixture.expected_key for key in store.requests)
        if store.requests:
            metadata["required_lookup"] += 1
            metadata["resolved" if adaptive != strict else "unresolved"] += 1
        else:
            metadata["no_lookup"] += 1
        scopes_by_arm = {"structured": case.gold_scopes, "strict": strict, "adaptive": adaptive}
        for arm, scopes in scopes_by_arm.items():
            source = select_source(case.notices, scopes)
            request = query_outcome(case, source)
            counts = Counter({request: 1})
            count_decisions(case, source, request, counts)
            totals[arm].update(counts)
            layouts[case.layout, arm].update(counts)

    reference = Counter(correct_query=96, scope_abstention=128, supported_choice=768, correct_abstention=2816)
    baseline = Counter(correct_query=32, missed_query=64, scope_abstention=128,
                       supported_choice=256, missed_choice=512, correct_abstention=2816)
    assert totals["structured"] == reference, (condition, totals["structured"])
    assert totals["strict"] == baseline, (condition, totals["strict"])
    assert totals["adaptive"] == (reference if condition == "matching" else baseline), (condition, totals["adaptive"])
    assert metadata == Counter(required_lookup=192, no_lookup=32,
                               resolved=128 if condition == "matching" else 0,
                               unresolved=64 if condition == "matching" else 192), (condition, metadata)
    for layout in OPEN_SCOPE:
        adaptive_counts = layouts[layout, "adaptive"]
        strict_counts = layouts[layout, "strict"]
        if condition == "matching" and layout in RECOVERED_LAYOUTS:
            assert adaptive_counts["correct_query"] - strict_counts["correct_query"] == 32, layout
            assert adaptive_counts["supported_choice"] - strict_counts["supported_choice"] == 256, layout
        else:
            assert adaptive_counts == strict_counts, (condition, layout, adaptive_counts)
    print(f"{condition}: metadata={dict(metadata)}")
    for arm, counts in totals.items():
        print(f"{arm}: {dict(counts)}")
    for layout in OPEN_SCOPE:
        print(f"{layout}: {dict(layouts[layout, 'adaptive'])}")


def main() -> None:
    cases = build_cases(PARAPHRASE, SCENARIOS)
    validate(cases)
    validate_paraphrase(build_cases(TRANSFER, SCENARIOS), cases)
    fixtures = tuple(map(build_fixture, cases))
    assert fixtures[::2] == fixtures[1::2]
    assert Counter(case.layout for case, fixture in zip(cases, fixtures, strict=True) if fixture.expected_key) == {
        layout: 32 for layout, scope in OPEN_SCOPE.items() if scope is not None
    }
    digest = sha256()
    for case, fixture in zip(cases, fixtures, strict=True):
        digest.update(f"{case.render()} {fixture!r}\n".encode("utf-8"))
    print(f"cases={len(cases)} worlds_per_case={len(STATUSES) ** 2} cases_and_replies_sha256={digest.hexdigest()}")
    for condition in CONDITIONS:
        audit(cases, fixtures, condition)


if __name__ == "__main__":
    main()
