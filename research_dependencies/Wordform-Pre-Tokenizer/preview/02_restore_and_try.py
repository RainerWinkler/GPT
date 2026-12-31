# Paste this file into the second Python cell and run it after the first.
import json


RESTORE_FORMS = {(CAP_MARKER, base): form for form, base in CAP_FORMS.items()}
RESTORE_FORMS.update({(rule.marker, VERB_BASE): rule.form for rule in VERB_RULES})
RESTORE_PATTERN = re.compile(
    re.escape(ESCAPE_MARKER) + r"(?P<literal>" + RESERVED_MARKER_PATTERN + r")"
    + r"|(?P<nb1>" + re.escape(NOBLANK_MARKER) + r")?(?P<markers>(?:"
    + RULE_MARKER_PATTERN + r")+)(?P<nb2>" + re.escape(NOBLANK_MARKER)
    + r")? (?P<spaced_base>\w+)"
    + r"|(?P<noblank_alone>" + re.escape(NOBLANK_MARKER) + r") (?P<plain_base>\w+)"
    + r"|(?P<adjacent_markers>(?:" + RULE_MARKER_PATTERN + r")+)(?P<base>\w*)"
    + r"|(?P<dangling>" + re.escape(NOBLANK_MARKER) + r")"
)


def wordform_pre_detokenize(text):
    """Restore one text field and preserve unsupported marker sequences.

    Markers may appear in any order around a word when the result is
    unambiguous; a dangling [NOBLANK] (no word after it) is dropped.
    """
    def replace(match):
        literal = match["literal"]
        if literal is not None:
            return literal
        if match["spaced_base"] is not None:
            # A blank between a marker run and a word is always artificial.
            key = (match["markers"], match["spaced_base"])
            return RESTORE_FORMS.get(key, match[0])
        if match["plain_base"] is not None:
            return match["plain_base"]
        if match["dangling"] is not None:
            return ""
        return RESTORE_FORMS.get((match["adjacent_markers"], match["base"]), match[0])

    return RESTORE_PATTERN.sub(replace, text)


example_jsonl = """\
{"question":"Wie heißt Du?","answer":"Ich heiße GPT."}
{"question":"Was ist Dein Name?","answer":"Mein Name ist GPT."}
{"question":"Was ist mein Name?","answer":"Dein Name ist Peter."}
{"question":"Was ist [CAP]?","answer":"[V1SG] bleibt wörtlich."}
{"question":"Wie heißt Du? [ESC]","answer":"Zwei [V2SG] Marker."}
"""

example_count = 0
for line in example_jsonl.splitlines():
    original = json.loads(line)
    prepared = dict(original)
    for field in ("question", "answer"):
        prepared[field] = wordform_pre_tokenize(original[field])
        restored = wordform_pre_detokenize(prepared[field])
        assert restored == original[field], (field, original[field], restored)
    example_count += 1
    print(json.dumps(prepared, ensure_ascii=False))
print(f"all {example_count} examples round-trip exactly")
