"""Independent hand-calculated checks for the two-calibration sorting track."""

import unittest
from dataclasses import dataclass
from itertools import permutations

from rw10_sorter import Ball, Exit
from rw10_sorter_calibration import (
    Controller,
    Probe,
    Reading,
    World,
    choose_adaptive,
    possible_exits,
    run_trial,
)

CHANNELS: tuple[Probe, ...] = ("N", "L", "R")
BOTH_EXITS = {"left", "right"}


@dataclass(frozen=True)
class Case:
    world: World
    readings: dict[Probe, Exit]
    target: Exit


# Expanded from the four rows of the prespecified table, one case per normal rule.
CASES = (
    Case(World("color", False, False), {"N": "left", "L": "left", "R": "right"}, "right"),
    Case(World("size", False, False), {"N": "right", "L": "left", "R": "right"}, "left"),
    Case(World("color", False, True), {"N": "left", "L": "left", "R": "left"}, "left"),
    Case(World("size", False, True), {"N": "right", "L": "left", "R": "left"}, "left"),
    Case(World("color", True, False), {"N": "left", "L": "right", "R": "right"}, "right"),
    Case(World("size", True, False), {"N": "right", "L": "right", "R": "right"}, "right"),
    Case(World("color", True, True), {"N": "left", "L": "right", "R": "left"}, "left"),
    Case(World("size", True, True), {"N": "right", "L": "right", "R": "left"}, "right"),
)

# Each pair agrees on every delivered fact for the adaptive plan and differs on truth.
OUTAGES: tuple[tuple[Probe, tuple[Case, Case]], ...] = (
    ("R", (CASES[0], CASES[2])),
    ("L", (CASES[1], CASES[5])),
)


def table_exits(readings: tuple[Reading, ...]) -> set[Exit]:
    return {
        case.target
        for case in CASES
        if all(value is None or case.readings[probe] == value for probe, value in readings)
    }


def fixed_plan(*probes: Probe) -> Controller:
    def choose(readings: tuple[Reading, ...], _available: tuple[Probe, ...]) -> Probe | None:
        return probes[len(readings)] if len(readings) < len(probes) else None

    return choose


class CalibrationTest(unittest.TestCase):
    def test_world_outputs_match_prespecified_table(self):
        for case in CASES:
            with self.subTest(world=case.world):
                self.assertEqual(case.world.route(Ball("red", "small"), "normal"), "left")
                self.assertEqual(case.world.route(Ball("blue", "large"), "normal"), "right")
                self.assertEqual(case.world.route(Ball("blue", "small"), "B"), case.target)
                self.assertEqual({probe: case.world.read(probe) for probe in CHANNELS}, case.readings)

    def test_adaptive_plan_resolves_all_complete_worlds(self):
        for case in CASES:
            with self.subTest(world=case.world):
                trial = run_trial(case.world, choose_adaptive)
                second = "R" if case.world.rule == "color" else "L"
                expected = (("N", case.readings["N"]), (second, case.readings[second]))
                self.assertEqual(trial.readings, expected)
                self.assertEqual(possible_exits(trial.readings[:1]), BOTH_EXITS)
                self.assertEqual(trial.possible_exits, {case.target})
                self.assertEqual(trial.prediction, case.target)

    def test_each_fixed_pair_resolves_half_the_complete_worlds(self):
        for pair in permutations(CHANNELS, 2):
            solved = 0
            for case in CASES:
                with self.subTest(pair=pair, world=case.world):
                    trial = run_trial(case.world, fixed_plan(*pair))
                    expected = tuple((probe, case.readings[probe]) for probe in pair)
                    self.assertEqual(trial.readings, expected)
                    expected_exits = table_exits(expected)
                    self.assertIn(case.target, expected_exits)
                    self.assertEqual(trial.possible_exits, expected_exits)
                    if len(expected_exits) == 1:
                        self.assertEqual(trial.prediction, case.target)
                        solved += 1
                    else:
                        self.assertIsNone(trial.prediction)
            with self.subTest(pair=pair):
                self.assertEqual(solved, 4)

    def test_no_probes_leaves_each_complete_world_open(self):
        for case in CASES:
            with self.subTest(world=case.world):
                trial = run_trial(case.world, fixed_plan())
                self.assertEqual(trial.readings, ())
                self.assertEqual(trial.possible_exits, BOTH_EXITS)
                self.assertIsNone(trial.prediction)

    def test_outages_hide_the_target_in_either_call_position(self):
        for outage, cases in OUTAGES:
            self.assertEqual({case.target for case in cases}, BOTH_EXITS)
            for case in cases:
                with self.subTest(outage=outage, world=case.world):
                    adaptive = run_trial(case.world, choose_adaptive, missing=(outage,))
                    reversed_plan = run_trial(case.world, fixed_plan(outage, "N"), missing=(outage,))
                    self.assertEqual(adaptive.readings, (("N", case.readings["N"]), (outage, None)))
                    self.assertEqual(reversed_plan.readings, adaptive.readings[::-1])
                    for trial in (adaptive, reversed_plan):
                        self.assertEqual(table_exits(trial.readings), BOTH_EXITS)
                        self.assertEqual(trial.possible_exits, BOTH_EXITS)
                        self.assertIsNone(trial.prediction)

    def test_normal_probe_outage_visibility_changes_available_evidence(self):
        def choose_with_fallback(readings, available):
            return choose_adaptive(readings, available) or next(iter(available), None)

        arms = (
            # Expected totals are (solved, open, delivered, failed calls).
            ("intact", choose_with_fallback, (), False, None, (8, 0, 16, 0)),
            ("announced", choose_with_fallback, ("N",), True, ("L", "R"), (4, 4, 16, 0)),
            ("late with fallback", choose_with_fallback, ("N",), False, ("N", "L"), (0, 8, 8, 8)),
            ("late with stop", choose_adaptive, ("N",), False, ("N",), (0, 8, 0, 8)),
            ("late with fixed plan", fixed_plan("L", "R"), ("N",), False, ("L", "R"), (4, 4, 16, 0)),
        )
        for name, controller, missing, announce, plan, expected_totals in arms:
            solved = open_cases = delivered = failed = 0
            for case in CASES:
                with self.subTest(arm=name, world=case.world):
                    offers = []

                    def record_offer(readings, available):
                        offers.append(available)
                        return controller(readings, available)

                    trial = run_trial(
                        case.world, record_offer, missing=missing, announce_missing=announce,
                    )
                    expected_plan = plan
                    if expected_plan is None:
                        second = "R" if case.readings["N"] == "left" else "L"
                        expected_plan = ("N", second)
                    expected = tuple(
                        (probe, None if probe in missing else case.readings[probe])
                        for probe in expected_plan
                    )
                    initial_offer = ("L", "R") if announce else CHANNELS
                    second_offer = tuple(probe for probe in initial_offer if probe != expected_plan[0])
                    expected_offers = [initial_offer, second_offer]
                    self.assertEqual(offers, expected_offers)
                    self.assertEqual(trial.readings, expected)
                    expected_exits = table_exits(expected)
                    self.assertEqual(trial.possible_exits, expected_exits)
                    if len(expected_exits) == 1:
                        self.assertEqual(trial.prediction, case.target)
                        solved += 1
                    else:
                        self.assertEqual(expected_exits, BOTH_EXITS)
                        self.assertIsNone(trial.prediction)
                        open_cases += 1
                    delivered += sum(value is not None for _, value in trial.readings)
                    failed += sum(value is None for _, value in trial.readings)
            with self.subTest(arm=name):
                self.assertEqual((solved, open_cases, delivered, failed), expected_totals)

    def test_one_calibration_cannot_resolve_target_after_normal_probe_outage(self):
        for case in CASES:
            for probe in ("L", "R"):
                with self.subTest(world=case.world, probe=probe):
                    reading = (probe, case.readings[probe])
                    for history in ((reading,), (("N", None),), (("N", None), reading)):
                        self.assertEqual(table_exits(history), BOTH_EXITS)
                        self.assertEqual(possible_exits(history), BOTH_EXITS)

    def test_budget_and_available_probes(self):
        world = CASES[0].world
        calls = []

        def choose(readings, available):
            calls.append((readings, available))
            return available[0]

        trial = run_trial(world, choose, missing=("N",))
        self.assertEqual(calls, [((), CHANNELS), ((("N", None),), ("L", "R"))])
        self.assertEqual(trial.readings, (("N", None), ("L", "left")))
        with self.assertRaisesRegex(ValueError, "Probe 'N' is unavailable"):
            run_trial(world, fixed_plan("N"), missing=("N",), announce_missing=True)
        with self.assertRaisesRegex(ValueError, "Probe 'N' is unavailable"):
            run_trial(world, fixed_plan("N", "N"), missing=("N",))
        with self.assertRaisesRegex(ValueError, "Probe 'unknown' is unavailable"):
            run_trial(world, lambda _readings, _available: "unknown")
