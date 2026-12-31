"""Unit tests for the notebook preview cells in preview/.

Run from the repository root with: python3 -m unittest discover -s tests
"""
import contextlib
import io
import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PREVIEW_DIR = REPO_ROOT / "preview"


def load_preview():
    """Load both notebook cells into one shared namespace, like a notebook run."""
    namespace = {}
    for name in ("01_normalize.py", "02_restore_and_try.py"):
        code = (PREVIEW_DIR / name).read_text(encoding="utf-8")
        # The second cell prints its examples; keep test output clean.
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(code, name, "exec"), namespace)
    return namespace


PREVIEW = load_preview()
wordform_pre_tokenize = PREVIEW["wordform_pre_tokenize"]
wordform_pre_detokenize = PREVIEW["wordform_pre_detokenize"]

ROUND_TRIP_CASES = [
    # README / demo examples
    "Wie heißt Du?",
    "Was ist Dein Name?",
    "Was ist mein Name?",
    "Ich heiße GPT.",
    # literal markers must survive via [ESC] escaping
    "[CAP] wörtlich",
    "Text mit [V1SG]heißen drin",
    "[ESC][CAP] schon escaped",
    "[NOBLANK] wörtlich",
    "Wie [CAP] und [V2SG] Marker",
    "Was ist [CAP]?",
    "Wie heißt Du? [ESC]",
    "Zwei [V2SG] Marker.",
    # whitespace and empty input
    "  Wie heißt Du?",
    "",
    # word directly after punctuation gets [NOBLANK]
    "Du?Ich heiße.",
    # near-misses that must stay untouched by the rule markers
    "wie heißt du?",
    "Heißt Du?",
    "Wie heißt das?",
    "ich heiße GPT.",
    "WIESO heißt Du das?",
    "Willi heißt Du?",
    "Das ist, was ich meine.",
    "Häuser mit drei haus",
    # marker alone at the end of a field
    "[CAP]",
    # both verb rules in one sentence
    "Ich heiße und wie heißt Du?",
    # multi-line text: each line is processed independently
    "Wie heißt Du? Ich heiße GPT.\nWas ist Dein Name? Mein Name ist GPT.\nWas ist mein Name? Dein Name ist Peter.",
    "Hallo.\nWas ist los?",
    "Das ist alles,\nwas ich sage.",
    "\nWie geht es?",
    "a\n\n  Was ist los?",
    "Wie\nWas",
    "Ende.\n",
    "xWie\nWas",
    "Zeile mit [CAP]\nUnd [V1SG] Marker\nWie geht es?",
    "Ich\nheiße",
    "Er sagt: heißt\nDu kommst?",
    "\n",
    "Zeile mit \r\nWindows-Ende\nWas?",
]

PASS_THROUGH_CASES = [
    "",
    "wie heißt du?",
    "Heißt Du?",
    "ich heiße GPT.",
    "Das ist, was ich meine.",
    "Häuser mit drei haus",
    "WIESO",
    "Willi",
]


class GoldenPreTokenizeTests(unittest.TestCase):
    """Pin the exact prepared representation of the README examples."""

    def test_readme_examples(self):
        self.assertEqual(
            wordform_pre_tokenize("Wie heißt Du?"), "[CAP][NOBLANK] wie [V2SG] heißen Du?"
        )
        self.assertEqual(
            wordform_pre_tokenize("Ich heiße GPT."), "[NOBLANK] Ich [V1SG] heißen GPT."
        )
        self.assertEqual(
            wordform_pre_tokenize("Was ist Dein Name?"), "[CAP][NOBLANK] was ist Dein Name?"
        )

    def test_blank_before_every_word(self):
        self.assertEqual(
            wordform_pre_tokenize("Du?Ich heiße."), "[NOBLANK] Du?[NOBLANK] Ich [V1SG] heißen."
        )

    def test_literal_markers_are_escaped(self):
        self.assertEqual(wordform_pre_tokenize("[CAP] wörtlich"), "[ESC][CAP] wörtlich")
        self.assertEqual(
            wordform_pre_tokenize("[ESC][CAP] x"), "[ESC][ESC][ESC][CAP] x"
        )
        self.assertEqual(wordform_pre_tokenize("[NOBLANK] x"), "[ESC][NOBLANK] x")


class RoundTripTests(unittest.TestCase):
    """wordform_pre_detokenize(wordform_pre_tokenize(text)) == text for every supported and edge case."""

    def test_round_trip(self):
        for case in ROUND_TRIP_CASES:
            with self.subTest(case=case):
                self.assertEqual(wordform_pre_detokenize(wordform_pre_tokenize(case)), case)


class MultiLineTests(unittest.TestCase):
    """Multi-line input: every line start is a field start, rules stay per line."""

    CORPUS = (
        "Wie heißt Du? Ich heiße GPT.\n"
        "Was ist Dein Name? Mein Name ist GPT.\n"
        "Was ist mein Name? Dein Name ist Peter."
    )
    EXPECTED = (
        "[CAP][NOBLANK] wie [V2SG] heißen Du? Ich [V1SG] heißen GPT.\n"
        "[CAP][NOBLANK] was ist Dein Name? Mein Name ist GPT.\n"
        "[CAP][NOBLANK] was ist mein Name? Dein Name ist Peter."
    )

    def test_corpus_golden(self):
        self.assertEqual(wordform_pre_tokenize(self.CORPUS), self.EXPECTED)
        self.assertEqual(wordform_pre_detokenize(self.EXPECTED), self.CORPUS)

    def test_rules_do_not_cross_line_boundaries(self):
        self.assertNotIn("[V1SG]", wordform_pre_tokenize("Ich\nheiße"))
        self.assertNotIn("[V2SG]", wordform_pre_tokenize("Er sagt: heißt\nDu kommst?"))
        self.assertEqual(wordform_pre_detokenize(wordform_pre_tokenize("Ich\nheiße")), "Ich\nheiße")


class PassThroughTests(unittest.TestCase):
    """Unsupported text gets no rule markers, only blank normalization."""

    def test_pass_through(self):
        for case in PASS_THROUGH_CASES:
            with self.subTest(case=case):
                prepared = wordform_pre_tokenize(case)
                for marker in ("[CAP]", "[V1SG]", "[V2SG]"):
                    self.assertNotIn(marker, prepared)
                self.assertEqual(wordform_pre_detokenize(prepared), case)


class RestoreEdgeTests(unittest.TestCase):
    """wordform_pre_detokenize preserves marker sequences it cannot interpret."""

    def test_known_forms(self):
        self.assertEqual(wordform_pre_detokenize("[CAP]wie"), "Wie")
        self.assertEqual(wordform_pre_detokenize("[V2SG]heißen Du?"), "heißt Du?")
        self.assertEqual(wordform_pre_detokenize("[ESC][CAP]"), "[CAP]")
        self.assertEqual(wordform_pre_detokenize("[CAP][NOBLANK] wie"), "Wie")
        self.assertEqual(wordform_pre_detokenize("[V1SG] heißen"), "heiße")
        self.assertEqual(wordform_pre_detokenize("[NOBLANK] Hallo"), "Hallo")

    def test_unknown_sequences_preserved(self):
        self.assertEqual(wordform_pre_detokenize("[CAP]"), "[CAP]")
        self.assertEqual(wordform_pre_detokenize("[CAP][V2SG]heißen"), "[CAP][V2SG]heißen")
        self.assertEqual(wordform_pre_detokenize("[FOO]bar"), "[FOO]bar")


class RestoreModelOutputTests(unittest.TestCase):
    """Model-generated prepared text with permuted or dangling markers."""

    CASES = [
        (
            "[CAP][NOBLANK] wie [V2SG] heißen Du? [NOBLANK] Ich [V1SG] heißen GPT.",
            "Wie heißt Du? Ich heiße GPT.",
        ),
        (
            "[CAP][NOBLANK] was ist Dein Name? [NOBLANK] Mein Name ist GPT.",
            "Was ist Dein Name? Mein Name ist GPT.",
        ),
        (
            "[CAP][NOBLANK] was ist mein Name? [NOBLANK] Dein Name ist Peter.",
            "Was ist mein Name? Dein Name ist Peter.",
        ),
        (
            "[CAP][NOBLANK] wie ist Dein Name? [NOBLANK] Mein Name ist GPT.",
            "Wie ist Dein Name? Mein Name ist GPT.",
        ),
        (
            "[CAP][NOBLANK] wie heißt GPT? [NOBLANK] Ich [V1SG] heißen GPT.",
            "Wie heißt GPT? Ich heiße GPT.",
        ),
        # [NOBLANK] before the marker run instead of after it
        (
            "[NOBLANK] Wer bist Du? [NOBLANK][V1SG] heißen GPT.",
            "Wer bist Du? heiße GPT.",
        ),
        # dangling [NOBLANK] before punctuation is dropped
        ("[CAP][NOBLANK] wie alt bist Du? [NOBLANK].", "Wie alt bist Du? ."),
        # repeated words, trailing dangling [NOBLANK]
        (
            "[NOBLANK] Wo wohnst Du? [NOBLANK] was ist Dein Name?"
            " [NOBLANK] wie [NOBLANK] wie [NOBLANK] wie [NOBLANK]",
            "Wo wohnst Du? was ist Dein Name? wie wie wie ",
        ),
        ("[NOBLANK] 123456 [NOBLANK] Ich [V1SG] heißen GPT.", "123456 Ich heiße GPT."),
    ]

    def test_model_output(self):
        for prepared, expected in self.CASES:
            with self.subTest(prepared=prepared):
                self.assertEqual(wordform_pre_detokenize(prepared), expected)


class MarkersFunctionTests(unittest.TestCase):
    """The reserved marker list is what the BPE tokenizer must special-case."""

    def test_reserved_markers(self):
        self.assertEqual(
            PREVIEW["wordform_pre_tokenizer_markers"](),
            ["[CAP]", "[V1SG]", "[V2SG]", "[NOBLANK]", "[ESC]"],
        )


class DemoExamplesTests(unittest.TestCase):
    """Every JSONL line in the second cell must round-trip in both fields."""

    def test_demo_examples_round_trip(self):
        lines = PREVIEW["example_jsonl"].splitlines()
        self.assertEqual(len(lines), 5)
        for line in lines:
            with self.subTest(line=line):
                original = json.loads(line)
                for field in ("question", "answer"):
                    self.assertEqual(
                        wordform_pre_detokenize(wordform_pre_tokenize(original[field])), original[field]
                    )


class ReproducibilityTests(unittest.TestCase):
    """Identical input must give byte-identical output on every run."""

    def test_pre_tokenize_is_deterministic(self):
        text = "Wie heißt Du? Ich heiße [CAP] und [ESC] mal."
        self.assertEqual(wordform_pre_tokenize(text), wordform_pre_tokenize(text))

    def test_pre_detokenize_is_deterministic(self):
        prepared = wordform_pre_tokenize("Wie heißt Du? Ich heiße [CAP] mal.")
        self.assertEqual(wordform_pre_detokenize(prepared), wordform_pre_detokenize(prepared))


if __name__ == "__main__":
    unittest.main()
