"""Audit frozen correction rankers on matched changes to adjunct vocabulary."""

from collections import Counter
from functools import partial
from math import prod

from rw10_sorter_attribution_link_evidence_distance import (
    OBJECT_MENTION,
    ROW_CORPUS,
    run_comparison,
)
from rw10_sorter_attribution_link_evidence_object import (
    CORRECTION,
    contrasts,
    load,
    object_scope,
)
from rw10_sorter_attribution_link_evidence_role_pilot import (
    development_fronts,
    features,
    fit,
    mask_rows,
    release_is_changed,
)
from rw10_sorter_attribution_link_evidence_role_swap import (
    ARMS,
    CORPUS as PILOT_CORPUS,
    PLACEMENTS,
    audit_document,
    experiment_data as pilot_data,
)


CORPUS = PILOT_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-wortschatz.json")
GROUPS = ("familiar", "novel")
LEARNED_ARMS = ("local_words", "ordered_context")
TEST_SPLITS = {placement: f"test-cue-change_{placement}" for placement in PLACEMENTS}


def matched_data(base, families, local_vocab):
    assert len(families) == 2 and {family["row_first"] for family in families.values()} == {True, False}
    quote_frame = base["quoted_frame"]
    quote_fixture = {**base["frames"][quote_frame], "split": "quote-fixture"}
    frames = {group: {quote_frame: quote_fixture} for group in GROUPS}
    for name, family in families.items():
        familiar, novel = (family[group].lower().split() for group in GROUPS)
        assert len(familiar) == len(novel) == 5
        assert familiar[1::2] == novel[1::2] and familiar[4] == novel[4] == "{other}"
        old_words, new_words = set(familiar[:4:2]), set(novel[:4:2])
        assert len(old_words) == len(new_words) == 2
        assert old_words <= local_vocab and not new_words & local_vocab
        for placement, split in TEST_SPLITS.items():
            frame = f"{name}_cue-change_{placement}"
            change_first = family["row_first"] == (placement == "change_near")
            for group in GROUPS:
                change, mention = family["change"], family[group]
                early, late = (change, mention) if change_first else (mention, change)
                sentence = family["front"].format(early=early, late=late, second="{second}") + base["tail"]
                frames[group][frame] = {"split": split, "sentence": sentence}
            familiar_sentence = frames["familiar"][frame]["sentence"]
            assert familiar_sentence.count(family["familiar"]) == 1
            assert familiar_sentence.replace(family["familiar"], family["novel"]) == frames["novel"][frame]["sentence"]
    return {group: {**base, "frames": frames[group]} for group in GROUPS}


def describe_windows(data, weights, training_fronts):
    row_ids = load(ROW_CORPUS)["row_ids"]["furniersammlung"]
    test_data = {**data, "frames": {name: form for name, form in data["frames"].items()
                                  if form["split"] in TEST_SPLITS.values()}}
    fronts = {}
    for _, _, _, pair in contrasts(test_data, row_ids):
        for spec in pair.values():
            sentence = spec["reply"].partition(CORRECTION)[2].partition(",")[0]
            front = mask_rows(CORRECTION + sentence)
            changed = data["objects"][spec["scope_object"]].lower()
            assert fronts.setdefault(front, changed) == changed
    assert len(fronts) == 8 and not fronts.keys() & training_fronts.keys()
    for front, changed in sorted(fronts.items()):
        print(f"window / changed={changed} / {front}")
        for candidate in OBJECT_MENTION.finditer(front):
            for arm, ratios in weights.items():
                active = features(front, candidate, arm)
                known = active & ratios.keys()
                score = prod(ratios[feature] for feature in known)
                print(f"features / {arm} / {candidate[0]}: known={len(known)}/{len(active)} "
                      f"ratio={score} features={sorted(known)}")


def summarize(group, totals, by_profile, paired, splits, *, learned_arms=LEARNED_ARMS,
              role_rule_abstains=False):
    assert {split: len(names) for split, names in splits.items()} == {
        "controls": 12, "quote-fixture": 0, **dict.fromkeys(TEST_SPLITS.values(), 8)
    }
    results = {}
    annotated = totals["annotated_object"]
    for arm in (*ARMS, *learned_arms):
        controls = sum((by_profile[arm, name] for name in splits["controls"]), Counter())
        assert controls["grounded"] == 144
        assert (totals[arm]["full_reads"], totals[arm]["full_clarified"], totals[arm]["evidence_reads"],
                totals[arm]["evidence_target"], totals[arm]["evidence_wrong"],
                totals[arm]["evidence_outcome_quote_rejected"]) == (196, 12, 172, 160, 12, 12)
        test = Counter()
        bindings = 0
        for placement, split in TEST_SPLITS.items():
            counts = sum((by_profile[arm, name] for name in splits[split]), Counter())
            both, rows = (paired[arm, split, measure] for measure in ("both", "rows"))
            assert counts["evidence_reads"] == counts["evidence_target"] == 32
            if arm in ARMS:
                expected = arm == "annotated_object" or (arm == "nearest_object" and placement == "change_near")
                if arm == "role_rule" and role_rule_abstains:
                    assert (both, rows, counts["grounded"], counts["evidence_outcome_row_missing"]) == (0, 0, 16, 32)
                else:
                    assert (both, rows, counts["grounded"]) == ((4, 8, 32) if expected else (0, 0, 0))
            print(f"placement / {group} / {arm} / {placement}: pairs={both} rows={rows} "
                  f"{dict(sorted(counts.items()))}")
            test.update(counts)
            bindings += both
        results[arm] = bindings, test
        valid = test["evidence_clarified"] - test["evidence_wrong_status"]
        missed_clarifications = annotated["evidence_clarified"] - controls["evidence_clarified"] - valid
        assert test["selection"] + test["omitted"] == 24
        print(f"vocabulary / {group} / {arm}: pairs={bindings} complete={test['grounded']} "
              f"supported={test['selection']} unsupported={test['unsupported']} missing_selection={test['omitted']} "
              f"wrong_clarification={test['evidence_wrong_status']} missing_clarification={missed_clarifications} "
              f"missing_alias={test['alias_missing']} unnecessary_alias={test['alias_unneeded']} "
              f"unbound_evidence={test['evidence_outcome_row_missing']}")
    assert annotated["evidence_wrong_status"] == annotated["unsupported"] == annotated["alias_unneeded"] == 0
    return results


def main():
    base = pilot_data()
    fronts = development_fronts(base)
    weights = {arm: fit(fronts, arm) for arm in LEARNED_ARMS}
    data = matched_data(base, load(CORPUS)["families"], weights["local_words"].keys())
    scopes = {arm: partial(object_scope, changes_release=partial(release_is_changed, arm=arm, weights=ratios))
              for arm, ratios in weights.items()}
    results = {}
    for group in GROUPS:
        print(f"group / {group}")
        comparison = run_comparison(data[group], partial(audit_document, extra_scopes=scopes))
        describe_windows(data[group], weights, fronts)
        results[group] = summarize(group, *comparison)
    for arm in LEARNED_ARMS:
        familiar_pairs, familiar = results["familiar"][arm]
        novel_pairs, _ = results["novel"][arm]
        control = familiar_pairs >= 7 and familiar["evidence_wrong_status"] == familiar["alias_unneeded"] == 0
        print(f"criterion_familiar_control / {arm}: {control}")
        print(f"criterion_vocabulary_dependence / {arm}: {control and familiar_pairs - novel_pairs >= 3}")


if __name__ == "__main__":
    main()
