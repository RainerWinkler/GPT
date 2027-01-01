"""Compare relevance rules for one-read evidence routing at fixed validity."""

from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_link_selection import COMPETING
from rw10_sorter_attribution_link_validity import CORPUS as PREVIOUS
from rw10_sorter_attribution_link_validity import evaluate, make_links, select_link, word_match
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-verweisrelevanz.json")
ARMS = ("word_rule", "paraphrase_rule", "scope_rule", "annotated_topic")
PARAPHRASES = ({"schritt", "genehmigt"}, {"arbeitsschritt", "zusage"}, {"handlung", "erlaubt"})
SCOPES = (
    ("für", "diese", "zeile"),
    ("für", "diesen", "vorgang"),
    ("zum", "aktuellen", "eintrag"),
)
DECOY_CONTROLS = ("literal_with_decoy", "covered_with_decoy", "decoy_only")


def paraphrase_match(description):
    tokens = words(description)
    return word_match(description) or any(pair.issubset(tokens) for pair in PARAPHRASES)


def scope_match(description):
    tokens = words(description)
    return any(window in SCOPES for window in zip(tokens, tokens[1:], tokens[2:]))


def scoped_relevance(description):
    return paraphrase_match(description) and scope_match(description)


def make_policies(doc, links, _target, *, relevant_topics):
    text_entries = make_links(doc, links, include_field=True)
    annotated_entries = tuple(
        (doc["anchors"][slot], (topic in relevant_topics, standing))
        for slot, topic, standing, _ in links
    )
    return tuple(
        (arm, entries, partial(select_link, metadata=lambda entry: entry, relevant=match))
        for arm, entries, match in zip(
            ARMS,
            (text_entries, text_entries, text_entries, annotated_entries),
            (word_match, paraphrase_match, scoped_relevance, bool),
            strict=True,
        )
    )


def validate_corpus(data, previous, quoted_words):
    docs, profiles = data["documents"], data["profiles"]
    sources = {doc["source"] for doc in docs}
    assert len(sources) == len(docs) == 4 and len(profiles) == 14
    assert sources.isdisjoint(doc["source"] for doc in previous["documents"])
    assert all(cue_role(words(word)) == label for label, word in quoted_words.items())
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
        assert {topic for topic, desc in topics.items() if word_match(desc)} == {
            "literal", "decoy", "separate_scope",
        }
        assert {topic for topic, desc in topics.items() if paraphrase_match(desc)} == {
            "literal", "covered", "decoy", "separate_scope",
        }
        assert {topic for topic, desc in topics.items() if scope_match(desc)} == {
            "literal", "covered", "novel", "separate_scope",
        }
        assert topics["separate_scope"].startswith(topics["decoy"] + " ")
        assert not any(scoped_relevance(sentence) for sentence in topics["separate_scope"].split("."))
    assert set(data["standing_text"]) == {"active", "withdrawn", "unknown"}
    assert not any(scope_match(desc) for desc in data["standing_text"].values())


def main():
    data = load(CORPUS)
    previous = load(CORPUS.with_name(data["base_corpus"]))
    selection = load(CORPUS.with_name(previous["base_corpus"]))
    followup = load(CORPUS.with_name(selection["base_corpus"]))
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    validate_corpus(data, previous, quoted_words)
    policies = partial(make_policies, relevant_topics=set(data["relevant_topics"]))
    totals, by_profile, by_family = (defaultdict(Counter) for _ in range(3))
    profiles = data["profiles"]
    for doc in data["documents"]:
        fixture = {**doc, "standing_text": data["standing_text"]}
        evaluate(fixture, profiles, quoted_words, followup["evidence_text"],
                 totals, by_profile, by_family, make_policies=policies)

    word, paraphrase, scoped, annotated = (totals[arm] for arm in ARMS)
    states_per_profile = len(data["documents"]) * len(quoted_words) * 2
    for profile in COMPETING:
        assert all(by_profile[arm, profile]["evidence_reads"] == 0 for arm in ARMS)
    assert (annotated["grounded"], annotated["evidence_reads"], annotated["evidence_target"]) == (
        192, 96, 96,
    )
    assert all(totals[arm]["full_reads"] == 208 and totals[arm]["full_clarified"] == 16 for arm in ARMS)
    criterion = (
        scoped["grounded"] - word["grounded"] >= 32
        and scoped["unsupported"] == scoped["alias_unneeded"] == scoped["evidence_wrong"] == 0
    )
    predictions = (
        tuple(totals[arm]["grounded"] for arm in ARMS) == (80, 112, 160, 192)
        and tuple(totals[arm]["selection"] for arm in ARMS) == (24, 24, 36, 48)
        and tuple(totals[arm]["evidence_target"] for arm in ARMS) == (16, 48, 80, 96)
        and tuple(totals[arm]["evidence_wrong"] for arm in ARMS) == (48, 32, 16, 0)
        and tuple(totals[arm]["unsupported"] for arm in ARMS) == (36, 24, 12, 0)
        and tuple(totals[arm]["alias_unneeded"] for arm in ARMS) == (24, 16, 8, 0)
        and all(by_profile["scope_rule", profile]["grounded"] == states_per_profile
                for profile in DECOY_CONTROLS)
        and paraphrase["grounded"] - word["grounded"] == 32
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
