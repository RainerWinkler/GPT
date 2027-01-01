"""Move a temporal adjunct to test incidental context in frozen role rankers."""

from functools import partial

from rw10_sorter_attribution_link_evidence_distance import OBJECT_MENTION, ROW_CORPUS, run_comparison
from rw10_sorter_attribution_link_evidence_object import CORRECTION, contrasts, load, object_scope
from rw10_sorter_attribution_link_evidence_role_paraphrases import CORPUS as PARAPHRASES, paired_families
from rw10_sorter_attribution_link_evidence_role_pilot import (
    development_fronts,
    features,
    fit,
    mask_rows,
    release_is_changed,
)
from rw10_sorter_attribution_link_evidence_role_swap import audit_document, experiment_data
from rw10_sorter_attribution_link_evidence_role_vocabulary import (
    GROUPS,
    LEARNED_ARMS,
    TEST_SPLITS,
    describe_windows,
    matched_data,
    summarize,
)


CORPUS = PARAPHRASES.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-begleitkontext.json")
DISPLACED = {TEST_SPLITS["mention_near"]: "die", TEST_SPLITS["change_near"]: "objekt"}


def forms():
    recipe = load(CORPUS)
    assert CORPUS.with_name(recipe["base_corpus"]) == PARAPHRASES
    original = paired_families()["paraphrase"]
    family = recipe["family"]
    registratur = original[family]
    time = f" {recipe['original_time']} "
    assert registratur["front"].count(time) == 1 and registratur["change"] == "der {object}"
    moved = {
        **registratur,
        "front": registratur["front"].replace(time, " "),
        "change": f"{recipe['moved_time']} {registratur['change']}",
    }
    return {"paraphrase": original, "moved_time": {**original, family: moved}}, family


def check_windows(original, moved, family, group, weights):
    row_ids = load(ROW_CORPUS)["row_ids"]["furniersammlung"]
    test_splits = set(TEST_SPLITS.values())
    datasets = [{**data, "frames": {name: form for name, form in data["frames"].items()
                                  if form["split"] in test_splits}} for data in (original, moved)]
    for before, after in zip(*(contrasts(data, row_ids) for data in datasets), strict=True):
        split, _, names, original_specs = before
        assert before[:3] == after[:3]
        for name in names:
            original_spec, moved_spec = original_specs[name], after[3][name]
            assert {**original_spec, "reply": moved_spec["reply"]} == moved_spec
            if not name.startswith(f"{family}_"):
                assert original_spec == moved_spec
                continue
            target = original["objects"][original_spec["scope_object"]].lower()
            fronts = [mask_rows(CORRECTION + spec["reply"].partition(CORRECTION)[2].partition(",")[0])
                      for spec in (original_spec, moved_spec)]
            candidates = [list(OBJECT_MENTION.finditer(front)) for front in fronts]
            assert [match[0] for match in candidates[0]] == [match[0] for match in candidates[1]]
            removed = {DISPLACED[split]}
            if group == "familiar" and split == TEST_SPLITS["change_near"]:
                removed.add("abgleich")
            for first, second in zip(*candidates, strict=True):
                for arm, ratios in weights.items():
                    old = features(fronts[0], first, arm)
                    new = features(fronts[1], second, arm)
                    if first[0] != target:
                        assert old == new
                    elif arm == "local_words":
                        assert old & ratios.keys() == {"der"} | removed, (name, old, removed)
                        assert new & ratios.keys() == {"der"}, (name, new)
                    else:
                        assert new & ratios.keys() <= old & ratios.keys()


def main():
    base = experiment_data()
    fronts = development_fronts(base)
    weights = {arm: fit(fronts, arm) for arm in LEARNED_ARMS}
    scopes = {arm: partial(object_scope, changes_release=partial(release_is_changed, arm=arm, weights=ratios))
              for arm, ratios in weights.items()}
    variants, family = forms()
    datasets = {form: matched_data(base, families, weights["local_words"].keys())
                for form, families in variants.items()}
    audit = partial(audit_document, extra_scopes=scopes, expect_mit=False)
    for group in GROUPS:
        results, profiles = {}, {}
        for form, data in datasets.items():
            label = f"{form}/{group}"
            print(f"group / {label}")
            comparison = run_comparison(data[group], audit)
            profiles[form] = {key: counts for key, counts in comparison[1].items()
                              if not key[1].startswith(f"{family}_")}
            describe_windows(data[group], weights, fronts)
            results[form] = summarize(label, *comparison, role_rule_abstains=True)
        assert profiles["paraphrase"] == profiles["moved_time"]
        check_windows(datasets["paraphrase"][group], datasets["moved_time"][group], family, group, weights)
        for arm in LEARNED_ARMS:
            before, baseline = results["paraphrase"][arm]
            after, counts = results["moved_time"][arm]
            assert before == (4 if arm == "ordered_context" and group == "novel" else 8)
            assert baseline["grounded"] == (48 if before == 4 else 64)
            safe = counts["evidence_wrong_status"] == counts["unsupported"] == counts["alias_unneeded"] == 0
            expected_pairs = 4 if group == "novel" else 8
            expected = (expected_pairs, 64 if expected_pairs == 8 else 48, 0 if expected_pairs == 8 else 32)
            actual = (after, counts["grounded"], counts["evidence_outcome_row_missing"])
            print(f"criterion / {arm} / {group}: loss={before - after} matches_prediction={safe and actual == expected}")


if __name__ == "__main__":
    main()
