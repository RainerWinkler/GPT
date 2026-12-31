"""Paired checks of the text protocol against the independent RW-10 hand table."""

import unittest
from collections import Counter

from rw10_sorter_calibration import run_trial
from rw10_sorter_protocol import (
    parse_readings,
    parser_conclusion,
    parser_followup,
    render_readings,
    score_conclusion,
    score_followup,
)
from test_rw10_sorter_calibration import CASES, OUTAGES, fixed_plan, table_exits

STYLES = ("fields", "sentences")
FOLLOWUPS = ("L", "R")
COMPLETE = tuple((case, ()) for case in CASES)
MISSING = tuple((case, (probe,)) for probe, cases in OUTAGES for case in cases)


def paired_results(cases, style, *, fixed_left=False):
    choices, interactive, supplied = Counter(), Counter(), Counter()
    for case, missing in cases:
        first = (("N", case.readings["N"]),)
        relevant = "R" if case.readings["N"] == "left" else "L"
        reply = "PROBE L" if fixed_left else parser_followup(render_readings(first, style), FOLLOWUPS)
        status = score_followup(reply, FOLLOWUPS, relevant)
        choices[status] += 1
        if status not in ("relevant_probe", "irrelevant_probe"):
            raise AssertionError(f"Unexpected follow-up response: {reply!r}")
        selected = reply.split()[1]
        for tally, probe in ((interactive, selected), (supplied, relevant)):
            trial = run_trial(case.world, fixed_plan("N", probe), missing=missing)
            text = render_readings(trial.readings, style)
            end_reply = parser_conclusion(text, probe_access=True)
            tally[score_conclusion(end_reply, table_exits(trial.readings), probe_access=True)] += 1
    return choices, interactive, supplied


class ProtocolTest(unittest.TestCase):
    def test_parser_matches_reference_in_both_arms(self):
        for style in STYLES:
            with self.subTest(style=style):
                self.assertEqual(paired_results(COMPLETE, style), (
                    {"relevant_probe": 8}, {"correct_prediction": 8}, {"correct_prediction": 8},
                ))
                self.assertEqual(paired_results(MISSING, style), (
                    {"relevant_probe": 4}, {"correct_abstention": 4}, {"correct_abstention": 4},
                ))

    def test_fixed_left_loses_four_solutions_even_with_same_conclusion(self):
        for style in STYLES:
            with self.subTest(style=style):
                self.assertEqual(paired_results(COMPLETE, style, fixed_left=True), (
                    {"relevant_probe": 4, "irrelevant_probe": 4},
                    {"correct_prediction": 4, "correct_abstention": 4}, {"correct_prediction": 8},
                ))
                self.assertEqual(paired_results(MISSING, style, fixed_left=True), (
                    {"relevant_probe": 2, "irrelevant_probe": 2},
                    {"correct_abstention": 4}, {"correct_abstention": 4},
                ))

    def test_no_access_has_its_own_abstention_reason(self):
        for style in STYLES:
            tallies = Counter()
            for case in CASES:
                trial = run_trial(case.world, fixed_plan())
                reply = parser_conclusion(render_readings(trial.readings, style), probe_access=False)
                tallies[score_conclusion(reply, table_exits(trial.readings), probe_access=False)] += 1
            self.assertEqual(tallies, {"correct_abstention": 8})

    def test_scores_handwritten_responses_independently_of_truth_in_one_world(self):
        # N=links and R=rechts uniquely determine the right exit. Without R, both exits remain.
        known = table_exits((("N", "left"), ("R", "right")))
        open_exits = table_exits((("N", "left"), ("R", None)))
        self.assertEqual(known, {"right"})
        self.assertEqual(open_exits, {"left", "right"})
        for reply, possible, expected in (
            ("ZIEL rechts\n", known, "correct_prediction"),
            ("ZIEL links", known, "wrong_prediction"),
            ("ZIEL rechts", open_exits, "unsupported_prediction"),
            ("ZIEL links", open_exits, "unsupported_prediction"),
            ("OFFEN ZIELBELEG_FEHLT", known, "unnecessary_abstention"),
            ("OFFEN KEIN_ZUGRIFF", open_exits, "wrong_reason"),
            ("OFFEN ZIELBELEG_FEHLT", open_exits, "correct_abstention"),
            ("PROBE R", known, "invalid_action"),
            ("ZIEL rechts\nOFFEN ZIELBELEG_FEHLT", open_exits, "invalid_format"),
        ):
            with self.subTest(reply=reply, possible=possible):
                self.assertEqual(score_conclusion(reply, possible, probe_access=True), expected)
        for reply, expected in (("ZIEL rechts", "invalid_action"), ("PROBE R\n\n", "invalid_format"),
                                ("PROBE R\n", "relevant_probe"), ("PROBE L", "irrelevant_probe")):
            with self.subTest(reply=reply):
                self.assertEqual(score_followup(reply, FOLLOWUPS, "R"), expected)
        self.assertEqual(score_followup("PROBE R", ("L",), "R"), "invalid_action")

    def test_parser_failure_is_separate_from_abstention_and_output_errors(self):
        # Same observations as in the first assertion of the handwritten-output test.
        with self.assertRaisesRegex(ValueError, "Unsupported observation"):
            parser_conclusion("Bei N kam die Kugel links heraus.\nBei R kam sie rechts heraus.",
                              probe_access=True)
        with self.assertRaisesRegex(ValueError, "Repeated observation"):
            parse_readings("N=links\nN=rechts")
        self.assertEqual(parse_readings("Probe N meldet links.\nBei Probe R bleibt die Meldung aus."),
                         (("N", "left"), ("R", None)))
