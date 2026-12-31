"""Sorting track practice worlds with two visible handbook rules."""

from collections.abc import Iterator
from dataclasses import dataclass
from itertools import product
from typing import Literal

from rw10_sorter import Exit
from rw10_sorter_protocol import TEXT_EXITS

Level = Literal["hell", "mittel", "dunkel"]
Rule = Literal["gleich", "verschieden"]
Channel = Literal["L", "R"]
Split = Literal["train", "dev"]
LEVELS: tuple[Level, ...] = ("hell", "mittel", "dunkel")
RULES: tuple[Rule, ...] = ("gleich", "verschieden")
EXITS: tuple[Exit, ...] = ("left", "right")


@dataclass(frozen=True)
class Context:
    """Only these fields are visible before selecting a channel."""

    rule: Rule
    first: Level
    second: Level

    @property
    def group(self) -> str:
        return "".join(sorted((self.first[0], self.second[0]))).upper()

    @property
    def split(self) -> Split:
        return "dev" if self.group in {"DD", "DM"} else "train"


@dataclass(frozen=True)
class World:
    context: Context
    left: Exit
    right: Exit

    def read(self, channel: Channel, *, missing: Channel | None = None) -> Exit | None:
        outlet = {"L": self.left, "R": self.right}[channel]
        return None if channel == missing else outlet


def worlds() -> Iterator[World]:
    for rule, first, second, left, right in product(RULES, LEVELS, LEVELS, EXITS, EXITS):
        yield World(Context(rule, first, second), left, right)


def choose_probe(context: Context) -> Channel:
    matching = context.first == context.second
    left_if_matching = context.rule == "gleich"
    return "L" if matching == left_if_matching else "R"


def conclude(context: Context, channel: Channel, reading: Exit | None) -> str:
    if reading is None or channel != choose_probe(context):
        return "OFFEN ZIELBELEG_FEHLT"
    return f"ZIEL {TEXT_EXITS[reading]}"
