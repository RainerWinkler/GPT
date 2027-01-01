"""Compare a rule for a known adjunct with proximity and annotated change roles."""

import re
from collections import Counter
from functools import partial

from rw10_sorter_attribution_link_evidence_distance import (
    CORPUS as DISTANCE_CORPUS,
    NEAREST_SCOPE,
    OBJECT_MENTION,
    check_contrasts,
    checks as distance_checks,
    run_comparison,
)
from rw10_sorter_attribution_link_evidence_object import (
    NO_READ,
    RELEASE,
    annotated_scope,
    contrasts,
    evaluate,
    load,
    object_replies,
    object_scope,
    render,
    status_statement,
    text_check,
)


CORPUS = DISTANCE_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjektrolle.json")
KNOWN_ADJUNCT = re.compile(r"\bmit der\s+$", re.IGNORECASE)
ARMS = ("nearest_object", "role_rule", "annotated_object")
PLACEMENTS = ("change_near", "mention_near")


def release_is_changed(front):
    mentions = list(OBJECT_MENTION.finditer(front))
    if len(mentions) < 2:
        return bool(RELEASE.search(front))
    candidates = [mention for mention in mentions
                  if not KNOWN_ADJUNCT.search(front[:mention.start()])]
    if len(candidates) != 1:
        return None
    return bool(RELEASE.fullmatch(candidates[0][0]))


ROLE_SCOPE = partial(object_scope, changes_release=release_is_changed)


def checks(expected_row):
    previous = distance_checks(expected_row)
    return {
        "nearest_object": previous["nearest_object"],
        "role_rule": partial(text_check, arm="bound_id", expected_row=expected_row,
                             resolve_scope=ROLE_SCOPE),
        "annotated_object": previous["annotated_object"],
    }


def experiment_data():
    data = load(CORPUS)
    assert CORPUS.with_name(data["development_corpus"]) == DISTANCE_CORPUS
    development = load(DISTANCE_CORPUS)
    frames = {name: form for name, form in development["frames"].items()
              if form["split"].startswith("development_")}
    for frame, forms in data["frames"].items():
        assert set(forms) == set(PLACEMENTS)
        for cue, adjunct in data["adjuncts"].items():
            for placement, front in forms.items():
                split = f"{cue}_{placement}"
                frames[f"{frame}_{split}"] = {
                    "split": split,
                    "sentence": front.replace("{mention}", adjunct) + data["tail"],
                }
    return {**data, "frames": frames}


def audit_document(doc, data, controls, wording, row_ids, base, followup, descriptions,
                   quoted_words, totals, by_profile, paired, splits):
    pairs = list(contrasts(data, row_ids))
    profiles = controls.copy()
    for split, _, _, pair in pairs:
        assert not profiles.keys() & pair.keys()
        profiles.update(pair)
        splits[split].update(pair)
    assert len(profiles) == 52

    read_profiles = set(profiles).difference(NO_READ)
    plain = followup["evidence_text"]["follow_up"]
    bodies = {name: render(profiles[name], wording, row_ids, plain) for name in sorted(read_profiles)}
    fields = {}
    for name, body in bodies.items():
        spec = profiles[name]
        expected = row_ids.get(spec["reply_row"])
        statement, annotated = status_statement(body, resolve_scope=annotated_scope(spec.get("scope_object")))
        _, nearest = status_statement(body, resolve_scope=NEAREST_SCOPE)
        _, role = status_statement(body, resolve_scope=ROLE_SCOPE)
        assert statement and annotated == expected, (doc["source"], name, annotated, expected)
        fields[name] = (nearest, role, annotated)
        print(f"field / {doc['source']} / {name}: nearest={nearest} role={role} "
              f"annotated_object={annotated} expected={expected} text={body}")
    paired.update(check_contrasts(doc["source"], pairs, bodies, data["objects"],
                                  row_ids, fields, arms=ARMS))

    fixture = {
        **doc,
        "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
        "standing_text": base["standing_text"],
    }
    cases = {name: {**spec, "underlying_status": spec["expected_status"]}
             for name, spec in profiles.items()}
    evaluate(fixture, {"profiles": cases, "row_ids": {doc["source"]: row_ids}}, descriptions,
             quoted_words, followup["evidence_text"], totals, by_profile, make_checks=checks,
             make_replies=partial(object_replies, wording=wording), read_profiles=read_profiles)


def summarize(totals, by_profile, paired, splits):
    split_counts = {}
    assert {split: len(names) for split, names in splits.items()} == {
        "controls": 12,
        **{f"development_{placement}": 4 for placement in PLACEMENTS},
        **{f"{cue}_{placement}": 8 for cue in ("known", "unseen") for placement in PLACEMENTS},
    }
    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for split, profiles in splits.items():
            counts = sum((by_profile[arm, name] for name in profiles), Counter())
            split_counts[arm, split] = counts
            print(f"split / {arm} / {split}: {dict(sorted(counts.items()))}")
            if split != "controls":
                print(f"pairs / {arm} / {split}: both={paired[arm, split, 'both']} "
                      f"correct_rows={paired[arm, split, 'rows']}")

    assert totals["annotated_object"]["grounded"] == 624
    assert all((counts["full_reads"], counts["full_clarified"], counts["evidence_reads"],
                counts["evidence_target"], counts["evidence_wrong"],
                counts["evidence_outcome_quote_rejected"]) == (612, 12, 588, 576, 12, 12)
               for counts in totals.values())
    role = totals["role_rule"]
    controls_complete = all(split_counts[arm, "controls"]["grounded"] == 144 for arm in ARMS)
    safe = role["evidence_wrong_status"] == role["unsupported"] == role["alias_unneeded"] == 0
    known_transfer = controls_complete and safe and all(
        split_counts["role_rule", f"known_{placement}"]["grounded"] == 96
        and paired["role_rule", f"known_{placement}", "both"] == 12
        for placement in PLACEMENTS
    )
    unrestricted_transfer = known_transfer and all(
        split_counts["role_rule", f"unseen_{placement}"]["grounded"] == 96
        and paired["role_rule", f"unseen_{placement}", "both"] == 12
        for placement in PLACEMENTS
    )
    predictions = (
        known_transfer and not unrestricted_transfer
        and all(split_counts["role_rule", f"development_{placement}"]["grounded"] == 48
                for placement in PLACEMENTS)
        and all(split_counts["role_rule", f"unseen_{placement}"]["grounded"] == 48
                and split_counts["role_rule", f"unseen_{placement}"]["evidence_outcome_row_missing"] == 96
                and paired["role_rule", f"unseen_{placement}", "rows"] == 0
                for placement in PLACEMENTS)
        and all(split_counts["nearest_object", f"{cue}_change_near"]["grounded"] == 96
                and split_counts["nearest_object", f"{cue}_mention_near"]["grounded"] == 0
                for cue in ("known", "unseen"))
        and [(counts["grounded"], counts["selection"], counts["unsupported"],
              counts["evidence_wrong_status"], counts["alias_missing"], counts["alias_unneeded"])
             for counts in (totals[arm] for arm in ARMS)]
        == [(384, 144, 90, 120, 60, 60), (528, 162, 0, 0, 48, 0), (624, 234, 0, 0, 0, 0)]
    )
    print(f"criterion_known_adjunct_transfer={known_transfer}")
    print(f"criterion_unrestricted_transfer={unrestricted_transfer}")
    print(f"predictions_met={predictions}")


def main():
    summarize(*run_comparison(experiment_data(), audit_document))


if __name__ == "__main__":
    main()
