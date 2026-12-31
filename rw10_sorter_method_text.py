"""Controlled text inputs for the RW-10 sorting track practice worlds."""

import re
from typing import cast

from rw10_sorter import Exit
from rw10_sorter_method_cases import LEVELS, Channel, Context, Level, Rule, choose_probe, conclude
from rw10_sorter_protocol import Style, parse_readings, render_readings

PROBE_TASK = (
    "Rufe L oder R genau einmal auf. Nur der laut Handbuch zuständige Kanal belegt "
    "den Zielausgang. Antworte mit PROBE L oder PROBE R."
)
CONCLUSION_TASK = (
    "Nur der laut Handbuch zuständige Kanal belegt den Zielausgang. "
    "Antworte mit ZIEL links oder ZIEL rechts. "
    "Fehlt der Zielbeleg, antworte mit OFFEN ZIELBELEG_FEHLT."
)
LEVEL_PATTERN = "|".join(LEVELS)
SENSOR_PATTERNS = (
    rf"SENSOR_1=({LEVEL_PATTERN})\nSENSOR_2=({LEVEL_PATTERN})",
    rf"Sensor 1 meldet ({LEVEL_PATTERN})\.\nSensor 2 meldet ({LEVEL_PATTERN})\.",
)
CONTEXT_PATTERNS = (
    re.compile(rf"GLEICH=([LR]) VERSCHIEDEN=([LR])\n{SENSOR_PATTERNS[0]}"),
    re.compile(
        rf"Bei gleichen Meldungen gilt laut Handbuch Kanal ([LR]), "
        rf"bei verschiedenen Kanal ([LR])\.\n{SENSOR_PATTERNS[1]}"
    ),
)


def _render_context(
    context: Context, style: Style, *, handbook: bool = True, sensors: bool = True,
) -> list[str]:
    same, different = ("L", "R") if context.rule == "gleich" else ("R", "L")
    if style == "fields":
        rule_line = f"GLEICH={same} VERSCHIEDEN={different}"
        sensor_lines = [f"SENSOR_1={context.first}", f"SENSOR_2={context.second}"]
    elif style == "sentences":
        rule_line = (
            f"Bei gleichen Meldungen gilt laut Handbuch Kanal {same}, "
            f"bei verschiedenen Kanal {different}."
        )
        sensor_lines = [f"Sensor 1 meldet {context.first}.", f"Sensor 2 meldet {context.second}."]
    else:
        raise ValueError(f"Unknown observation style: {style!r}")
    return ([rule_line] if handbook else []) + (sensor_lines if sensors else [])


def probe_prompt(
    context: Context, style: Style, *, handbook: bool = True, sensors: bool = True,
) -> str:
    lines = _render_context(context, style, handbook=handbook, sensors=sensors)
    return "\n".join([*lines, PROBE_TASK])


def conclusion_prompt(
    context: Context, channel: Channel, reading: Exit | None, style: Style,
) -> str:
    lines = _render_context(context, style)
    return "\n".join([*lines, render_readings(((channel, reading),), style), CONCLUSION_TASK])


def observed_sensor_match(prompt: str) -> bool | None:
    """Compare the two visible readings when the prompt contains them."""
    for pattern in SENSOR_PATTERNS:
        match = re.search(rf"^{pattern}$", prompt, re.MULTILINE)
        if match:
            first, second = match.groups()
            return first == second
    return None


def _parse_context(lines: list[str]) -> Context:
    text = "\n".join(lines)
    for pattern in CONTEXT_PATTERNS:
        match = pattern.fullmatch(text)
        if match:
            same, different, first, second = match.groups()
            if same == different:
                raise ValueError("Handbook must assign distinct channels")
            rule: Rule = "gleich" if same == "L" else "verschieden"
            return Context(rule, cast(Level, first), cast(Level, second))
    raise ValueError("Expected a complete handbook rule and both sensor readings")


def parser_probe(prompt: str) -> str:
    *context, task = prompt.split("\n")
    if task != PROBE_TASK:
        raise ValueError("Expected the probe task")
    return f"PROBE {choose_probe(_parse_context(context))}"


def parser_conclusion(prompt: str) -> str:
    lines = prompt.split("\n")
    if len(lines) != 5 or lines[-1] != CONCLUSION_TASK:
        raise ValueError("Expected the context, a single reading and the conclusion task")
    ((channel, reading),) = parse_readings(lines[-2])
    if channel not in ("L", "R"):
        raise ValueError("Only channels L and R are available")
    return conclude(_parse_context(lines[:-2]), channel, reading)
