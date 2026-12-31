"""Compare one-query signal retrieval across clause and list boundaries."""

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import product
import re
from typing import Iterable

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, decision_outcome
from rw10_sorter_release_lookup_audit import STATUSES, lookup
from rw10_sorter_release_observation_audit import SignalStatus, choice_from_observation


SIGNALS = ("Rampenlicht", "Schleusenlicht")
SIGNAL_NAMES = "|".join(map(re.escape, SIGNALS))
SIGNAL_WORD = re.compile(rf"\b(?:{SIGNAL_NAMES})\b")
TIME_SIGNAL = re.compile(rf"\b(?:vor|nach) dem Signal ({SIGNAL_NAMES})\b")
RELEASE = re.compile(r"\bfreigegeben\b")
BOUNDARIES = {"comma_and": ", und ", "and": " und ", "comma": ", "}
LISTS = {
    "single": "Einlauf",
    "comma": "Einlauf, Durchlauf, Auslauf",
    "and": "Einlauf und Auslauf",
    "comma_and": "Einlauf, Durchlauf und Auslauf",
}
SEPARATOR = r",\s*(?:und\s+)?|\s+und\s+"
SPLIT_ANY = re.compile(SEPARATOR)
SPLIT_BEFORE_SUBJECT = re.compile(rf"(?:{SEPARATOR})(?=(?:der Betrieb ist|das Prüfgerät muss)\b)")
QUERY_OUTCOMES = ("correct_query", "foreign_query", "no_query")


@dataclass(frozen=True)
class Form:
    boundary: str
    internal: str
    maintenance_first: bool
    second_subject_first: bool


@dataclass(frozen=True)
class Notice:
    text: str
    form: Form
    plans: tuple[Plan, Plan]
    conditions: tuple[SignalStatus, SignalStatus]
    targets: dict[str, Plan | None]


def build_notice(
    form: Form, after_first: bool, plans: tuple[Plan, Plan], signal: str, other: str,
) -> Notice:
    sections = []
    scope = LISTS[form.internal]
    orders = (form.maintenance_first, not form.maintenance_first)
    for plan, after, maintenance_first in zip(plans, (after_first, not after_first), orders, strict=True):
        direction = "nach" if after else "vor"
        release_time = f"{direction} dem Signal {signal}"
        maintenance_time = f"{direction} dem Signal {other}"
        release = f"der Betrieb ist {release_time} für {scope} freigegeben"
        maintenance = f"das Prüfgerät muss {maintenance_time} für {scope} bereitstehen"
        if maintenance_first:
            first = maintenance
            second = release if form.second_subject_first else (
                f"{release_time} ist der Betrieb für {scope} freigegeben"
            )
        else:
            first = release
            second = maintenance if form.second_subject_first else (
                f"{maintenance_time} muss das Prüfgerät für {scope} bereitstehen"
            )
        first = first[0].upper() + first[1:]
        sections.append(f"Kennung {plan}: {first}{BOUNDARIES[form.boundary]}{second}.")

    occurred, excluded = plans if after_first else plans[::-1]
    targets = {"occurred": occurred, "excluded": excluded, "unknown": None, "missing": None}
    conditions = SignalStatus(signal, after_first), SignalStatus(signal, not after_first)
    return Notice("; ".join(sections), form, plans, conditions, targets)


def signal_in_release(parts: Iterable[str]) -> str | None:
    candidates = {signal for part in parts if RELEASE.search(part) for signal in TIME_SIGNAL.findall(part)}
    return next(iter(candidates)) if len(candidates) == 1 else None


def text_queries(text: str) -> dict[str, str | None]:
    section = text.split("; ", 1)[0].split(": ", 1)[1]
    first = TIME_SIGNAL.search(section)
    return {
        "first_temporal": first[1] if first else None,
        "sentence": signal_in_release(section.split(".")),
        "clause": signal_in_release(SPLIT_ANY.split(section)),
        "clause_subject": signal_in_release(SPLIT_BEFORE_SUBJECT.split(section)),
    }


def validate(pairs: tuple[tuple[Notice, Notice], ...], forms: tuple[Form, ...]) -> None:
    notices = [notice for pair in pairs for notice in pair]
    assert len(notices) == len({notice.text for notice in notices}) == 384
    for left, right in pairs:
        swapped = SIGNAL_WORD.sub(lambda match: SIGNALS[1 - SIGNALS.index(match[0])], left.text)
        assert swapped == right.text and left.targets == right.targets
        assert left.conditions[0].signal != right.conditions[0].signal
    for notice in notices:
        for section in notice.text.split("; "):
            assert Counter(TIME_SIGNAL.findall(section)) == dict.fromkeys(SIGNALS, 1)
            assert (section.count("vor dem Signal"), section.count("nach dem Signal")) in ((2, 0), (0, 2))
            assert section.count(f"für {LISTS[notice.form.internal]} ") == 2
            assert len(RELEASE.findall(section)) == 1
    for status in ("occurred", "excluded"):
        counts = Counter((notice.form, notice.targets[status]) for notice in notices)
        assert counts == {key: 4 for key in product(forms, ("A", "B"))}


def audit() -> None:
    forms = tuple(Form(*values) for values in product(BOUNDARIES, LISTS, (False, True), (False, True)))
    pairs = tuple(
        (build_notice(*configuration, *SIGNALS), build_notice(*configuration, *SIGNALS[::-1]))
        for configuration in product(forms, (False, True), PLAN_ORDERS)
    )
    validate(pairs, forms)
    pair_hits = Counter()
    totals: dict[str, Counter] = {}
    strata: dict[Form, Counter] = {form: Counter() for form in forms}
    for pair in pairs:
        correct_in_pair = Counter()
        for notice in pair:
            signal = notice.conditions[0].signal
            for arm, query in {"structured": signal, **text_queries(notice.text)}.items():
                counts = totals.setdefault(arm, Counter())
                if query is None:
                    outcome = "no_query"
                elif query == signal:
                    outcome = "correct_query"
                    correct_in_pair[arm] += 1
                else:
                    outcome = "foreign_query"
                strata[notice.form][arm, outcome] += 1
                for values in product(STATUSES, repeat=2):
                    log = dict(zip(SIGNALS, values, strict=True))
                    expected = notice.targets[log[signal]]
                    selected = choice_from_observation(notice.plans, notice.conditions, lookup(log, query))
                    if arm == "structured":
                        assert selected == expected, (notice, log, selected)
                    counts[outcome] += 1
                    counts[decision_outcome(expected, selected)] += 1
                    if set(values) == {"occurred", "excluded"}:
                        counts["opposite_correct_selection"] += selected == expected
                    if log[signal] in ("unknown", "missing"):
                        counts[f"{log[signal]}_abstain"] += selected is None
        for arm in totals:
            pair_hits[arm] += correct_in_pair[arm] == 2

    digest = sha256("\n".join(notice.text for pair in pairs for notice in pair).encode("utf-8"))
    print(f"notices={2 * len(pairs)} role_swap_pairs={len(pairs)} worlds_per_notice=16 trials={32 * len(pairs)}")
    print(f"notices_sha256={digest.hexdigest()}")
    print("decidable=3072 unknown=1536 missing=1536 opposite=768")
    for arm, counts in totals.items():
        print(f"{arm}: role_swap_pairs={pair_hits[arm]} {dict(counts)}")
    print("Notices per stratum (correct/foreign/skipped):")
    print("boundary internal order second_start", *totals)
    for form, counts in strata.items():
        order = "maintenance_first" if form.maintenance_first else "release_first"
        start = "subject" if form.second_subject_first else "time"
        print(form.boundary, form.internal, order, start, *(
            "/".join(str(counts[arm, outcome]) for outcome in QUERY_OUTCOMES) for arm in totals
        ))


if __name__ == "__main__":
    audit()
