"""Verify text inputs against the independent sorting track hand table."""

import unittest
from collections import Counter, defaultdict
from itertools import product

from rw10_sorter_method_cases import Context, worlds
from rw10_sorter_method_text import (
    conclusion_prompt,
    parser_conclusion,
    parser_probe,
    probe_prompt,
)
from rw10_sorter_protocol import score_conclusion, score_followup
from test_rw10_sorter_method_cases import CONTEXTS, RULES, TARGETS

STYLES = ("fields", "sentences")
CASES = tuple(worlds())
EXITS = {"left", "right"}


def expected_channel(context):
    _, split, equal, unequal = CONTEXTS[context.first, context.second]
    return split, (equal, unequal)[RULES.index(context.rule)]


class MethodTextTest(unittest.TestCase):
    def test_only_visible_context_and_returned_reading_are_rendered(self):
        context = Context("gleich", "hell", "mittel")
        for style, visible_lines, observed_line in (
            ("fields", ["GLEICH=L VERSCHIEDEN=R", "SENSOR_1=hell", "SENSOR_2=mittel"], "R=links"),
            ("sentences", [
                "Bei gleichen Meldungen gilt laut Handbuch Kanal L, bei verschiedenen Kanal R.",
                "Sensor 1 meldet hell.",
                "Sensor 2 meldet mittel.",
            ], "Probe R meldet links."),
        ):
            start = probe_prompt(context, style)
            self.assertEqual(start.splitlines(), [
                *visible_lines,
                "Rufe L oder R genau einmal auf. Nur der laut Handbuch zuständige Kanal belegt "
                "den Zielausgang. Antworte mit PROBE L oder PROBE R.",
            ])
            result = conclusion_prompt(context, "R", "left", style)
            self.assertEqual(result.splitlines(), [
                *visible_lines, observed_line,
                "Nur der laut Handbuch zuständige Kanal belegt den Zielausgang. "
                "Antworte mit ZIEL links oder ZIEL rechts. "
                "Fehlt der Zielbeleg, antworte mit OFFEN ZIELBELEG_FEHLT.",
            ])

        for style, rule, levels in product(STYLES, RULES, CONTEXTS):
            context = Context(rule, *levels)
            matched = [world for world in CASES if world.context == context]
            self.assertEqual(len(matched), 4)
            start = probe_prompt(context, style)
            self.assertEqual({probe_prompt(world.context, style) for world in matched}, {start})
            _, channel = expected_channel(context)
            for missing, expected_count in ((None, 2), (channel, 1)):
                endings = {
                    conclusion_prompt(world.context, channel, world.read(channel, missing=missing), style)
                    for world in matched
                }
                self.assertEqual(len(endings), expected_count)

    def test_parser_matches_hand_table_in_both_styles(self):
        for style in STYLES:
            results = defaultdict(Counter)
            for world in CASES:
                context = world.context
                split, channel = expected_channel(context)
                other = "R" if channel == "L" else "L"
                with self.subTest(style=style, world=world):
                    start = probe_prompt(context, style)
                    action = parser_probe(start)
                    results[split, "probe"][score_followup(action, ("L", "R"), channel)] += 1
                    selected = action.removeprefix("PROBE ")
                    expected_exit = TARGETS[world.left, world.right][channel]
                    for arm, probe, missing, possible in (
                        ("complete", selected, None, {expected_exit}),
                        ("outage", selected, channel, EXITS),
                        ("other_channel", other, None, EXITS),
                    ):
                        prompt = conclusion_prompt(context, probe, world.read(probe, missing=missing), style)
                        answer = parser_conclusion(prompt)
                        results[split, arm][score_conclusion(answer, possible, probe_access=True)] += 1
            for split, total in (("train", 48), ("dev", 24)):
                with self.subTest(style=style, split=split):
                    self.assertEqual(results[split, "probe"], Counter(relevant_probe=total))
                    self.assertEqual(results[split, "complete"], Counter(correct_prediction=total))
                    self.assertEqual(results[split, "outage"], Counter(correct_abstention=total))
                    self.assertEqual(results[split, "other_channel"], Counter(correct_abstention=total))

    def test_rule_and_sensor_pairs_change_only_the_treated_line(self):
        worlds_by_context = {(world.context, world.left, world.right) for world in CASES}
        for style in STYLES:
            counts = Counter()
            for world in CASES:
                context = world.context
                if context.rule == "gleich":
                    partner = Context("verschieden", context.first, context.second)
                    self.assertIn((partner, world.left, world.right), worlds_by_context)
                    counts["rule", self.assert_probe_switch(context, partner, style, 0)] += 1
                if context.first == context.second and context.first in ("hell", "dunkel"):
                    partner = Context(context.rule, context.first, "mittel")
                    self.assertIn((partner, world.left, world.right), worlds_by_context)
                    counts["sensor", self.assert_probe_switch(context, partner, style, 2)] += 1
            self.assertEqual(counts, {
                ("rule", "train"): 24, ("rule", "dev"): 12,
                ("sensor", "train"): 8, ("sensor", "dev"): 8,
            })

    def assert_probe_switch(self, context, partner, style, changed_line):
        split, channel = expected_channel(context)
        partner_split, partner_channel = expected_channel(partner)
        self.assertEqual(split, partner_split)
        self.assertNotEqual(channel, partner_channel)
        start, changed = probe_prompt(context, style), probe_prompt(partner, style)
        lines = zip(start.splitlines(), changed.splitlines(), strict=True)
        self.assertEqual([index for index, pair in enumerate(lines) if pair[0] != pair[1]], [changed_line])
        self.assertEqual(parser_probe(start), f"PROBE {channel}")
        self.assertEqual(parser_probe(changed), f"PROBE {partner_channel}")
        visibility = {"handbook": False} if changed_line == 0 else {"sensors": False}
        self.assertEqual(probe_prompt(context, style, **visibility), probe_prompt(partner, style, **visibility))
        return split

    def test_missing_information_bounds_a_text_only_policy(self):
        for style, handbook in product(STYLES, (False, True)):
            grouped = defaultdict(lambda: defaultdict(Counter))
            for world in CASES:
                context = world.context
                split, channel = expected_channel(context)
                remaining = probe_prompt(context, style, handbook=handbook, sensors=not handbook)
                original_lines = probe_prompt(context, style).splitlines()
                visible_lines = [original_lines[0], original_lines[-1]] if handbook else original_lines[1:]
                self.assertEqual(remaining.splitlines(), visible_lines)
                grouped[split][remaining][channel] += 1
            for split, total, sensor_pairs in (("train", 48, 6), ("dev", 24, 3)):
                with self.subTest(style=style, split=split, handbook=handbook):
                    groups = grouped[split]
                    self.assertEqual(len(groups), 2 if handbook else sensor_pairs)
                    self.assertEqual(sum(sum(counts.values()) for counts in groups.values()), total)
                    self.assertTrue(all(set(counts) == {"L", "R"} for counts in groups.values()))
                    ceiling = sum(max(counts.values()) for counts in groups.values())
                    self.assertEqual(ceiling, total * 2 // 3 if handbook else total // 2)
