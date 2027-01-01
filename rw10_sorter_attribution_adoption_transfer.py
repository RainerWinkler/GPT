"""Compare word counts and local word order on held-out quote-adoption constructions."""

from collections import Counter, defaultdict
from fractions import Fraction
from math import prod

from rw10_sorter_attribution_clause_scope import TARGET_MARKER, cue_role
from rw10_sorter_attribution_quote_adoption import ARMS, evaluate
from rw10_sorter_attribution_quote_adoption import CORPUS as PREVIOUS
from rw10_sorter_attribution_quoted_cues import CONDITIONS, QUOTE_SPAN
from rw10_sorter_directory_note_attribution import load
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-uebernahmetransfer.json")
QUOTE = "<quote>"
PAIR = ("adopted", "mentioned")
LEARNED = ("unigrams", "unigrams_bigrams")
THRESHOLD = 2


def frame_tokens(target):
    quote, = QUOTE_SPAN.finditer(target)
    return words(target[:quote.start()]) + (QUOTE,) + words(target[quote.end():])


def check_pair(frames):
    adopted, rejected = (frame_tokens(frames[profile].format(quote="„Zitat“")) for profile in PAIR)
    assert adopted != rejected and Counter(adopted) == Counter(rejected)
    assert all(tokens[:3] == TARGET_MARKER and tokens.count("nicht") == 1 for tokens in (adopted, rejected))
    return adopted, rejected


def features(tokens, arm):
    unigrams = tuple((token,) for token in tokens)
    return unigrams + tuple(zip(tokens, tokens[1:])) if arm == "unigrams_bigrams" else unigrams


def fit(pairs, arm):
    adopted, rejected = (Counter(feature for tokens in side for feature in features(tokens, arm))
                         for side in zip(*pairs, strict=True))
    assert adopted.total() == rejected.total()
    vocab = adopted.keys() | rejected.keys()
    # Equal class totals and a shared vocabulary cancel the smoothed denominators.
    ratios = {feature: Fraction(adopted[feature] + 1, rejected[feature] + 1) for feature in vocab}
    print(f"fit / {arm}: vocabulary={len(vocab)} distinct_ratios={sum(ratio != 1 for ratio in ratios.values())}")
    return ratios


def evidence(tokens, arm, ratios):
    return [(feature, ratios[feature]) for feature in features(tokens, arm) if ratios.get(feature, 1) != 1]


def scores(target, models):
    tokens = frame_tokens(target)
    return {arm: prod(ratio for _, ratio in evidence(tokens, arm, ratios)) for arm, ratios in models.items()}


def learned_roles(clauses, outside_role, models):
    target, = (clause for clause in clauses if words(clause)[:3] == TARGET_MARKER)
    quote, = QUOTE_SPAN.findall(target)
    return {arm: cue_role(words(quote)) if odds >= THRESHOLD else outside_role
            for arm, odds in scores(target, models).items()}


def main():
    data, previous = map(load, (CORPUS, PREVIOUS))
    training = data["training"]
    documents = data["documents"]
    ids = {doc["id"] for doc in documents}
    assert len(training) == len(ids) == len(documents) == 4
    assert ids.isdisjoint(training) and ids.isdisjoint(doc["id"] for doc in previous["documents"])
    assert all(frames.keys() == set(PAIR) for frames in training.values())
    train_pairs = [check_pair(frames) for frames in training.values()]
    test_pairs = [check_pair(doc["frames"]) for doc in documents]
    assert len({tokens for pair in train_pairs + test_pairs for tokens in pair}) == 16
    assert Counter((doc["group"], doc["target_first"]) for doc in documents) == {
        (group, first): 1 for group in ("adjacent", "separated") for first in (False, True)
    }
    for doc, (_, rejected) in zip(documents, test_pairs, strict=True):
        gap = rejected.index("nicht") - rejected.index(QUOTE) - 1
        assert (gap == 0) if doc["group"] == "adjacent" else (gap >= 3)
    assert all(rejected.index("nicht") == rejected.index(QUOTE) + 1 for _, rejected in train_pairs)
    assert {tuple(doc["quotes"]) for doc in documents} == {("„", "“"), ("»", "«")}

    models = {arm: fit(train_pairs, arm) for arm in LEARNED}
    totals = {arm: Counter() for arm in (*ARMS, *LEARNED)}
    by_document, by_condition = defaultdict(Counter), defaultdict(Counter)
    for doc in documents:
        opening, closing = doc["quotes"]
        for profile, template in doc["frames"].items():
            target = template.format(quote=opening + previous["quoted_words"]["reported"] + closing)
            tokens = frame_tokens(target)
            score = scores(target, models)
            assert score["unigrams"] == 1
            assert scores(template.format(quote=opening + previous["quoted_words"]["denied"] + closing),
                          models) == score
            terms = evidence(tokens, "unigrams_bigrams", models["unigrams_bigrams"])
            print(f"score / {doc['id']} / {profile}: {score['unigrams_bigrams']} terms={terms!r}")
        evaluate({**doc, "group": doc["id"]}, previous, totals, by_document,
                 additional_roles=lambda clauses, outside: learned_roles(clauses, outside, models),
                 by_condition=by_condition)

    reference = totals["structured"]
    assert (reference["grounded_states"], reference["correct_selection"], reference["correct_abstention"]) == (64, 24, 40)
    assert (reference["register_hits"], reference["register_misses"]) == (16, 0)
    assert all(totals[arm] == totals["outside_quotes"] for arm in ("explicit_adoption", "unigrams"))
    assert all(by_condition[condition, "adopted", "structured"]["register_hits"] == 4 for condition in CONDITIONS)
    pairs = Counter()
    for doc in documents:
        for arm in totals:
            grounded = sum(by_document[doc["id"], profile, arm]["grounded_states"] for profile in PAIR)
            pairs[arm] += grounded == 8
            print(f"pair / {doc['id']} / {doc['group']} / {arm}: {grounded}/8")
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    for group in ("adjacent", "separated"):
        for arm in totals:
            counts = Counter()
            for doc in documents:
                if doc["group"] == group:
                    for profile in PAIR:
                        counts.update(by_document[doc["id"], profile, arm])
            print(f"distance / {group} / {arm}: {dict(sorted(counts.items()))}")
    for key, counts in sorted(by_condition.items()):
        print(f"condition / {' / '.join(key)}: {dict(sorted(counts.items()))}")
    model = "unigrams_bigrams"
    controls_correct = all(
        by_condition[condition, profile, model] == by_condition[condition, profile, "structured"]
        for condition in CONDITIONS
        for profile in ("unclear", *previous["controls"])
    )
    criterion = (
        pairs[model] >= 1
        and all(pairs[model] > pairs[arm] for arm in ("explicit_adoption", "unigrams"))
        and totals[model]["unsupported_selection"] == 0
        and controls_correct
    )
    print(f"full_pairs={dict(pairs)} controls_correct={controls_correct} criterion_met={criterion}")


if __name__ == "__main__":
    main()
