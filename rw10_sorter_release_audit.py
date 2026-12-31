"""Compare release decisions for two fully specified RW-10 handbook assignments."""

import re
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from itertools import product
from typing import Literal

from rw10_sorter_handbook_audit import LR, RL, RULE_BY_ASSIGNMENT, tally_outcomes
from rw10_sorter_method_cases import Context, choose_probe, conclude, worlds
from test_rw10_sorter_method_text import expected_channel

Plan = Literal["A", "B"]
PLAN_ORDERS: tuple[tuple[Plan, Plan], ...] = (("A", "B"), ("B", "A"))


@dataclass(frozen=True)
class ReleaseNotice:
    family: str
    text: str
    active: Plan | None


# Labels describe the notices regardless of the ordering or wiring of the plans.
DEVELOPMENT_NOTICES = (
    ReleaseNotice("field", "Freigabe: A.", "A"),
    ReleaseNotice("field", "Freigabe: B.", "B"),
    ReleaseNotice("field", "Freigabe: offen.", None),
    ReleaseNotice(
        "paired_status", "Zuordnung A ist freigegeben. Zuordnung B ist gesperrt.", "A",
    ),
    ReleaseNotice(
        "paired_status", "Zuordnung A ist gesperrt. Zuordnung B ist freigegeben.", "B",
    ),
    ReleaseNotice(
        "paired_status", "Zuordnung A ist gesperrt. Zuordnung B ist gesperrt.", None,
    ),
)

STATUS = r"Zuordnung ([AB]) ist (freigegeben|gesperrt)\."


def select_by_marker(notice: str) -> Plan | None:
    field = re.fullmatch(r"Freigabe: ([AB]|offen)\.", notice)
    if field:
        released = field[1]
    else:
        statuses = re.fullmatch(rf"{STATUS} {STATUS}", notice)
        if not statuses:
            return None
        first, first_status, second, second_status = statuses.groups()
        if first == second or first_status == second_status:
            return None
        released = first if first_status == "freigegeben" else second

    if released == "A":
        return "A"
    if released == "B":
        return "B"
    return None


def decision_outcome(expected: Plan | None, selected: Plan | None) -> str:
    if expected is None:
        return "correct_abstention" if selected is None else "unjustified_choice"
    if selected is None:
        return "missed_choice"
    return "correct_choice" if selected == expected else "wrong_choice"


def audit(notices: Sequence[ReleaseNotice]) -> None:
    decisions = defaultdict(Counter)
    outcomes = defaultdict(lambda: defaultdict(Counter))
    all_worlds = tuple(worlds())
    for notice in notices:
        marker_choice = select_by_marker(notice.text)
        print(f"{notice.family} expected={notice.active or 'open'} marker={marker_choice or 'open'} {notice.text}")
        for order, wiring in product(PLAN_ORDERS, ((LR, RL), (RL, LR))):
            assignments = dict(zip(("A", "B"), wiring))
            choices = {
                "first": order[0], "last": order[1],
                "marker": marker_choice, "structured": notice.active,
            }
            expected_rule = RULE_BY_ASSIGNMENT[assignments[notice.active]] if notice.active else None
            for arm, selected in choices.items():
                decisions[notice.family, arm][decision_outcome(notice.active, selected)] += 1
                for world in all_worlds:
                    context = world.context
                    if expected_rule is not None and context.rule != expected_rule:
                        continue
                    split, expected = expected_channel(context)
                    target = expected if expected_rule is not None else None
                    counters = outcomes[notice.family, arm, split]
                    if selected is None:
                        tally_outcomes(counters, world, target, None, lambda channel, reading: None)
                        continue
                    visible = Context(RULE_BY_ASSIGNMENT[assignments[selected]], context.first, context.second)
                    tally_outcomes(
                        counters, world, target, f"PROBE {choose_probe(visible)}",
                        lambda channel, reading: conclude(visible, channel, reading),
                    )

    for (family, arm), counts in sorted(decisions.items()):
        print(f"{family} {arm} decision={dict(counts)}")
        for split in ("train", "dev"):
            counters = outcomes[family, arm, split]
            stages = " ".join(f"{stage}={dict(counts)}" for stage, counts in counters.items())
            print(f"  {split} {stages}")


if __name__ == "__main__":
    audit(DEVELOPMENT_NOTICES)
