"""Compare frozen attribution weights with a word rule on new archive documents."""

import json
from collections import Counter
from hashlib import sha256

from rw10_sorter_attribution_transfer_pilot import (
    CORPUS as PILOT,
    PREVIOUS,
    THRESHOLD,
    fit,
    observed_claim,
)
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import structured_arm, text_arm
from rw10_sorter_source_directory_audit import words


CORPUS = PILOT.with_name("2027-01-01-rw-10-aussagestatus-wortregel.json")
ARMS = ("frozen", "word_rule", "learned", "structured")


def signal_words(families):
    reported = Counter()
    other = set()
    for family in families.values():
        for frame in family["reported"]:
            reported.update(set(words(frame)))
        for frame in family["other"]:
            other.update(words(frame))
    return {word for word, count in reported.items() if count >= 2 and word not in other}


def check_split(documents, pilot, previous, signals):
    families = pilot["training_families"]
    assert len(families) == 3
    pilot_docs = pilot["test_documents"]
    old_ids = set(families) | {doc["id"] for doc in pilot_docs + previous["documents"]}
    new_ids = {doc["id"] for doc in documents}
    assert len(new_ids) == len(documents) == 6 and new_ids.isdisjoint(old_ids)
    assert Counter(doc["signal_group"] for doc in documents) == {"familiar": 3, "novel": 3}
    prior_frames = [frame for family in families.values() for group in family.values() for frame in group]
    prior_frames += [doc[key] for doc in pilot_docs for key in ("reported_frame", "control_frame")]
    test_frames = [frame for doc in documents for frame in doc["frames"].values()]
    test_sequences = set(map(words, test_frames))
    assert len(test_sequences) == len(test_frames) == 18
    assert test_sequences.isdisjoint(map(words, prior_frames))
    for document in documents:
        frames = document["frames"]
        assert frames.keys() == {"reported", "binding", "unclear"}
        hits = signals.intersection(words(frames["reported"]))
        assert hits == signals.intersection(words(frames["binding"]))
        assert bool(hits) == (document["signal_group"] == "familiar")
        print(f"signals / {document['id']} / {document['signal_group']}: {sorted(hits)}")


def evaluate(document, corpus, odds, word_score, totals):
    source, revision = document["id"], document["revision"]
    requested, alias, other = (words(document[key]) for key in ("requested", "alias", "other"))
    assert len({requested, alias, other}) == 3
    aside = ("laut", *requested)
    confirmation, denial = document["confirmation"], document["denial"]
    assert observed_claim(confirmation, "frozen", odds)[0] == ("name", requested)
    assert observed_claim(denial, "frozen", odds)[0] == ("denied", alias)
    passages_by_profile = {
        "confirmation_only": (confirmation,),
        "direct": (confirmation, denial),
        **{profile: (confirmation, f"{frame}: {denial}") for profile, frame in document["frames"].items()},
    }
    annotations = corpus["claim_roles"]
    targets = {"active_requested": (requested, other), "active_other": (other, requested)}
    selections = corpus["expected_selection"]
    assert selections.keys() == targets.keys() and annotations.keys() == passages_by_profile.keys()

    for profile, passages in passages_by_profile.items():
        gold_role = annotations[profile]
        gold = (("name", requested),)
        if gold_role is not None:
            gold += ((gold_role, alias),)
        if profile in document["frames"]:
            assert observed_claim(passages[-1], "any_frame", odds)[0] == ("reported", alias)
            assert observed_claim(passages[-1], "frozen", odds)[0] == ("unknown", ())

        for condition, (active, archived) in targets.items():
            rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
            catalog = register_view(rows, source, revision)
            reversed_catalog = register_view(rows[::-1], source, revision)
            assert catalog == reversed_catalog == {alias: (active,)}
            assert selections[condition].keys() == annotations.keys()
            expected = selections[condition][profile]
            gold_queries = {"hit": 1} if gold_role == "denied" else {}
            alias_role = "denied" if active == requested else "other"
            gold_roles = {alias_role: 1} if gold_queries else {}

            for arm, counts in totals.items():
                score = None
                if arm == "structured":
                    claims = gold
                else:
                    reader, scoring = ("learned", word_score) if arm == "word_rule" else (arm, odds)
                    observed = tuple(observed_claim(passage, reader, scoring) for passage in passages)
                    assert observed[::-1] == tuple(
                        observed_claim(passage, reader, scoring) for passage in passages[::-1]
                    )
                    claims = tuple(claim for claim, _ in observed)
                    if arm == "learned":
                        score = observed[-1][1]
                accepted, _, queries, roles = structured_arm(aside, claims, catalog)
                reversed_accepted, _, reversed_queries, reversed_roles = structured_arm(
                    aside, claims[::-1], reversed_catalog
                )
                assert (accepted, queries, roles) == (reversed_accepted, reversed_queries, reversed_roles)
                if arm == "frozen":
                    original_accepted, _, original_queries, original_roles = text_arm(aside, passages, catalog)
                    assert (accepted, queries, roles) == (original_accepted, original_queries, original_roles)
                selected = "confirmation" if accepted else None
                register_correct = queries == gold_queries and roles == gold_roles
                evidence_correct = claims == gold and register_correct
                if arm == "structured":
                    assert selected == expected and evidence_correct
                counts["correct_selection"] += selected is not None and selected == expected
                counts["correct_abstention"] += selected is None and expected is None
                counts["unsupported_selection"] += selected is not None and selected != expected
                counts["omitted_selection"] += selected is None and expected is not None
                counts["correct_claims"] += claims == gold
                counts["correct_register"] += register_correct
                counts["register_hits"] += queries["hit"]
                counts["register_misses"] += queries["miss"]
                counts["false_reports"] += claims[-1][0] == "reported" and gold_role != "reported"
                counts["matched_reports"] += profile == "reported" and selected == expected and evidence_correct
                counts["omitted_reports"] += profile == "reported" and selected is None and expected is not None
                counts["direct_controls"] += profile == "direct" and selected == expected and evidence_correct
                counts["grounded_binding_other"] += (
                    profile == "binding" and condition == "active_other" and selected == expected and evidence_correct
                )
                likelihood = "-" if score is None else f"{float(score):.6f}"
                print(f"{source} / {condition} / {profile} / {arm}: selection={selected}/{expected} "
                      f"claims={claims!r}/{gold!r} alias_roles={dict(roles)}/{gold_roles} "
                      f"queries={dict(queries)}/{gold_queries} odds={likelihood}")


def main():
    paths = (CORPUS, PILOT, PREVIOUS)
    payloads = [path.read_bytes() for path in paths]
    for path, payload in zip(paths, payloads, strict=True):
        print(f"sha256 / {path.name}: {sha256(payload).hexdigest()}")
    corpus, pilot, previous = map(json.loads, payloads)
    families, documents = pilot["training_families"], corpus["documents"]
    signals = signal_words(families)
    print(f"word_rule_signals={sorted(signals)}")
    check_split(documents, pilot, previous, signals)
    odds = fit(families)

    def word_score(frame):
        return THRESHOLD if signals.intersection(words(frame)) else 0

    totals = {arm: Counter() for arm in ARMS}
    gains = []
    for document in documents:
        counts = {arm: Counter() for arm in ARMS}
        evaluate(document, corpus, odds, word_score, counts)
        if counts["learned"]["matched_reports"] == counts["word_rule"]["omitted_reports"] == 2:
            gains.append(document["signal_group"])
        for arm in ARMS:
            totals[arm].update(counts[arm])
            print(f"document / {document['id']} / {arm}: {dict(sorted(counts[arm].items()))}")
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    ref = totals["structured"]
    assert (ref["correct_selection"], ref["correct_abstention"]) == (36, 24)
    assert (ref["register_hits"], ref["register_misses"], ref["correct_register"]) == (24, 0, 60)
    assert (ref["direct_controls"], ref["matched_reports"], ref["grounded_binding_other"]) == (12, 12, 6)
    learned = totals["learned"]
    criterion = (
        len(gains) >= 2 and "novel" in gains
        and learned["unsupported_selection"] == learned["false_reports"] == 0
        and learned["direct_controls"] == 12
    )
    print(f"extra_families={len(gains)} without_signal={gains.count('novel')} "
          f"learned_advantage_criterion_met={criterion}")


if __name__ == "__main__":
    main()
