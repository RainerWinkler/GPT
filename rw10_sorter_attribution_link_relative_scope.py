"""Compare a bounded relative-clause heuristic with existing evidence routing."""

import re
from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_followup_evidence import CORPUS as FOLLOWUP
from rw10_sorter_attribution_link_clause_scope import CORPUS as PREVIOUS
from rw10_sorter_attribution_link_clause_scope import (
    clause_relevance,
    make_policies as clause_policies,
    validate_corpus as validate_previous,
)
from rw10_sorter_attribution_link_relevance import paraphrase_match, scope_match
from rw10_sorter_attribution_link_selection import COMPETING
from rw10_sorter_attribution_link_validity import evaluate, select_link
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-verweisrelativsatz.json")
BASELINE = "clause_backref"
RELATIVE = "clause_backref_relative"
ARMS = ("sentence_local", BASELINE, RELATIVE, "annotated_binding", "annotated_link")
RELATIVE_OPENING = re.compile(r"\s*(?:der|die|das)\s+(?:auf|bei|für|in|neben|unter)\b")


def relative_relevance(description):
    if clause_relevance(description, backrefs=True):
        return True
    for sentence in re.split(r"[.!?]", description):
        pieces = sentence.split(",")
        if len(pieces) != 3 or ";" in sentence:
            continue
        before, aside, after = pieces
        if RELATIVE_OPENING.match(aside.casefold()) and (
            scope_match(before) or scope_match(after)
        ) and paraphrase_match(f"{before} {after}"):
            return True
    return False


def make_policies(doc, links, target):
    sentence, _, backref, annotated, oracle = clause_policies(doc, links, target)
    relative = (
        RELATIVE, backref[1],
        partial(select_link, metadata=lambda entry: entry, relevant=relative_relevance),
    )
    return sentence, backref, relative, annotated, oracle


def validate_corpus(data, previous, base, profiles, quoted_words):
    inherited_profiles = {**base["profiles"], **previous["additional_profiles"]}
    additions = data["additional_profiles"]
    assert set(additions) == {"embedded_row_only", "embedded_topic_only", "embedded_genitive"}
    assert set(inherited_profiles).isdisjoint(additions)
    assert {doc["source"] for doc in data["documents"]}.isdisjoint(
        doc["source"] for doc in previous["documents"]
    )

    # Reuse the predecessor's checks on profiles shared by both experiments.
    inherited_topics = {
        topic for spec in inherited_profiles.values() for _, topic, _, _ in spec["links"]
    }
    inherited_docs = [
        {**doc, "descriptions": {key: value for key, value in doc["descriptions"].items()
                                 if key in inherited_topics}}
        for doc in data["documents"]
    ]
    validate_previous({**previous, "documents": inherited_docs}, base, inherited_profiles, quoted_words)

    topics = {topic for spec in profiles.values() for _, topic, _, _ in spec["links"]}
    for profile, spec in additions.items():
        relevant = profile == "embedded_genitive"
        assert spec["full"] == "current_short" and spec["form"] == "short"
        assert spec["target"] == ("a" if relevant else None)
        assert spec["expected"] == ("adopted" if relevant else "open")
        assert {(topic, standing, payload) for _, topic, standing, payload in spec["links"]} == {
            (profile, "active", "adopted"), ("other", "active", "unresolved"),
        }
        assert {slot for slot, _, _, _ in spec["links"]} == {"a", "b"}
        if relevant:
            assert ("a", profile, "active", "adopted") in map(tuple, spec["links"])

    for doc in data["documents"]:
        descriptions = doc["descriptions"]
        assert set(descriptions) == topics
        positive, positive_units = descriptions["embedded_scope"]
        for contrast in ("embedded_row_only", "embedded_topic_only"):
            negative, units = descriptions[contrast]
            assert Counter(words(positive)) == Counter(words(negative))
            assert all(len(unit) == 2 for unit in units)
            assert ("approval", "current") not in map(tuple, units)
        genitive, genitive_units = descriptions["embedded_genitive"]
        before, _, after = positive.split(",")
        genitive_before, _, genitive_after = genitive.split(",")
        assert (before, after) == (genitive_before, genitive_after)
        assert positive_units[0] == genitive_units[0] == ["approval", "current"]


def main():
    data = load(CORPUS)
    previous = load(PREVIOUS)
    base = load(PREVIOUS.with_name(previous["base_corpus"]))
    followup = load(FOLLOWUP)
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    profiles = {**base["profiles"], **previous["additional_profiles"], **data["additional_profiles"]}
    validate_corpus(data, previous, base, profiles, quoted_words)

    totals, by_profile, by_family = (defaultdict(Counter) for _ in range(3))
    lost_targets = 0
    for doc in data["documents"]:
        fixture = {
            **doc,
            "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
            "standing_text": base["standing_text"],
        }
        family_profiles = defaultdict(Counter)
        evaluate(fixture, profiles, quoted_words, followup["evidence_text"],
                 totals, family_profiles, by_family, make_policies=make_policies)
        for key, counts in family_profiles.items():
            by_profile[key].update(counts)
        for profile in profiles:
            lost_targets += max(
                0, family_profiles[BASELINE, profile]["evidence_target"]
                - family_profiles[RELATIVE, profile]["evidence_target"],
            )

    states_per_profile = len(data["documents"]) * len(quoted_words) * 2
    oracle = totals["annotated_link"]
    assert oracle["grounded"] == len(profiles) * states_per_profile
    assert oracle["evidence_reads"] == oracle["evidence_target"] == 108
    for profile in COMPETING:
        assert all(by_profile[arm, profile]["evidence_reads"] == 0 for arm in ARMS[:-1])
    assert all(totals[arm]["full_reads"] == 216 and totals[arm]["full_clarified"] == 12 for arm in ARMS)

    relative = totals[RELATIVE]
    criterion = (
        relative["grounded"] - totals[BASELINE]["grounded"] >= states_per_profile
        and lost_targets == relative["evidence_wrong"] == relative["unsupported"] == relative["alias_unneeded"] == 0
        and all(by_profile[RELATIVE, profile]["evidence_target"] == states_per_profile
                for profile in ("embedded_scope", "backref", "fronted_backref"))
        and all(by_profile[RELATIVE, profile]["grounded"] == states_per_profile
                for profile in ("embedded_row_only", "embedded_topic_only", "ambiguous", "unrelated"))
    )
    predicted_totals = {
        "grounded": (132, 168, 180, 204, 228),
        "evidence_target": (48, 48, 60, 84, 108),
        "evidence_wrong": (36, 0, 0, 0, 0),
        "unsupported": (27, 0, 0, 0, 0),
        "alias_unneeded": (18, 0, 0, 0, 0),
    }
    predictions = (
        all(tuple(totals[arm][metric] for arm in ARMS) == expected
            for metric, expected in predicted_totals.items())
        and criterion
        and by_profile[RELATIVE, "embedded_genitive"]["evidence_skipped_target"] == states_per_profile
        and by_profile["annotated_binding", "embedded_genitive"]["evidence_target"] == states_per_profile
    )

    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")
        for doc in data["documents"]:
            source = doc["source"]
            print(f"family / {arm} / {source}: {dict(sorted(by_family[arm, source].items()))}")
    print(f"criterion_met={criterion} lost_target_reads={lost_targets}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
