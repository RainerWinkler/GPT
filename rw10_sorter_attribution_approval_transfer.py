"""Measure whether a separate pending-approval class improves quote adoption."""

from collections import Counter, defaultdict
from fractions import Fraction
from math import prod

from rw10_sorter_attribution_adoption_transfer import CORPUS as FROZEN_CORPUS
from rw10_sorter_attribution_adoption_transfer import (
    THRESHOLD,
    check_pair,
    features,
    fit,
    frame_tokens,
    scores,
)
from rw10_sorter_attribution_clause_scope import TARGET_MARKER, cue_role
from rw10_sorter_attribution_quote_adoption import ARMS as REFERENCE_ARMS
from rw10_sorter_attribution_quote_adoption import CORPUS as ANNOTATIONS
from rw10_sorter_attribution_quote_adoption import evaluate
from rw10_sorter_attribution_quoted_cues import QUOTE_SPAN, STATUS_WORDS
from rw10_sorter_directory_note_attribution import load
from rw10_sorter_source_directory_audit import words


CORPUS = ANNOTATIONS.with_name("2027-01-01-rw-10-aussagestatus-freigabetransfer.json")
WORD_PAIRS = "unigrams_bigrams"
PAIR = ("adopted", "unclear")
PROFILES = (*PAIR, "mentioned")
GATE_CUES = {("erst", "nach"), ("nur", "bei")}
ARMS = ("frozen", "fixed_gate", "binary", "three_classes", "structured")


def frames(family):
    template, approvals = family["adoption"], family["approval"]
    assert all(template.count(slot) == 1 for slot in ("{approval}", "{quote}", "{negation}"))
    assert "{quote} {negation}" in template and approvals.keys() == set(PAIR)
    assert len(set(approvals.values())) == 2
    assert all(value and "nicht" not in words(value) for value in approvals.values())
    return {
        profile: template.format(
            quote="{quote}",
            approval=approvals["adopted" if profile == "mentioned" else profile],
            negation="nicht " if profile == "mentioned" else "",
        )
        for profile in PROFILES
    }


def approval_gate(tokens):
    return not GATE_CUES.isdisjoint(zip(tokens, tokens[1:]))


def check_corpus(training, documents, frozen_data, annotations):
    known_ids = frozen_data["training"].keys() | {
        doc["id"] for corpus in (frozen_data, annotations) for doc in corpus["documents"]
    }
    ids = {doc["id"] for doc in documents}
    assert len(training) == len(ids) == len(documents) == 4
    assert ids.isdisjoint(training) and known_ids.isdisjoint(ids | training.keys())
    assert Counter((doc["group"], doc["target_first"]) for doc in documents) == {
        (group, first): 1 for group in ("fixed_cue", "new_cue") for first in (False, True)
    }
    for group in ("fixed_cue", "new_cue"):
        assert {tuple(doc["quotes"]) for doc in documents if doc["group"] == group} == {
            ("„", "“"), ("»", "«")
        }

    all_frames, slots = set(), set()
    for family in (*training.values(), *documents):
        for slot in family["approval"].values():
            assert words(slot) not in slots
            slots.add(words(slot))
        for profile, template in frames(family).items():
            tokens = frame_tokens(template.format(quote="„Zitat“"))
            assert tokens[:3] == TARGET_MARKER and tokens not in all_frames
            assert STATUS_WORDS.isdisjoint(tokens)
            assert tokens.count("nicht") == (profile == "mentioned")
            assert approval_gate(tokens) == (
                family.get("group") == "fixed_cue" and profile == "unclear"
            )
            all_frames.add(tokens)
    assert sum(approval_gate(words(doc["neighbor"])) for doc in documents) == 1


def fit_classes(training_frames, groups):
    counts = {
        label: Counter(feature for profile in profiles for template in training_frames
                       for feature in features(frame_tokens(template[profile].format(quote="„Zitat“")), WORD_PAIRS))
        for label, profiles in groups.items()
    }
    vocabulary = set().union(*(count.keys() for count in counts.values()))
    denominators = {label: count.total() + len(vocabulary) for label, count in counts.items()}
    return {
        label: {feature: Fraction(count[feature] + 1, denominators[label]) for feature in vocabulary}
        for label, count in counts.items()
    }


def odds(tokens, probabilities):
    likelihoods = {
        label: prod(chances[feature] for feature in features(tokens, WORD_PAIRS) if feature in chances)
        for label, chances in probabilities.items()
    }
    return likelihoods["adopted"] / max(score for label, score in likelihoods.items() if label != "adopted")


def score_target(target, frozen, learned):
    tokens = frame_tokens(target)
    frozen_odds = scores(target, frozen)[WORD_PAIRS]
    return {
        "frozen": frozen_odds,
        "fixed_gate": 0 if approval_gate(tokens) else frozen_odds,
        **{arm: odds(tokens, probabilities) for arm, probabilities in learned.items()},
    }


def roles(clauses, outside, frozen, learned):
    target, = (clause for clause in clauses if words(clause)[:3] == TARGET_MARKER)
    quote, = QUOTE_SPAN.findall(target)
    return {
        arm: cue_role(words(quote)) if score >= THRESHOLD else outside
        for arm, score in score_target(target, frozen, learned).items()
    }


def main():
    data, frozen_data, annotations = map(load, (CORPUS, FROZEN_CORPUS, ANNOTATIONS))
    training, documents = data["training"], data["documents"]
    check_corpus(training, documents, frozen_data, annotations)

    frozen_pairs = [check_pair(family) for family in frozen_data["training"].values()]
    frozen = {WORD_PAIRS: fit(frozen_pairs, WORD_PAIRS)}
    training_frames = [frames(family) for family in training.values()]
    class_groups = {
        "binary": {"adopted": ("adopted",), "other": ("mentioned", "unclear")},
        "three_classes": {profile: (profile,) for profile in PROFILES},
    }
    learned = {arm: fit_classes(training_frames, groups) for arm, groups in class_groups.items()}
    for arm, probabilities in learned.items():
        samples = {label: len(profiles) * len(training_frames) for label, profiles in class_groups[arm].items()}
        print(f"fit / {arm}: samples={samples} vocabulary={len(probabilities['adopted'])}")

    totals = {arm: Counter() for arm in dict.fromkeys((*ARMS, *REFERENCE_ARMS))}
    by_document, by_condition = defaultdict(Counter), defaultdict(Counter)
    for doc in documents:
        templates = frames(doc)
        for profile, template in templates.items():
            opening, closing = doc["quotes"]
            targets = (template.format(quote=opening + word + closing)
                       for word in annotations["quoted_words"].values())
            first, second = targets
            score = score_target(first, frozen, learned)
            assert score == score_target(second, frozen, learned)
            print(f"score / {doc['id']} / {profile}: "
                  + " ".join(f"{arm}={value}" for arm, value in score.items()))
        evaluate({**doc, "group": doc["id"], "frames": templates}, annotations, totals, by_document,
                 additional_roles=lambda clauses, outside: roles(clauses, outside, frozen, learned),
                 by_condition=by_condition)

    reference = totals["structured"]
    assert (reference["grounded_states"], reference["correct_selection"], reference["correct_abstention"]) == (64, 24, 40)
    assert (reference["register_hits"], reference["register_misses"]) == (16, 0)
    full_pairs = dict.fromkeys(ARMS, 0)
    for doc in documents:
        for arm in ARMS:
            correct = sum(by_document[doc["id"], profile, arm]["grounded_states"] for profile in PAIR)
            full_pairs[arm] += correct == 8
            print(f"pair / {doc['id']} / {doc['group']} / {arm}: {correct}/8")
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    for key, counts in sorted(by_condition.items()):
        print(f"condition / {' / '.join(key)}: {dict(sorted(counts.items()))}")

    model = "three_classes"
    controls_correct = sum(
        counts["grounded_states"]
        for (_, profile, arm), counts in by_condition.items()
        if arm == model and profile not in PAIR
    ) == 32
    criterion = (
        full_pairs[model] >= 1
        and all(full_pairs[model] > full_pairs[arm] for arm in ("frozen", "fixed_gate", "binary"))
        and controls_correct
        and totals[model]["unsupported_selection"] == totals[model]["unnecessary_hits"] == 0
    )
    print(f"full_pairs={full_pairs} controls_correct={controls_correct} criterion_met={criterion}")


if __name__ == "__main__":
    main()
