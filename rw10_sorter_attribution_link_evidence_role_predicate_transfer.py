"""Compare left and bilateral contexts with whole predicate families held out."""

from collections import Counter
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_distance import run_comparison
from rw10_sorter_attribution_link_evidence_object import load, object_scope
from rw10_sorter_attribution_link_evidence_role_pilot import fit, release_is_changed, words
from rw10_sorter_attribution_link_evidence_role_predicates import (
    CORPUS as TEST_CORPUS,
    predicate_pairs,
    predicate_release,
    test_data,
)
from rw10_sorter_attribution_link_evidence_role_swap import CORPUS as PILOT_CORPUS, audit_document, experiment_data
from rw10_sorter_attribution_link_evidence_role_vocabulary import summarize


CORPUS = TEST_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-praedikattransfer.json")
ARMS = ("ordered_context", "bilateral_context")


def development_fronts(templates, objects, family):
    fronts = {}
    for template, order, change_first in product(templates, (objects, objects[::-1]), (True, False)):
        change, mention = family["change"], family["mention"]
        first, second = (change, mention) if change_first else (mention, change)
        front = template.format(second="zeilenkennung", early=order[0], late=order[1],
                                early_predicate=first, late_predicate=second).lower()
        fronts[front] = order[0 if change_first else 1].lower()
    assert len(fronts) == 16
    return fronts


def test_recipes(recipe):
    (first, original), (second, other) = recipe["families"].items()
    yield "original", recipe, {first: first, second: second}
    crossed = {first: {**other, "front": original["front"]},
               second: {**original, "front": other["front"]}}
    yield "crossed", {**recipe, "families": crossed}, {first: second, second: first}


def audit_folds(base, recipe, templates):
    objects = tuple(load(PILOT_CORPUS.with_name(base["base_corpus"]))["objects"].values())
    families = recipe["families"]
    results = Counter()
    for trained, family in families.items():
        fronts = development_fronts(templates, objects, family)
        seen_tokens = {token for front in fronts for token in words(front)}
        for name, predicates in families.items():
            members = {predicates["change"], predicates["mention"]}
            assert members & seen_tokens == (members if name == trained else set())

        weights = {arm: fit(fronts, arm) for arm in ARMS}
        for arm, values in weights.items():
            informative = [(feature, str(weight)) for feature, weight in sorted(values.items()) if weight != 1]
            print(f"development / {trained} / {arm}: fronts={len(fronts)} "
                  f"features={len(values)} nonunit_weights={informative}")
        scopes = {arm: partial(object_scope, changes_release=partial(release_is_changed, arm=arm, weights=values))
                  for arm, values in weights.items()}
        scopes["predicate_rule"] = partial(object_scope, changes_release=predicate_release)
        for mapping, test_recipe, frame_family in test_recipes(recipe):
            data = test_data(base, test_recipe)
            comparison = run_comparison(data, partial(audit_document, extra_scopes=scopes, expect_mit=False))
            profiles = comparison[1]
            summarize(f"{trained}-{mapping}", *comparison, learned_arms=tuple(scopes), role_rule_abstains=True)
            for first, expected, names, _, sentences in predicate_pairs(data, fronts):
                frame = names[0].partition("_")[0]
                group = "familiar" if frame_family[frame] == trained else "heldout"
                for arm, scope in scopes.items():
                    rows = tuple(scope(first, [sentence]) for sentence in sentences)
                    counts = sum((profiles[arm, name] for name in names), Counter())
                    assert (rows == expected) == (counts["grounded"] == 8)
                    if arm == "predicate_rule":
                        assert rows == expected
                    print(f"pair / {trained} / {mapping} / {group} / {arm} / {names}: "
                          f"expected={expected} actual={rows}")
                    results[group, arm, "pairs"] += 1
                    results[group, arm, "correct"] += rows == expected
                    results[group, arm, "same_bound"] += rows[0] is not None and rows[0] == rows[1]
                    results[group, arm, "wrong_rows"] += sum(
                        row is not None and row != target for row, target in zip(rows, expected, strict=True))
                    for metric in ("grounded", "evidence_outcome_row_missing", "evidence_wrong_status",
                                   "selection", "unsupported", "omitted", "alias_missing", "alias_unneeded"):
                        results[group, arm, metric] += counts[metric]
    return results


def main():
    results = audit_folds(experiment_data(), load(TEST_CORPUS), load(CORPUS)["development_fronts"])
    for group, arm in product(("familiar", "heldout"), (*ARMS, "predicate_rule")):
        counts = {metric: total for (label, model, metric), total in results.items()
                  if (label, model) == (group, arm)}
        assert counts["pairs"] == 16
        print(f"transfer / {group} / {arm}: {counts}")


if __name__ == "__main__":
    main()
