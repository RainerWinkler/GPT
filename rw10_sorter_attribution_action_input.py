"""Compare whole-clause and annotated action inputs to the frozen approval model."""

from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_approval_binding import (
    CORPUS as BINDING_CORPUS,
    DELIMITER,
    action_adopts,
    make_frames,
)
from rw10_sorter_attribution_approval_transfer import (
    ANNOTATIONS,
    CORPUS as APPROVAL_CORPUS,
    FROZEN_CORPUS,
    PAIR,
    PROFILES,
    REFERENCE_ARMS,
    TARGET_MARKER,
    THRESHOLD,
    approval_gate,
    evaluate,
    fit_classes,
    frame_tokens,
    frames,
    load,
    odds,
)
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_quoted_cues import QUOTE_SPAN
from rw10_sorter_source_directory_audit import words


CORPUS = BINDING_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-handlungseingabe.json")
TARGET_PREFIX = "Für diese Zeile "
MODEL_ARMS = ("whole_clause", "annotated_action")
ARMS = (*MODEL_ARMS, "action_rule", "structured")
STANDALONE = "standalone"


def action_input(target, action_index):
    actions = target.split(DELIMITER)
    if len(actions) == 1:
        return target
    assert len(actions) == 2
    action = actions[action_index]
    assert QUOTE_SPAN.search(action) and not QUOTE_SPAN.search(actions[1 - action_index])
    return action if action_index == 0 else TARGET_PREFIX + action


def inputs(target, action_index):
    return frame_tokens(target), frame_tokens(action_input(target, action_index))


def roles(clauses, outside, *, action_index, probabilities):
    target, = (clause for clause in clauses if words(clause)[:3] == TARGET_MARKER)
    quote, = QUOTE_SPAN.findall(target)
    status = cue_role(words(quote))
    whole, action = inputs(target, action_index)
    return {
        "whole_clause": status if odds(whole, probabilities) >= THRESHOLD else outside,
        "annotated_action": status if odds(action, probabilities) >= THRESHOLD else outside,
        "action_rule": status if action_adopts(action) and not approval_gate(action) else outside,
    }


def check_families(documents, approval, older, binding, annotations):
    ids = {doc["id"] for doc in documents}
    known_ids = approval["training"].keys() | older["training"].keys() | {
        doc["id"] for corpus in (approval, older, binding, annotations) for doc in corpus["documents"]
    }
    assert len(ids) == len(documents) == 4 and ids.isdisjoint(known_ids)
    assert Counter((words(doc["approval"])[:2], doc["adoption_action"]) for doc in documents) == {
        (cue, index): 1 for cue in (("erst", "nach"), ("nur", "bei")) for index in (0, 1)
    }
    assert {(tuple(doc["quotes"]), doc["target_first"]) for doc in documents} == {
        (marks, first) for marks in (("„", "“"), ("»", "«")) for first in (False, True)
    }


def check_inputs(doc, templates, annotations, prior_inputs, probabilities):
    opening, closing = doc["quotes"]
    action_index = doc["adoption_action"]
    all_inputs = {}
    for profile, template in templates.items():
        whole, action = first = inputs(
            template.format(quote=opening + annotations["quoted_words"]["reported"] + closing), action_index
        )
        second = inputs(
            template.format(quote=opening + annotations["quoted_words"]["denied"] + closing), action_index
        )
        assert first == second and all(tokens[:3] == TARGET_MARKER for tokens in first)
        assert prior_inputs.isdisjoint(first)
        assert approval_gate(whole) == (profile != STANDALONE)
        assert approval_gate(action) == (profile == "unclear")
        assert action_adopts(action) == (profile != "mentioned")
        if profile != STANDALONE:
            assert whole != action
        all_inputs[profile] = first
        print(f"score / {doc['id']} / {profile}: whole={odds(whole, probabilities)} action={odds(action, probabilities)}")
    assert Counter(all_inputs["adopted"][0]) == Counter(all_inputs["unclear"][0])
    standalone = all_inputs["adopted"][1]
    assert all_inputs[STANDALONE] == (standalone, standalone)
    prior_inputs.update(tokens for pair in all_inputs.values() for tokens in pair)


def main():
    data, approval, older, binding, annotations = map(
        load, (CORPUS, APPROVAL_CORPUS, FROZEN_CORPUS, BINDING_CORPUS, ANNOTATIONS)
    )
    documents = data["documents"]
    check_families(documents, approval, older, binding, annotations)
    training = [frames(family) for family in approval["training"].values()]
    probabilities = fit_classes(training, {profile: (profile,) for profile in PROFILES})
    print(f"fit / three_classes: samples={len(training) * len(PROFILES)} vocabulary={len(probabilities['adopted'])}")
    prior_inputs = {
        frame_tokens(template.format(quote="„Zitat“"))
        for family in (*training, *(frames(doc) for doc in approval["documents"]),
                       *(make_frames(doc) for doc in binding["documents"]))
        for template in family.values()
    }
    evaluation_data = {**annotations, "annotations": {
        **annotations["annotations"], STANDALONE: annotations["annotations"]["adopted"],
    }}
    totals = {arm: Counter() for arm in (*REFERENCE_ARMS, *ARMS)}
    by_document, by_condition = defaultdict(Counter), defaultdict(Counter)
    for doc in documents:
        templates = make_frames(doc)
        templates[STANDALONE] = action_input(templates["adopted"], doc["adoption_action"])
        check_inputs(doc, templates, annotations, prior_inputs, probabilities)
        evaluate(
            {**doc, "group": doc["id"], "frames": templates}, evaluation_data, totals, by_document,
            additional_roles=partial(roles, action_index=doc["adoption_action"], probabilities=probabilities),
            by_condition=by_condition,
        )

    reference = totals["structured"]
    assert (reference["grounded_states"], reference["correct_selection"], reference["correct_abstention"]) == (80, 36, 44)
    assert (reference["register_hits"], reference["register_misses"]) == (24, 0)
    assert totals["action_rule"] == reference
    full_pairs = Counter()
    for doc in documents:
        for arm in ARMS:
            counts = {profile: by_document[doc["id"], profile, arm]["grounded_states"]
                      for profile in (*PROFILES, STANDALONE)}
            full_pairs[arm] += sum(counts[profile] for profile in PAIR) == 8
            print(f"family / {doc['id']} / {arm}: {counts}")
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    for key, counts in sorted(by_condition.items()):
        print(f"condition / {' / '.join(key)}: {dict(sorted(counts.items()))}")

    action = "annotated_action"
    controls = sum(counts["grounded_states"] for (_, profile, arm), counts in by_condition.items()
                   if arm == action and profile not in PAIR)
    criterion = (
        full_pairs[action] >= 2
        and full_pairs[action] > full_pairs["whole_clause"]
        and controls == 48
        and totals[action]["unsupported_selection"] == totals[action]["unnecessary_hits"] == 0
    )
    print(f"full_pairs={dict(full_pairs)} action_controls={controls}/48 criterion_met={criterion}")


if __name__ == "__main__":
    main()
