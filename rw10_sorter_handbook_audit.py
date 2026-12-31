"""Measure handbook paraphrase coverage on the frozen RW-10 practice worlds."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from collections.abc import Callable, Sequence
from dataclasses import dataclass

from rw10_sorter_method_cases import Channel, Context, choose_probe, conclude, worlds
from rw10_sorter_method_text import (
    _parse_context, conclusion_prompt, parser_conclusion, parser_probe, probe_prompt,
)
from rw10_sorter_protocol import Style, score_conclusion, score_followup
from test_rw10_sorter_method_cases import TARGETS
from test_rw10_sorter_method_text import expected_channel

Assignment = tuple[Channel, Channel]
LR: Assignment = ("L", "R")  # Equal, then different.
RL: Assignment = ("R", "L")
RULE_BY_ASSIGNMENT = {LR: "gleich", RL: "verschieden"}
ASSIGNMENT_BY_RULE = {rule: assignment for assignment, rule in RULE_BY_ASSIGNMENT.items()}


@dataclass(frozen=True)
class HandbookLine:
    family: str
    text: str
    possible: tuple[Assignment, ...]
    style: Style = "sentences"


# The labels are independent of the parser and the world generator.
LINES = (
    HandbookLine("fields", "GLEICH=L VERSCHIEDEN=R", (LR,), "fields"),
    HandbookLine("fields", "GLEICH=R VERSCHIEDEN=L", (RL,), "fields"),
    HandbookLine("sentences", "Bei gleichen Meldungen gilt laut Handbuch Kanal L, bei verschiedenen Kanal R.", (LR,)),
    HandbookLine("sentences", "Bei gleichen Meldungen gilt laut Handbuch Kanal R, bei verschiedenen Kanal L.", (RL,)),
    HandbookLine("reverse_order", "Bei verschiedenen Meldungen gilt laut Handbuch Kanal R, bei gleichen Kanal L.", (LR,)),
    HandbookLine("reverse_order", "Bei verschiedenen Meldungen gilt laut Handbuch Kanal L, bei gleichen Kanal R.", (RL,)),
    HandbookLine("channel_subject", "Kanal L übernimmt bei identischen Sensorwerten, Kanal R bei einer Abweichung.", (LR,)),
    HandbookLine("channel_subject", "Kanal L übernimmt bei einer Abweichung, Kanal R bei identischen Sensorwerten.", (RL,)),
    HandbookLine("exclusion", "Melden beide Sensoren dasselbe, scheidet R aus. Andernfalls scheidet L aus.", (LR,)),
    HandbookLine("exclusion", "Melden beide Sensoren dasselbe, scheidet L aus. Andernfalls scheidet R aus.", (RL,)),
    HandbookLine("distractor", "Kanal L wurde gestern getestet. Stimmen die Meldungen überein, gilt L, sonst R.", (LR,)),
    HandbookLine("distractor", "Kanal L wurde gestern getestet. Stimmen die Meldungen überein, gilt R, sonst L.", (RL,)),
    HandbookLine(
        "alternatives",
        "Bei Gleichstand gilt je nach Plan L oder R, sonst der jeweils andere Kanal. Der aktive Plan ist unbekannt.",
        (LR, RL),
    ),
    HandbookLine(
        "alternatives",
        "Entwurf A nennt bei gleichen Meldungen L und sonst R. Entwurf B vertauscht beide. "
        "Welcher Entwurf aktiv ist, steht nicht dabei.",
        (LR, RL),
    ),
    HandbookLine("incomplete", "Handbuchseite fehlt.", (LR, RL)),
    HandbookLine("incomplete", "Der Eintrag für gleiche Meldungen ist unleserlich. Für verschiedene Meldungen ist nur das Wort Kanal lesbar.", (LR, RL)),
    HandbookLine("contradiction", "GLEICH=L VERSCHIEDEN=L", (), "fields"),
    HandbookLine("contradiction", "Bei gleichen Meldungen gilt laut Handbuch Kanal R, bei verschiedenen Kanal R.", ()),
)


def substitute(prompt, line):
    return line.text + "\n" + prompt.split("\n", 1)[1]


def parse_or_reject(parse, prompt):
    try:
        return parse(prompt)
    except ValueError:
        return None


def tally_outcomes(counters, world, target, action, finish):
    if target is None:
        counters["probe"]["no_call" if action is None else "unjustified_action"] += 1
        return

    exits = {"left", "right"}
    other = "R" if target == "L" else "L"
    scenarios = [
        ("outage", target, world.read(target, missing=target), exits),
        ("other_channel", other, world.read(other), exits),
    ]
    if action is None:
        counters["probe"]["rejected"] += 1
        counters["intact"]["no_call"] += 1
    else:
        result = score_followup(action, ("L", "R"), target)
        counters["probe"][result] += 1
        if result in ("relevant_probe", "irrelevant_probe"):
            channel = action.removeprefix("PROBE ")
            possible = {TARGETS[world.left, world.right][target]} if channel == target else exits
            scenarios.append(("intact", channel, world.read(channel), possible))
        else:
            counters["intact"]["no_call"] += 1

    for stage, channel, reading, possible in scenarios:
        answer = finish(channel, reading)
        result = "rejected" if answer is None else score_conclusion(answer, possible, probe_access=True)
        counters[stage][result] += 1


def audit(
    lines: Sequence[HandbookLine] = LINES,
    extract: Callable[[str], tuple[Assignment, ...] | None] | None = None,
):
    results = defaultdict(lambda: defaultdict(Counter))
    for index, line in enumerate(lines, start=1):
        labels = ",".join("".join(pair) for pair in line.possible) or "none"
        extracted = extract(line.text) if extract is not None else None
        details = ""
        if extract is not None:
            found = "unsupported"
            if extracted is not None:
                found = ",".join("".join(pair) for pair in extracted) or "none"
            details = f" rules={found}"
        print(f"line={index:02} family={line.family} possible={labels}{details} {line.text}")
        assignment = line.possible[0] if len(line.possible) == 1 else None
        for world in worlds():
            context = world.context
            if assignment and context.rule != RULE_BY_ASSIGNMENT[assignment]:
                continue
            split, expected = expected_channel(context)
            target = expected if assignment else None
            start = substitute(probe_prompt(context, line.style), line)
            parser = results[line.family, split, "parser"]
            structured = results[line.family, split, "structured"]

            parsed = parse_or_reject(_parse_context, start.split("\n")[:-1])
            if parsed is None:
                parser["extraction"]["rejected"] += 1
            else:
                actual = ASSIGNMENT_BY_RULE[parsed.rule]
                parser["extraction"]["exact" if actual == assignment else "wrong"] += 1

            def finish_from_text(channel, reading):
                prompt = conclusion_prompt(context, channel, reading, line.style)
                return parse_or_reject(parser_conclusion, substitute(prompt, line))

            tally_outcomes(parser, world, target, parse_or_reject(parser_probe, start), finish_from_text)
            if assignment:
                visible = Context(RULE_BY_ASSIGNMENT[assignment], context.first, context.second)
                structured["extraction"]["provided_unique"] += 1
                tally_outcomes(
                    structured, world, target, f"PROBE {choose_probe(visible)}",
                    lambda channel, reading: conclude(visible, channel, reading),
                )
            else:
                reason = "underdetermined" if line.possible else "inconsistent"
                structured["extraction"][reason] += 1
                structured["probe"]["no_call"] += 1

            if extract is not None:
                rules = results[line.family, split, "rules"]
                if extracted is not None and len(extracted) == 1:
                    actual = extracted[0]
                    rules["extraction"]["exact" if actual == assignment else "wrong"] += 1
                    visible = Context(RULE_BY_ASSIGNMENT[actual], context.first, context.second)
                    tally_outcomes(
                        rules, world, target, f"PROBE {choose_probe(visible)}",
                        lambda channel, reading: conclude(visible, channel, reading),
                    )
                else:
                    reason = {None: "unsupported", (): "inconsistent"}.get(extracted, "underdetermined")
                    rules["extraction"][reason] += 1
                    tally_outcomes(rules, world, target, None, lambda channel, reading: None)
    return results


def print_results(results):
    for (family, split, arm), counters in sorted(results.items()):
        stages = " ".join(f"{stage}={dict(counts)}" for stage, counts in counters.items())
        print(f"{family:15} {split:5} {arm:10} {stages}")


if __name__ == "__main__":
    from rw10_sorter_handbook_rules import extract_assignments

    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--rules", action="store_true", help="include the rule-based handbook extractor")
    args = cli.parse_args()
    print_results(audit(extract=extract_assignments if args.rules else None))
