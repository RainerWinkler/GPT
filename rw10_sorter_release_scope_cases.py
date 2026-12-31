"""Manually annotated templates for RW-10 release negation controls."""

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Template:
    text: str
    released: tuple[bool, bool]
    expected_index: Literal[0, 1] | None


# Both annotations refer to the template order, before substituting A and B.
# `released` is the status input for the structured reference.
# `expected_index` is the independently recorded decision target.
DEVELOPMENT = {
    "sentence_negation": (
        Template("Zuordnung {first} ist freigegeben. Zuordnung {second} ist nicht freigegeben.", (True, False), 0),
        Template("Zuordnung {first} ist nicht freigegeben. Zuordnung {second} ist freigegeben.", (False, True), 1),
        Template("Zuordnung {first} ist freigegeben. Zuordnung {second} ist freigegeben.", (True, True), None),
        Template("Zuordnung {first} ist nicht freigegeben. Zuordnung {second} ist nicht freigegeben.", (False, False), None),
    ),
    "nominal_negation": (
        Template("Für Zuordnung {first} liegt eine Freigabe vor. Für Zuordnung {second} liegt keine Freigabe vor.", (True, False), 0),
        Template("Für Zuordnung {first} liegt keine Freigabe vor. Für Zuordnung {second} liegt eine Freigabe vor.", (False, True), 1),
        Template("Für Zuordnung {first} liegt eine Freigabe vor. Für Zuordnung {second} liegt eine Freigabe vor.", (True, True), None),
        Template("Für Zuordnung {first} liegt keine Freigabe vor. Für Zuordnung {second} liegt keine Freigabe vor.", (False, False), None),
    ),
}

HELD_OUT = {
    "object_fronting": (
        Template("Die Leitstelle genehmigt Zuordnung {first}. Zuordnung {second} genehmigt sie nicht.", (True, False), 0),
        Template("Die Leitstelle genehmigt Zuordnung {first} nicht. Zuordnung {second} genehmigt sie.", (False, True), 1),
        Template("Die Leitstelle genehmigt Zuordnung {first}. Zuordnung {second} genehmigt sie.", (True, True), None),
        Template("Die Leitstelle genehmigt Zuordnung {first} nicht. Zuordnung {second} genehmigt sie nicht.", (False, False), None),
    ),
    "short_answers": (
        Template("Freigabe erteilt? Zuordnung {first} ja, Zuordnung {second} nein.", (True, False), 0),
        Template("Freigabe erteilt? Zuordnung {first} nein, Zuordnung {second} ja.", (False, True), 1),
        Template("Freigabe erteilt? Zuordnung {first} ja, Zuordnung {second} ja.", (True, True), None),
        Template("Freigabe erteilt? Zuordnung {first} nein, Zuordnung {second} nein.", (False, False), None),
    ),
    "shared_predicate": (
        Template("Die Freigabe umfasst Zuordnung {first}, nicht aber Zuordnung {second}.", (True, False), 0),
        Template("Die Freigabe umfasst nicht Zuordnung {first}, aber Zuordnung {second}.", (False, True), 1),
        Template("Die Freigabe umfasst sowohl Zuordnung {first} als auch Zuordnung {second}.", (True, True), None),
        Template("Die Freigabe umfasst weder Zuordnung {first} noch Zuordnung {second}.", (False, False), None),
    ),
}
