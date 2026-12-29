import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from typescript_repair.language_model import apply_policy
from typescript_repair.language_pipeline import repair_tests, repair_text
from typescript_repair.pipeline import repair_file
from typescript_repair.repair_cases import apply_action, parse_source


class TypeScriptRepairTest(unittest.TestCase):
    source = (
        "export function selectInRange(values: number[]): number[] {\r\n"
        "    return values.filter(value => value > -9 && value < 13);\r\n}\r\n"
    )

    def test_action_changes_only_selected_comparator(self):
        match, lower, upper = parse_source(self.source)
        self.assertEqual((lower, upper), (-9, 13))
        fixed = apply_action(self.source, match, "include_lower")
        self.assertEqual(fixed, self.source.replace("> -9", ">= -9"))
        self.assertIsNone(apply_action(fixed, parse_source(fixed)[0], "include_lower"))

    def test_source_with_additional_code_is_rejected_before_loading_model(self):
        with TemporaryDirectory(dir=Path(__file__).parent) as directory:
            source = Path(directory) / "input.ts"
            output = Path(directory) / "output.ts"
            source.write_text(self.source + '\nconsole.log("extra");', encoding="utf-8")
            with patch("typescript_repair.pipeline.load") as load:
                result = repair_file(Path(directory), source, output)
            self.assertEqual(result["status"], "abstained")
            self.assertFalse(output.exists())
            load.assert_not_called()

    def test_failed_behavior_check_prevents_publication(self):
        with TemporaryDirectory(dir=Path(__file__).parent) as directory:
            source = Path(directory) / "input.ts"
            output = Path(directory) / "output.ts"
            source.write_bytes(self.source.encode())
            model = Mock()
            model.predict.return_value = ["include_lower"]
            with patch("typescript_repair.pipeline.load", return_value=(model, 1)):
                with patch("typescript_repair.pipeline.verify_programs") as verify:
                    verify.return_value = {"candidate": [{"name": "upper", "passed": False}]}
                    result = repair_file(Path(directory), source, output)
            self.assertEqual(result["status"], "abstained")
            candidate, _ = verify.call_args.args[1]["candidate"]
            self.assertEqual(candidate, self.source.replace("> -9", ">= -9"))
            self.assertFalse(output.exists())

    def test_instruction_policy_can_change_both_comparators(self):
        match, lower, upper = parse_source(self.source)
        closed = apply_policy(self.source, match, "closed")
        self.assertEqual(closed, self.source.replace("> -9", ">= -9").replace("< 13", "<= 13"))
        tests = repair_tests(lower, upper, "right-closed")
        self.assertEqual(tests[0]["expected"], [upper])

    def test_expected_policy_is_independent_of_model_input(self):
        with TemporaryDirectory(dir=Path(__file__).parent) as directory:
            path = Path(directory)
            source = path / "input.ts"
            output = path / "output.ts"
            source.write_bytes(self.source.encode())
            model = Mock()
            model.encode.return_value = [1, 2, 3]
            model.predict.return_value = "open"
            with patch("typescript_repair.language_pipeline.load_language", return_value=model):
                result = repair_text(path, source, "Beide Grenzen einschließen.", "Notes", "closed", output)
            model.encode.assert_called_once_with(self.source, "Beide Grenzen einschließen.", "Notes")
            self.assertEqual(result["status"], "abstained")
            self.assertFalse(output.exists())
