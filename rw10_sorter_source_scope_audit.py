"""Audit applicability of conflicting sources before a one-read signal lookup."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
from itertools import product

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, decision_outcome
from rw10_sorter_release_lookup_audit import STATUSES, lookup
from rw10_sorter_release_observation_audit import SignalStatus, choice_from_observation


Scope = tuple[str, str]
SOURCE_IDS = ("F2", "K7")
SCENARIOS = (
    ("area", ("Nord", "Sortieren"), ("Süd", "Sortieren"), ("Bogenpuls", "Feldpuls")),
    ("mode", ("West", "Automatik"), ("West", "Einrichten"), ("Taktimpuls", "Prüfimpuls")),
)
# The final column is the annotated result, in stable source order.
SCOPE_CASES = (
    ("f2_only", (True, False), "F2"),
    ("k7_only", (False, True), "K7"),
    ("conflict", (True, True), None),
    ("outside", (False, False), None),
)
TARGETS_BY_SOURCE: dict[tuple[str, bool], tuple[Plan, Plan]] = {
    ("F2", False): ("A", "B"),
    ("K7", False): ("B", "A"),
    ("F2", True): ("B", "A"),
    ("K7", True): ("A", "B"),
}


@dataclass(frozen=True)
class Source:
    source_id: str
    scope: Scope
    signal: str
    plans: tuple[Plan, Plan]  # Occurred, then excluded.

    def render(self) -> str:
        area, mode = self.scope
        after, before = self.plans
        return (f"Vermerk {self.source_id} gilt im Bereich {area} für Betriebsart {mode}. "
                f"Nach Eintritt von {self.signal} gilt Kennung {after}, davor Kennung {before}.")


@dataclass(frozen=True)
class Case:
    scenario: str
    layout: str
    context: Scope
    sources: tuple[Source, Source]
    expected_source: str | None
    expected_signal: str | None
    expected_choices: dict[str, Plan | None]

    def render(self) -> str:
        area, mode = self.context
        return " ".join((f"Auftrag im Bereich {area}, Betriebsart {mode}.",
                         *(source.render() for source in self.sources)))


def build_cases() -> tuple[Case, ...]:
    cases = []
    for (scenario, context, other, signals), swap_signal, swap_plans in product(
        SCENARIOS, (False, True), (False, True),
    ):
        assigned_signals = signals[::-1] if swap_signal else signals
        plans = PLAN_ORDERS[::-1] if swap_plans else PLAN_ORDERS
        for layout, matching, expected_source in SCOPE_CASES:
            first, second = (
                Source(source_id, context if applies else other, signal, order)
                for source_id, applies, signal, order in zip(
                    SOURCE_IDS, matching, assigned_signals, plans, strict=True,
                )
            )
            expected_signal = None
            expected_choices: dict[str, Plan | None] = dict.fromkeys(STATUSES)
            if expected_source is not None:
                index = 0 if expected_source == "F2" else 1
                expected_signal = signals[1 - index if swap_signal else index]
                expected_choices["occurred"], expected_choices["excluded"] = (
                    TARGETS_BY_SOURCE[expected_source, swap_plans]
                )
            for order in ((first, second), (second, first)):
                cases.append(Case(scenario, layout, context, order, expected_source,
                                  expected_signal, expected_choices))
    return tuple(cases)


def validate(cases: tuple[Case, ...]) -> None:
    assert len(cases) == len({case.render() for case in cases}) == 64
    strata = Counter((case.scenario, case.layout, case.sources[0].source_id) for case in cases)
    assert len(strata) == 16 and set(strata.values()) == {4}
    balanced = Counter((case.scenario, case.layout, case.expected_signal, case.expected_choices["occurred"])
                       for case in cases if case.expected_source is not None)
    assert len(balanced) == 16 and set(balanced.values()) == {2}
    for first, second in zip(cases[::2], cases[1::2], strict=True):
        assert first.sources == second.sources[::-1]
        assert first.expected_source == second.expected_source
        assert first.expected_signal == second.expected_signal
        assert first.expected_choices == second.expected_choices
    for case in cases:
        first, second = case.sources
        assert first.signal != second.signal and first.plans == second.plans[::-1]
        if case.layout == "conflict":
            assert first.scope == second.scope == case.context
        elif case.layout == "outside":
            assert first.scope == second.scope != case.context
        assert first.scope == second.scope or sum(
            left != right for left, right in zip(first.scope, second.scope, strict=True)
        ) == 1
        if case.expected_source is None:
            assert case.expected_signal is None and set(case.expected_choices.values()) == {None}
        else:
            assert set(case.expected_choices.values()) == {"A", "B", None}
            assert tuple(source.source_id for source in case.sources if source.scope == case.context) == (
                case.expected_source,
            )


def query_outcome(case: Case, source: Source | None) -> str:
    if source is None:
        return "scope_abstention" if case.expected_source is None else "missed_query"
    if case.expected_source is None:
        return "query_without_unique_source"
    if (source.source_id, source.signal) == (case.expected_source, case.expected_signal):
        return "correct_query"
    return "foreign_query"


def audit() -> None:
    cases = build_cases()
    validate(cases)
    queries = defaultdict(Counter)
    decisions = defaultdict(Counter)
    by_layout = defaultdict(Counter)
    for case in cases:
        matching = [source for source in case.sources if source.scope == case.context]
        selections = {
            "structured": next((source for source in case.sources
                                if source.source_id == case.expected_source), None),
            "first_hit": case.sources[0],
            "unique_scope": matching[0] if len(matching) == 1 else None,
        }
        signals = tuple(source.signal for source in case.sources)
        for arm, source in selections.items():
            request = query_outcome(case, source)
            queries[arm][request] += 1
            by_layout[case.layout, arm][request] += 1
            if arm == "structured":
                assert request in ("correct_query", "scope_abstention"), case
            for values in product(STATUSES, repeat=2):
                log = dict(zip(signals, values, strict=True))
                target_status = log[case.expected_signal] if case.expected_signal is not None else "missing"
                expected = case.expected_choices[target_status]
                selected = None
                if source is not None:
                    conditions = SignalStatus(source.signal, True), SignalStatus(source.signal, False)
                    selected = choice_from_observation(source.plans, conditions, lookup(log, source.signal))
                if arm == "structured":
                    assert selected == expected, (case, log, selected)
                outcome = decision_outcome(expected, selected)
                if outcome == "correct_choice":
                    outcome = "supported_choice" if request == "correct_query" else "coincidental_choice"
                decisions[arm][outcome] += 1
                if case.expected_signal is not None and target_status in ("unknown", "missing"):
                    decisions[arm][f"{target_status}_abstention"] += selected is None
                by_layout[case.layout, arm][outcome] += 1

    digest = sha256("\n".join(case.render() for case in cases).encode("utf-8"))
    print(f"cases={len(cases)} order_pairs={len(cases) // 2} worlds_per_case=16 trials_per_arm={16 * len(cases)}")
    print(f"sources_sha256={digest.hexdigest()}")
    for arm, counts in queries.items():
        print(f"{arm} queries={dict(counts)} decisions={dict(decisions[arm])}")
    for (layout, arm), counts in by_layout.items():
        print(f"{layout} {arm} {dict(counts)}")


if __name__ == "__main__":
    audit()
