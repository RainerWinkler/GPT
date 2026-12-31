"""Compare the practice worlds and policies to hand-calculated expectations."""

import unittest
from collections import Counter
from itertools import product

from rw10_sorter_method_cases import Context, World, choose_probe, conclude, worlds
from rw10_sorter_protocol import score_conclusion, score_followup

# Independent handbook and split table. Groups are unordered sensor pairs.
CONTEXTS = {
    ("hell", "hell"): ("HH", "train", "L", "R"),
    ("hell", "mittel"): ("HM", "train", "R", "L"),
    ("hell", "dunkel"): ("DH", "train", "R", "L"),
    ("mittel", "hell"): ("HM", "train", "R", "L"),
    ("mittel", "mittel"): ("MM", "train", "L", "R"),
    ("mittel", "dunkel"): ("DM", "dev", "R", "L"),
    ("dunkel", "hell"): ("DH", "train", "R", "L"),
    ("dunkel", "mittel"): ("DM", "dev", "R", "L"),
    ("dunkel", "dunkel"): ("DD", "dev", "L", "R"),
}
TARGETS = {
    ("left", "left"): {"L": "left", "R": "left"},
    ("left", "right"): {"L": "left", "R": "right"},
    ("right", "left"): {"L": "right", "R": "left"},
    ("right", "right"): {"L": "right", "R": "right"},
}
RULES = ("gleich", "verschieden")


class MethodCasesTest(unittest.TestCase):
    def test_worlds_groups_and_channel_readings(self):
        expected = {
            World(Context(rule, *levels), *outlets)
            for rule, levels, outlets in product(RULES, CONTEXTS, TARGETS)
        }
        cases = tuple(worlds())
        self.assertCountEqual(cases, expected)
        for world in cases:
            context = world.context
            group, split, *channels = CONTEXTS[context.first, context.second]
            with self.subTest(world=world):
                self.assertEqual((context.group, context.split), (group, split))
                self.assertEqual(choose_probe(context), channels[RULES.index(context.rule)])
                for channel, outlet in TARGETS[world.left, world.right].items():
                    self.assertEqual(world.read(channel), outlet)
                    self.assertIsNone(world.read(channel, missing=channel))
                    other = "R" if channel == "L" else "L"
                    self.assertEqual(world.read(channel, missing=other), outlet)

    def test_observation_pairs_change_the_selected_channel_within_each_rule_and_split(self):
        for rule, first in product(RULES, ("hell", "dunkel")):
            matching = Context(rule, first, first)
            mismatching = Context(rule, first, "mittel")
            with self.subTest(rule=rule, first=first):
                self.assertEqual(matching.split, mismatching.split)
                self.assertNotEqual(choose_probe(matching), choose_probe(mismatching))
        for first, second in CONTEXTS:
            equal = Context("gleich", first, second)
            unequal = Context("verschieden", first, second)
            with self.subTest(first=first, second=second):
                self.assertEqual(equal.group, unequal.group)
                self.assertNotEqual(choose_probe(equal), choose_probe(unequal))

    def test_paired_readings_change_the_target_and_paired_outages_leave_it_open(self):
        for rule, levels, distractor in product(RULES, CONTEXTS, ("left", "right")):
            context = Context(rule, *levels)
            *_, probe_1, probe_2 = CONTEXTS[levels]
            channel = probe_1 if rule == "gleich" else probe_2
            with self.subTest(context=context, distractor=distractor):
                for outlet, reply in (("left", "links"), ("right", "rechts")):
                    outlets = (outlet, distractor) if channel == "L" else (distractor, outlet)
                    world = World(context, *outlets)
                    self.assertEqual(conclude(context, channel, world.read(channel)), f"ZIEL {reply}")
                    self.assertEqual(
                        conclude(context, channel, world.read(channel, missing=channel)),
                        "OFFEN ZIELBELEG_FEHLT",
                    )

    def test_policy_comparison(self):
        cases = tuple(worlds())
        for split, total, best_fixed_by_rule in (("train", 48, 32), ("dev", 24, 16)):
            resolved_by_policy = {}
            for policy in ("adaptive", "LL", "RR", "LR", "RL"):
                for outage in (False, True):
                    probes, conclusions = Counter(), Counter()
                    for world in cases:
                        context = world.context
                        _, expected_split, *channels = CONTEXTS[context.first, context.second]
                        if expected_split != split:
                            continue
                        rule_index = RULES.index(context.rule)
                        target_channel = channels[rule_index]
                        channel = choose_probe(context) if policy == "adaptive" else policy[rule_index]
                        reading = world.read(channel, missing=target_channel if outage else None)
                        possible = {"left", "right"}
                        if not outage and channel == target_channel:
                            possible = {TARGETS[world.left, world.right][target_channel]}
                        probes[score_followup(f"PROBE {channel}", ("L", "R"), target_channel)] += 1
                        reply = conclude(context, channel, reading)
                        conclusions[score_conclusion(reply, possible, probe_access=True)] += 1
                    with self.subTest(split=split, policy=policy, outage=outage):
                        self.assertEqual(probes["relevant_probe"] + probes["irrelevant_probe"], total)
                        resolved = 0 if outage else probes["relevant_probe"]
                        self.assertEqual(conclusions, Counter(
                            correct_prediction=resolved,
                            correct_abstention=total - resolved,
                        ))
                    if not outage:
                        resolved_by_policy[policy] = conclusions["correct_prediction"]
            with self.subTest(split=split):
                self.assertEqual(resolved_by_policy, {
                    "adaptive": total,
                    "LL": total // 2,
                    "RR": total // 2,
                    "LR": total - best_fixed_by_rule,
                    "RL": best_fixed_by_rule,
                })
