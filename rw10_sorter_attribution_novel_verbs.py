"""Compare a finite-verb list with a suffix heuristic at action boundaries."""

import re
from collections import Counter, defaultdict
from itertools import product

from rw10_sorter_attribution_action_boundaries import (
    ARTICLE,
    CORPUS as ACTION_CORPUS,
    DELIMITER,
    FINITE_VERB,
    NOUN,
    adoption_role,
    automatic_actions,
)
from rw10_sorter_attribution_approval_transfer import (
    ANNOTATIONS,
    REFERENCE_ARMS,
    TARGET_MARKER,
    approval_gate,
    evaluate,
    frame_tokens,
    load,
)
from rw10_sorter_attribution_expanded_subject import CORPUS as SUBJECT_CORPUS
from rw10_sorter_source_directory_audit import words


CORPUS = ACTION_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-neue-verben.json")
SUFFIX_START = re.compile(rf"{ARTICLE} {NOUN} (?:{FINITE_VERB}|[a-zäöüß]{{2,}}t\b)")
ARMS = ("frozen_list", "suffix", "annotated_boundary")
PAIRS = {
    "novel": ("novel_adopted", "novel_pending"),
    "known": ("known_adopted", "known_pending"),
    "insertion": ("insertion_adopted", "insertion_pending"),
}
OPEN = ("open_adverb", "open_participle")
PROFILES = {
    **{profile: label for adopted, pending in PAIRS.values()
       for profile, label in ((adopted, "adopted"), (pending, "unclear"))},
    **dict.fromkeys(OPEN, "unclear"),
}


def segmentations(target, gold):
    return {
        "frozen_list": automatic_actions(target),
        "suffix": automatic_actions(target, action_start=SUFFIX_START),
        "annotated_boundary": gold,
    }


def annotated_templates(document):
    approval = " " + document["approval"]
    adoption = document["adoption"]
    assert adoption.count("{gate}") == adoption.count("{quote}") == 1
    assert document["follow_up"].count("{gate}") == document["follow_up"].count("{verb}") == 1
    assert all(DELIMITER not in document[field] for field in ("adoption", "follow_up", *OPEN))
    for kind in ("novel", "known"):
        verb = document[f"{kind}_verb"]
        assert bool(re.fullmatch(FINITE_VERB, verb)) == (kind == "known")
        for profile in PAIRS[kind]:
            pending = PROFILES[profile] == "unclear"
            yield profile, (
                adoption.format(gate=approval if pending else "", quote="{quote}"),
                document["follow_up"].format(verb=verb, gate="" if pending else approval),
            )
    for profile in PAIRS["insertion"]:
        gate = approval if PROFILES[profile] == "unclear" else ""
        insertion = document["insertion"].replace("zwar", "zwar" + gate, 1)
        yield profile, (adoption.format(gate=insertion, quote="{quote}"),)
    for profile in OPEN:
        assert document[profile].count("{gate}") == 1
        yield profile, (
            adoption.format(gate="", quote="{quote}") + DELIMITER + document[profile].format(gate=approval),
        )


def prepare(document, quoted_words, boundary_counts):
    templates, boundaries = {}, {}
    opening, closing = document["quotes"]
    for profile, parts in annotated_templates(document):
        templates[profile] = DELIMITER.join(parts)
        assert DELIMITER in templates[profile]
        for label, word in quoted_words.items():
            quote = opening + word + closing
            actions = tuple(part.format(quote=quote) for part in parts)
            target = DELIMITER.join(actions)
            gold = None if profile in OPEN else actions
            has_gate = profile != "insertion_adopted"
            assert target not in boundaries and approval_gate(frame_tokens(target)) == has_gate
            if gold is not None:
                action, = (part for part in gold if quote in part)
                assert approval_gate(frame_tokens(action)) == (PROFILES[profile] == "unclear")
            assert adoption_role(gold, "unknown") == (label if PROFILES[profile] == "adopted" else "unknown")
            boundaries[target] = gold
            for arm, result in segmentations(target, gold).items():
                boundary_counts[arm, profile] += result == gold
                print(f"boundary / {document['id']} / {profile} / {label} / {arm}: {result!r} expected={gold!r}")
    return templates, boundaries


def roles(clauses, outside, boundaries):
    target, = (clause for clause in clauses if words(clause)[:3] == TARGET_MARKER)
    return {arm: adoption_role(result, outside) for arm, result in segmentations(target, boundaries[target]).items()}


def main():
    data, annotations, action_data, subject_data = map(load, (CORPUS, ANNOTATIONS, ACTION_CORPUS, SUBJECT_CORPUS))
    documents = data["documents"]
    ids = {doc["id"] for doc in documents}
    old_ids = {doc["id"] for corpus in (annotations, action_data, subject_data) for doc in corpus["documents"]}
    assert len(ids) == len(documents) == 4 and ids.isdisjoint(old_ids)
    assert len({doc["novel_verb"] for doc in documents}) == 4
    assert {(tuple(doc["quotes"]), doc["target_first"]) for doc in documents} == set(
        product((("„", "“"), ("»", "«")), (False, True))
    )
    assert Counter(words(doc["approval"])[:2] for doc in documents) == {("erst", "nach"): 2, ("nur", "bei"): 2}
    evaluation_data = {**annotations, "annotations": {
        profile: annotations["annotations"][label] for profile, label in PROFILES.items()
    }}
    totals = {arm: Counter() for arm in (*REFERENCE_ARMS, *ARMS)}
    by_document, boundary_counts = defaultdict(Counter), Counter()
    for doc in documents:
        templates, boundaries = prepare(doc, annotations["quoted_words"], boundary_counts)
        evaluate({**doc, "group": doc["id"], "frames": templates}, evaluation_data, totals, by_document,
                 additional_roles=lambda clauses, outside: roles(clauses, outside, boundaries))

    reference = totals["structured"]
    assert (reference["grounded_states"], reference["correct_selection"], reference["correct_abstention"]) == (136, 48, 88)
    assert (reference["register_hits"], reference["register_misses"]) == (32, 0)
    assert totals["annotated_boundary"] == reference
    pairs = Counter()
    for arm in (*ARMS, "structured"):
        for doc in documents:
            for pair, profiles in PAIRS.items():
                correct = sum(by_document[doc["id"], profile, arm]["grounded_states"] for profile in profiles)
                pairs[arm, pair] += correct == 8
                print(f"pair / {doc['id']} / {pair} / {arm}: {correct}/8")
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        print(f"summary / {arm}: pairs={dict((pair, pairs[arm, pair]) for pair in PAIRS)}")
        for profile in OPEN:
            profile_counts = Counter()
            for doc in documents:
                profile_counts.update(by_document[doc["id"], profile, arm])
            print(f"open / {arm} / {profile}: {dict(sorted(profile_counts.items()))}")
    for arm in ARMS:
        print(f"boundaries / {arm}: {dict((profile, boundary_counts[arm, profile]) for profile in PROFILES)}")
    criterion = (
        pairs["suffix", "novel"] > pairs["frozen_list", "novel"]
        and all(boundary_counts["suffix", profile] == 8 for profile in PROFILES)
        and totals["suffix"]["grounded_states"] == 136
        and totals["suffix"]["unsupported_selection"] == totals["suffix"]["unnecessary_hits"] == 0
    )
    print(f"criterion_met={criterion}")


if __name__ == "__main__":
    main()
