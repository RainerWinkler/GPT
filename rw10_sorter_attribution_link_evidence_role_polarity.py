"""Audit frozen predicate rankers on matched archive annotations with swapped polarity."""

import re
from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_distance import (
    NEAREST_SCOPE, OBJECT_MENTION, ROW_CORPUS, object_distances, run_comparison,
)
from rw10_sorter_attribution_link_evidence_object import (
    CORRECTION, RELEASE, annotated_scope, contrasts, load, object_scope,
)
from rw10_sorter_attribution_link_evidence_role import ROLE_SCOPE
from rw10_sorter_attribution_link_evidence_role_pilot import features, fit, mask_rows, release_is_changed, words
from rw10_sorter_attribution_link_evidence_role_predicate_transfer import (
    ARMS, CORPUS as TRANSFER_CORPUS, TEST_CORPUS as PREDICATE_CORPUS, development_fronts,
)
from rw10_sorter_attribution_link_evidence_role_predicates import CHANGE_TO_MENTION
from rw10_sorter_attribution_link_evidence_role_swap import CORPUS as PILOT_CORPUS, audit_document, experiment_data
from rw10_sorter_attribution_link_evidence_role_vocabulary import TEST_SPLITS, summarize


CORPUS = PREDICATE_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaet.json")
ACTIONS = re.compile(r" (\w+) \((ja|nein)\) / (\w+) \((ja|nein)\)(?=\s|$)")
RULE = "polarity_rule"
METRICS = ("grounded", "evidence_outcome_row_missing", "evidence_wrong_status", "selection",
           "unsupported", "omitted", "alias_missing", "alias_unneeded")


def polarity_release(front):
    candidates = list(OBJECT_MENTION.finditer(front))
    if len(candidates) < 2:
        return bool(RELEASE.search(front))
    if len(candidates) != 2 or candidates[0][0].lower() == candidates[1][0].lower():
        return None

    orders, changes = [], []
    for candidate in candidates:
        action = ACTIONS.match(front, candidate.end())
        if action is None:
            return None
        first, first_polarity, second, second_polarity = action.groups()
        if first_polarity == second_polarity:
            return None
        if CHANGE_TO_MENTION.get(first) == second:
            change_polarity = first_polarity
        elif CHANGE_TO_MENTION.get(second) == first:
            change_polarity = second_polarity
        else:
            return None
        orders.append((first, second))
        if change_polarity == "ja":
            changes.append(candidate)
    if orders[0] == orders[1] and len(changes) == 1:
        return bool(RELEASE.fullmatch(changes[0][0]))
    return None


def action_lists(predicates, change_first):
    actions = [
        (f"{predicates['change']} (ja)", f"{predicates['mention']} (nein)"),
        (f"{predicates['change']} (nein)", f"{predicates['mention']} (ja)"),
    ]
    return tuple(" / ".join(pair if change_first else pair[::-1]) for pair in actions)


def test_data(base, templates, predicates, change_first):
    quoted = base["quoted_frame"]
    frames = {quoted: {**base["frames"][quoted], "split": "quote-fixture"}}
    changed, mentioned = action_lists(predicates, change_first)
    for (name, template), (placement, split) in product(templates.items(), TEST_SPLITS.items()):
        early, late = (("{object}", changed), ("{other}", mentioned))
        if placement == "mention_near":
            early, late = late, early
        front = template.format(second="{second}", early=early[0], early_actions=early[1],
                                late=late[0], late_actions=late[1])
        frames[f"{name}_cue-change_{placement}"] = {"split": split, "sentence": front + base["tail"]}
    return {**base, "frames": frames}


def pairs(data, fronts, predicates):
    row_ids = load(ROW_CORPUS)["row_ids"]["furniersammlung"]
    normalized_fronts = {tuple(mask_rows(front).split()) for front in fronts}
    frames = {name: form for name, form in data["frames"].items() if form["split"] in TEST_SPLITS.values()}
    groups = defaultdict(list)
    for split, rows, _, profiles in contrasts({**data, "frames": frames}, row_ids):
        for name, spec in profiles.items():
            sentence = CORRECTION + spec["reply"].partition(CORRECTION)[2]
            front = sentence.partition(",")[0]
            candidates = list(OBJECT_MENTION.finditer(front))
            order = tuple(candidate[0] for candidate in candidates)
            assert len(order) == len(set(order)) == 2
            assert tuple(mask_rows(front).split()) not in normalized_fronts
            for candidate in candidates:
                right = words(front[candidate.end():])[:4]
                assert set(right[::2]) == {predicates["change"], predicates["mention"]}
                assert set(right[1::2]) == {"ja", "nein"}
            left = tuple(features(front, candidate, "ordered_context") for candidate in candidates)
            groups[name.partition("_")[0], rows, order].append((split, name, spec, sentence, left))

    assert len(groups) == 8
    for (_, (first, second), _), pair in groups.items():
        (split_a, name_a, spec_a, sentence_a, left_a), (split_b, name_b, spec_b, sentence_b, left_b) = pair
        assert {split_a, split_b} == set(TEST_SPLITS.values()) and left_a == left_b
        front_a, comma_a, tail_a = sentence_a.partition(",")
        front_b, comma_b, tail_b = sentence_b.partition(",")
        assert comma_a == comma_b == "," and tail_a == tail_b
        assert object_distances(front_a) == object_distances(front_b)
        expected = tuple(row_ids[spec["reply_row"]] for spec in (spec_a, spec_b))
        assert set(expected) == {first, second}
        swaps = Counter((a, b) for a, b in zip(front_a.split(), front_b.split(), strict=True) if a != b)
        assert swaps == {("(ja)", "(nein)"): 2, ("(nein)", "(ja)"): 2}
        yield first, expected, (name_a, name_b), (spec_a, spec_b), (sentence_a, sentence_b)


def check_rule():
    prefix = "Freigabe gespeichert (ja) / nachgelesen (nein) und Registerangabe "
    for ending in (
        "gelöscht (nein) / nachgelesen (ja)",
        "gespeichert (ja) / nachgelesen (ja)",
        "gespeichert (ja) / nachgelesen (nein)",
        "gespeichert (nein) / nachgelesen",
        "nachgelesen (ja) / gespeichert (nein)",
    ):
        assert polarity_release(prefix + ending) is None
    assert polarity_release(prefix.replace("gespeichert (ja) / nachgelesen (nein)",
                                           "gespeichert (nein) / nachgelesen (ja)")
                            + "gespeichert (nein) / nachgelesen (ja)") is None


def frozen_scopes(development, family, predicates, objects):
    fronts = development_fronts(development, objects, predicates)
    assert {"ja", "nein"}.isdisjoint(token for front in fronts for token in words(front))
    scopes = {
        arm: partial(object_scope, changes_release=partial(release_is_changed, arm=arm, weights=fit(fronts, arm)))
        for arm in ARMS
    }
    return fronts, scopes


def audit_cases(base, templates, families, build_scopes):
    objects = tuple(load(PILOT_CORPUS.with_name(base["base_corpus"]))["objects"].values())
    results = defaultdict(Counter)
    for family, predicates in families.items():
        fronts, scopes = build_scopes(family, predicates, objects)
        scopes[RULE] = partial(object_scope, changes_release=polarity_release)
        for change_first in (True, False):
            group = f"{family}-{'change' if change_first else 'mention'}-first"
            data = test_data(base, templates, predicates, change_first)
            comparison = run_comparison(data, partial(audit_document, extra_scopes=scopes, expect_mit=False))
            summarize(group, *comparison, learned_arms=tuple(scopes), role_rule_abstains=True)
            profiles = comparison[1]
            for first, expected, names, specs, sentences in pairs(data, fronts, predicates):
                rules = {"nearest_object": NEAREST_SCOPE, "role_rule": ROLE_SCOPE, **scopes}
                actual = {arm: tuple(scope(first, [sentence]) for sentence in sentences)
                          for arm, scope in rules.items()}
                actual["annotated_object"] = tuple(annotated_scope(spec["scope_object"])(first, [sentence])
                                                   for spec, sentence in zip(specs, sentences, strict=True))
                for arm, rows in actual.items():
                    counts = sum((profiles[arm, name] for name in names), Counter())
                    assert (rows == expected) == (counts["grounded"] == 8)
                    result = results[arm]
                    result["pairs"] += 1
                    result["correct"] += rows == expected
                    result["correct_rows"] += sum(row == target for row, target in zip(rows, expected, strict=True))
                    result["wrong_rows"] += sum(row is not None and row != target
                                                for row, target in zip(rows, expected, strict=True))
                    result.update({metric: counts[metric] for metric in METRICS})
                assert actual[RULE] == actual["annotated_object"] == expected
                print(f"pair / {group} / {names}: expected={expected} actual={actual}")
    return results


def main():
    check_rule()
    base = experiment_data()
    templates = load(CORPUS)["frames"]
    families = load(PREDICATE_CORPUS)["families"]
    development = load(TRANSFER_CORPUS)["development_fronts"]
    results = audit_cases(base, templates, families, partial(frozen_scopes, development))
    for arm, counts in results.items():
        assert counts["pairs"] == 32
        if arm in {RULE, "annotated_object"}:
            assert counts["correct"] == 32 and counts["grounded"] == 256
            assert all(counts[metric] == 0 for metric in ("evidence_wrong_status", "unsupported", "alias_unneeded"))
        print(f"polarity / {arm}: {dict(counts)}")
    predicted = all(results[arm]["correct"] == 0 and results[arm]["evidence_outcome_row_missing"] == 256
                    for arm in ARMS)
    print(f"polarity / model_prediction_met={predicted}")


if __name__ == "__main__":
    main()
