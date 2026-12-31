"""Transfer notices with separately annotated release and register values."""

from rw10_sorter_release_predicate_rules import PredicateTemplate


TRANSFER = {
    "adjacent": (
        PredicateTemplate(
            "Zuordnung {first} wurde für den Sortierbetrieb freigegeben und steht nicht im Betriebsregister; "
            "Zuordnung {second} wurde für den Sortierbetrieb nicht freigegeben und steht im Betriebsregister.",
            (True, False), 0, (False, True),
        ),
        PredicateTemplate(
            "Zuordnung {first} wurde für den Sortierbetrieb nicht freigegeben und steht im Betriebsregister; "
            "Zuordnung {second} wurde für den Sortierbetrieb freigegeben und steht nicht im Betriebsregister.",
            (False, True), 1, (True, False),
        ),
        PredicateTemplate(
            "Zuordnung {first} wurde für den Sortierbetrieb freigegeben und steht nicht im Betriebsregister; "
            "Zuordnung {second} wurde für den Sortierbetrieb freigegeben und steht nicht im Betriebsregister.",
            (True, True), None, (False, False),
        ),
        PredicateTemplate(
            "Zuordnung {first} wurde für den Sortierbetrieb nicht freigegeben und steht im Betriebsregister; "
            "Zuordnung {second} wurde für den Sortierbetrieb nicht freigegeben und steht im Betriebsregister.",
            (False, False), None, (True, True),
        ),
    ),
    "intervening_phrase": (
        PredicateTemplate(
            "Zuordnung {first} wurde für den Sortierbetrieb freigegeben und steht nicht im Betriebsregister; "
            "Zuordnung {second} wurde nicht für den Sortierbetrieb freigegeben und steht im Betriebsregister.",
            (True, False), 0, (False, True),
        ),
        PredicateTemplate(
            "Zuordnung {first} wurde nicht für den Sortierbetrieb freigegeben und steht im Betriebsregister; "
            "Zuordnung {second} wurde für den Sortierbetrieb freigegeben und steht nicht im Betriebsregister.",
            (False, True), 1, (True, False),
        ),
        PredicateTemplate(
            "Zuordnung {first} wurde für den Sortierbetrieb freigegeben und steht nicht im Betriebsregister; "
            "Zuordnung {second} wurde für den Sortierbetrieb freigegeben und steht nicht im Betriebsregister.",
            (True, True), None, (False, False),
        ),
        PredicateTemplate(
            "Zuordnung {first} wurde nicht für den Sortierbetrieb freigegeben und steht im Betriebsregister; "
            "Zuordnung {second} wurde nicht für den Sortierbetrieb freigegeben und steht im Betriebsregister.",
            (False, False), None, (True, True),
        ),
    ),
}
