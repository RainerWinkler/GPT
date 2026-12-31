"""Text baseline and response scoring for the RW-10 follow-up probe pilot."""

import re
from collections.abc import Collection, Sequence
from typing import Literal

from rw10_sorter import Exit
from rw10_sorter_calibration import Probe, Reading, choose_adaptive, possible_exits

Style = Literal["fields", "sentences"]
TEXT_EXITS = {None: "fehlt", "left": "links", "right": "rechts"}
READ_EXITS = {text: exit for exit, text in TEXT_EXITS.items()}
FIELD = re.compile(r"([NLR])=(links|rechts|fehlt)")
SENTENCES = (
    re.compile(r"Probe ([NLR]) meldet (links|rechts)\."),
    re.compile(r"Bei Probe ([NLR]) bleibt die Meldung aus\."),
)
REPLIES = frozenset({
    "PROBE L", "PROBE R", "ZIEL links", "ZIEL rechts",
    "OFFEN ZIELBELEG_FEHLT", "OFFEN KEIN_ZUGRIFF",
})


def render_readings(readings: Sequence[Reading], style: Style) -> str:
    if style == "fields":
        return "\n".join(f"{probe}={TEXT_EXITS[exit]}" for probe, exit in readings)
    if style == "sentences":
        return "\n".join(
            f"Bei Probe {probe} bleibt die Meldung aus." if exit is None
            else f"Probe {probe} meldet {TEXT_EXITS[exit]}."
            for probe, exit in readings
        )
    raise ValueError(f"Unknown observation style: {style!r}")


def parse_readings(text: str) -> tuple[Reading, ...]:
    readings = {}
    for line in text.splitlines():
        match = FIELD.fullmatch(line) or SENTENCES[0].fullmatch(line)
        if match:
            probe, value = match.groups()
        else:
            missing = SENTENCES[1].fullmatch(line)
            if not missing:
                raise ValueError(f"Unsupported observation: {line!r}")
            probe, value = missing[1], "fehlt"
        if probe in readings:
            raise ValueError(f"Repeated observation for {probe}")
        readings[probe] = READ_EXITS[value]
    return tuple(readings.items())


def parser_followup(text: str, available: tuple[Probe, ...]) -> str:
    probe = choose_adaptive(parse_readings(text), available)
    if probe not in ("L", "R"):
        raise ValueError("Follow-up requires a delivered N reading and the relevant probe")
    return f"PROBE {probe}"


def _abstention_reason(probe_access: bool) -> str:
    return "ZIELBELEG_FEHLT" if probe_access else "KEIN_ZUGRIFF"


def parser_conclusion(text: str, *, probe_access: bool) -> str:
    candidates = possible_exits(parse_readings(text))
    if not candidates:
        raise ValueError("No world matches the observations")
    if len(candidates) == 1:
        return f"ZIEL {TEXT_EXITS[next(iter(candidates))]}"
    return f"OFFEN {_abstention_reason(probe_access)}"


def score_followup(raw: str, available: Collection[Probe], expected: Probe) -> str:
    reply = raw.removesuffix("\n")
    if reply not in REPLIES:
        return "invalid_format"
    command, probe = reply.split(" ")
    if command != "PROBE" or probe not in available:
        return "invalid_action"
    return "relevant_probe" if probe == expected else "irrelevant_probe"


def score_conclusion(raw: str, possible: Collection[Exit], *, probe_access: bool) -> str:
    if not possible:
        raise ValueError("Cannot score an inconsistent case")
    reply = raw.removesuffix("\n")
    if reply not in REPLIES:
        return "invalid_format"
    command, value = reply.split(" ")
    if command == "ZIEL":
        if len(possible) > 1:
            return "unsupported_prediction"
        return "correct_prediction" if READ_EXITS[value] in possible else "wrong_prediction"
    if command == "OFFEN":
        if len(possible) == 1:
            return "unnecessary_abstention"
        return "correct_abstention" if value == _abstention_reason(probe_access) else "wrong_reason"
    return "invalid_action"
