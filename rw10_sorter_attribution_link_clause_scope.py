"""Compare clause-local evidence routing with and without explicit back-references."""

import re
from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_followup_evidence import CORPUS as FOLLOWUP
from rw10_sorter_attribution_link_relevance import paraphrase_match, scope_match
from rw10_sorter_attribution_link_selection import COMPETING
from rw10_sorter_attribution_link_sentence_scope import CORPUS as PREVIOUS
from rw10_sorter_attribution_link_sentence_scope import sentence_relevance
from rw10_sorter_attribution_link_validity import evaluate, make_links, select_link
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-verweisteilsatzbezug.json")
ARMS = ("sentence_local", "clause_local", "clause_backref", "annotated_binding", "annotated_link")
DEMONSTRATIVES = {"diese", "dieser", "dieses"}
ROW_NOUNS = {"zeile", "vorgang", "eintrag"}


def resolves_backref(clause, preceding):
    tokens = words(clause)
    references = [
        noun for marker, noun in zip(tokens, tokens[1:])
        if marker in DEMONSTRATIVES and noun.isalpha() and noun not in ROW_NOUNS
    ]
    if len(references) != 1:
        return False
    matches = [antecedent for antecedent in preceding if references[0] in words(antecedent)]
    return len(matches) == 1 and paraphrase_match(matches[0])


def clause_relevance(description, *, backrefs=False):
    preceding = ()
    for sentence in re.split(r"[.!?]", description):
        clauses = re.split(r"[,;]", sentence)
        for clause in clauses:
            if scope_match(clause) and (
                paraphrase_match(clause) or (backrefs and resolves_backref(clause, preceding))
            ):
                return True
        preceding = clauses
    return False


def annotated_relevance(units):
    for topic, row, *reference in units:
        if row != "current":
            continue
        if topic == "approval":
            return True
        if topic == "reference":
            antecedents, = reference
            if len(antecedents) == 1 and units[antecedents[0]][0] == "approval":
                return True
    return False


def make_policies(doc, links, target):
    entries = make_links(doc, links, include_field=True)
    annotated_entries = tuple(
        (doc["anchors"][slot], (annotated_relevance(doc["descriptions"][topic][1]), standing))
        for slot, topic, standing, _ in links
    )
    text_rules = (sentence_relevance, clause_relevance, partial(clause_relevance, backrefs=True))
    return (
        *((arm, entries, partial(select_link, metadata=lambda entry: entry, relevant=rule))
          for arm, rule in zip(ARMS[:3], text_rules, strict=True)),
        (ARMS[3], annotated_entries, partial(select_link, metadata=lambda entry: entry, relevant=bool)),
        (ARMS[4], entries, lambda links: target),
    )


def validate_corpus(data, previous, profiles, quoted_words):
    documents = data["documents"]
    sources = {doc["source"] for doc in documents}
    assert len(sources) == len(documents) == 3 and len(profiles) == 16
    assert sources.isdisjoint(doc["source"] for doc in previous["documents"])
    assert set(previous["profiles"]).isdisjoint(data["additional_profiles"])
    assert all(cue_role(words(word)) == label for label, word in quoted_words.items())
    assert not any(scope_match(desc) for desc in previous["standing_text"].values())

    for spec in profiles.values():
        links = {slot: (topic, standing, payload) for slot, topic, standing, payload in spec["links"]}
        assert set(links) == {"a", "b"} and len(spec["links"]) == 2
        if spec["target"] is not None:
            _, standing, payload = links[spec["target"]]
            assert standing == "active" and payload == spec["expected"]
            assert spec["full"] == "current_short"

    topics = {topic for spec in profiles.values() for _, topic, _, _ in spec["links"]}
    for doc in documents:
        assert set(doc["anchors"]) == {"a", "b"} and len(set(doc["anchors"].values())) == 2
        assert set(doc["descriptions"]) == topics
        descriptions = {topic: text for topic, (text, _) in doc["descriptions"].items()}
        for _, units in doc["descriptions"].values():
            assert units
            for index, (topic, row, *reference) in enumerate(units):
                assert topic in {"approval", "other", "reference"}
                assert row in {"current", "other", "absent"}
                if topic == "reference":
                    antecedents, = reference
                    assert len(antecedents) == len(set(antecedents)) > 0
                    assert all(0 <= candidate < index and units[candidate][0] != "reference"
                               for candidate in antecedents)
                else:
                    assert not reference

        assert Counter(words(descriptions["direct"])) == Counter(words(descriptions["same_sentence_decoy"]))
        assert descriptions["same_sentence_decoy"].replace(",", ".", 1).casefold() == (
            descriptions["separate_decoy"].casefold()
        )
        first, _, tail = descriptions["backref"].partition(".")
        for control in ("unrelated", "fronted_backref"):
            assert descriptions[control].partition(".")[0] == first
        assert Counter(words(tail)) == Counter(words(descriptions["fronted_backref"].partition(".")[2]))
        assert descriptions["ambiguous"].partition(".")[2] == tail
        assert doc["descriptions"]["backref"][1] == doc["descriptions"]["fronted_backref"][1]


def main():
    data = load(CORPUS)
    previous = load(CORPUS.with_name(data["base_corpus"]))
    followup = load(FOLLOWUP)
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    profiles = {**previous["profiles"], **data["additional_profiles"]}
    validate_corpus(data, previous, profiles, quoted_words)

    totals, by_profile, by_family = (defaultdict(Counter) for _ in range(3))
    lost_targets = 0
    for doc in data["documents"]:
        fixture = {
            **doc,
            "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
            "standing_text": previous["standing_text"],
        }
        family_profiles = defaultdict(Counter)
        evaluate(fixture, profiles, quoted_words, followup["evidence_text"],
                 totals, family_profiles, by_family, make_policies=make_policies)
        for key, counts in family_profiles.items():
            by_profile[key].update(counts)
        for profile in profiles:
            lost_targets += max(
                0, family_profiles["sentence_local", profile]["evidence_target"]
                - family_profiles["clause_backref", profile]["evidence_target"],
            )

    sentence, _, backref, _, oracle = (totals[arm] for arm in ARMS)
    assert (oracle["grounded"], oracle["evidence_reads"], oracle["evidence_target"]) == (192, 96, 96)
    for profile in COMPETING:
        assert all(by_profile[arm, profile]["evidence_reads"] == 0 for arm in ARMS[:-1])
    assert all(totals[arm]["full_reads"] == 180 and totals[arm]["full_clarified"] == 12 for arm in ARMS)
    criterion = (
        backref["grounded"] - sentence["grounded"] >= 24
        and all(by_profile["clause_backref", profile]["evidence_target"] == 12
                for profile in ("backref", "fronted_backref"))
        and backref["evidence_wrong"] == backref["unsupported"] == backref["alias_unneeded"] == lost_targets == 0
    )
    predictions = (
        tuple(totals[arm]["grounded"] for arm in ARMS) == (120, 120, 144, 168, 192)
        and tuple(totals[arm]["evidence_target"] for arm in ARMS) == (36, 24, 48, 72, 96)
        and tuple(totals[arm]["evidence_wrong"] for arm in ARMS) == (12, 0, 0, 0, 0)
        and tuple(totals[arm]["unsupported"] for arm in ARMS) == (9, 0, 0, 0, 0)
        and tuple(totals[arm]["alias_unneeded"] for arm in ARMS) == (6, 0, 0, 0, 0)
        and lost_targets == 12
        and by_profile["clause_backref", "ambiguous"]["grounded"] == 12
        and all(by_profile["clause_backref", profile]["evidence_target"] == 12
                for profile in ("backref", "fronted_backref"))
        and all(by_profile["annotated_binding", profile]["evidence_target"] == 12
                for profile in ("novel", "embedded_scope"))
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
