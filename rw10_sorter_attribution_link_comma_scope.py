"""Audit the frozen relative-clause heuristic on independent comma clauses."""

import re
from collections import Counter, defaultdict

from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_followup_evidence import CORPUS as FOLLOWUP
from rw10_sorter_attribution_link_clause_scope import annotated_relevance
from rw10_sorter_attribution_link_relative_scope import (
    ARMS, BASELINE, CORPUS as PREVIOUS, RELATIVE, make_policies,
)
from rw10_sorter_attribution_link_selection import COMPETING
from rw10_sorter_attribution_link_sentence_scope import CORPUS as BASE
from rw10_sorter_attribution_link_validity import evaluate
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-verweiskommagrenze.json")
POSITIVE = ("relative", "genitive")
NEGATIVE = ("independent", "periods")
CONTROLS = ("direct", *COMPETING, "full_adopted", "local_pending")


def validate_corpus(data, previous, profiles, quoted_words):
    documents = data["documents"]
    sources = {doc["source"] for doc in documents}
    assert len(sources) == len(documents) == 3
    assert sources.isdisjoint(doc["source"] for doc in previous["documents"])
    assert set(data["profiles"]) == set(POSITIVE + NEGATIVE)
    assert len(quoted_words) == 2
    assert all(cue_role(words(word)) == label for label, word in quoted_words.items())

    for profile in POSITIVE + NEGATIVE:
        spec = profiles[profile]
        assert spec["form"] == "short" and spec["full"] == "current_short"
        assert spec["target"] == ("b" if profile in POSITIVE else None)
        assert spec["expected"] == ("adopted" if profile in POSITIVE else "open")
        assert spec["links"] == [
            ["a", "other", "active", "unresolved"], ["b", profile, "active", "adopted"],
        ]

    topics = {topic for spec in profiles.values() for _, topic, _, _ in spec["links"]}
    for doc in documents:
        descriptions = doc["descriptions"]
        assert set(descriptions) == topics
        assert set(doc["anchors"]) == {"a", "b"} and len(set(doc["anchors"].values())) == 2
        relative, relative_units = descriptions["relative"]
        independent, independent_units = descriptions["independent"]
        periods, period_units = descriptions["periods"]
        genitive, genitive_units = descriptions["genitive"]
        before, middle, after = relative.split(",")
        _, independent_middle, _ = independent.split(",")
        genitive_before, genitive_middle, genitive_after = genitive.split(",")
        assert all(re.fullmatch(r"[^.!?;]+\.", text) for text in (relative, independent, genitive))
        assert words(middle)[:4] == words(independent_middle)[:4]
        assert (before, after) == (genitive_before, genitive_after)
        assert words(genitive_middle)[0] in {"deren", "dessen"}
        assert independent.replace(",", ".").casefold() == periods.casefold()
        assert independent_units == period_units and relative_units == genitive_units
        assert Counter(map(tuple, relative_units)) == {("approval", "current"): 1, ("other", "absent"): 1}
        assert Counter(map(tuple, independent_units)) == {
            ("approval", "other"): 1, ("other", "absent"): 1, ("other", "current"): 1,
        }
        for topic, (_, units) in descriptions.items():
            assert annotated_relevance(units) == (topic in (*POSITIVE, "direct"))


def main():
    data = load(CORPUS)
    base = load(BASE)
    followup = load(FOLLOWUP)
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    profiles = {**data["profiles"], **{name: base["profiles"][name] for name in CONTROLS}}
    validate_corpus(data, load(PREVIOUS), profiles, quoted_words)

    totals, by_profile, by_family = (defaultdict(Counter) for _ in range(3))
    for doc in data["documents"]:
        fixture = {
            **doc,
            "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
            "standing_text": base["standing_text"],
        }
        evaluate(fixture, profiles, quoted_words, followup["evidence_text"],
                 totals, by_profile, by_family, make_policies=make_policies)

    states_per_profile = len(data["documents"]) * len(quoted_words) * 2
    assert totals["annotated_link"]["grounded"] == len(profiles) * states_per_profile
    assert totals["annotated_link"]["evidence_target"] == 5 * states_per_profile
    assert all(totals[arm]["full_reads"] == 9 * states_per_profile
               and totals[arm]["full_clarified"] == states_per_profile for arm in ARMS)
    assert all(by_profile[arm, profile]["evidence_reads"] == 0
               for profile in COMPETING for arm in ARMS[:-1])

    criterion = (
        by_profile[RELATIVE, "relative"]["evidence_target"] == states_per_profile
        and all(by_profile[arm, "independent"]["grounded"] == states_per_profile
                for arm in (BASELINE, "annotated_binding"))
        and all(by_profile[arm, "periods"]["grounded"] == states_per_profile for arm in ARMS)
        and by_profile[RELATIVE, "independent"]["evidence_wrong_status"] > 0
    )
    expected_totals = {
        "grounded": (84, 72, 72, 96, 120),
        "evidence_target": (36, 12, 24, 36, 60),
        "evidence_wrong": (12, 0, 12, 0, 0),
        "evidence_wrong_status": (12, 0, 12, 0, 0),
        "unsupported": (9, 0, 9, 0, 0),
        "alias_unneeded": (6, 0, 6, 0, 0),
    }
    predictions = (
        criterion
        and all(tuple(totals[arm][metric] for arm in ARMS) == expected
                for metric, expected in expected_totals.items())
        and by_profile[RELATIVE, "genitive"]["evidence_skipped_target"] == states_per_profile
        and by_profile["annotated_binding", "genitive"]["evidence_target"] == states_per_profile
    )

    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")
        for doc in data["documents"]:
            source = doc["source"]
            print(f"family / {arm} / {source}: {dict(sorted(by_family[arm, source].items()))}")
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
