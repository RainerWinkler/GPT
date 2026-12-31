"""Transfer clause-boundary rules to fresh sorting-line notices."""

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import product
import re

from rw10_sorter_release_audit import PLAN_ORDERS, Plan, decision_outcome
from rw10_sorter_release_lookup_audit import STATUSES, lookup
from rw10_sorter_release_lookup_clause_audit import (
    BOUNDARIES, LISTS, QUERY_OUTCOMES, RELEASE, SEPARATOR, SIGNAL_WORD,
    SIGNAL_NAMES, SIGNALS, TIME_SIGNAL, signal_in_release, text_queries,
)
from rw10_sorter_release_observation_audit import SignalStatus, choice_from_observation


WORD = r"[^\W\d_]+"
FINITE = r"(?:ist|muss|wird|soll|bleibt|gilt)\b"
SUBJECT = rf"(?:der|die|das)(?: {WORD}){{0,3}}"
TIME_START = rf"(?:vor|nach) dem Signal (?:{SIGNAL_NAMES})"
SPLIT_TYPED_START = re.compile(rf"(?:{SEPARATOR})(?=(?:{SUBJECT}|{TIME_START}) {FINITE})")
SPLIT_VERB_WINDOW = re.compile(rf"(?:{SEPARATOR})(?=(?:{WORD} ){{1,4}}{FINITE})")
STARTS = ("subject", "time", "other_prefield")
ORDERS = ("release_first", "maintenance_first")
FAMILIES = {
    "foerderstrecke": (
        ("die neue Förderstrecke", "bleibt", "freigegeben"),
        ("die alte Messstation", "soll", "geprüft werden"),
        "im aktuellen Versuch",
    ),
    "seitenkanal": (
        ("der kurze Seitenkanal", "gilt", "als freigegeben"),
        ("das mobile Lesegerät", "wird", "gewartet"),
        "beim heutigen Test",
    ),
}


@dataclass(frozen=True)
class Form:
    family: str
    boundary: str
    internal: str
    order: str
    second_start: str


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
    release, maintenance, other_prefield = FAMILIES[form.family]
    statements = ((release, signal), (maintenance, other))
    first_order = statements if form.order == "release_first" else statements[::-1]
    sections = []
    for plan, after, ordered in zip(plans, (after_first, not after_first),
                                    (first_order, first_order[::-1]), strict=True):
        direction = "nach" if after else "vor"
        clauses = []
        for start, ((subject, verb, predicate), name) in zip(("subject", form.second_start), ordered, strict=True):
            time = f"{direction} dem Signal {name}"
            starts = {
                "subject": f"{subject} {verb} {time}",
                "time": f"{time} {verb} {subject}",
                "other_prefield": f"{other_prefield} {verb} {subject} {time}",
            }
            clauses.append(f"{starts[start]} für {LISTS[form.internal]} {predicate}")
        first, second = clauses
        sections.append(f"Kennung {plan}: {first[0].upper()}{first[1:]}{BOUNDARIES[form.boundary]}{second}.")

    occurred, excluded = plans if after_first else plans[::-1]
    targets = {"occurred": occurred, "excluded": excluded, "unknown": None, "missing": None}
    conditions = SignalStatus(signal, after_first), SignalStatus(signal, not after_first)
    return Notice("; ".join(sections), form, plans, conditions, targets)


def queries(notice: Notice) -> dict[str, str | None]:
    section = notice.text.split("; ", 1)[0].split(": ", 1)[1]
    return {
        "structured": notice.conditions[0].signal,
        **text_queries(notice.text),
        "typed_start": signal_in_release(SPLIT_TYPED_START.split(section)),
        "verb_window": signal_in_release(SPLIT_VERB_WINDOW.split(section)),
    }


def validate(pairs: tuple[tuple[Notice, Notice], ...], forms: tuple[Form, ...]) -> None:
    notices = [notice for pair in pairs for notice in pair]
    assert len(notices) == len({notice.text for notice in notices}) == 1152
    for left, right in pairs:
        swapped = SIGNAL_WORD.sub(lambda match: SIGNALS[1 - SIGNALS.index(match[0])], left.text)
        assert swapped == right.text and left.targets == right.targets
        assert left.conditions[0].signal != right.conditions[0].signal
    for notice in notices:
        for section, plan, condition in zip(notice.text.split("; "), notice.plans, notice.conditions, strict=True):
            assert section.startswith(f"Kennung {plan}: ")
            assert Counter(TIME_SIGNAL.findall(section)) == dict.fromkeys(SIGNALS, 1)
            assert section.count("nach dem Signal") == 2 * condition.occurred
            assert section.count(f"für {LISTS[notice.form.internal]} ") == 2
            assert len(RELEASE.findall(section)) == 1
    for status in ("occurred", "excluded"):
        counts = Counter((notice.form, notice.targets[status]) for notice in notices)
        assert counts == {key: 4 for key in product(forms, ("A", "B"))}


def audit() -> None:
    forms = tuple(Form(*values) for values in product(FAMILIES, BOUNDARIES, LISTS, ORDERS, STARTS))
    pairs = tuple(
        (build_notice(*configuration, *SIGNALS), build_notice(*configuration, *SIGNALS[::-1]))
        for configuration in product(forms, (False, True), PLAN_ORDERS)
    )
    validate(pairs, forms)
    arm_names = tuple(queries(pairs[0][0]))
    totals = {arm: Counter() for arm in arm_names}
    strata = {arm: Counter() for arm in arm_names}
    for pair in pairs:
        pair_hits = Counter()
        for notice in pair:
            signal = notice.conditions[0].signal
            for arm, query in queries(notice).items():
                counts = totals[arm]
                if query is None:
                    outcome = "no_query"
                elif query == signal:
                    outcome = "correct_query"
                    pair_hits[arm] += 1
                else:
                    outcome = "foreign_query"
                strata[arm][notice.form, outcome] += 1
                for values in product(STATUSES, repeat=2):
                    log = dict(zip(SIGNALS, values, strict=True))
                    expected = notice.targets[log[signal]]
                    selected = choice_from_observation(notice.plans, notice.conditions, lookup(log, query))
                    if arm == "structured":
                        assert query == signal and selected == expected, (notice, log, selected)
                    counts[outcome] += 1
                    counts[decision_outcome(expected, selected)] += 1
                    if set(values) == {"occurred", "excluded"}:
                        counts["opposite_correct_selection"] += selected == expected
                    if log[signal] in ("unknown", "missing"):
                        counts[f"{log[signal]}_abstain"] += selected is None
        for arm in arm_names:
            totals[arm]["role_swap_pairs"] += pair_hits[arm] == 2

    digest = sha256("\n".join(notice.text for pair in pairs for notice in pair).encode("utf-8"))
    print(f"notices={2 * len(pairs)} role_swap_pairs={len(pairs)} worlds_per_notice=16 trials={32 * len(pairs)}")
    print(f"notices_sha256={digest.hexdigest()}")
    for arm, counts in totals.items():
        print(f"{arm}: {dict(counts)}")
    print("Correct notices by second start and list type (each out of 96):")
    print("second_start internal", *arm_names)
    for start, internal in product(STARTS, LISTS):
        group = [form for form in forms if (form.second_start, form.internal) == (start, internal)]
        print(start, internal, *(sum(strata[arm][form, "correct_query"] for form in group) for arm in arm_names))
    print("Missed notices with internal marker and non-subject start:")
    for order in ORDERS:
        group = [form for form in forms if form.order == order
                 and form.internal != "single" and form.second_start != "subject"]
        size = sum(strata["structured"][form, "correct_query"] for form in group)
        print(order, *(f"{sum(strata[arm][form, outcome] for form in group for outcome in QUERY_OUTCOMES[1:])}"
                       f"/{size}" for arm in arm_names))
    print("Verb-window misses by form (family, boundary, list, order, second start):")
    for form in forms:
        misses = sum(strata["verb_window"][form, outcome] for outcome in QUERY_OUTCOMES[1:])
        if misses:
            print(form, misses)


if __name__ == "__main__":
    audit()
