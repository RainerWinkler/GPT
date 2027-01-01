"""Compare right-context evidence for finite verbs at archival action boundaries."""

import re
from collections import Counter, defaultdict
from itertools import product

from rw10_sorter_attribution_action_boundaries import (
    ARTICLE,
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
from rw10_sorter_attribution_novel_verbs import CORPUS as VERB_CORPUS
from rw10_sorter_attribution_novel_verbs import SUFFIX_START
from rw10_sorter_source_directory_audit import words


CORPUS = VERB_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-verbkontext.json")
SUFFIX_VERB = r"[a-zäöüß]{2,}t\b"
NOMINAL = rf"(?:den|die|das|einen|eine|ein) {NOUN}\b"
CONTEXT_START = re.compile(rf"{ARTICLE} {NOUN} (?:{FINITE_VERB}|{SUFFIX_VERB}(?= {NOMINAL}))")
ARMS = ("frozen_list", "suffix", "right_context", "annotated_boundary")
PAIRS = {
    kind: (f"{kind}_adopted", f"{kind}_pending")
    for kind in ("transitive", "intransitive", "known", "insertion")
}
OPEN = ("open_short", "open_duration")
PROFILES = {
    **{profile: role for adopted, pending in PAIRS.values()
       for profile, role in ((adopted, "adopted"), (pending, "unclear"))},
    **dict.fromkeys(OPEN, "unclear"),
}


def segmentations(target, gold):
    return {
        "frozen_list": automatic_actions(target),
        "suffix": automatic_actions(target, action_start=SUFFIX_START),
        "right_context": automatic_actions(target, action_start=CONTEXT_START),
        "annotated_boundary": gold,
    }


def annotated_templates(document):
    gate = " " + document["approval"]
    adoption = document["adoption"]
    subject = document["subject"]
    assert adoption.count("{gate}") == adoption.count("{quote}") == 1
    assert re.fullmatch(rf"{ARTICLE} {NOUN}", subject)
    for field in ("homograph", "intransitive"):
        assert re.fullmatch(SUFFIX_VERB, document[field])
        assert not re.fullmatch(FINITE_VERB, document[field])
    assert re.fullmatch(FINITE_VERB, document["known_verb"])
    homograph = f"{subject} {document['homograph']}"
    follow_ups = {
        "transitive": f"{homograph} {document['object']}",
        "intransitive": f"{subject} {document['intransitive']}",
        "known": f"{subject} {document['known_verb']} {document['known_object']}",
    }
    for kind, follow_up in follow_ups.items():
        adopted, pending = PAIRS[kind]
        assert DELIMITER not in follow_up
        yield adopted, (adoption.format(gate="", quote="{quote}"), follow_up + gate)
        yield pending, (adoption.format(gate=gate, quote="{quote}"), follow_up)
    for profile in PAIRS["insertion"]:
        insertion = document["insertion"]
        if PROFILES[profile] == "unclear":
            insertion = insertion.replace("zwar", "zwar" + gate, 1)
        yield profile, (adoption.format(gate=insertion, quote="{quote}"),)
    for profile, fragment in zip(OPEN, (homograph, f"{homograph} {document['duration']}"), strict=True):
        yield profile, (adoption.format(gate="", quote="{quote}") + DELIMITER + fragment + gate,)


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
            assert target not in boundaries
            assert approval_gate(frame_tokens(target)) == (profile != "insertion_adopted")
            expected_role = label if PROFILES[profile] == "adopted" else "unknown"
            assert adoption_role(gold, "unknown") == expected_role
            boundaries[target] = gold
            for arm, result in segmentations(target, gold).items():
                boundary_counts[arm, profile] += result == gold
                print(f"boundary / {document['id']} / {profile} / {label} / {arm}: {result!r} expected={gold!r}")
    return templates, boundaries


def roles(clauses, outside, boundaries):
    target, = (clause for clause in clauses if words(clause)[:3] == TARGET_MARKER)
    return {arm: adoption_role(result, outside) for arm, result in segmentations(target, boundaries[target]).items()}


def main():
    data, previous, annotations = map(load, (CORPUS, VERB_CORPUS, ANNOTATIONS))
    documents = data["documents"]
    ids = {doc["id"] for doc in documents}
    old_ids = {doc["id"] for corpus in (previous, annotations) for doc in corpus["documents"]}
    assert len(ids) == len(documents) == 4 and ids.isdisjoint(old_ids)
    verbs = {doc[field] for doc in documents for field in ("homograph", "intransitive")}
    assert len(verbs) == 8 and verbs.isdisjoint(doc["novel_verb"] for doc in previous["documents"])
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
    assert (reference["grounded_states"], reference["correct_selection"], reference["correct_abstention"]) == (176, 60, 116)
    assert (reference["register_hits"], reference["register_misses"]) == (40, 0)
    assert totals["annotated_boundary"] == reference
    pairs = Counter()
    for arm in (*ARMS, "structured"):
        for kind, profiles in PAIRS.items():
            for doc in documents:
                correct = sum(by_document[doc["id"], profile, arm]["grounded_states"] for profile in profiles)
                pairs[arm, kind] += correct == 8
                print(f"pair / {doc['id']} / {kind} / {arm}: {correct}/8")
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        print(f"summary / {arm}: pairs={dict((kind, pairs[arm, kind]) for kind in PAIRS)}")
        for profile in PROFILES:
            profile_counts = Counter()
            for doc in documents:
                profile_counts.update(by_document[doc["id"], profile, arm])
            print(f"profile / {arm} / {profile}: {dict(sorted(profile_counts.items()))}")
    for arm in ARMS:
        print(f"boundaries / {arm}: {dict((profile, boundary_counts[arm, profile]) for profile in PROFILES)}")
    context = totals["right_context"]
    criterion = (
        pairs["right_context", "transitive"] > pairs["frozen_list", "transitive"]
        and all(boundary_counts["right_context", profile] == 8 for profile in PROFILES)
        and context["grounded_states"] == 176
        and context["unsupported_selection"] == context["unnecessary_hits"] == 0
    )
    print(f"criterion_met={criterion}")


if __name__ == "__main__":
    main()
