"""Audit changes in release decisions after a controlled signal observation."""

from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from itertools import product

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, decision_outcome
from rw10_sorter_release_predicate_rules import RULES
from rw10_sorter_release_scope_audit import Choice
from rw10_sorter_release_time_audit import REGISTER_PATTERNS


PHRASINGS = (
    (
        "ab Auftreten von {signal} freigegeben",
        "nur bis zum Auftreten von {signal} freigegeben",
    ),
    (
        "erst nach Eintritt des Signals {signal} freigegeben",
        "ausschließlich vor Eintritt des Signals {signal} freigegeben",
    ),
)
SIGNALS = ("Taktimpuls", "Prüfimpuls")

# Independently specified targets name the position in the notice.
AFTER_FIRST_TARGETS = {
    "before": None,
    "occurred": 0,
    "excluded": 1,
    "unknown": None,
    "other_occurred": None,
    "other_excluded": None,
}
BEFORE_FIRST_TARGETS = AFTER_FIRST_TARGETS | {"occurred": 1, "excluded": 0}
RESOLVING_VIEWS = ("occurred", "excluded")


@dataclass(frozen=True)
class SignalStatus:
    signal: str
    occurred: bool | None


@dataclass(frozen=True)
class Notice:
    text: str
    plans: tuple[Plan, Plan]
    conditions: tuple[SignalStatus, SignalStatus]
    observations: dict[str, SignalStatus | None]
    expected: dict[str, Choice]


def build_notice(
    phrases: tuple[str, str],
    signal: str,
    after_first: bool,
    plans: tuple[Plan, Plan],
    registered: tuple[bool, bool],
) -> Notice:
    other_signal = next(name for name in SIGNALS if name != signal)
    if not after_first:
        phrases = phrases[::-1]
    sections = []
    for phrase, plan, entry in zip(phrases, plans, registered, strict=True):
        register = "steht im Betriebsregister" if entry else "steht nicht im Betriebsregister"
        sections.append(f"Kennung {plan} ist {phrase.format(signal=signal)} und {register}")

    observations = {
        "before": None,
        "occurred": SignalStatus(signal, True),
        "excluded": SignalStatus(signal, False),
        "unknown": SignalStatus(signal, None),
        "other_occurred": SignalStatus(other_signal, True),
        "other_excluded": SignalStatus(other_signal, False),
    }
    positions = AFTER_FIRST_TARGETS if after_first else BEFORE_FIRST_TARGETS
    expected = {view: plans[position] if position is not None else None
                for view, position in positions.items()}
    conditions = SignalStatus(signal, after_first), SignalStatus(signal, not after_first)
    return Notice("; ".join(sections) + ".", plans, conditions, observations, expected)


def temporal_choice(notice: Notice, view: str, *, match_signal: bool = True) -> Choice:
    return choice_from_observation(
        notice.plans, notice.conditions, notice.observations[view], match_signal=match_signal,
    )


def choice_from_observation(
    plans: tuple[Plan, Plan],
    conditions: tuple[SignalStatus, SignalStatus],
    observation: SignalStatus | None,
    *,
    match_signal: bool = True,
) -> Choice:
    if observation is None or observation.occurred is None:
        return None

    current = [
        condition.occurred == observation.occurred
        if not match_signal or condition.signal == observation.signal else None
        for condition in conditions
    ]
    if None not in current and current.count(True) == 1:
        return plans[current.index(True)]
    return None


def validate(notices: tuple[Notice, ...]) -> None:
    assert len(notices) == len({notice.text for notice in notices}) == 64
    assert Counter(
        tuple("steht nicht" not in section for section in notice.text.split("; "))
        for notice in notices
    ) == dict.fromkeys(REGISTER_PATTERNS, 16)
    for view in AFTER_FIRST_TARGETS:
        expected = {"A": 32, "B": 32} if view in RESOLVING_VIEWS else {None: 64}
        assert Counter(notice.expected[view] for notice in notices) == expected, view
    for notice in notices:
        assert tuple(notice.observations) == tuple(notice.expected), notice
        assert {notice.expected[view] for view in RESOLVING_VIEWS} == {"A", "B"}, notice
        for view, expected in notice.expected.items():
            assert temporal_choice(notice, view) == expected, (notice, view)
    print("validated distinct_notices=64 views_per_notice=6 decisions=384")


def report(
    name: str, notices: tuple[Notice, ...], predict: Callable[[Notice, str], Choice],
) -> None:
    outcomes = {view: Counter() for view in AFTER_FIRST_TARGETS}
    complete = both_resolved = 0
    from_open = Counter()
    for notice in notices:
        selected = {view: predict(notice, view) for view in notice.expected}
        for view, expected in notice.expected.items():
            outcomes[view][decision_outcome(expected, selected[view])] += 1
        complete += selected == notice.expected
        both_resolved += all(selected[view] == notice.expected[view] for view in RESOLVING_VIEWS)
        if selected["before"] is None:
            for view in RESOLVING_VIEWS:
                from_open[view] += selected[view] == notice.expected[view]

    print(name)
    totals = Counter()
    for view, counts in outcomes.items():
        totals.update(counts)
        print(f"  {view} {dict(counts)}")
    print(f"  total {dict(totals)}")
    print(f"  from_open_to_correct={dict(from_open)}/{len(notices)} per view")
    print(f"  both_resolved={both_resolved}/{len(notices)} complete={complete}/{len(notices)}")


def main() -> None:
    notices = tuple(
        build_notice(*configuration)
        for configuration in product(
            PHRASINGS, SIGNALS, (False, True), PLAN_ORDERS, REGISTER_PATTERNS,
        )
    )
    validate(notices)
    report("structured", notices, temporal_choice)
    report("ignore_signal", notices, lambda notice, view: temporal_choice(notice, view, match_signal=False))
    for name, predict in RULES.items():
        report(name, notices, lambda notice, view: predict(notice.text))


if __name__ == "__main__":
    main()
