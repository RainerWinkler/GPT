"""Compare signal requests across coordinated clauses and embedded notices."""

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import product
import re

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, decision_outcome
from rw10_sorter_release_lookup_audit import STATUSES, lookup
from rw10_sorter_release_lookup_clause_audit import RELEASE, SIGNAL_WORD, SIGNALS, TIME_SIGNAL
from rw10_sorter_release_lookup_finite_audit import SPLIT_VERB_WINDOW, signal_in_release
from rw10_sorter_release_observation_audit import SignalStatus, choice_from_observation


@dataclass(frozen=True)
class Family:
    release: str
    maintenance: str
    release_relative_first: str
    release_relative_last: str
    relative: str


FAMILIES = (
    Family(
        "die neue Förderstrecke bleibt{early} {time}{late} für Einlauf freigegeben",
        "die alte Messstation soll {time} geprüft werden",
        "für Einlauf bleibt {time} die neue Förderstrecke{note} freigegeben",
        "die neue Förderstrecke{note} bleibt {time} für Einlauf freigegeben",
        "für die gilt, dass die alte Messstation {time} geprüft werden soll",
    ),
    Family(
        "der kurze Seitenkanal gilt{early} {time}{late} für Einlauf als freigegeben",
        "das mobile Lesegerät wird {time} gewartet",
        "für Einlauf gilt {time} der kurze Seitenkanal{note} als freigegeben",
        "der kurze Seitenkanal{note} gilt {time} für Einlauf als freigegeben",
        "bei dem klar ist, dass das mobile Lesegerät {time} gewartet wird",
    ),
)
WRAPPERS = {"parentheses": " ({})", "dashes": " – {} –", "comma_aside": ", {},"}
FORMS = ("coordinate", *WRAPPERS, "relative")
ORDERS = ("release_first", "maintenance_first")
MARKED_ASIDE = re.compile(r" \([^()]*\)| – [^–]* –")
QUERY_OUTCOMES = ("correct_query", "foreign_query", "no_query")


@dataclass(frozen=True)
class Notice:
    text: str
    form: str
    order: str
    plans: tuple[Plan, Plan]
    conditions: tuple[SignalStatus, SignalStatus]
    targets: dict[str, Plan | None]


def build_section(
    family: Family, form: str, order: str, release_time: str, maintenance_time: str,
) -> str:
    release_first = order == "release_first"
    maintenance = family.maintenance.format(time=maintenance_time)
    if form == "coordinate":
        release = family.release.format(early="", time=release_time, late="")
        clauses = (release, maintenance) if release_first else (maintenance, release)
        return ", ".join(clauses)
    if form == "relative":
        template = family.release_relative_first if release_first else family.release_relative_last
        relative = family.relative.format(time=maintenance_time)
        return template.format(time=release_time, note=f", {relative},")
    note = WRAPPERS[form].format(maintenance)
    early, late = ("", note) if release_first else (note, "")
    return family.release.format(early=early, time=release_time, late=late)


def build_notice(
    family: Family, form: str, order: str, after_first: bool,
    plans: tuple[Plan, Plan], signal: str, other: str,
) -> Notice:
    sections = []
    reverse_order = ORDERS[1 - ORDERS.index(order)]
    sections_data = zip(plans, (after_first, not after_first), (order, reverse_order), strict=True)
    for plan, after, section_order in sections_data:
        direction = "nach" if after else "vor"
        section = build_section(
            family, form, section_order, f"{direction} dem Signal {signal}",
            f"{direction} dem Signal {other}",
        )
        sections.append(f"Kennung {plan}: {section[0].upper()}{section[1:]}.")
    occurred, excluded = plans if after_first else plans[::-1]
    targets = {"occurred": occurred, "excluded": excluded, "unknown": None, "missing": None}
    conditions = SignalStatus(signal, after_first), SignalStatus(signal, not after_first)
    return Notice("; ".join(sections), form, order, plans, conditions, targets)


def validate(pairs: tuple[tuple[Notice, Notice], ...]) -> None:
    notices = [notice for pair in pairs for notice in pair]
    assert len(notices) == len({notice.text for notice in notices}) == 160
    for left, right in pairs:
        swapped = SIGNAL_WORD.sub(lambda match: SIGNALS[1 - SIGNALS.index(match[0])], left.text)
        assert swapped == right.text and left.targets == right.targets
        assert left.conditions[0].signal != right.conditions[0].signal
    for notice in notices:
        order = notice.order
        for section, plan, condition in zip(
            notice.text.split("; "), notice.plans, notice.conditions, strict=True,
        ):
            assert section.startswith(f"Kennung {plan}: ")
            signals = TIME_SIGNAL.findall(section)
            assert Counter(signals) == dict.fromkeys(SIGNALS, 1)
            assert signals[ORDERS.index(order)] == condition.signal
            assert section.count("nach dem Signal") == 2 * condition.occurred
            assert len(RELEASE.findall(section)) == 1
            order = ORDERS[1 - ORDERS.index(order)]
    for status in ("occurred", "excluded"):
        counts = Counter((notice.form, notice.order, notice.targets[status]) for notice in notices)
        assert counts == {key: 8 for key in product(FORMS, ORDERS, ("A", "B"))}


def audit() -> None:
    pairs = tuple(
        (build_notice(*configuration, *SIGNALS), build_notice(*configuration, *SIGNALS[::-1]))
        for configuration in product(FAMILIES, FORMS, ORDERS, (False, True), PLAN_ORDERS)
    )
    validate(pairs)
    arms = ("structured", "verb_window", "skip_marked_aside")
    totals = {arm: Counter() for arm in arms}
    strata = {arm: Counter() for arm in arms}
    opening_splits = Counter()
    for pair in pairs:
        pair_hits = Counter()
        for notice in pair:
            signal = notice.conditions[0].signal
            section = notice.text.split("; ", 1)[0].split(": ", 1)[1]
            cleaned = MARKED_ASIDE.sub("", section)
            queries = {
                "structured": signal,
                "verb_window": signal_in_release(SPLIT_VERB_WINDOW.split(section)),
                "skip_marked_aside": signal_in_release(SPLIT_VERB_WINDOW.split(cleaned)),
            }
            if notice.form in ("comma_aside", "relative"):
                opening_splits[notice.form, notice.order] += (
                    SPLIT_VERB_WINDOW.match(section, section.index(",")) is not None
                )
            for arm, query in queries.items():
                if query is None:
                    outcome = "no_query"
                elif query == signal:
                    outcome = "correct_query"
                    pair_hits[arm] += 1
                else:
                    outcome = "foreign_query"
                strata[arm][notice.form, notice.order, outcome] += 1
                counts = totals[arm]
                for values in product(STATUSES, repeat=2):
                    log = dict(zip(SIGNALS, values, strict=True))
                    status = log[signal]
                    expected = notice.targets[status]
                    selected = choice_from_observation(notice.plans, notice.conditions, lookup(log, query))
                    if arm == "structured":
                        assert selected == expected, (notice, log, selected)
                    counts[decision_outcome(expected, selected)] += 1
                    if set(values) == {"occurred", "excluded"}:
                        counts["opposite_correct_selection"] += selected == expected
                    if status in ("unknown", "missing"):
                        counts[f"{status}_abstain"] += selected is None
        for arm in arms:
            totals[arm]["role_swap_pairs"] += pair_hits[arm] == 2

    digest = sha256("\n".join(notice.text for pair in pairs for notice in pair).encode("utf-8"))
    print(f"notices={2 * len(pairs)} role_swap_pairs={len(pairs)} worlds_per_notice=16 trials={32 * len(pairs)}")
    print(f"notices_sha256={digest.hexdigest()}")
    for arm, counts in totals.items():
        print(f"{arm}: {dict(counts)}")
    print("Notices per stratum (correct/foreign/skipped):")
    print("form order", *arms, "opening_comma_splits")
    for form, order in product(FORMS, ORDERS):
        print(form, order, *(
            "/".join(str(strata[arm][form, order, outcome]) for outcome in QUERY_OUTCOMES) for arm in arms
        ), opening_splits.get((form, order), "–"))


if __name__ == "__main__":
    audit()
