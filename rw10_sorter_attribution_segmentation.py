"""Isolate clause segmentation while keeping status and alias rules fixed."""

import re
from collections import Counter
from itertools import product

from rw10_sorter_attribution_clause_scope import (
    CORPUS as PREVIOUS,
    CUES,
    NEIGHBOR_MARKER,
    TARGET_MARKER,
    scoped_role,
)
from rw10_sorter_directory_note_attribution import load, named_clause
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import structured_arm
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-segmentierung.json")
MARKERS = {"target": TARGET_MARKER, "neighbor": NEIGHBOR_MARKER}
MARKER_PATTERN = "|".join(r"\s+".join(map(re.escape, marker)) for marker in MARKERS.values())
BOUNDARY = re.compile(rf"(?:[,;]|\s+–)\s+(?=(?:{MARKER_PATTERN})\b)", re.IGNORECASE)
ARMS = ("comma", "line_marker", "annotated_boundaries", "structured")
VARIANTS = {
    "plain_comma": (False, False),
    "internal_comma": (True, False),
    "alternative": (False, True),
    "internal_and_alternative": (True, True),
}
PAIR = ("reported", "binding")
CONTROLS = ("confirmation_only", "direct")


def render(document, layout, variant):
    has_insertion, alternative = VARIANTS[variant]
    insertion = document["insertion"] if has_insertion else ""
    separator = document["alternative_separator"] if alternative else ", "
    ordered = layout if document["target_first"] else layout[::-1]
    clauses = tuple(
        f"{' '.join(MARKERS[marker])} {document['predicates'][predicate].format(insertion=insertion)}"
        for marker, predicate in ordered
    )
    clauses = (clauses[0][0].upper() + clauses[0][1:], clauses[1])
    return separator.join(clauses), clauses


def evaluate(document, corpus, totals, variants):
    source, revision = document["id"], document["revision"]
    requested, alias, other = (words(document[key]) for key in ("requested", "alias", "other"))
    assert all((requested, alias, other)) and len({requested, alias, other}) == 3
    aside = ("laut", *requested)
    confirmation, denial = document["confirmation"], document["denial"]
    name_claim, denial_claim = ("name", requested), ("denied", alias)
    observed_name = named_clause(confirmation, track_carrier=True)
    observed_denial = named_clause(denial, track_carrier=True)
    assert observed_name == name_claim and observed_denial == denial_claim
    profiles = corpus["profiles"]
    annotations = corpus["claim_roles"]
    targets = {"active_requested": (requested, other), "active_other": (other, requested)}
    assert corpus["expected_selection"].keys() == targets.keys()
    assert annotations.keys() == {*CONTROLS, *profiles}
    assert all(values.keys() == annotations.keys() for values in corpus["expected_selection"].values())
    assert set(document["predicates"]) == {predicate for layout in profiles.values() for _, predicate in layout}
    insertion = document["insertion"]
    assert insertion.count(",") == 2 and insertion.startswith(", ") and insertion.endswith(",")
    assert not (set(words(insertion)) & set().union(*CUES.values()))
    assert not any(" ".join(marker) in insertion.casefold() for marker in MARKERS.values())
    assert all(predicate.count("{insertion}") == 1 for predicate in document["predicates"].values())

    frames_seen = set()
    for variant, (has_insertion, alternative) in VARIANTS.items():
        reported, binding = (render(document, profiles[profile], variant)[0] for profile in PAIR)
        assert reported != binding and Counter(words(reported)) == Counter(words(binding))
        assert reported.count(",") == 4 * has_insertion + (not alternative)
        assert binding.count(",") == reported.count(",")

    cases = list(product(VARIANTS, profiles)) + [("unframed", profile) for profile in CONTROLS]
    pair_matches = Counter()
    for variant, profile in cases:
        gold_role = annotations[profile]
        gold = (name_claim,) if gold_role is None else (name_claim, (gold_role, alias))
        observed = (observed_name, observed_denial) if profile == "direct" else (observed_name,)
        claims_by_arm = dict.fromkeys(ARMS, observed)
        claims_by_arm["structured"] = gold
        if profile in profiles:
            raw, annotated = render(document, profiles[profile], variant)
            assert raw not in frames_seen and ":" not in raw
            frames_seen.add(raw)
            frame, separator, body = f"{raw}: {denial}".partition(": ")
            inner = named_clause(body, track_carrier=True)
            assert separator and inner == denial_claim
            segments = {
                "comma": tuple(clause.strip() for clause in frame.split(",")),
                "line_marker": tuple(BOUNDARY.split(frame)),
                "annotated_boundaries": annotated,
            }
            for arm, clauses in segments.items():
                claims_by_arm[arm] = observed_name, (scoped_role(clauses), inner[1])
                exact = clauses == annotated
                variants[variant, arm]["exact_boundaries"] += exact
                print(f"boundaries / {source} / {variant} / {profile} / {arm}: exact={exact} segments={clauses!r}")

        for condition, (active, archived) in targets.items():
            rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
            catalog = register_view(rows, source, revision)
            reversed_catalog = register_view(rows[::-1], source, revision)
            assert catalog == reversed_catalog == {alias: (active,)}
            expected = corpus["expected_selection"][condition][profile]
            gold_queries = {"hit": 1} if gold_role == "denied" else {}
            alias_role = "denied" if condition == "active_requested" else "other"
            gold_roles = {alias_role: 1} if gold_queries else {}
            for arm, claims in claims_by_arm.items():
                accepted, _, queries, roles = structured_arm(aside, claims, catalog)
                reverse_accepted, _, reverse_queries, reverse_roles = structured_arm(
                    aside, claims[::-1], reversed_catalog
                )
                assert (accepted, queries, roles) == (reverse_accepted, reverse_queries, reverse_roles)
                selected = "confirmation" if accepted else None
                register_correct = queries == gold_queries and roles == gold_roles
                grounded = selected == expected and claims == gold and register_correct
                if arm in {"annotated_boundaries", "structured"}:
                    assert grounded
                counts = Counter({
                    "correct_selection": selected is not None and selected == expected,
                    "correct_abstention": selected is None and expected is None,
                    "unsupported_selection": selected is not None and selected != expected,
                    "omitted_selection": selected is None and expected is not None,
                    "correct_claims": claims == gold,
                    "correct_register": register_correct,
                    "register_hits": queries["hit"],
                    "register_misses": queries["miss"],
                    "grounded_states": grounded,
                })
                for name, count in counts.items():
                    totals[arm][name] += count
                    variants[variant, arm][name] += count
                if profile in PAIR:
                    pair_matches[variant, arm] += grounded
                print(f"state / {source} / {variant} / {profile} / {condition} / {arm}: "
                      f"selection={selected}/{expected} claims={claims!r}/{gold!r} "
                      f"alias_roles={dict(roles)}/{gold_roles} queries={dict(queries)}/{gold_queries}")

    for (variant, arm), matches in pair_matches.items():
        variants[variant, arm]["complete_pairs"] += matches == 4


def main():
    corpus, previous = map(load, (CORPUS, PREVIOUS))
    documents = corpus["documents"]
    ids = {document["id"] for document in documents}
    assert len(ids) == len(documents) == 4 and ids.isdisjoint(doc["id"] for doc in previous["documents"])
    assert Counter((doc["alternative_separator"], doc["target_first"]) for doc in documents) == {
        (separator, first): 1 for separator, first in product(("; ", " – "), (False, True))
    }
    assert set(corpus["profiles"]) == {*PAIR, "unclear_marker", "unclear_cue"}
    totals = {arm: Counter() for arm in ARMS}
    variants = {(variant, arm): Counter() for variant, arm in product((*VARIANTS, "unframed"), ARMS)}
    for document in documents:
        evaluate(document, corpus, totals, variants)
    reference = totals["structured"]
    assert (reference["correct_selection"], reference["correct_abstention"]) == (60, 84)
    assert (reference["register_hits"], reference["register_misses"], reference["grounded_states"]) == (40, 0, 144)
    assert all(variants["plain_comma", arm]["exact_boundaries"] == 16 for arm in ARMS[:2])
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    for (variant, arm), counts in variants.items():
        print(f"variant / {variant} / {arm}: {dict(sorted(counts.items()))}")
    gains = {
        variant for variant in VARIANTS if
        variants[variant, "line_marker"]["complete_pairs"] > variants[variant, "comma"]["complete_pairs"]
    }
    criterion = (
        totals["line_marker"]["grounded_states"] == 144
        and totals["line_marker"]["unsupported_selection"] == 0
        and all(variants[variant, "line_marker"]["exact_boundaries"] == 16 for variant in VARIANTS)
        and gains == VARIANTS.keys() - {"plain_comma"}
    )
    print(f"criterion_met={criterion} pair_gains={sorted(gains)}")


if __name__ == "__main__":
    main()
