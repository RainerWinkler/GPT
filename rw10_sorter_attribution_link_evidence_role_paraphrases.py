"""Compare frozen correction rankers on paired natural paraphrases without 'mit'."""

from functools import partial

from rw10_sorter_attribution_link_evidence_distance import run_comparison
from rw10_sorter_attribution_link_evidence_object import load, object_scope
from rw10_sorter_attribution_link_evidence_role_pilot import development_fronts, fit, release_is_changed
from rw10_sorter_attribution_link_evidence_role_swap import audit_document, experiment_data
from rw10_sorter_attribution_link_evidence_role_vocabulary import (
    CORPUS as ORIGINAL_CORPUS,
    GROUPS,
    LEARNED_ARMS,
    describe_windows,
    matched_data,
    summarize,
)


CORPUS = ORIGINAL_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-paraphrasen.json")


def paired_families():
    data = load(CORPUS)
    assert CORPUS.with_name(data["base_corpus"]) == ORIGINAL_CORPUS
    original = load(ORIGINAL_CORPUS)["families"]
    assert original.keys() == data["rewrites"].keys()
    rewritten = {}
    for name, family in original.items():
        rewrite = data["rewrites"][name]
        verb = f" {rewrite['original_verb']} "
        assert family["front"].count(verb) == 1 and family["change"] == "mit der {object}"
        assert rewrite["change"].endswith(" {object}") and "mit" not in rewrite["change"].split()
        front = family["front"].replace(verb, f" {rewrite['verb']} ", 1) + rewrite["suffix"]
        rewritten[name] = {**family, "front": front, "change": rewrite["change"]}
    return {"original": original, "paraphrase": rewritten}


def main():
    base = experiment_data()
    fronts = development_fronts(base)
    weights = {arm: fit(fronts, arm) for arm in LEARNED_ARMS}
    scopes = {arm: partial(object_scope, changes_release=partial(release_is_changed, arm=arm, weights=ratios))
              for arm, ratios in weights.items()}
    results = {}
    for form, families in paired_families().items():
        datasets = matched_data(base, families, weights["local_words"].keys())
        paraphrase = form == "paraphrase"
        for group in GROUPS:
            label = f"{form}/{group}"
            dataset = datasets[group]
            print(f"group / {label}")
            comparison = run_comparison(dataset, partial(audit_document, extra_scopes=scopes,
                                                        expect_mit=not paraphrase))
            describe_windows(dataset, weights, fronts)
            results[form, group] = summarize(label, *comparison, role_rule_abstains=paraphrase)

    for arm in LEARNED_ARMS:
        losses = {}
        for group in GROUPS:
            original, baseline = results["original", group][arm]
            assert (original, baseline["grounded"], baseline["evidence_wrong_status"],
                    baseline["alias_unneeded"]) == (8, 64, 0, 0)
            rewritten, counts = results["paraphrase", group][arm]
            loss = losses[group] = original - rewritten
            safe = counts["evidence_wrong_status"] == counts["alias_unneeded"] == 0
            print(f"criterion / {arm} / {group}: loss={loss} safe_transfer={rewritten >= 7 and safe}")
        print(f"criterion / {arm}: novel_loss_at_least_two={losses['novel'] >= 2} "
              f"larger_loss_novel={losses['novel'] > losses['familiar']}")


if __name__ == "__main__":
    main()
