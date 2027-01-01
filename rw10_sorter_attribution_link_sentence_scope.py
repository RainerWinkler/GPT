"""Compare whole-description and sentence-local evidence relevance."""

import re
from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_link_relevance import CORPUS as PREVIOUS
from rw10_sorter_attribution_link_relevance import scope_match, scoped_relevance
from rw10_sorter_attribution_link_selection import COMPETING
from rw10_sorter_attribution_link_validity import evaluate, make_links, select_link
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-verweissatzbezug.json")
ARMS = ("whole_description", "sentence_local", "annotated_topic", "annotated_link")


def sentence_relevance(description):
    return any(scoped_relevance(sentence) for sentence in re.split(r"[.!?]", description))


def make_policies(doc, links, target, *, relevant_topics):
    text_entries = make_links(doc, links, include_field=True)
    annotated_entries = tuple(
        (doc["anchors"][slot], (topic in relevant_topics, standing))
        for slot, topic, standing, _ in links
    )
    return (
        (ARMS[0], text_entries, partial(select_link, metadata=lambda entry: entry,
                                      relevant=scoped_relevance)),
        (ARMS[1], text_entries, partial(select_link, metadata=lambda entry: entry,
                                      relevant=sentence_relevance)),
        (ARMS[2], annotated_entries, partial(select_link, metadata=lambda entry: entry,
                                            relevant=bool)),
        (ARMS[3], text_entries, lambda links: target),
    )


def validate_corpus(data, previous, quoted_words):
    docs, profiles = data["documents"], data["profiles"]
    sources = {doc["source"] for doc in docs}
    assert len(sources) == len(docs) == 4 and len(profiles) == 13
    assert sources.isdisjoint(doc["source"] for doc in previous["documents"])
    assert all(cue_role(words(word)) == label for label, word in quoted_words.items())
    assert set(data["relevant_topics"]) == {"direct", "backref", "novel", "covered"}
    assert data["standing_text"] == previous["standing_text"]
    assert not any(scope_match(desc) for desc in data["standing_text"].values())
    for spec in profiles.values():
        links = {slot: (topic, standing, payload) for slot, topic, standing, payload in spec["links"]}
        assert set(links) == {"a", "b"} and len(spec["links"]) == 2
        if spec["target"] is not None:
            topic, standing, payload = links[spec["target"]]
            assert topic in data["relevant_topics"]
            assert standing == "active" and payload == spec["expected"]
            assert spec["full"] == "current_short"
    for doc in docs:
        assert set(doc["anchors"]) == {"a", "b"} and len(set(doc["anchors"].values())) == 2
        topics = doc["topics"]
        assert {topic for topic, desc in topics.items() if scoped_relevance(desc)} == {
            "direct", "same_sentence_decoy", "separate_decoy", "backref", "unrelated", "covered",
        }
        assert {topic for topic, desc in topics.items() if sentence_relevance(desc)} == {
            "direct", "same_sentence_decoy", "covered",
        }
        assert Counter(words(topics["direct"])) == Counter(words(topics["same_sentence_decoy"]))
        assert topics["same_sentence_decoy"].replace(",", ".", 1).casefold() == (
            topics["separate_decoy"].casefold()
        )
        assert topics["backref"].partition(".")[0] == topics["unrelated"].partition(".")[0]


def main():
    data = load(CORPUS)
    previous = load(CORPUS.with_name(data["base_corpus"]))
    validity = load(CORPUS.with_name(previous["base_corpus"]))
    selection = load(CORPUS.with_name(validity["base_corpus"]))
    followup = load(CORPUS.with_name(selection["base_corpus"]))
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    validate_corpus(data, previous, quoted_words)

    policies = partial(make_policies, relevant_topics=set(data["relevant_topics"]))
    totals, by_profile, by_family = (defaultdict(Counter) for _ in range(3))
    for doc in data["documents"]:
        fixture = {**doc, "standing_text": data["standing_text"]}
        evaluate(fixture, data["profiles"], quoted_words, followup["evidence_text"],
                 totals, by_profile, by_family, make_policies=policies)

    whole, sentence, annotated, oracle = (totals[arm] for arm in ARMS)
    assert (oracle["grounded"], oracle["evidence_reads"], oracle["evidence_target"]) == (208, 96, 96)
    for profile in COMPETING:
        assert all(by_profile[arm, profile]["evidence_reads"] == 0 for arm in ARMS[:-1])
    assert all(totals[arm]["full_reads"] == 192 and totals[arm]["full_clarified"] == 16 for arm in ARMS)
    criterion = (
        sentence["grounded"] - whole["grounded"] >= 16
        and sentence["evidence_wrong"] == sentence["unsupported"] == sentence["alias_unneeded"] == 0
        and by_profile["sentence_local", "backref"]["evidence_target"] == 16
    )
    predictions = (
        (whole["grounded"], sentence["grounded"], annotated["grounded"]) == (112, 128, 176)
        and tuple(totals[arm]["evidence_target"] for arm in ARMS) == (48, 32, 64, 96)
        and tuple(totals[arm]["evidence_wrong"] for arm in ARMS) == (48, 16, 0, 0)
        and tuple(totals[arm]["unsupported"] for arm in ARMS) == (36, 12, 0, 0)
        and tuple(totals[arm]["alias_unneeded"] for arm in ARMS) == (24, 8, 0, 0)
        and by_profile["sentence_local", "separate_decoy"]["grounded"] == 16
        and by_profile["sentence_local", "unrelated"]["grounded"] == 16
        and by_profile["sentence_local", "same_sentence_decoy"]["evidence_wrong"] == 16
        and by_profile["sentence_local", "backref"]["evidence_skipped_target"] == 16
    )
    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in data["profiles"]:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")
        for doc in data["documents"]:
            source = doc["source"]
            print(f"family / {arm} / {source}: {dict(sorted(by_family[arm, source].items()))}")
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
