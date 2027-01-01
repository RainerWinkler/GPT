"""Test learned attribution frames with a fixed revision-aware reader."""

import json
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import prod

from rw10_sorter_directory_note_attribution import named_clause
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import CORPUS as PREVIOUS, structured_arm, text_arm
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-transfer.json")
THRESHOLD = 3
ARMS = ("frozen", "any_frame", "learned", "structured")


def fit(families):
    counts = {"reported": Counter(), "other": Counter()}
    for family in families.values():
        assert family.keys() == counts.keys()
        for role, frames in family.items():
            assert len(frames) == 2
            for frame in frames:
                counts[role].update(words(frame))
    reported, other = counts.values()
    vocab = reported.keys() | other.keys()
    totals = {role: counts[role].total() + len(vocab) for role in counts}
    ratios = {
        word: Fraction((reported[word] + 1) * totals["other"],
                       (other[word] + 1) * totals["reported"])
        for word in vocab
    }

    def odds(frame):
        return prod((ratios[word] for word in words(frame) if word in ratios), start=Fraction(1))

    print(f"fit: families={len(families)} frames={4 * len(families)} "
          f"vocabulary={len(vocab)} stored_likelihood_ratios={len(ratios)} threshold={THRESHOLD}")
    return odds


def observed_claim(passage, arm, odds):
    claim = named_clause(passage, track_carrier=True)
    if claim is not None:
        return claim, None
    frame, separator, body = passage.partition(": ")
    if separator and "„" not in frame:
        inner = named_clause(body, track_carrier=True)
        if inner is not None and inner[0] == "denied":
            score = odds(frame) if arm == "learned" else None
            if arm == "any_frame" or (score is not None and score >= THRESHOLD):
                return ("reported", inner[1]), score
            if arm == "learned":
                return ("unknown", inner[1]), score
    return ("unknown", ()), None


def evaluate(document, odds, totals):
    source, revision = document["id"], document["revision"]
    requested, alias, archived = (words(document[key])
                                  for key in ("requested", "alias", "archived_target"))
    assert len({requested, alias, archived}) == 3
    aside = ("laut", *requested)
    rows = ((source, revision, alias, requested), (source, revision - 1, alias, archived))
    active = register_view(rows, source, revision)
    assert active == register_view(rows[::-1], source, revision) == {alias: (requested,)}
    confirmation, denial = document["confirmation"], document["denial"]
    assert named_clause(confirmation, track_carrier=True) == ("name", requested)
    assert named_clause(denial, track_carrier=True) == ("denied", alias)
    profiles = {
        "direct": (denial, "denied"),
        "reported": (f"{document['reported_frame']}: {denial}", "reported"),
        "control": (f"{document['control_frame']}: {denial}", document["control_role"]),
        "confirmation_only": (None, None),
    }
    expected_selections = document["expected_selection"]
    assert profiles.keys() == expected_selections.keys()

    for profile, (counterpassage, gold_role) in profiles.items():
        passages = (confirmation,) if counterpassage is None else (confirmation, counterpassage)
        gold = (("name", requested),) if gold_role is None else (("name", requested), (gold_role, alias))
        expected = expected_selections[profile]
        gold_queries = {"hit": 1} if gold_role == "denied" else {}
        gold_roles = {"denied": 1} if gold_queries else {}
        if counterpassage is not None:
            assert counterpassage.endswith(denial)

        for arm, counts in totals.items():
            if arm == "structured":
                claims, score = gold, None
            else:
                observed = tuple(observed_claim(passage, arm, odds) for passage in passages)
                claims = tuple(claim for claim, _ in observed)
                score = observed[-1][1]
                assert observed[::-1] == tuple(observed_claim(passage, arm, odds) for passage in passages[::-1])
            accepted, _, queries, roles = structured_arm(aside, claims, active)
            reverse_accepted, _, reverse_queries, reverse_roles = structured_arm(
                aside, claims[::-1], register_view(rows[::-1], source, revision)
            )
            assert (accepted, queries, roles) == (reverse_accepted, reverse_queries, reverse_roles)
            if arm == "frozen":
                original_accepted, _, original_queries, original_roles = text_arm(aside, passages, active)
                assert (accepted, queries, roles) == (original_accepted, original_queries, original_roles)
            selected = "confirmation" if accepted else None
            if arm == "structured":
                assert (selected, queries, roles) == (expected, gold_queries, gold_roles)
            counts["correct_selection"] += selected is not None and selected == expected
            counts["correct_abstention"] += selected is None and expected is None
            counts["unsupported_selection"] += selected is not None and selected != expected
            counts["omitted_selection"] += selected is None and expected is not None
            counts["correct_claims"] += claims == gold
            counts["correct_register"] += queries == gold_queries and roles == gold_roles
            counts["register_hits"] += queries["hit"]
            counts["register_misses"] += queries["miss"]
            counts["false_reports"] += claims[-1][0] == "reported" and gold_role != "reported"
            counts["recovered_reports"] += profile == "reported" and selected == expected
            counts["direct_controls"] += (
                profile == "direct" and selected == expected and claims == gold
                and queries == gold_queries and roles == gold_roles
            )
            likelihood = "-" if score is None else f"{float(score):.6f}"
            print(f"{source} / {profile} / {arm}: selection={selected}/{expected} "
                  f"claims={claims!r}/{gold!r} alias_roles={dict(roles)}/{gold_roles} "
                  f"queries={dict(queries)}/{gold_queries} odds={likelihood}")


def diagnose_previous(documents, odds):
    for document in documents:
        for key, passage in document["passages"].items():
            claim, score = observed_claim(passage, "learned", odds)
            annotation = document["annotations"][key]
            gold = annotation["role"], words(annotation["target"])
            likelihood = "-" if score is None else f"{float(score):.6f}"
            print(f"diagnostic / {document['id']} / {key}: claim={claim!r}/{gold!r} odds={likelihood}")


def main():
    payloads = [path.read_bytes() for path in (CORPUS, PREVIOUS)]
    for path, payload in zip((CORPUS, PREVIOUS), payloads, strict=True):
        print(f"sha256 / {path.name}: {sha256(payload).hexdigest()}")
    corpus, previous = map(json.loads, payloads)
    families, documents = corpus["training_families"], corpus["test_documents"]
    previous_ids = {document["id"] for document in previous["documents"]}
    test_ids = {document["id"] for document in documents}
    assert len(families) == 3 and len(test_ids) == len(documents) == 4
    assert len(set(families) | test_ids | previous_ids) == 9
    frames = [frame for family in families.values() for group in family.values() for frame in group]
    frames += [document[key] for document in documents for key in ("reported_frame", "control_frame")]
    assert len(frames) == len(set(map(words, frames))) == 20
    assert Counter(document["control_role"] for document in documents) == {"denied": 3, "unknown": 1}
    odds = fit(families)
    totals = {arm: Counter() for arm in ARMS}
    for document in documents:
        evaluate(document, odds, totals)
    diagnose_previous(previous["documents"], odds)
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    ref = totals["structured"]
    assert (ref["correct_selection"], ref["correct_abstention"]) == (8, 8)
    assert (ref["register_hits"], ref["register_misses"], ref["correct_register"]) == (7, 0, 16)
    learned, frozen = totals["learned"], totals["frozen"]
    criterion = (
        learned["correct_selection"] >= frozen["correct_selection"] + 2
        and learned["recovered_reports"] >= frozen["recovered_reports"] + 2
        and learned["unsupported_selection"] == learned["false_reports"] == 0
        and learned["direct_controls"] == 4
    )
    print(f"pilot_criterion_met={criterion}")


if __name__ == "__main__":
    main()
