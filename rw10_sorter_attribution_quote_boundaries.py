"""Measure the effect of quoted line markers on clause segmentation."""

import re
from collections import Counter

from rw10_sorter_attribution_clause_scope import CUES, scoped_role
from rw10_sorter_attribution_segmentation import BOUNDARY, CORPUS as PREVIOUS, MARKERS
from rw10_sorter_directory_note_attribution import load, named_clause
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import structured_arm
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-zitatgrenzen.json")
QUOTE_PATTERN = r"„[^„“»«]*“|»[^„“»«]*«"
QUOTES_OR_BOUNDARY = re.compile(rf"{QUOTE_PATTERN}|(?P<boundary>{BOUNDARY.pattern})", BOUNDARY.flags)
ARMS = ("frozen", "quote_aware", "annotated_boundaries", "structured")
CONDITIONS = ("active_requested", "active_other")


def split_outside_quotes(frame):
    clauses = []
    start = 0
    for match in QUOTES_OR_BOUNDARY.finditer(frame):
        if match.group("boundary") is not None:
            clauses.append(frame[start:match.start()])
            start = match.end()
    clauses.append(frame[start:])
    return tuple(clauses)


def framed_cases(document):
    opening, closing = document["quotes"]
    joins = document["primary_separator"], document["candidate_separator"]
    if document["target_first"]:
        joins = joins[::-1]
    candidate = 1 if document["target_first"] else 2
    for profile, pair in document["pairs"].items():
        assert pair.keys() == {"real", "quoted"}
        raw_frames = {}
        for variant, case in pair.items():
            clauses = tuple(case["clauses"])
            assert len(clauses) == (3 if variant == "real" else 2)
            assert all(words(clause)[:3] in MARKERS.values() for clause in clauses)
            if variant == "real":
                raw = clauses[0] + joins[0] + clauses[1] + joins[1] + clauses[2]
                assert words(clauses[candidate])[:3] == MARKERS[document["candidate_marker"]]
            else:
                raw = document["primary_separator"].join(clauses)
            assert ":" not in raw and raw.count(opening) == raw.count(closing) == 1
            quote = raw.split(opening)[1].split(closing)[0]
            assert not (set(words(quote)) & set().union(*CUES.values()))
            candidate_count = sum(words(clause)[:3] == MARKERS[document["candidate_marker"]]
                                  for clause in clauses)
            assert candidate_count == (2 if variant == "real" else 1)
            raw_frames[variant] = raw, clauses, case
        real, quoted = (raw_frames[variant][0] for variant in ("real", "quoted"))
        assert real.replace(closing, "") == quoted.replace(closing, "")
        assert real.index(closing) < quoted.index(closing)
        for variant, (raw, clauses, case) in raw_frames.items():
            yield variant, profile, raw, clauses, case


def evaluate(document, controls, totals, groups):
    source, revision = document["id"], document["revision"]
    requested, alias, other = (words(document[key]) for key in ("requested", "alias", "other"))
    assert all((requested, alias, other)) and len({requested, alias, other}) == 3
    aside = ("laut", *requested)
    confirmation, denial = document["confirmation"], document["denial"]
    name_claim, denial_claim = ("name", requested), ("denied", alias)
    observed_name = named_clause(confirmation, track_carrier=True)
    observed_denial = named_clause(denial, track_carrier=True)
    assert (observed_name, observed_denial) == (name_claim, denial_claim)
    cases = list(framed_cases(document))
    assert len({raw for _, _, raw, _, _ in cases}) == len(cases) == 4
    cases.extend(("unframed", profile, None, (), case) for profile, case in controls.items())

    for variant, profile, raw, annotated, case in cases:
        role = case["claim_role"]
        gold = (name_claim,) if role is None else (name_claim, (role, alias))
        observed = (observed_name, observed_denial) if profile == "direct" else (observed_name,)
        claims_by_arm = dict.fromkeys(ARMS, observed)
        claims_by_arm["structured"] = gold
        if raw is not None:
            frame, separator, body = f"{raw}: {denial}".partition(": ")
            inner = named_clause(body, track_carrier=True)
            assert separator and inner == denial_claim
            segments = {
                "frozen": tuple(BOUNDARY.split(frame)),
                "quote_aware": split_outside_quotes(frame),
                "annotated_boundaries": annotated,
            }
            for arm, clauses in segments.items():
                claims_by_arm[arm] = observed_name, (scoped_role(clauses), inner[1])
                exact = clauses == annotated
                totals[arm]["exact_boundaries"] += exact
                groups[variant, arm]["exact_boundaries"] += exact
                print(f"boundaries / {source} / {variant} / {profile} / {arm}: "
                      f"exact={exact} segments={clauses!r}")

        for condition, expected, active, archived in zip(
            CONDITIONS, case["selection"], (requested, other), (other, requested), strict=True
        ):
            rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
            catalog, reverse_catalog = (register_view(entries, source, revision) for entries in (rows, rows[::-1]))
            assert catalog == reverse_catalog == {alias: (active,)}
            gold_queries = {"hit": 1} if role == "denied" else {}
            alias_role = "denied" if condition == "active_requested" else "other"
            gold_roles = {alias_role: 1} if gold_queries else {}
            for arm, claims in claims_by_arm.items():
                accepted, _, queries, roles = structured_arm(aside, claims, catalog)
                reverse_accepted, _, reverse_queries, reverse_roles = structured_arm(
                    aside, claims[::-1], reverse_catalog
                )
                assert (accepted, queries, roles) == (reverse_accepted, reverse_queries, reverse_roles)
                selected = "confirmation" if accepted else None
                register_correct = queries == gold_queries and roles == gold_roles
                grounded = selected == expected and claims == gold and register_correct
                if arm in {"annotated_boundaries", "structured"}:
                    assert grounded
                counts = {
                    "correct_selection": int(selected is not None and selected == expected),
                    "correct_abstention": int(selected is None and expected is None),
                    "unsupported_selection": int(selected is not None and selected != expected),
                    "omitted_selection": int(selected is None and expected is not None),
                    "correct_claims": int(claims == gold),
                    "correct_register": int(register_correct),
                    "register_hits": queries["hit"],
                    "register_misses": queries["miss"],
                    "grounded_states": int(grounded),
                }
                totals[arm].update(counts)
                groups[variant, arm].update(counts)
                print(f"state / {source} / {variant} / {profile} / {condition} / {arm}: "
                      f"selection={selected}/{expected} claims={claims!r}/{gold!r} "
                      f"alias_roles={dict(roles)}/{gold_roles} queries={dict(queries)}/{gold_queries}")


def main():
    corpus, previous = map(load, (CORPUS, PREVIOUS))
    documents = corpus["documents"]
    ids = {document["id"] for document in documents}
    assert len(ids) == len(documents) == 4 and ids.isdisjoint(doc["id"] for doc in previous["documents"])
    marker_groups = Counter((doc["candidate_marker"], doc["target_first"]) for doc in documents)
    assert marker_groups == {(marker, first): 1 for marker in MARKERS for first in (False, True)}
    assert Counter(tuple(doc["quotes"]) for doc in documents) == {("„", "“"): 2, ("»", "«"): 2}
    assert {doc["candidate_separator"] for doc in documents} == {", ", "; ", " – "}
    assert corpus["controls"].keys() == {"confirmation_only", "direct"}
    totals = {arm: Counter() for arm in ARMS}
    groups = {(variant, arm): Counter() for variant in ("real", "quoted", "unframed") for arm in ARMS}
    for document in documents:
        evaluate(document, corpus["controls"], totals, groups)
    reference = totals["structured"]
    assert (reference["correct_selection"], reference["correct_abstention"]) == (24, 24)
    assert (reference["register_hits"], reference["register_misses"], reference["grounded_states"]) == (16, 0, 48)
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    for (variant, arm), counts in groups.items():
        print(f"variant / {variant} / {arm}: {dict(sorted(counts.items()))}")
    criterion = (
        totals["quote_aware"] == totals["annotated_boundaries"]
        and totals["quote_aware"]["exact_boundaries"] == 16
        and all(groups["real", arm]["exact_boundaries"] == 8 for arm in ARMS[:2])
        and groups["quoted", "quote_aware"]["grounded_states"] > groups["quoted", "frozen"]["grounded_states"]
    )
    print(f"criterion_met={criterion}")


if __name__ == "__main__":
    main()
