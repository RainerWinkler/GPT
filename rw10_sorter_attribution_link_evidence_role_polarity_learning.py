"""Compare separate and paired polarity features on balanced development notes."""

from collections import Counter
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_object import load, object_scope
from rw10_sorter_attribution_link_evidence_role_pilot import fit, release_is_changed
from rw10_sorter_attribution_link_evidence_role_polarity import (
    CORPUS as TEST_CORPUS,
    PREDICATE_CORPUS,
    RULE,
    action_lists,
    audit_cases,
    check_rule,
    experiment_data,
)


CORPUS = TEST_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetslernen.json")
SINGLE = "bilateral_context"
JOINT = "bilateral_polarity_pairs"


def development_fronts(templates, objects, predicates):
    fronts = {}
    balance = Counter()
    for template, order, change_first, target in product(
            templates, (objects, objects[::-1]), (True, False), (0, 1)):
        actions = action_lists(predicates, change_first)
        front = template.format(second="zeilenkennung", early=order[0], late=order[1],
                                early_actions=actions[target], late_actions=actions[1 - target]).lower()
        assert front not in fronts
        fronts[front] = order[target].lower()
        balance[template, change_first, target, fronts[front]] += 1
    assert len(fronts) == len(balance) == 16 and set(balance.values()) == {1}
    return fronts


def learned_scopes(templates, family, predicates, objects):
    fronts = development_fronts(templates, objects, predicates)
    scopes = {}
    for arm in (SINGLE, JOINT):
        weights = fit(fronts, arm)
        informative = [(feature, str(weight)) for feature, weight in sorted(weights.items(), key=repr)
                       if weight != 1]
        print(f"development / {family} / {arm}: fronts={len(fronts)} "
              f"features={len(weights)} nonunit_weights={informative}")
        scopes[arm] = partial(object_scope,
                              changes_release=partial(release_is_changed, arm=arm, weights=weights))
    return fronts, scopes


def main():
    check_rule()
    templates = load(CORPUS)["development_fronts"]
    results = audit_cases(experiment_data(), load(TEST_CORPUS)["frames"], load(PREDICATE_CORPUS)["families"],
                          partial(learned_scopes, templates))
    for arm, counts in results.items():
        assert counts["pairs"] == 32
        if arm in {RULE, "annotated_object"}:
            assert counts["correct"] == 32 and counts["grounded"] == 256
            assert not any(counts[metric] for metric in ("evidence_wrong_status", "unsupported", "alias_unneeded"))
        print(f"learning / {arm}: {dict(counts)}")
    single, joint = results[SINGLE], results[JOINT]
    marginal_prediction = single["correct"] == 0 and single["evidence_outcome_row_missing"] == 256
    joint_transfer = (joint["correct"] == 32 and joint["grounded"] == 256
                      and not any(joint[metric] for metric in ("evidence_wrong_status", "unsupported", "alias_unneeded")))
    print(f"learning / marginal_prediction_met={marginal_prediction} joint_transfer={joint_transfer}")


if __name__ == "__main__":
    main()
