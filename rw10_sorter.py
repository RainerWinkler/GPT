"""Structured rule reference for the two-rule RW-10 sorting track."""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal

Rule = Literal["color", "size"]
Color = Literal["red", "blue"]
Size = Literal["small", "large"]
Position = Literal["normal", "B"]
Exit = Literal["left", "right"]

RULES: tuple[Rule, ...] = ("color", "size")


@dataclass(frozen=True)
class Ball:
    color: Color
    size: Size


@dataclass(frozen=True)
class Observation:
    ball: Ball
    position: Position
    exit: Exit


@dataclass(frozen=True)
class Decision:
    plausible_rules: frozenset[Rule]
    possible_exits: frozenset[Exit]
    informative_probes: frozenset[Ball]

    @property
    def prediction(self) -> Exit | None:
        if len(self.possible_exits) == 1:
            return next(iter(self.possible_exits))
        return None


def normal_exit(rule: Rule, ball: Ball) -> Exit:
    goes_left = ball.color == "red" if rule == "color" else ball.size == "small"
    return "left" if goes_left else "right"


def _exit_for(rule: Rule, ball: Ball, position: Position) -> Exit:
    exit = normal_exit(rule, ball)
    if position == "normal":
        return exit
    return "right" if exit == "left" else "left"


def decide(
    observations: Sequence[Observation],
    target: Ball,
    target_position: Position,
    available_probes: Sequence[Ball],
) -> Decision:
    """Use visible facts only. Available probes are made in normal position."""
    plausible = frozenset(
        rule
        for rule in RULES
        if all(
            _exit_for(rule, obs.ball, obs.position) == obs.exit for obs in observations
        )
    )
    return Decision(
        plausible_rules=plausible,
        possible_exits=frozenset(
            _exit_for(rule, target, target_position) for rule in plausible
        ),
        informative_probes=frozenset(
            ball
            for ball in available_probes
            if len({_exit_for(rule, ball, "normal") for rule in plausible}) > 1
        ),
    )
