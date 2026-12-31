"""Measure source selection and evidence use with scope stated in prose."""

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
from itertools import product

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, decision_outcome
from rw10_sorter_release_lookup_audit import STATUSES, lookup
from rw10_sorter_release_observation_audit import SignalStatus, choice_from_observation
from rw10_sorter_source_scope_audit import SCENARIOS, SOURCE_IDS, TARGETS_BY_SOURCE, Scope
from rw10_sorter_source_scope_text_rules import Applicability, applicability


@dataclass(frozen=True)
class Family:
    name: str
    restriction: str
    exception: str
    missing: str


DEVELOPMENT = Family(
    "development", "Dieser Vermerk gilt ausschließlich im Bereich {area} für die Betriebsart {mode}.",
    "Ausgenommen ist der Bereich {area} in der Betriebsart {mode}.",
    "Dieser Vermerk wurde im Handbuch abgelegt.",
)
DEVELOPMENT_SCENARIOS = (
    ("area", ("Halle", "Pufferung"), ("Vorfeld", "Pufferung"), ("Lichttakt", "Randpuls")),
    ("mode", ("Rampe", "Normalbetrieb"), ("Rampe", "Probebetrieb"), ("Startpuls", "Testtakt")),
)
TRANSFER = Family(
    "shared_markers", "Ausschließlich für die Betriebsart {mode} im Bereich {area} ist die Anweisung verbindlich.",
    "Ausgenommen bleibt die Betriebsart {mode} im Bereich {area}.",
    "Ein Abdruck liegt im Ordner der Schichtleitung.",
)
PARAPHRASE = Family(
    "new_exception", TRANSFER.restriction,
    "Beim Betrieb im Bereich {area} in der Betriebsart {mode} entfällt diese Vorschrift.",
    TRANSFER.missing,
)

# Each row annotates applicability and the one justified source role, if any.
LAYOUTS = (
    ("restricted_only", ("here", "elsewhere"), ("applies", "excluded"), 0),
    ("exception_allows", ("except_elsewhere", "elsewhere"), ("applies", "excluded"), 0),
    ("exception_blocks", ("here", "except_here"), ("applies", "excluded"), 0),
    ("exception_conflict", ("here", "except_elsewhere"), ("applies", "applies"), None),
    ("missing_rival", ("here", "missing"), ("applies", "unknown"), None),
    ("missing_candidate", ("missing", "elsewhere"), ("unknown", "excluded"), None),
    ("outside", ("elsewhere", "except_here"), ("excluded", "excluded"), None),
)
QUERY_OUTCOMES = ("correct_query", "foreign_query", "missed_query", "query_without_unique_source", "scope_abstention")
Scenario = tuple[str, Scope, Scope, tuple[str, str]]


@dataclass(frozen=True)
class Notice:
    source_id: str
    text: str
    signal: str
    plans: tuple[Plan, Plan]


@dataclass(frozen=True)
class Case:
    scenario: str
    layout: str
    context: Scope
    notices: tuple[Notice, Notice]
    gold_scopes: tuple[Applicability, Applicability]
    gold_source: str | None
    gold_signal: str | None
    gold_choices: dict[str, Plan | None]

    def render(self) -> str:
        return " ".join((str(self.context), *(str(notice) for notice in self.notices)))


def build_cases(family: Family, scenarios: tuple[Scenario, ...]) -> tuple[Case, ...]:
    cases = []
    for (scenario, context, other, signals), swap_roles, swap_signals, swap_plans in product(
        scenarios, (False, True), (False, True), (False, True),
    ):
        here = family.restriction.format(area=context[0], mode=context[1])
        elsewhere = family.restriction.format(area=other[0], mode=other[1])
        except_here = family.exception.format(area=context[0], mode=context[1])
        except_elsewhere = family.exception.format(area=other[0], mode=other[1])
        texts = {"here": here, "elsewhere": elsewhere, "missing": family.missing,
                 "except_here": f"{here} {except_here}", "except_elsewhere": f"{here} {except_elsewhere}"}
        assigned_signals = signals[::-1] if swap_signals else signals
        plans = PLAN_ORDERS[::-1] if swap_plans else PLAN_ORDERS
        for layout, roles, scopes, target in LAYOUTS:
            assigned_roles = roles[::-1] if swap_roles else roles
            assigned_scopes = scopes[::-1] if swap_roles else scopes
            notices = tuple(Notice(source_id, texts[role], signal, order) for source_id, role, signal, order in zip(
                SOURCE_IDS, assigned_roles, assigned_signals, plans, strict=True,
            ))
            gold_source = gold_signal = None
            gold_choices = dict.fromkeys(STATUSES)
            if target is not None:
                target_index = 1 - target if swap_roles else target
                gold_source = SOURCE_IDS[target_index]
                gold_signal = assigned_signals[target_index]
                gold_choices["occurred"], gold_choices["excluded"] = TARGETS_BY_SOURCE[gold_source, swap_plans]
            cases.append(Case(scenario, layout, context, notices, assigned_scopes,
                              gold_source, gold_signal, gold_choices))
            cases.append(Case(scenario, layout, context, notices[::-1], assigned_scopes[::-1],
                              gold_source, gold_signal, gold_choices))
    return tuple(cases)


def select_source(
    notices: tuple[Notice, Notice], scopes: tuple[Applicability, Applicability], *, allow_unknown: bool = False,
) -> Notice | None:
    if scopes.count("applies") != 1 or (not allow_unknown and "unknown" in scopes):
        return None
    return notices[scopes.index("applies")]


def validate(cases: tuple[Case, ...]) -> None:
    assert len(cases) == len({case.render() for case in cases}) == 224
    strata = Counter((case.scenario, case.layout, case.notices[0].source_id) for case in cases)
    assert len(strata) == 28 and set(strata.values()) == {8}
    choices = Counter((case.scenario, case.layout, case.gold_source, case.gold_signal,
                       case.gold_choices["occurred"]) for case in cases if case.gold_source is not None)
    assert len(choices) == 48 and set(choices.values()) == {2}
    for first, second in zip(cases[::2], cases[1::2], strict=True):
        assert first.notices == second.notices[::-1] and first.gold_scopes == second.gold_scopes[::-1]
        assert first.gold_source == second.gold_source and first.gold_choices == second.gold_choices
        assert first.gold_signal == second.gold_signal
    for case in cases:
        first, second = case.notices
        assert first.signal != second.signal and first.plans == second.plans[::-1]


def validate_paraphrase(original: tuple[Case, ...], paraphrased: tuple[Case, ...]) -> None:
    edits = Counter()
    for left, right in zip(original, paraphrased, strict=True):
        assert (left.context, left.layout, left.gold_scopes, left.gold_source, left.gold_signal, left.gold_choices) == (
            right.context, right.layout, right.gold_scopes, right.gold_source, right.gold_signal, right.gold_choices,
        )
        for first, second in zip(left.notices, right.notices, strict=True):
            assert (first.source_id, first.signal, first.plans) == (second.source_id, second.signal, second.plans)
            if first.text != second.text:
                prefix, marker, exception = first.text.partition(". Ausgenommen ")
                assert marker and exception and second.text.startswith(f"{prefix}. Beim Betrieb ")
                edits[left.layout] += 1
    assert edits == dict.fromkeys(("exception_allows", "exception_blocks", "exception_conflict", "outside"), 32)


def query_outcome(case: Case, source: Notice | None) -> str:
    if source is None:
        return "scope_abstention" if case.gold_source is None else "missed_query"
    if case.gold_source is None:
        return "query_without_unique_source"
    if (source.source_id, source.signal) == (case.gold_source, case.gold_signal):
        return "correct_query"
    return "foreign_query"


def audit(family: Family, cases: tuple[Case, ...]) -> None:
    validate(cases)
    queries = defaultdict(Counter)
    decisions = defaultdict(Counter)
    by_layout = defaultdict(Counter)
    extraction = defaultdict(Counter)
    for case in cases:
        strict = tuple(applicability(notice.text, case.context) for notice in case.notices)
        skip = tuple(applicability(notice.text, case.context, skip_unknown=True) for notice in case.notices)
        for arm, scopes in (("strict", strict), ("skip_sentences", skip)):
            extraction[arm].update(zip(case.gold_scopes, scopes, strict=True))
        scopes_by_arm = {"structured": case.gold_scopes, "strict": strict, "ignore_unknown_source": strict,
                         "skip_sentences": skip}
        signals = tuple(notice.signal for notice in case.notices)
        for arm, scopes in scopes_by_arm.items():
            source = select_source(case.notices, scopes, allow_unknown=arm == "ignore_unknown_source")
            request = query_outcome(case, source)
            queries[arm][request] += 1
            by_layout[case.layout, arm][request] += 1
            if arm == "structured":
                assert request in ("correct_query", "scope_abstention"), case
            for values in product(STATUSES, repeat=2):
                log = dict(zip(signals, values, strict=True))
                target_status = log[case.gold_signal] if case.gold_signal is not None else "missing"
                expected = case.gold_choices[target_status]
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

    assert queries["structured"] == {"correct_query": 96, "scope_abstention": 128}
    assert decisions["structured"] == {"supported_choice": 768, "correct_abstention": 2816}
    digest = sha256("\n".join(case.render() for case in cases).encode("utf-8"))
    print(f"{family.name}: cases={len(cases)} order_pairs={len(cases) // 2} worlds_per_case=16")
    print(f"sources_sha256={digest.hexdigest()}")
    for arm, counts in extraction.items():
        print(f"{arm} scopes (gold, predicted)={dict(counts)}")
    for arm, counts in queries.items():
        print(f"{arm} queries={dict(counts)} decisions={dict(decisions[arm])}")
    print("Queries by layout (correct, foreign, missed, without unique source, abstained):")
    for layout, *_ in LAYOUTS:
        for arm in queries:
            print(layout, arm, "/".join(str(by_layout[layout, arm][outcome]) for outcome in QUERY_OUTCOMES))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("split", choices=("development", "test"))
    if parser.parse_args().split == "development":
        audit(DEVELOPMENT, build_cases(DEVELOPMENT, DEVELOPMENT_SCENARIOS))
    else:
        original = build_cases(TRANSFER, SCENARIOS)
        paraphrased = build_cases(PARAPHRASE, SCENARIOS)
        validate_paraphrase(original, paraphrased)
        audit(TRANSFER, original)
        audit(PARAPHRASE, paraphrased)


if __name__ == "__main__":
    main()
