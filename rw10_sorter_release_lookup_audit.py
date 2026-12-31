"""Separate query selection from release decisions in a one-read signal log."""

import argparse
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import product
import random
import re

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, decision_outcome
from rw10_sorter_release_observation_audit import SignalStatus, choice_from_observation


SIGNALS = ("Bogenpuls", "Feldpuls")
SIGNAL_WORD = re.compile(r"\b(?:" + "|".join(map(re.escape, SIGNALS)) + r")\b")
PHRASINGS = (
    ("darf ab dem Zeichen {signal} laufen", "darf bis zum Zeichen {signal} laufen"),
    ("ist gültig, sobald {signal} ausgelöst wurde",
     "ist gültig, solange {signal} noch aussteht"),
)
LAYOUTS = {
    "separate_before": "Wartung erfasst {other}; Diagnose erfasst {other}; {first}; {second}",
    "separate_after": "{first}; {second}; Wartung erfasst {other}; Diagnose erfasst {other}",
    "inline_before": "{first} (Wartung: {other}): {left}; {second} (Diagnose: {other}): {right}",
    "inline_after": "{first}: {left} (Wartung: {other}); {second}: {right} (Diagnose: {other})",
}
STATUSES = ("occurred", "excluded", "unknown", "missing")


@dataclass(frozen=True)
class Case:
    text: str
    layout: str
    plans: tuple[Plan, Plan]
    signal: str
    conditions: tuple[SignalStatus, SignalStatus]
    target_by_status: dict[str, Plan | None]


def build_case(
    phrases: tuple[str, str],
    layout: str,
    signal: str,
    after_first: bool,
    plans: tuple[Plan, Plan],
) -> Case:
    other = next(name for name in SIGNALS if name != signal)
    if not after_first:
        phrases = phrases[::-1]
    left, right = (phrase.format(signal=signal) for phrase in phrases)
    first, second = (f"Kennung {plan}" for plan in plans)
    if layout.startswith("separate"):
        first = f"{first}: {left}"
        second = f"{second}: {right}"
    text = LAYOUTS[layout].format(first=first, second=second, left=left, right=right, other=other)
    conditions = SignalStatus(signal, after_first), SignalStatus(signal, not after_first)
    # Specify the expected selection separately from the runtime release evaluator.
    by_position = (0, 1, None, None) if after_first else (1, 0, None, None)
    targets = {status: plans[position] if position is not None else None
               for status, position in zip(STATUSES, by_position, strict=True)}
    return Case(text + ".", layout, plans, signal, conditions, targets)


def first_mention(text: str) -> str:
    match = SIGNAL_WORD.search(text)
    assert match is not None, text
    return match.group()


def first_release_mention(text: str) -> str:
    section = next(section for section in text.split("; ") if section.startswith("Kennung "))
    return first_mention(section)


def lookup(statuses: dict[str, str], query: str | None) -> SignalStatus | None:
    if query is None or statuses[query] == "missing":
        return None
    occurred = {"occurred": True, "excluded": False, "unknown": None}
    return SignalStatus(query, occurred[statuses[query]])


def validate(cases: tuple[Case, ...]) -> None:
    assert len(cases) == len({case.text for case in cases}) == 64
    assert Counter((case.layout, case.signal) for case in cases) == {
        key: 8 for key in product(LAYOUTS, SIGNALS)
    }
    for status in STATUSES[:2]:
        assert Counter((case.layout, case.target_by_status[status]) for case in cases) == {
            key: 8 for key in product(LAYOUTS, ("A", "B"))
        }
    for case in cases:
        assert Counter(SIGNAL_WORD.findall(case.text)) == dict.fromkeys(SIGNALS, 2)
        assert set(case.target_by_status.values()) == {"A", "B", None}
        assert case.target_by_status["unknown"] is case.target_by_status["missing"] is None


def run(seed: int) -> None:
    cases = tuple(build_case(*args) for args in product(
        PHRASINGS, LAYOUTS, SIGNALS, (False, True), PLAN_ORDERS,
    ))
    validate(cases)
    rng = random.Random(seed)
    assignment = sha256()
    totals = {name: Counter() for name in (
        "structured", "first_mention", "first_release_mention", "first_catalogue", "no_lookup",
    )}
    for notice_id, case in enumerate(cases, start=1):
        queries = {
            "structured": case.signal,
            "first_mention": first_mention(case.text),
            "first_release_mention": first_release_mention(case.text),
            "first_catalogue": SIGNALS[0],
            "no_lookup": None,
        }
        # Select every query before creating that notice's runtime worlds.
        worlds = list(product(STATUSES, repeat=len(SIGNALS)))
        rng.shuffle(worlds)
        for world_id, values in enumerate(worlds, start=1):
            assignment.update(f"{notice_id},{world_id},{','.join(values)}\n".encode("ascii"))
            log = dict(zip(SIGNALS, values, strict=True))
            target_status = log[case.signal]
            expected = case.target_by_status[target_status]
            opposite = set(values) == {"occurred", "excluded"}
            for name, query in queries.items():
                stats = totals[name]
                observation = lookup(log, query)
                selected = choice_from_observation(case.plans, case.conditions, observation)
                if name == "structured":
                    assert selected == expected, (case, log, selected)
                stats["queries"] += query is not None
                stats["correct_query"] += query == case.signal
                stats[f"correct_query_{case.layout}"] += query == case.signal
                stats["foreign_query"] += query is not None and query != case.signal
                stats[decision_outcome(expected, selected)] += 1
                if opposite:
                    stats["opposite_correct_selection"] += selected == expected
                if target_status in ("unknown", "missing"):
                    stats[f"{target_status}_abstain"] += selected is None
                    stats[f"{target_status}_correct_query"] += query == case.signal

    print(f"seed={seed} notices={len(cases)} worlds_per_notice=16 trials={len(cases) * 16}")
    print(f"world_assignment_sha256={assignment.hexdigest()}")
    print("decidable=512 unknown=256 missing=256 opposite=128 trials_per_layout=256")
    for name, stats in totals.items():
        print(f"{name}: {dict(stats)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, required=True)
    run(parser.parse_args().seed)
