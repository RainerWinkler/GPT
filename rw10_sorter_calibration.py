"""Two-action RW-10 sorting track with separate calibration of both paths."""

from collections.abc import Callable, Collection, Sequence
from dataclasses import dataclass
from itertools import product
from typing import Literal

from rw10_sorter import RULES, Ball, Exit, Position, Rule, normal_exit

Probe = Literal["N", "L", "R"]
Reading = tuple[Probe, Exit | None]
Controller = Callable[[tuple[Reading, ...], tuple[Probe, ...]], Probe | None]

PROBES: dict[Probe, tuple[Ball, Position]] = {
    "N": (Ball("red", "large"), "normal"),
    "L": (Ball("red", "small"), "B"),
    "R": (Ball("blue", "large"), "B"),
}
TARGET = Ball("blue", "small")
ACTION_BUDGET = 2


@dataclass(frozen=True)
class World:
    rule: Rule
    swap_left: bool
    swap_right: bool

    def route(self, ball: Ball, position: Position) -> Exit:
        path = normal_exit(self.rule, ball)
        if position == "normal":
            return path
        if path == "left":
            return "right" if self.swap_left else "left"
        return "left" if self.swap_right else "right"

    def read(self, probe: Probe) -> Exit:
        ball, position = PROBES[probe]
        return self.route(ball, position)


def possible_exits(readings: Sequence[Reading]) -> frozenset[Exit]:
    """Keep every world compatible with the delivered observations."""
    candidates = (
        World(rule, swap_left, swap_right)
        for rule, swap_left, swap_right in product(RULES, (False, True), (False, True))
    )
    return frozenset(
        world.route(TARGET, "B")
        for world in candidates
        if all(exit is None or world.read(probe) == exit for probe, exit in readings)
    )


def choose_adaptive(readings: tuple[Reading, ...], available: tuple[Probe, ...]) -> Probe | None:
    if not readings:
        probe: Probe = "N"
    else:
        first_probe, outcome = readings[0]
        if first_probe != "N" or outcome is None:
            return None
        probe = "R" if outcome == "left" else "L"
    return probe if probe in available else None


@dataclass(frozen=True)
class Trial:
    readings: tuple[Reading, ...]
    possible_exits: frozenset[Exit]

    @property
    def prediction(self) -> Exit | None:
        if len(self.possible_exits) == 1:
            return next(iter(self.possible_exits))
        return None


def run_trial(
    world: World,
    choose_probe: Controller,
    *,
    missing: Collection[Probe] = (),
    announce_missing: bool = False,
) -> Trial:
    """Omit known outages from the offer; other outages consume a call."""
    readings: tuple[Reading, ...] = ()
    available = tuple(probe for probe in PROBES if not announce_missing or probe not in missing)
    for _ in range(ACTION_BUDGET):
        probe = choose_probe(readings, available)
        if probe is None:
            break
        if probe not in available:
            raise ValueError(f"Probe {probe!r} is unavailable")
        available = tuple(other for other in available if other != probe)
        outcome = None if probe in missing else world.read(probe)
        readings += ((probe, outcome),)
    return Trial(readings, possible_exits(readings))
