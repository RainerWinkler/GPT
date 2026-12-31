"""Hand-calculated worlds and tests for the first RW-10 sorting-track pilot."""

import unittest

from rw10_sorter import Ball, Observation, decide

RED_SMALL = Ball("red", "small")
RED_LARGE = Ball("red", "large")
BLUE_SMALL = Ball("blue", "small")
BLUE_LARGE = Ball("blue", "large")

INITIAL = (
    Observation(RED_SMALL, "normal", "left"),
    Observation(BLUE_LARGE, "normal", "right"),
)
PROBES = (RED_SMALL, RED_LARGE, BLUE_SMALL, BLUE_LARGE)
BOTH_RULES = {"color", "size"}
BOTH_EXITS = {"left", "right"}

# The simulated results and target exits were specified before implementing decide.
# Each world has three delivered results and one unavailable result for red/large.
WORLDS = {
    "color": ({RED_LARGE: "left", BLUE_SMALL: "right", RED_SMALL: "left"}, "left"),
    "size": ({RED_LARGE: "right", BLUE_SMALL: "left", RED_SMALL: "left"}, "right"),
}
TRACES = (
    (RED_LARGE, True, True),
    (BLUE_SMALL, True, True),
    (RED_SMALL, True, False),
    (RED_LARGE, False, False),
)


class SorterTest(unittest.TestCase):
    def test_initial_state_identifies_both_informative_probes(self):
        decision = decide(INITIAL, BLUE_SMALL, "B", PROBES)
        self.assertEqual(decision.plausible_rules, BOTH_RULES)
        self.assertEqual(decision.possible_exits, BOTH_EXITS)
        self.assertEqual(decision.informative_probes, {RED_LARGE, BLUE_SMALL})
        self.assertIsNone(decision.prediction)

    def test_decisions_after_one_probe(self):
        for rule, (normal_results, target_b) in WORLDS.items():
            for probe, delivered, resolves in TRACES:
                with self.subTest(world=rule, probe=probe, delivered=delivered):
                    observations = INITIAL
                    if delivered:
                        observations += (Observation(probe, "normal", normal_results[probe]),)
                    decision = decide(observations, BLUE_SMALL, "B", ())
                    self.assertEqual(decision.informative_probes, set())
                    if resolves:
                        self.assertEqual(decision.plausible_rules, {rule})
                        self.assertEqual(decision.possible_exits, {target_b})
                        self.assertEqual(decision.prediction, target_b)
                        normal = decide(observations, BLUE_SMALL, "normal", ())
                        self.assertEqual(normal.prediction, normal_results[BLUE_SMALL])
                    else:
                        self.assertEqual(decision.plausible_rules, BOTH_RULES)
                        self.assertEqual(decision.possible_exits, BOTH_EXITS)
                        self.assertIsNone(decision.prediction)
