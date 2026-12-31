"""Measure signal retrieval when maintenance and release share temporal cues."""

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import product
import re

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, decision_outcome
from rw10_sorter_release_lookup_audit import STATUSES, lookup
from rw10_sorter_release_observation_audit import SignalStatus, choice_from_observation


SIGNALS = ("Spurlicht", "Torlicht")
SIGNAL_NAMES = "|".join(map(re.escape, SIGNALS))
SIGNAL_WORD = re.compile(rf"\b({SIGNAL_NAMES})\b")
TIME_SIGNAL = re.compile(rf"\b(?:vor|nach) dem Signal ({SIGNAL_NAMES})\b")
PARENTHESES = re.compile(r"\([^()]*\)")
LAYOUTS = ("parentheses", "sentences", "coordination")


@dataclass(frozen=True)
class Notice:
    text: str
    layout: str
    orders: tuple[bool, bool]
    plans: tuple[Plan, Plan]
    conditions: tuple[SignalStatus, SignalStatus]
    targets: dict[str, Plan | None]


def build_notice(
    layout: str, orders: tuple[bool, bool], after_first: bool,
    plans: tuple[Plan, Plan], signal: str, other: str,
) -> Notice:
    sections = []
    for plan, after, maintenance_first in zip(plans, (after_first, not after_first), orders, strict=True):
        time = "nach" if after else "vor"
        release = f"Der Betrieb ist {time} dem Signal {signal} freigegeben"
        maintenance = f"Das Prüfgerät muss {time} dem Signal {other} laufen"
        if layout == "parentheses":
            maintenance = f"({maintenance})"
        first, second = (maintenance, release) if maintenance_first else (release, maintenance)
        if layout == "coordination":
            body = f"{first}, und {second[0].lower()}{second[1:]}"
        else:
            separator = " " if layout == "parentheses" else ". "
            body = separator.join((first, second))
        sections.append(f"Kennung {plan}: {body}.")

    occurred, excluded = plans if after_first else plans[::-1]
    targets = {"occurred": occurred, "excluded": excluded, "unknown": None, "missing": None}
    conditions = SignalStatus(signal, after_first), SignalStatus(signal, not after_first)
    return Notice("; ".join(sections), layout, orders, plans, conditions, targets)


def query_arms(notice: Notice) -> dict[str, str | None]:
    first_section = notice.text.split("; ", 1)[0]
    first_mention = SIGNAL_WORD.search(first_section)
    unbracketed = PARENTHESES.sub(" ", first_section)
    first_temporal = TIME_SIGNAL.search(unbracketed)
    candidates = {
        signal
        for sentence in unbracketed.split(".")
        if re.search(r"\bfreigegeben\b", sentence)
        for signal in TIME_SIGNAL.findall(sentence)
    }
    return {
        "structured": notice.conditions[0].signal,
        "first_mention": first_mention[0] if first_mention else None,
        "first_unbracketed_temporal": first_temporal[1] if first_temporal else None,
        "release_sentence": next(iter(candidates)) if len(candidates) == 1 else None,
    }


def validate(pairs: tuple[tuple[Notice, Notice], ...]) -> None:
    notices = [notice for pair in pairs for notice in pair]
    assert len(notices) == len({notice.text for notice in notices}) == 96
    assert Counter((notice.layout, notice.orders, notice.conditions[0].signal) for notice in notices) == {
        key: 4 for key in product(LAYOUTS, product((False, True), repeat=2), SIGNALS)
    }
    for left, right in pairs:
        swapped = SIGNAL_WORD.sub(lambda match: SIGNALS[1 - SIGNALS.index(match[0])], left.text)
        assert swapped == right.text and left.targets == right.targets
    for notice in notices:
        for section in notice.text.split("; "):
            assert Counter(TIME_SIGNAL.findall(section)) == dict.fromkeys(SIGNALS, 1)
            assert ("vor dem Signal" in section) != ("nach dem Signal" in section)
    for status in STATUSES[:2]:
        assert Counter((notice.layout, notice.targets[status]) for notice in notices) == {
            key: 16 for key in product(LAYOUTS, ("A", "B"))
        }


def audit() -> None:
    pairs = tuple(
        (build_notice(*configuration, *SIGNALS), build_notice(*configuration, *SIGNALS[::-1]))
        for configuration in product(LAYOUTS, product((False, True), repeat=2), (False, True), PLAN_ORDERS)
    )
    validate(pairs)
    cases = [(notice, query_arms(notice)) for pair in pairs for notice in pair]
    arm_names = tuple(cases[0][1])
    pair_hits = Counter()
    totals = {arm: Counter() for arm in arm_names}
    groups = {arm: Counter() for arm in arm_names}
    for (left, left_queries), (right, right_queries) in zip(cases[::2], cases[1::2], strict=True):
        for arm in arm_names:
            pair_hits[arm] += (left_queries[arm] == left.conditions[0].signal
                               and right_queries[arm] == right.conditions[0].signal)

    for notice, queries in cases:
        signal = notice.conditions[0].signal
        order = "maintenance_first" if notice.orders[0] else "release_first"
        for values in product(STATUSES, repeat=2):
            log = dict(zip(SIGNALS, values, strict=True))
            expected = notice.targets[log[signal]]
            for arm, query in queries.items():
                selected = choice_from_observation(notice.plans, notice.conditions, lookup(log, query))
                if arm == "structured":
                    assert selected == expected, (notice, log, selected)
                if query is None:
                    query_outcome = "no_query"
                elif query == signal:
                    query_outcome = "correct_query"
                else:
                    query_outcome = "foreign_query"
                totals[arm][query_outcome] += 1
                totals[arm][decision_outcome(expected, selected)] += 1
                groups[arm][notice.layout, order, query_outcome] += 1
                if set(values) == {"occurred", "excluded"}:
                    totals[arm]["opposite_correct_selection"] += selected == expected
                if log[signal] in ("unknown", "missing"):
                    totals[arm][f"{log[signal]}_abstain"] += selected is None
                    totals[arm][f"{log[signal]}_correct_query"] += query == signal

    digest = sha256("\n".join(notice.text for notice, _ in cases).encode("utf-8"))
    print(f"notices={len(cases)} role_swap_pairs={len(pairs)} worlds_per_notice=16 trials={len(cases) * 16}")
    print(f"notices_sha256={digest.hexdigest()}")
    print("decidable=768 unknown=384 missing=384 opposite=192 trials_per_layout_and_first_order=256")
    for arm in arm_names:
        print(f"{arm}: role_swap_pairs={pair_hits[arm]} {dict(totals[arm])}")
        for layout, order in product(LAYOUTS, ("maintenance_first", "release_first")):
            counts = {outcome: groups[arm][layout, order, outcome]
                      for outcome in ("correct_query", "foreign_query", "no_query")}
            print(f"  {layout} {order}: {counts}")


if __name__ == "__main__":
    audit()
