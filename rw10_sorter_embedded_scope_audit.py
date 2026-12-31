"""Compare embedded scope exceptions against annotated and prepared inputs."""

from collections import Counter, defaultdict
from dataclasses import replace
from hashlib import sha256
from itertools import product

from rw10_sorter_release_audit import PLAN_ORDERS
from rw10_sorter_release_lookup_audit import STATUSES
from rw10_sorter_source_revision_audit import score
from rw10_sorter_source_scope_audit import SCENARIOS, SOURCE_IDS, TARGETS_BY_SOURCE, Scope
from rw10_sorter_source_scope_text_audit import Case, Notice
from rw10_sorter_source_scope_text_rules import applicability


RESTRICTION = "Die Sortiervorschrift gilt nur im Bereich {area} in der Betriebsart {mode}."
FAMILIES = {
    "parenthesis": (
        "Die Sortiervorschrift gilt (ausgenommen ist der Bereich {except_area} in der Betriebsart "
        "{except_mode} für {target}) nur im Bereich {area} in der Betriebsart {mode}."
    ),
    "trailing": (
        "Die Sortiervorschrift gilt nur im Bereich {area} in der Betriebsart {mode}, wobei "
        "{target} im Bereich {except_area} in der Betriebsart {except_mode} außer Kraft ist."
    ),
    "prepared": (
        RESTRICTION + " Ausgenommen ist der Bereich {except_area} in der Betriebsart {except_mode} für {target}."
    ),
}

# Each row gives the source texts, independent scope labels and unique source role.
LAYOUTS = (
    ("plain", ("here", "elsewhere"), ("applies", "excluded"), 0),
    ("other_context", ("exception_elsewhere", "elsewhere"), ("applies", "excluded"), 0),
    ("active_exception", ("here", "exception_here"), ("applies", "excluded"), 0),
    ("other_target", ("exception_other_target", "elsewhere"), ("applies", "excluded"), 0),
    ("unclear_rival", ("here", "exception_unclear"), ("applies", "unknown"), None),
    ("unclear_candidate", ("exception_unclear", "elsewhere"), ("unknown", "excluded"), None),
    ("conflict", ("here", "exception_elsewhere"), ("applies", "applies"), None),
    ("outside", ("elsewhere", "exception_here"), ("excluded", "excluded"), None),
    ("unclear_elsewhere", ("exception_unclear_elsewhere", "elsewhere"), ("applies", "excluded"), 0),
)


def notice_texts(template: str, context: Scope, other: Scope) -> dict[str, str]:
    area, mode = context
    texts = {
        "here": RESTRICTION.format(area=area, mode=mode),
        "elsewhere": RESTRICTION.format(area=other[0], mode=other[1]),
    }
    for role, exception, target in (
        ("exception_here", context, "die Sortiervorschrift"),
        ("exception_elsewhere", other, "die Sortiervorschrift"),
        ("exception_other_target", context, "die Prüfvorschrift"),
        ("exception_unclear", context, "eine der beiden Vorschriften"),
        ("exception_unclear_elsewhere", other, "eine der beiden Vorschriften"),
    ):
        texts[role] = template.format(
            area=area, mode=mode, except_area=exception[0], except_mode=exception[1], target=target,
        )
    return texts


def build_cases(template: str) -> tuple[Case, ...]:
    cases = []
    for scenario, context, other, signals in SCENARIOS:
        texts = notice_texts(template, context, other)
        for swap_roles, swap_signals, swap_plans in product((False, True), repeat=3):
            assigned_signals = signals[::-1] if swap_signals else signals
            plans = PLAN_ORDERS[::-1] if swap_plans else PLAN_ORDERS
            for layout, roles, scopes, target in LAYOUTS:
                assigned_roles = roles[::-1] if swap_roles else roles
                first, second = (
                    Notice(source_id, texts[role], signal, order)
                    for source_id, role, signal, order in zip(
                        SOURCE_IDS, assigned_roles, assigned_signals, plans, strict=True,
                    )
                )
                notices = first, second
                assigned_scopes = scopes[::-1] if swap_roles else scopes
                gold_source = gold_signal = None
                gold_choices = dict.fromkeys(STATUSES)
                if target is not None:
                    target_notice = notices[1 - target if swap_roles else target]
                    gold_source, gold_signal = target_notice.source_id, target_notice.signal
                    gold_choices["occurred"], gold_choices["excluded"] = TARGETS_BY_SOURCE[gold_source, swap_plans]
                cases.append(Case(scenario, layout, context, notices, assigned_scopes,
                                  gold_source, gold_signal, gold_choices))
                cases.append(Case(scenario, layout, context, notices[::-1], assigned_scopes[::-1],
                                  gold_source, gold_signal, gold_choices))
    return tuple(cases)


def validate(cases: tuple[Case, ...], prepared: tuple[Case, ...]) -> None:
    assert len(cases) == len({case.render() for case in cases}) == 288
    strata = Counter((case.layout, case.scenario, case.notices[0].source_id) for case in cases)
    assert len(strata) == 36 and set(strata.values()) == {8}
    for first, second in zip(cases[::2], cases[1::2], strict=True):
        assert replace(first, notices=first.notices[::-1], gold_scopes=first.gold_scopes[::-1]) == second
        assert first.notices[0].signal != first.notices[1].signal
        assert first.notices[0].plans == first.notices[1].plans[::-1]
    for embedded, canonical in zip(cases, prepared, strict=True):
        first, second = (replace(notice, text=reference.text) for notice, reference in zip(
            embedded.notices, canonical.notices, strict=True,
        ))
        assert replace(embedded, notices=(first, second)) == canonical
        changed = sum(a.text != b.text for a, b in zip(embedded.notices, canonical.notices, strict=True))
        assert changed == (0 if embedded.layout == "plain" else 1)


def audit(cases: tuple[Case, ...], *, structured: bool = False) -> dict[str, Counter[str]]:
    by_layout = defaultdict(Counter)
    for case in cases:
        scopes = case.gold_scopes
        if not structured:
            first, second = (applicability(notice.text, case.context) for notice in case.notices)
            scopes = first, second
        counts = by_layout[case.layout]
        counts.update(score(case, scopes))
        for gold, inferred in zip(case.gold_scopes, scopes, strict=True):
            if gold != inferred:
                counts[f"scope_{gold}_as_{inferred}"] += 1
    return by_layout


def print_results(arm: str, counts: dict[str, Counter[str]]) -> None:
    totals = Counter()
    for values in counts.values():
        totals.update(values)
    print(f"{arm}: {dict(sorted(totals.items()))}")
    for layout, *_ in LAYOUTS:
        print(f"  {layout}: {dict(sorted(counts[layout].items()))}")


def main() -> None:
    cases = {family: build_cases(template) for family, template in FAMILIES.items()}
    for family in ("parenthesis", "trailing"):
        validate(cases[family], cases["prepared"])

    reference = audit(cases["prepared"], structured=True)
    assert set(reference) == {layout for layout, *_ in LAYOUTS}
    for layout, _, _, target in LAYOUTS:
        expected = (
            Counter(scope_abstention=32, correct_abstention=512) if target is None
            else Counter(correct_query=32, supported_choice=256, correct_abstention=256)
        )
        assert reference[layout] == expected, (layout, reference[layout])

    print(f"cases_per_arm=288 order_pairs_per_arm=144 worlds_per_case={len(STATUSES) ** 2}")
    print_results("structured", reference)
    for family, inputs in cases.items():
        digest = sha256("\n".join(map(repr, inputs)).encode("utf-8"))
        print(f"{family}_sha256={digest.hexdigest()}")
        print_results(family, audit(inputs))


if __name__ == "__main__":
    main()
