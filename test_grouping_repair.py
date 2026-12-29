import unittest

from typescript_repair.grouping_cases import (
    ACTIONS, all_policies, apply_action, challenge_cases, oracle, parse_source, rows_from, source_for, visible_baseline,
)


class GroupingRepairTest(unittest.TestCase):
    def test_controller_edits_only_one_policy_in_both_source_shapes(self):
        for style in ("buckets", "entries"):
            for policy in all_policies():
                source = source_for(style, policy)
                parsed = parse_source(source)
                self.assertEqual(parsed[2], policy)
                self.assertEqual(apply_action(source, parsed, "keep"), source)
                for action in ACTIONS[1:]:
                    edited = apply_action(source, parsed, action)
                    reparsed = parse_source(edited)
                    differences = {name for name in policy if policy[name] != reparsed[2][name]}
                    self.assertEqual(differences, {action})
                    self.assertEqual(apply_action(edited, reparsed, action), source)

    def test_controller_rejects_source_outside_supported_shapes(self):
        policy = {"order": "first", "duplicates": "keep", "empty": "none"}
        source = source_for("buckets", policy)
        with self.assertRaisesRegex(ValueError, "supported groupRows"):
            parse_source(source + "\nconsole.log('additional code');")

    def test_independent_laws_for_value_order_and_javascript_key_order(self):
        rows = rows_from([("\ue000", "x"), ("😀", "x"), ("😀", "x"), ("😀", "y")])
        policy = {"order": "sorted", "duplicates": "unique", "empty": "none"}
        self.assertEqual(oracle(rows, policy), [{"key": "😀", "values": ["x", "y"]}, {"key": "\ue000", "values": ["x"]}])
        self.assertEqual(oracle([], policy), [])
        self.assertEqual(oracle([], {**policy, "empty": "placeholder"}), [{"key": "unassigned", "values": []}])

    def test_challenge_exercises_each_edit_and_cases_without_visible_failure(self):
        cases = challenge_cases()
        self.assertEqual(len({case["id"] for case in cases}), 16)
        for action in ACTIONS:
            self.assertEqual(sum(case["action"] == action for case in cases), 4)
        blind_repairs = 0
        for case in cases:
            style, _, original = parse_source(case["source"])
            self.assertEqual(style, "entries")
            visible = case["visible"]
            if case["action"] != "keep" and oracle(visible["input"], original) == visible["expected"]:
                blind_repairs += 1
            for hidden in case["hidden"]:
                self.assertEqual(oracle(hidden["input"], case["policy"]), hidden["expected"])
        self.assertEqual(blind_repairs, 6)
        self.assertEqual(visible_baseline({"passed": True}), "keep")
