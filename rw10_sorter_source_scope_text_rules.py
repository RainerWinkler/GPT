"""Recognize explicit source restrictions and exceptions in controlled prose."""

import re
from typing import Literal

from rw10_sorter_source_scope_audit import Scope


Applicability = Literal["applies", "excluded", "unknown"]
AREA = re.compile(r"\bBereich (\w+)\b")
MODE = re.compile(r"\bBetriebsart (\w+)\b")
RESTRICTION = re.compile(r"\b(?:nur|ausschließlich)\b", re.IGNORECASE)
EXCEPTION = re.compile(r"^Ausgenommen\b")


def applicability(text: str, context: Scope, *, skip_unknown: bool = False) -> Applicability:
    restrictions = []
    exceptions = []
    for sentence in text.rstrip(".").split(". "):
        areas = AREA.findall(sentence)
        modes = MODE.findall(sentence)
        restriction = RESTRICTION.search(sentence) is not None
        exception = EXCEPTION.match(sentence) is not None
        if len(areas) != 1 or len(modes) != 1 or restriction == exception:
            if skip_unknown:
                continue
            return "unknown"
        scope = areas[0], modes[0]
        if restriction:
            restrictions.append(scope)
        else:
            exceptions.append(scope)
    if len(restrictions) != 1:
        return "unknown"
    if restrictions[0] != context or context in exceptions:
        return "excluded"
    return "applies"
