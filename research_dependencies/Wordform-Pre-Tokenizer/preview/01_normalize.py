# Paste this file into the first Python cell.
import re
from collections import namedtuple


CAP_MARKER = "[CAP]"
NOBLANK_MARKER = "[NOBLANK]"
ESCAPE_MARKER = "[ESC]"
CAP_FORMS = {"Wie": "wie", "Was": "was"}
VERB_BASE = "heißen"
VerbRule = namedtuple("VerbRule", ["marker", "form", "prefix", "suffix"])
VERB_RULES = (
    VerbRule("[V1SG]", "heiße", r"\bIch\s+", r"\b"),
    VerbRule("[V2SG]", "heißt", r"\b", r"\b(?=\s+Du\b)"),
)

CAP_PATTERN = re.compile(
    r"\A(\s*)(" + "|".join(re.escape(form) for form in CAP_FORMS) + r")\b"
)
RULE_MARKERS = (CAP_MARKER,) + tuple(rule.marker for rule in VERB_RULES)
RULE_MARKER_PATTERN = "|".join(re.escape(marker) for marker in RULE_MARKERS)
RESERVED_MARKER_PATTERN = (
    RULE_MARKER_PATTERN
    + "|" + re.escape(NOBLANK_MARKER)
    + "|" + re.escape(ESCAPE_MARKER)
)
# A word unit is an optional marker run (possibly escape-led) plus a word.
# The lookbehind keeps the pattern from matching inside a marker's brackets.
WORD_UNIT_PATTERN = re.compile(
    r"(?<![\w\[])((?:" + re.escape(ESCAPE_MARKER) + r")?(?:" + RULE_MARKER_PATTERN + r")*)(\w+)"
)


def wordform_pre_tokenizer_markers():
    """Reserved markers the BPE tokenizer must keep as single special tokens."""
    return list(RULE_MARKERS) + [NOBLANK_MARKER, ESCAPE_MARKER]


def add_blanks(line):
    """Put a blank in front of every word so BPE sees one uniform word start.

    If the original line had no whitespace before the word unit, a [NOBLANK]
    marker is added so wordform_pre_detokenize can remove the artificial blank again.
    """
    def insert(match):
        run, word = match.group(1), match.group(2)
        if run.startswith(ESCAPE_MARKER):
            return match.group(0)
        if match.start() > 0 and line[match.start() - 1].isspace():
            if not run:
                return match.group(0)
            return run + " " + word
        return run + NOBLANK_MARKER + " " + word

    return WORD_UNIT_PATTERN.sub(insert, line)


def wordform_pre_tokenize_line(line):
    """Prepare one line; no rule may cross a line boundary."""
    line = re.sub(RESERVED_MARKER_PATTERN, ESCAPE_MARKER + r"\g<0>", line)
    line = CAP_PATTERN.sub(
        lambda match: match[1] + CAP_MARKER + CAP_FORMS[match[2]], line
    )
    for rule in VERB_RULES:
        pattern = "(" + rule.prefix + ")" + re.escape(rule.form) + rule.suffix
        line = re.sub(pattern, r"\g<1>" + rule.marker + VERB_BASE, line)
    return add_blanks(line)


def wordform_pre_tokenize(text):
    """Prepare a text field; each line is processed independently."""
    return "\n".join(wordform_pre_tokenize_line(line) for line in text.split("\n"))
