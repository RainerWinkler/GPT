"""Compare a bounded subject extension on new archival document families."""

import re
from collections import Counter, defaultdict

from rw10_sorter_attribution_action_boundaries import (
    ANNOTATED_BOUNDARY,
    ARTICLE,
    CORPUS as PREVIOUS,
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
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-erweiterte-subjekte.json")
EXPANDED_START = re.compile(rf"{ARTICLE} (?:[a-zäöüß]+e ){{0,2}}{NOUN} {FINITE_VERB}")
ARMS = ("automatic_boundary", "expanded_subject", "annotated_boundary")
PAIRS = {
    "coordination": ("adopted", "unclear"),
    "insertion": ("insertion_adopted", "insertion_pending"),
}
PROFILES = {
    "adopted": "adopted",
    "unclear": "unclear",
    "insertion_adopted": "adopted",
    "insertion_pending": "unclear",
    "ambiguous_shared": "unclear",
    "ambiguous_ellipsis": "unclear",
    "bare_adopted": "adopted",
    "genitive_adopted": "adopted",
}
COORDINATED = {"adopted", "unclear", "bare_adopted", "genitive_adopted"}
OPEN = {"ambiguous_shared", "ambiguous_ellipsis"}


def segmentations(target, gold):
    return {
        "automatic_boundary": automatic_actions(target),
        "expanded_subject": automatic_actions(target, action_start=EXPANDED_START),
        "annotated_boundary": gold,
    }


def prepare(document, quoted_words, boundary_counts):
    frames = document["frames"]
    assert frames.keys() == PROFILES.keys() and len(set(frames.values())) == len(PROFILES)
    adopted, unclear = (frames[profile] for profile in PAIRS["coordination"])
    assert adopted.replace(" {approval}", "") == unclear.replace(" {approval}", "")
    assert adopted.split(ANNOTATED_BOUNDARY)[1].startswith(document["subject"] + " ")
    assert frames["ambiguous_ellipsis"].endswith(DELIMITER + document["subject"] + " ebenfalls")
    for profile, field in (("bare_adopted", "bare_subject"), ("genitive_adopted", "genitive_subject")):
        assert frames[profile] == adopted.replace(ANNOTATED_BOUNDARY + document["subject"] + " ",
                                                  ANNOTATED_BOUNDARY + document[field] + " ")

    templates, boundaries = {}, {}
    opening, closing = document["quotes"]
    for profile, marked in frames.items():
        assert marked.count("{quote}") == 1 and DELIMITER in marked
        has_gate = profile != "insertion_adopted"
        assert marked.count("{approval}") == int(has_gate)
        parts = marked.split(ANNOTATED_BOUNDARY)
        assert len(parts) == (2 if profile in COORDINATED else 1)
        assert all("|" not in part for part in parts)
        templates[profile] = marked.replace("|", "").format(approval=document["approval"], quote="{quote}")
        for label, word in quoted_words.items():
            quote = opening + word + closing
            target = templates[profile].format(quote=quote)
            gold = None if profile in OPEN else tuple(
                part.format(approval=document["approval"], quote=quote) for part in parts
            )
            assert target not in boundaries and approval_gate(frame_tokens(target)) == has_gate
            if gold is not None:
                assert DELIMITER.join(gold) == target
                action, = (part for part in gold if quote in part)
                assert approval_gate(frame_tokens(action)) == (PROFILES[profile] == "unclear")
            assert adoption_role(gold, "unknown") == (label if PROFILES[profile] == "adopted" else "unknown")
            boundaries[target] = gold
            for arm, actions in segmentations(target, gold).items():
                boundary_counts[arm, profile] += actions == gold
                print(f"boundary / {document['id']} / {profile} / {label} / {arm}: {actions!r} expected={gold!r}")
    return templates, boundaries


def roles(clauses, outside, boundaries):
    target, = (clause for clause in clauses if words(clause)[:3] == TARGET_MARKER)
    return {arm: adoption_role(actions, outside) for arm, actions in segmentations(target, boundaries[target]).items()}


def main():
    data, previous, annotations = map(load, (CORPUS, PREVIOUS, ANNOTATIONS))
    documents = data["documents"]
    ids = {doc["id"] for doc in documents}
    assert len(ids) == len(documents) == 4
    assert ids.isdisjoint(doc["id"] for corpus in (previous, annotations) for doc in corpus["documents"])
    assert Counter(len(words(doc["subject"])) for doc in documents) == {3: 2, 4: 2}
    for length in (3, 4):
        members = [doc for doc in documents if len(words(doc["subject"])) == length]
        assert {tuple(doc["quotes"]) for doc in members} == {("„", "“"), ("»", "«")}
        assert {doc["target_first"] for doc in members} == {False, True}
        assert {words(doc["approval"])[:2] for doc in members} == {("erst", "nach"), ("nur", "bei")}
        assert {doc["frames"]["adopted"].index("{quote}") < doc["frames"]["adopted"].index("|")
                for doc in members} == {False, True}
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
    assert (reference["grounded_states"], reference["correct_selection"], reference["correct_abstention"]) == (144, 60, 84)
    assert (reference["register_hits"], reference["register_misses"]) == (40, 0)
    assert totals["annotated_boundary"] == reference
    pairs, core_states = Counter(), Counter()
    for arm in (*ARMS, "structured"):
        for doc in documents:
            for pair, profiles in PAIRS.items():
                correct = sum(by_document[doc["id"], profile, arm]["grounded_states"] for profile in profiles)
                pairs[arm, pair] += correct == 8
                print(f"pair / {doc['id']} / {pair} / {arm}: {correct}/8")
        genitive = sum(by_document[doc["id"], "genitive_adopted", arm]["grounded_states"] for doc in documents)
        core_states[arm] = totals[arm]["grounded_states"] - genitive
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        print(f"summary / {arm}: pairs={dict((pair, pairs[arm, pair]) for pair in PAIRS)} "
              f"core={core_states[arm]}/128 genitive={genitive}/16")
    for arm in ARMS:
        print(f"boundaries / {arm}: {dict((profile, boundary_counts[arm, profile]) for profile in PROFILES)}")

    expanded = "expanded_subject"
    criterion = (
        core_states[expanded] == 128
        and all(boundary_counts[expanded, profile] == 8 for profile in PROFILES if profile != "genitive_adopted")
        and pairs[expanded, "coordination"] > pairs["automatic_boundary", "coordination"]
        and totals[expanded]["unsupported_selection"] == totals[expanded]["unnecessary_hits"] == 0
    )
    print(f"criterion_met={criterion}")


if __name__ == "__main__":
    main()
