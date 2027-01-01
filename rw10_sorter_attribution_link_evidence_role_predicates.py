"""Compare frozen left-context rankers on corrections with swapped predicates."""

import re
from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_link_evidence_distance import NEAREST_SCOPE, OBJECT_MENTION, ROW_CORPUS, run_comparison
from rw10_sorter_attribution_link_evidence_object import (
    CORRECTION, RELEASE, annotated_scope, contrasts, load, object_scope,
)
from rw10_sorter_attribution_link_evidence_role import ROLE_SCOPE
from rw10_sorter_attribution_link_evidence_role_pilot import (
    WINDOW, development_fronts, fit, mask_rows, release_is_changed, words,
)
from rw10_sorter_attribution_link_evidence_role_swap import CORPUS as PILOT_CORPUS, audit_document, experiment_data
from rw10_sorter_attribution_link_evidence_role_vocabulary import LEARNED_ARMS, TEST_SPLITS, summarize


CORPUS = PILOT_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-praedikattausch.json")
NEXT_WORD = re.compile(r"\s+(\w+)")
CHANGE_TO_MENTION = {"gespeichert": "nachgelesen", "eingetragen": "kontrolliert"}


def predicate_release(front):
    candidates = list(OBJECT_MENTION.finditer(front))
    if len(candidates) < 2:
        return bool(RELEASE.search(front))
    if len(candidates) != 2 or candidates[0][0].lower() == candidates[1][0].lower():
        return None
    predicates = []
    for candidate in candidates:
        match = NEXT_WORD.match(front, candidate.end())
        predicates.append(match[1].lower() if match else None)
    for change_index, predicate in enumerate(predicates):
        if predicate in CHANGE_TO_MENTION and predicates[1 - change_index] == CHANGE_TO_MENTION[predicate]:
            return bool(RELEASE.fullmatch(candidates[change_index][0]))
    return None


def test_data(base, recipe):
    assert CORPUS.with_name(recipe["base_corpus"]) == PILOT_CORPUS
    quoted = base["quoted_frame"]
    frames = {quoted: {**base["frames"][quoted], "split": "quote-fixture"}}
    for name, family in recipe["families"].items():
        change = ("{object}", family["change"])
        mention = ("{other}", family["mention"])
        for placement, split in TEST_SPLITS.items():
            early, late = (change, mention) if placement == "change_near" else (mention, change)
            front = family["front"].format(early=early[0], early_predicate=early[1],
                                           late=late[0], late_predicate=late[1], second="{second}")
            frames[f"{name}_cue-change_{placement}"] = {"split": split, "sentence": front + base["tail"]}
    return {**base, "frames": frames}


def predicate_pairs(data, training_fronts):
    row_ids = load(ROW_CORPUS)["row_ids"]["furniersammlung"]
    test_frames = {name: form for name, form in data["frames"].items() if form["split"] in TEST_SPLITS.values()}
    groups = defaultdict(list)
    for split, rows, _, profiles in contrasts({**data, "frames": test_frames}, row_ids):
        for name, spec in profiles.items():
            sentence = CORRECTION + spec["reply"].partition(CORRECTION)[2]
            front = sentence.partition(",")[0]
            candidates = list(OBJECT_MENTION.finditer(front))
            order = tuple(candidate[0] for candidate in candidates)
            assert len(order) == len(set(order)) == 2 and mask_rows(front) not in training_fronts
            windows = tuple(tuple(words(front[:candidate.start()])[-WINDOW:]) for candidate in candidates)
            assert all(len(window) == WINDOW for window in windows)
            groups[name.partition("_")[0], rows, order].append((split, name, spec, sentence, windows))

    assert len(groups) == 8
    for (_, (first, second), _), pair in groups.items():
        (split_a, name_a, spec_a, sentence_a, windows_a), (split_b, name_b, spec_b, sentence_b, windows_b) = pair
        assert {split_a, split_b} == set(TEST_SPLITS.values()) and windows_a == windows_b
        assert {spec["scope_object"] for spec in (spec_a, spec_b)} == {"release", "register"}
        expected = tuple(row_ids[spec["reply_row"]] for spec in (spec_a, spec_b))
        assert set(expected) == {first, second}
        tokens_a, tokens_b = sentence_a.split(), sentence_b.split()
        swaps = [(a.rstrip(","), b.rstrip(",")) for a, b in zip(tokens_a, tokens_b, strict=True) if a != b]
        assert len(swaps) == 2 and swaps[0] == swaps[1][::-1]
        assert any(set(swaps[0]) == {change, mention} for change, mention in CHANGE_TO_MENTION.items())
        print(f"left windows / {name_a} / {name_b}: {windows_a}")
        yield first, expected, (name_a, name_b), (spec_a, spec_b), (sentence_a, sentence_b)


def main():
    base = experiment_data()
    fronts = development_fronts(base)
    scopes = {
        arm: partial(object_scope, changes_release=partial(release_is_changed, arm=arm, weights=fit(fronts, arm)))
        for arm in LEARNED_ARMS
    }
    scopes["predicate_rule"] = partial(object_scope, changes_release=predicate_release)
    for suffix in ("überarbeitet", "eingetragen", "nachgelesen"):
        assert predicate_release(f"Freigabe eingetragen und Registerangabe {suffix}") is None

    data = test_data(base, load(CORPUS))
    audit = partial(audit_document, extra_scopes=scopes, expect_mit=False)
    comparison = run_comparison(data, audit)
    profiles = comparison[1]
    summarize("postposed", *comparison, learned_arms=tuple(scopes), role_rule_abstains=True)

    correct_pairs, same_bound_rows = Counter(), Counter()
    for first, expected, names, specs, sentences in predicate_pairs(data, fronts):
        rules = {"nearest_object": NEAREST_SCOPE, "role_rule": ROLE_SCOPE, **scopes}
        actual = {arm: tuple(scope(first, [sentence]) for sentence in sentences) for arm, scope in rules.items()}
        actual["annotated_object"] = tuple(annotated_scope(spec["scope_object"])(first, [sentence])
                                           for spec, sentence in zip(specs, sentences))
        for arm, rows in actual.items():
            assert (rows == expected) == all(profiles[arm, name]["grounded"] == 4 for name in names)
            correct_pairs[arm] += rows == expected
            same_bound_rows[arm] += rows[0] is not None and rows[0] == rows[1]
        assert all(actual[arm][0] == actual[arm][1] for arm in LEARNED_ARMS)
        print(f"predicate pair / {names}: expected={expected} actual={actual}")

    for arm, correct in correct_pairs.items():
        print(f"swaps / {arm}: correct_pairs={correct}/8 same_bound_row={same_bound_rows[arm]}")
        if arm in {"annotated_object", "predicate_rule"}:
            assert correct == 8


if __name__ == "__main__":
    main()
