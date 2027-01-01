"""Measure the effect of neutralizing 'mit' in frozen correction rankers."""

from functools import partial
from math import prod

from rw10_sorter_attribution_link_evidence_distance import (
    OBJECT_MENTION,
    ROW_CORPUS,
    run_comparison,
)
from rw10_sorter_attribution_link_evidence_object import CORRECTION, contrasts, load, object_scope
from rw10_sorter_attribution_link_evidence_role_pilot import (
    development_fronts,
    features,
    fit,
    mask_rows,
    release_is_changed,
)
from rw10_sorter_attribution_link_evidence_role_swap import audit_document, experiment_data
from rw10_sorter_attribution_link_evidence_role_vocabulary import (
    CORPUS,
    GROUPS,
    LEARNED_ARMS,
    TEST_SPLITS,
    matched_data,
    summarize,
)


def without_mit(arm, ratios):
    suppressed = {feature for feature in ratios if (feature if arm == "local_words" else feature[1]) == "mit"}
    assert suppressed
    return {feature: ratio for feature, ratio in ratios.items() if feature not in suppressed}


def describe_margins(group, data, fronts, weights, masked):
    row_ids = load(ROW_CORPUS)["row_ids"]["furniersammlung"]
    test_frames = {name: form for name, form in data["frames"].items()
                   if form["split"] in TEST_SPLITS.values()}
    cases = {}
    for split, _, names, pair in contrasts({**data, "frames": test_frames}, row_ids):
        for name in names:
            spec = pair[name]
            family = name.partition("_cue-")[0]
            front = mask_rows(CORRECTION + spec["reply"].partition(CORRECTION)[2].partition(",")[0])
            target = data["objects"][spec["scope_object"]].lower()
            assert cases.setdefault((family, split, front), target) == target
    assert len(cases) == 8 and all(front not in fronts for _, _, front in cases)
    for (family, split, front), target in sorted(cases.items()):
        candidates = sorted(OBJECT_MENTION.finditer(front), key=lambda candidate: candidate[0] != target)
        assert len(candidates) == 2 and candidates[0][0] == target != candidates[1][0]
        for arm, ratios in weights.items():
            changed, mentioned = (features(front, candidate, arm) for candidate in candidates)
            suppressed = ratios.keys() - masked[arm].keys()
            expected = "mit" if arm == "local_words" else (2, "mit")
            assert suppressed & changed == {expected} and not suppressed & mentioned
            original_score = prod(ratios.get(feature, 1) for feature in changed)
            neutral_score = prod(masked[arm].get(feature, 1) for feature in changed)
            mention_score = prod(ratios.get(feature, 1) for feature in mentioned)
            assert original_score == neutral_score * ratios[expected]
            print(f"margin / {group} / {family} / {split} / {target} / {arm}: "
                  f"frozen={original_score / mention_score} masked={neutral_score / mention_score}")


def main():
    base = experiment_data()
    fronts = development_fronts(base)
    weights = {arm: fit(fronts, arm) for arm in LEARNED_ARMS}
    masked = {arm: without_mit(arm, ratios) for arm, ratios in weights.items()}
    rankers = {arm: partial(release_is_changed, arm=arm, weights=ratios) for arm, ratios in weights.items()}
    for arm, ratios in masked.items():
        rankers[f"{arm}_no_mit"] = partial(release_is_changed, arm=arm, weights=ratios)
        suppressed = sorted(weights[arm].keys() - ratios.keys())
        print(f"suppressed / {arm}: {[(key, str(weights[arm][key])) for key in suppressed]}")
    scopes = {name: partial(object_scope, changes_release=ranker) for name, ranker in rankers.items()}
    datasets = matched_data(base, load(CORPUS)["families"], weights["local_words"].keys())
    losses = {}
    for group in GROUPS:
        print(f"group / {group}")
        comparison = run_comparison(datasets[group], partial(audit_document, extra_scopes=scopes))
        describe_margins(group, datasets[group], fronts, weights, masked)
        results = summarize(group, *comparison, learned_arms=tuple(rankers))
        losses[group] = {}
        for arm in LEARNED_ARMS:
            pairs, counts = results[arm]
            assert (pairs, counts["grounded"], counts["evidence_wrong_status"], counts["alias_unneeded"]) == (8, 64, 0, 0)
            losses[group][arm] = pairs - results[f"{arm}_no_mit"][0]
    for arm in LEARNED_ARMS:
        familiar, novel = (losses[group][arm] for group in GROUPS)
        print(f"criterion / {arm}: familiar_loss={familiar} novel_loss={novel} "
              f"cue_dependence={novel >= 2} larger_loss_novel={novel > familiar}")


if __name__ == "__main__":
    main()
