"""Fit candidate rankers on development corrections and audit held-out bindings."""

from collections import Counter
from fractions import Fraction
from functools import partial
from math import prod

from rw10_sorter_attribution_link_evidence_distance import (
    OBJECT_MENTION,
    ROW_CORPUS,
    run_comparison,
)
from rw10_sorter_attribution_link_evidence_object import (
    CORRECTION,
    RELEASE,
    ROW_TOKEN,
    WORDS,
    contrasts,
    load,
    object_scope,
)
from rw10_sorter_attribution_link_evidence_role_swap import (
    ARMS,
    CORPUS,
    audit_document,
    experiment_data,
    summarize as summarize_frozen,
)


LEARNED_ARMS = ("global_words", "local_words", "ordered_context")
WINDOW = 4


def mask_rows(text):
    return ROW_TOKEN.sub(" ZEILENKENNUNG ", text).lower()


def words(text):
    return WORDS.findall(OBJECT_MENTION.sub(" OBJEKT ", mask_rows(text)))


def features(front, candidate, arm):
    if arm == "global_words":
        return set(words(front))
    window = words(front[:candidate.start()])[-WINDOW:]
    if arm == "local_words":
        return set(window)
    left = set(enumerate(reversed(window), start=1))
    if arm in {"bilateral_context", "bilateral_polarity_pairs"}:
        right = words(front[candidate.end():])[:WINDOW]
        left.update((-offset, token) for offset, token in enumerate(right, start=1))
        if arm == "bilateral_polarity_pairs":
            left.update((predicate, marker) for predicate, marker in zip(right[::2], right[1::2])
                        if marker in {"ja", "nein"})
    return left


def development_fronts(data):
    base = load(CORPUS.with_name(data["base_corpus"]))
    annotated = {**data, "objects": base["objects"], "directions": base["directions"]}
    annotated["frames"] = {name: form for name, form in data["frames"].items()
                           if form["split"].startswith("development-")}
    source_rows = load(ROW_CORPUS)["row_ids"]
    fronts = {}
    development_sources = {source for source, split in data["archive_splits"].items()
                           if split == "development"}
    assert development_sources == {"faltblattarchiv", "siebdepot"}
    assert {name.split("_", 1)[0] for name in annotated["frames"]} == {"archiv", "eintrag"}
    for source in sorted(development_sources):
        for _, _, _, pair in contrasts(annotated, source_rows[source]):
            for spec in pair.values():
                sentence = spec["reply"].partition(CORRECTION)[2].partition(",")[0]
                front = mask_rows(CORRECTION + sentence)
                target = annotated["objects"][spec["scope_object"]].lower()
                assert fronts.setdefault(front, target) == target
    assert len(fronts) == 16
    return fronts


def fit(fronts, arm):
    changed, mentioned = Counter(), Counter()
    for front, target in fronts.items():
        candidates = list(OBJECT_MENTION.finditer(front))
        assert {candidate[0] for candidate in candidates} == {"freigabe", "registerangabe"}
        assert len(candidates) == 2
        for candidate in candidates:
            counts = changed if candidate[0] == target else mentioned
            counts.update(features(front, candidate, arm))
    vocab = changed.keys() | mentioned.keys()
    changed_total = changed.total() + len(vocab)
    mentioned_total = mentioned.total() + len(vocab)
    return {feature: Fraction((changed[feature] + 1) * mentioned_total,
                              (mentioned[feature] + 1) * changed_total)
            for feature in vocab}


def release_is_changed(front, *, arm, weights):
    candidates = list(OBJECT_MENTION.finditer(front))
    if len(candidates) < 2:
        return bool(RELEASE.search(front))
    if len(candidates) != 2 or candidates[0][0].lower() == candidates[1][0].lower():
        return None
    scores = [prod(weights.get(feature, 1) for feature in features(front, candidate, arm))
              for candidate in candidates]
    if scores[0] == scores[1]:
        return None
    winner = candidates[0] if scores[0] > scores[1] else candidates[1]
    return bool(RELEASE.fullmatch(winner[0]))


def summarize(totals, by_profile, paired, splits):
    summarize_frozen(totals, by_profile, paired, splits)
    all_arms = (*ARMS, *LEARNED_ARMS)
    test_splits = [split for split in splits if split.startswith("test-")]
    test_results, test_pairs = {}, Counter()
    for arm in all_arms:
        total = totals[arm]
        assert (total["full_reads"], total["full_clarified"], total["evidence_reads"],
                total["evidence_target"], total["evidence_wrong"],
                total["evidence_outcome_quote_rejected"]) == (516, 12, 492, 480, 12, 12)
        if arm in LEARNED_ARMS:
            print(f"total / {arm}: {dict(sorted(total.items()))}")
        test = Counter()
        for split, profiles in splits.items():
            counts = sum((by_profile[arm, name] for name in profiles), Counter())
            if split == "controls":
                assert counts["grounded"] == 144
            if arm in LEARNED_ARMS:
                print(f"split / {arm} / {split}: {dict(sorted(counts.items()))}")
                if split != "controls":
                    print(f"pairs / {arm} / {split}: both={paired[arm, split, 'both']} "
                          f"correct_rows={paired[arm, split, 'rows']}")
            if split in test_splits:
                test.update(counts)
                test_pairs[arm] += paired[arm, split, "both"]
        test_results[arm] = test
        print(f"held-out / {arm}: pairs={test_pairs[arm]} {dict(sorted(test.items()))}")
        for frame in ("leitung", "zuordnung"):
            counts = sum((by_profile[arm, name] for split in test_splits for name in splits[split]
                          if name.startswith(f"{frame}_")), Counter())
            print(f"held-out frame / {arm} / {frame}: {dict(sorted(counts.items()))}")

    assert all(paired["global_words", split, "rows"] == 0 for split in splits if split != "controls")
    assert test_pairs["annotated_object"] == 16
    assert test_pairs["nearest_object"] == test_pairs["role_rule"] == 8
    ordered = test_results["ordered_context"]
    rivals = ("nearest_object", "role_rule", "local_words")
    transfer = (
        test_pairs["ordered_context"] >= 10
        and all(test_pairs["ordered_context"] > test_pairs[arm] for arm in rivals)
        and paired["ordered_context", "test-cue-change_mention_near", "both"] >= 2
        and all(ordered[metric] < test_results[arm][metric]
                for metric in ("evidence_wrong_status", "alias_unneeded")
                for arm in ("nearest_object", "role_rule"))
    )
    print(f"criterion_ordered_transfer={transfer}")


def main():
    data = experiment_data()
    fronts = development_fronts(data)
    scopes = {}
    for arm in LEARNED_ARMS:
        weights = fit(fronts, arm)
        print(f"fit / {arm}: fronts={len(fronts)} candidates={2 * len(fronts)} weights={len(weights)}")
        scopes[arm] = partial(object_scope,
                              changes_release=partial(release_is_changed, arm=arm, weights=weights))
    summarize(*run_comparison(data, partial(audit_document, extra_scopes=scopes)))


if __name__ == "__main__":
    main()
