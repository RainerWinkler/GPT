import unittest

import torch

from rw7_model import GPTLanguageModel
from typescript_repair.grouping_cases import (
    ACTIONS, EXTENDED_TRAIN_STYLES, EXTENDED_VALIDATION_STYLES, STYLES, TRANSFER_STYLE, all_policies, apply_action,
    challenge_cases, oracle, parse_source, rows_from, source_for, visible_baseline,
)


class GroupingRepairTest(unittest.TestCase):
    def test_controller_edits_only_one_policy_in_each_source_shape(self):
        for style in STYLES:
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

    def test_transfer_cases_keep_source_shape_and_expectations_separate(self):
        self.assertNotIn(TRANSFER_STYLE, EXTENDED_TRAIN_STYLES + EXTENDED_VALIDATION_STYLES)
        cases = challenge_cases(transfer=True)
        self.assertEqual(len({case["id"] for case in cases}), 16)
        for case in cases:
            self.assertEqual(parse_source(case["source"])[0], TRANSFER_STYLE)
            for test in [case["visible"], *case["hidden"]]:
                self.assertEqual(oracle(test["input"], case["policy"]), test["expected"])

    def test_contrast_groups_hold_code_and_visible_test_fixed(self):
        cases = challenge_cases(suite="contrast")
        self.assertEqual(len({case["id"] for case in cases}), 16)
        groups = {case["contrast_id"] for case in cases}
        self.assertEqual(len(groups), 4)
        for key in groups:
            variants = [case for case in cases if case["contrast_id"] == key]
            self.assertCountEqual([case["action"] for case in variants], ACTIONS)
            self.assertEqual(len({case["source"] for case in variants}), 1)
            self.assertNotIn(parse_source(variants[0]["source"])[0], EXTENDED_TRAIN_STYLES + EXTENDED_VALIDATION_STYLES)
            self.assertEqual(len({case["instruction"] for case in variants}), 4)
            for case in variants:
                self.assertEqual(case["visible"], variants[0]["visible"])
                for test in [case["visible"], *case["hidden"]]:
                    self.assertEqual(oracle(test["input"], case["policy"]), test["expected"])

    def test_selected_policy_projection_matches_full_vocabulary_projection(self):
        model = GPTLanguageModel(vocab_size=20, block_size=8, n_embd=12, n_head=3, n_layer=1, dropout=0).eval()
        source = torch.arange(16).reshape(2, 8)
        positions = torch.tensor([[2, 3, 4], [5, 6, 7]])
        labels = [1, 7]
        rows = torch.arange(2).unsqueeze(1)
        with torch.inference_mode():
            features = model.hidden_states(source)[rows, positions]
            projected = torch.nn.functional.linear(features, model.lm_head.weight[labels], model.lm_head.bias[labels])
            logits, _ = model(source)
        torch.testing.assert_close(projected, logits[rows, positions][:, :, labels])
