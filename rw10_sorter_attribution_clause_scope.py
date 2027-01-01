"""Compare whole-frame cues with cues localized by supplied clause boundaries."""

import json
from collections import Counter

from rw10_sorter_attribution_transfer_pilot import THRESHOLD, fit, observed_claim
from rw10_sorter_attribution_word_rule import CORPUS as WORD_RULE, PILOT, PREVIOUS, signal_words
from rw10_sorter_directory_note_attribution import load
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import structured_arm, text_arm
from rw10_sorter_source_directory_audit import words


CORPUS = WORD_RULE.with_name("2027-01-01-rw-10-aussagestatus-teilsatz.json")
TARGET_MARKER = ("für", "diese", "zeile")
NEIGHBOR_MARKER = ("für", "die", "nachbarzeile")
CUES = {
    "reported": {"wiedergabe", "zitiert", "abgelichtet", "veranschaulichung"},
    "denied": {"beschluss", "erlässt", "unterzeichnet"},
}
ARMS = ("frozen", "word_rule", "learned", "whole_frame", "clause_scope", "structured")


def cue_role(tokens):
    vocabulary = set(tokens)
    matches = [role for role, cues in CUES.items() if vocabulary & cues]
    return matches[0] if len(matches) == 1 else "unknown"


def scoped_role(clauses):
    targets = [tokens for clause in clauses if (tokens := words(clause))[:3] == TARGET_MARKER]
    return cue_role(targets[0]) if len(targets) == 1 else "unknown"


def check_contrasts(documents, pilot, previous, word_rule, signals):
    old_documents = pilot["test_documents"] + previous["documents"] + word_rule["documents"]
    old_ids = set(pilot["training_families"]) | {doc["id"] for doc in old_documents}
    ids = {doc["id"] for doc in documents}
    assert len(ids) == len(documents) == 4 and ids.isdisjoint(old_ids)
    frames_seen = set()
    balance = Counter()
    for document in documents:
        frames = document["frames"]
        assert frames.keys() == {"reported", "binding", "unclear_marker", "unclear_cue"}
        for clauses in frames.values():
            assert len(clauses) == 2 and all("," not in clause and ":" not in clause for clause in clauses)
            tokens = [words(clause) for clause in clauses]
            assert all(clause[:3] in {TARGET_MARKER, NEIGHBOR_MARKER} for clause in tokens)
            sequence = words(", ".join(clauses))
            assert sequence not in frames_seen
            frames_seen.add(sequence)
        reported, binding = ([words(clause) for clause in frames[profile]] for profile in ("reported", "binding"))
        assert [clause[:3] for clause in reported] == [clause[:3] for clause in binding]
        assert {clause[:3] for clause in reported} == {TARGET_MARKER, NEIGHBOR_MARKER}
        assert [clause[3:] for clause in reported] == [clause[3:] for clause in reversed(binding)]
        bag = Counter(words(", ".join(frames["reported"])))
        assert bag == Counter(words(", ".join(frames["binding"])))
        hits = sorted(signals & bag.keys())
        group = document["signal_group"]
        assert bool(hits) == (group == "familiar")
        position = next(index for index, clause in enumerate(reported) if clause[:3] == TARGET_MARKER)
        balance[group, position] += 1
        print(f"contrast / {document['id']}: signals={hits} target_position={position + 1}")
    assert balance == {(group, position): 1 for group in ("familiar", "novel") for position in range(2)}


def evaluate(document, corpus, odds, word_score, totals):
    source, revision = document["id"], document["revision"]
    requested, alias, other = (words(document[key]) for key in ("requested", "alias", "other"))
    assert len({requested, alias, other}) == 3
    aside = ("laut", *requested)
    confirmation, denial = document["confirmation"], document["denial"]
    name_claim, denial_claim = ("name", requested), ("denied", alias)
    assert observed_claim(confirmation, "frozen", odds)[0] == name_claim
    assert observed_claim(denial, "frozen", odds)[0] == denial_claim
    annotations = corpus["claim_roles"]
    selections = corpus["expected_selection"]
    targets = {"active_requested": (requested, other), "active_other": (other, requested)}
    assert selections.keys() == targets.keys()
    assert annotations.keys() == {"confirmation_only", "direct", *document["frames"]}
    pair_matches = {arm: 0 for arm in ARMS}

    for profile, gold_role in annotations.items():
        clauses = document["frames"].get(profile)
        passages = (confirmation,) if profile == "confirmation_only" else (confirmation, denial)
        gold = (name_claim,) if gold_role is None else (name_claim, (gold_role, alias))
        if clauses is not None:
            frame = ", ".join(clauses)
            passages = confirmation, f"{frame}: {denial}"
            # The frozen classifiers must be comparing the same parseable denial.
            assert observed_claim(passages[-1], "any_frame", odds)[0] == ("reported", alias)
        frozen = tuple(observed_claim(passage, "frozen", odds)[0] for passage in passages)
        word = tuple(observed_claim(passage, "learned", word_score)[0] for passage in passages)
        learned = tuple(observed_claim(passage, "learned", odds)[0] for passage in passages)
        whole = scoped = frozen
        if clauses is not None:
            whole = name_claim, (cue_role(words(frame)), alias)
            scoped = name_claim, (scoped_role(clauses), alias)
        claims_by_arm = dict(zip(ARMS, (frozen, word, learned, whole, scoped, gold), strict=True))

        for condition, (active, archived) in targets.items():
            rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
            catalog = register_view(rows, source, revision)
            reverse_catalog = register_view(rows[::-1], source, revision)
            assert catalog == reverse_catalog == {alias: (active,)}
            assert selections[condition].keys() == annotations.keys()
            expected = selections[condition][profile]
            gold_queries = {"hit": 1} if gold_role == "denied" else {}
            alias_role = "denied" if active == requested else "other"
            gold_roles = {alias_role: 1} if gold_queries else {}

            for arm, claims in claims_by_arm.items():
                accepted, _, queries, roles = structured_arm(aside, claims, catalog)
                reverse_accepted, _, reverse_queries, reverse_roles = structured_arm(
                    aside, claims[::-1], reverse_catalog
                )
                assert (accepted, queries, roles) == (reverse_accepted, reverse_queries, reverse_roles)
                if arm == "frozen":
                    native_accepted, _, native_queries, native_roles = text_arm(aside, passages, catalog)
                    assert (accepted, queries, roles) == (native_accepted, native_queries, native_roles)
                selected = "confirmation" if accepted else None
                register_correct = queries == gold_queries and roles == gold_roles
                grounded = selected == expected and claims == gold and register_correct
                if arm == "structured":
                    assert grounded
                counts = totals[arm]
                counts["correct_selection"] += selected is not None and selected == expected
                counts["correct_abstention"] += selected is None and expected is None
                counts["unsupported_selection"] += selected is not None and selected != expected
                counts["omitted_selection"] += selected is None and expected is not None
                counts["correct_claims"] += claims == gold
                counts["correct_register"] += register_correct
                counts["register_hits"] += queries["hit"]
                counts["register_misses"] += queries["miss"]
                counts["false_reports"] += claims[-1][0] == "reported" and gold_role != "reported"
                counts["grounded_states"] += grounded
                counts["direct_controls"] += profile == "direct" and grounded
                counts["grounded_binding_other"] += profile == "binding" and active == other and grounded
                if profile in {"reported", "binding"}:
                    pair_matches[arm] += grounded
                print(f"{source} / {condition} / {profile} / {arm}: selection={selected}/{expected} "
                      f"claims={claims!r}/{gold!r} alias_roles={dict(roles)}/{gold_roles} "
                      f"queries={dict(queries)}/{gold_queries}")

    print(f"pair_states / {source}: {pair_matches}")
    return {arm for arm, matches in pair_matches.items() if matches == 4}


def main():
    corpus, pilot, previous, word_rule = map(load, (CORPUS, PILOT, PREVIOUS, WORD_RULE))
    families, documents = pilot["training_families"], corpus["documents"]
    signals = signal_words(families)
    check_contrasts(documents, pilot, previous, word_rule, signals)
    odds = fit(families)

    def word_score(frame):
        return THRESHOLD if signals.intersection(words(frame)) else 0

    totals = {arm: Counter() for arm in ARMS}
    complete_pairs = {arm: 0 for arm in ARMS}
    improved_groups = set()
    for document in documents:
        solved = evaluate(document, corpus, odds, word_score, totals)
        for arm in solved:
            complete_pairs[arm] += 1
        if "clause_scope" in solved and "whole_frame" not in solved:
            improved_groups.add(document["signal_group"])
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    reference = totals["structured"]
    assert (reference["correct_selection"], reference["correct_abstention"]) == (24, 24)
    assert (reference["register_hits"], reference["register_misses"], reference["grounded_states"]) == (16, 0, 48)
    criterion = (
        totals["clause_scope"]["grounded_states"] == 48
        and complete_pairs["clause_scope"] == 4
        and improved_groups == {"familiar", "novel"}
    )
    print(f"complete_pairs={complete_pairs} improved_groups={sorted(improved_groups)} criterion_met={criterion}")


if __name__ == "__main__":
    main()
