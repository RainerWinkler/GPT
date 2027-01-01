"""Test whether quote adoption depends on which action awaits approval."""

from collections import Counter, defaultdict

from rw10_sorter_attribution_adoption_transfer import QUOTE
from rw10_sorter_attribution_approval_transfer import (
    ANNOTATIONS,
    CORPUS as APPROVAL_CORPUS,
    FROZEN_CORPUS,
    REFERENCE_ARMS,
    TARGET_MARKER,
    THRESHOLD,
    WORD_PAIRS,
    approval_gate,
    check_pair,
    evaluate,
    features,
    fit,
    fit_classes,
    frame_tokens,
    frames,
    load,
    odds,
    scores,
)
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_quoted_cues import QUOTE_SPAN
from rw10_sorter_source_directory_audit import words


CORPUS = APPROVAL_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-freigabebindung.json")
DELIMITER = ", und "
PAIR = ("adopted", "unclear")
PROFILES = (*PAIR, "mentioned")
GROUPS = ("same_bigrams", "changed_bigrams")
ARMS = ("three_classes", "fixed_gate", "whole_rule", "action_rule")


def make_frames(document):
    actions = document["actions"]
    adoption = document["adoption_action"]
    assert len(actions) == 2 and adoption in (0, 1)
    assert all(action.count("{approval}") == 1 and DELIMITER not in action for action in actions)
    assert actions[adoption].count("{quote} {negation}") == 1
    assert "{quote}" not in actions[1 - adoption] and "{negation}" not in actions[1 - adoption]
    return {
        profile: DELIMITER.join(
            action.format(
                approval=" " + document["approval"] if index == gated else "",
                quote="{quote}",
                negation="nicht " if profile == "mentioned" else "",
            )
            for index, action in enumerate(actions)
        )
        for profile, gated in (("adopted", 1 - adoption), ("unclear", adoption), ("mentioned", 1 - adoption))
    }


def check_pair_features(document, tokens, vocabulary):
    adopted, pending = (tokens[profile] for profile in PAIR)
    assert adopted != pending and Counter(adopted) == Counter(pending)
    bags = [Counter(features(side, WORD_PAIRS)) for side in (adopted, pending)]
    same_bigrams = bags[0] == bags[1]
    assert same_bigrams == (document["group"] == "same_bigrams")
    visible = [{feature: bag[feature] for feature in bag.keys() & vocabulary} for bag in bags]
    same_known = visible[0] == visible[1]
    print(f"features / {document['id']}: same_bigrams={same_bigrams} same_known={same_known}")
    return same_known


def role_scores(target, frozen, probabilities):
    tokens = frame_tokens(target)
    return {
        "three_classes": odds(tokens, probabilities),
        "fixed_gate": 0 if approval_gate(tokens) else scores(target, frozen)[WORD_PAIRS],
    }


def action_adopts(tokens):
    quote_index = tokens.index(QUOTE)
    return "übernimmt" in tokens[:quote_index] and tokens[quote_index + 1:] == ("als", "eigene", "einordnung")


def roles(clauses, outside, frozen, probabilities):
    target, = (clause for clause in clauses if words(clause)[:3] == TARGET_MARKER)
    quote, = QUOTE_SPAN.findall(target)
    action, = (action for action in target.split(DELIMITER) if QUOTE_SPAN.search(action))
    tokens = frame_tokens(action)
    adopts = action_adopts(tokens)
    status = cue_role(words(quote))
    return {
        **{arm: status if score >= THRESHOLD else outside
           for arm, score in role_scores(target, frozen, probabilities).items()},
        "whole_rule": status if adopts and not approval_gate(frame_tokens(target)) else outside,
        "action_rule": status if adopts and not approval_gate(tokens) else outside,
    }


def check_documents(documents, previous, older, annotations):
    ids = {doc["id"] for doc in documents}
    previous_ids = previous["training"].keys() | older["training"].keys() | {
        doc["id"] for corpus in (previous, older, annotations) for doc in corpus["documents"]
    }
    assert len(ids) == len(documents) == 4 and ids.isdisjoint(previous_ids)
    for group in GROUPS:
        members = [doc for doc in documents if doc["group"] == group]
        assert len(members) == 2
        assert {tuple(doc["quotes"]) for doc in members} == {("„", "“"), ("»", "«")}
        assert {doc["target_first"] for doc in members} == {False, True}
        assert {doc["adoption_action"] for doc in members} == {0, 1}
        assert {words(doc["approval"])[:2] for doc in members} == {("erst", "nach"), ("nur", "bei")}
    assert sum(approval_gate(words(doc["neighbor"])) for doc in documents) == 1


def main():
    data, previous, older, annotations = map(load, (CORPUS, APPROVAL_CORPUS, FROZEN_CORPUS, ANNOTATIONS))
    documents = data["documents"]
    check_documents(documents, previous, older, annotations)
    pairs = [check_pair(family) for family in older["training"].values()]
    frozen = {WORD_PAIRS: fit(pairs, WORD_PAIRS)}
    training = [frames(family) for family in previous["training"].values()]
    probabilities = fit_classes(training, {profile: (profile,) for profile in PROFILES})
    vocabulary = probabilities["adopted"].keys()
    print(f"fit / three_classes: samples={len(training) * len(PROFILES)} vocabulary={len(vocabulary)}")

    totals = {arm: Counter() for arm in (*ARMS, *REFERENCE_ARMS)}
    by_document, by_condition = defaultdict(Counter), defaultdict(Counter)
    for doc in documents:
        templates = make_frames(doc)
        opening, closing = doc["quotes"]
        tokens, model_scores = {}, {}
        for profile, template in templates.items():
            adopted, denied = (template.format(quote=opening + word + closing)
                               for word in annotations["quoted_words"].values())
            tokens[profile] = frame_tokens(adopted)
            expected_gate = doc["adoption_action"] if profile == "unclear" else 1 - doc["adoption_action"]
            actions = QUOTE_SPAN.sub(" ", adopted).split(DELIMITER)
            assert [index for index, action in enumerate(actions) if approval_gate(words(action))] == [expected_gate]
            assert approval_gate(tokens[profile]) and tokens[profile].count("nicht") == (profile == "mentioned")
            model_scores[profile] = role_scores(adopted, frozen, probabilities)
            assert model_scores[profile] == role_scores(denied, frozen, probabilities)
            print(f"score / {doc['id']} / {profile}: {model_scores[profile]['three_classes']}")
        same_known = check_pair_features(doc, tokens, vocabulary)
        if same_known:
            assert model_scores["adopted"]["three_classes"] == model_scores["unclear"]["three_classes"]
        evaluate({**doc, "group": doc["id"], "frames": templates}, annotations, totals, by_document,
                 additional_roles=lambda clauses, outside: roles(clauses, outside, frozen, probabilities),
                 by_condition=by_condition)

    reference = totals["structured"]
    assert (reference["grounded_states"], reference["correct_selection"], reference["correct_abstention"]) == (64, 24, 40)
    assert (reference["register_hits"], reference["register_misses"]) == (16, 0)
    full_pairs = defaultdict(Counter)
    for doc in documents:
        for arm in (*ARMS, "structured"):
            correct = sum(by_document[doc["id"], profile, arm]["grounded_states"] for profile in PAIR)
            full_pairs[arm][doc["group"]] += correct == 8
            print(f"pair / {doc['id']} / {doc['group']} / {arm}: {correct}/8")
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    for key, counts in sorted(by_condition.items()):
        print(f"condition / {' / '.join(key)}: {dict(sorted(counts.items()))}")

    def no_unsupported_actions(arm):
        return totals[arm]["unsupported_selection"] == totals[arm]["unnecessary_hits"] == 0

    model = "three_classes"
    controls_correct = sum(counts["grounded_states"] for (_, profile, arm), counts in by_condition.items()
                           if arm == model and profile not in PAIR)
    model_transfer = full_pairs[model]["changed_bigrams"] == 2 and controls_correct == 32 and no_unsupported_actions(model)
    rule_binding = (totals["action_rule"]["grounded_states"] == 64 and no_unsupported_actions("action_rule")
                    and full_pairs["whole_rule"].total() == 0)
    print(f"criterion_model={model_transfer} model_controls={controls_correct} criterion_rule={rule_binding}")


if __name__ == "__main__":
    main()
