"""Transfer notices written after freezing the two release scope rules."""

from rw10_sorter_release_scope_cases import Template


TRANSFER = {
    "sentence_final_negation": (
        Template(
            "Zuordnung {first} ist nach Prüfung durch die Leitstelle freigegeben, "
            "Zuordnung {second} ist nicht freigegeben.",
            (True, False), 0,
        ),
        Template(
            "Zuordnung {first} ist nach Prüfung durch die Leitstelle nicht freigegeben, "
            "Zuordnung {second} ist freigegeben.",
            (False, True), 1,
        ),
        Template(
            "Zuordnung {first} ist nach Prüfung durch die Leitstelle freigegeben, "
            "Zuordnung {second} ist freigegeben.",
            (True, True), None,
        ),
        Template(
            "Zuordnung {first} ist nach Prüfung durch die Leitstelle nicht freigegeben, "
            "Zuordnung {second} ist nicht freigegeben.",
            (False, False), None,
        ),
    ),
    "fronted_nominal_negation": (
        Template(
            "Eine Freigabe erteilt die Leitstelle für Zuordnung {first}; "
            "keine Freigabe erteilt die Leitstelle nach erneuter Prüfung für Zuordnung {second}.",
            (True, False), 0,
        ),
        Template(
            "Keine Freigabe erteilt die Leitstelle für Zuordnung {first}; "
            "eine Freigabe erteilt die Leitstelle nach erneuter Prüfung für Zuordnung {second}.",
            (False, True), 1,
        ),
        Template(
            "Eine Freigabe erteilt die Leitstelle für Zuordnung {first}; "
            "eine Freigabe erteilt die Leitstelle nach erneuter Prüfung für Zuordnung {second}.",
            (True, True), None,
        ),
        Template(
            "Keine Freigabe erteilt die Leitstelle für Zuordnung {first}; "
            "keine Freigabe erteilt die Leitstelle nach erneuter Prüfung für Zuordnung {second}.",
            (False, False), None,
        ),
    ),
    "different_predicate_scope": (
        Template(
            "Zuordnung {first} ist nicht freigegeben und im Register eingetragen; "
            "Zuordnung {second} ist freigegeben.",
            (False, True), 1,
        ),
        Template(
            "Zuordnung {first} ist freigegeben und im Register eingetragen; "
            "Zuordnung {second} ist nicht freigegeben.",
            (True, False), 0,
        ),
        Template(
            "Zuordnung {first} ist freigegeben und nicht im Register eingetragen; "
            "Zuordnung {second} ist freigegeben.",
            (True, True), None,
        ),
        Template(
            "Nicht zutreffend sind „Zuordnung {first} ist freigegeben“ "
            "und „Zuordnung {second} ist freigegeben“.",
            (False, False), None,
        ),
    ),
}
