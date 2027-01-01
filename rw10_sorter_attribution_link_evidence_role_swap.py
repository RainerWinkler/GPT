"""Audit matched corrections where the same cue modifies either object."""

from collections import Counter
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_distance import (
    NEAREST_SCOPE,
    OBJECT_MENTION,
    check_contrasts,
    run_comparison,
)
from rw10_sorter_attribution_link_evidence_object import (
    CORRECTION,
    NO_READ,
    annotated_scope,
    contrasts,
    evaluate,
    load,
    object_replies,
    render,
    status_statement,
    text_check,
)
from rw10_sorter_attribution_link_evidence_role import (
    ARMS,
    CORPUS as ROLE_CORPUS,
    KNOWN_ADJUNCT,
    PLACEMENTS,
    ROLE_SCOPE,
    checks,
)


CORPUS = ROLE_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-rollentausch.json")
CUE_ROLES = ("change", "mention")
SPLITS = ("development", "test")


def experiment_data():
    data = load(CORPUS)
    assert Counter(family["split"] for family in data["families"].values()) == dict.fromkeys(SPLITS, 2)
    frames = {}
    for frame, family in data["families"].items():
        for cue_role, placement in product(CUE_ROLES, PLACEMENTS):
            phrases = family[f"cue_on_{cue_role}"]
            early, late = phrases["change"], phrases["mention"]
            if family["row_first"] != (placement == "change_near"):
                early, late = late, early
            if family["front"].startswith(f"{CORRECTION}{{early}}"):
                early = early[0].upper() + early[1:]
            front = family["front"].format(early=early, late=late, second="{second}",
                                            verb=phrases["verb"], end=phrases.get("end", ""))
            frames[f"{frame}_cue-{cue_role}_{placement}"] = {
                "split": f"{family['split']}-cue-{cue_role}_{placement}",
                "sentence": front + data["tail"],
            }
    return {**data, "frames": frames}


def audit_document(doc, data, controls, wording, row_ids, base, followup, descriptions,
                   quoted_words, totals, by_profile, paired, splits, *, extra_scopes=None, expect_mit=True):
    extra_scopes = extra_scopes or {}
    archive_split = data["archive_splits"][doc["source"]]
    archive_frames = {name: form for name, form in data["frames"].items()
                      if form["split"].startswith(f"{archive_split}-cue-")}
    pairs = list(contrasts({**data, "frames": archive_frames}, row_ids))
    profiles = controls.copy()
    cue_objects = {}
    for split, _, _, pair in pairs:
        assert not profiles.keys() & pair.keys()
        profiles.update(pair)
        splits[split].update(pair)
        for name, spec in pair.items():
            changed = spec["scope_object"]
            mentioned, = data["objects"].keys() - {changed}
            cue_objects[name] = data["objects"][changed if "-cue-change_" in split else mentioned]

    read_profiles = set(profiles).difference(NO_READ)
    plain = followup["evidence_text"]["follow_up"]
    bodies, fields = {}, {}
    for name in sorted(read_profiles):
        spec = profiles[name]
        body = bodies[name] = render(spec, wording, row_ids, plain)
        expected = row_ids.get(spec["reply_row"])
        if name in cue_objects:
            front = body.partition(CORRECTION)[2].partition(",")[0]
            cued = [match[0] for match in OBJECT_MENTION.finditer(front)
                    if KNOWN_ADJUNCT.search(front[:match.start()])]
            if expect_mit:
                assert front.lower().count("mit der ") == 1 and cued == [cue_objects[name]], (name, body)
            else:
                assert "mit" not in front.lower().split() and not cued, (name, body)
        statement, annotated = status_statement(body, resolve_scope=annotated_scope(spec.get("scope_object")))
        _, nearest = status_statement(body, resolve_scope=NEAREST_SCOPE)
        _, role = status_statement(body, resolve_scope=ROLE_SCOPE)
        assert statement and annotated == expected, (doc["source"], name, annotated, expected)
        fields[name] = (nearest, role, annotated)
        print(f"field / {doc['source']} / {name}: nearest={nearest} role={role} "
              f"annotated_object={annotated} expected={expected} text={body}")
        if extra_scopes:
            extra_rows = {arm: status_statement(body, resolve_scope=scope)[1]
                          for arm, scope in extra_scopes.items()}
            fields[name] += tuple(extra_rows.values())
            print(f"learned field / {doc['source']} / {name}: {extra_rows}")
    paired.update(check_contrasts(doc["source"], pairs, bodies, data["objects"],
                                  row_ids, fields, arms=(*ARMS, *extra_scopes)))

    def all_checks(expected_row):
        return {
            **checks(expected_row),
            **{arm: partial(text_check, arm="bound_id", expected_row=expected_row,
                            resolve_scope=scope) for arm, scope in extra_scopes.items()},
        }

    fixture = {
        **doc,
        "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
        "standing_text": base["standing_text"],
    }
    cases = {name: {**spec, "underlying_status": spec["expected_status"]}
             for name, spec in profiles.items()}
    evaluate(fixture, {"profiles": cases, "row_ids": {doc["source"]: row_ids}}, descriptions,
             quoted_words, followup["evidence_text"], totals, by_profile, make_checks=all_checks,
             make_replies=partial(object_replies, wording=wording), read_profiles=read_profiles)


def summarize(totals, by_profile, paired, splits):
    groups = {f"{split}-cue-{cue}_{placement}": (cue, placement)
              for split, cue, placement in product(SPLITS, CUE_ROLES, PLACEMENTS)}
    assert {split: len(names) for split, names in splits.items()} == {
        "controls": 12, **dict.fromkeys(groups, 8),
    }
    predictions = True
    for arm in ARMS:
        total = totals[arm]
        print(f"total / {arm}: {dict(sorted(total.items()))}")
        assert (total["full_reads"], total["full_clarified"], total["evidence_reads"],
                total["evidence_target"], total["evidence_wrong"],
                total["evidence_outcome_quote_rejected"]) == (516, 12, 492, 480, 12, 12)
        for split, profiles in splits.items():
            counts = sum((by_profile[arm, name] for name in profiles), Counter())
            print(f"split / {arm} / {split}: {dict(sorted(counts.items()))}")
            if split == "controls":
                assert counts["grounded"] == 144
                continue
            both, rows = (paired[arm, split, measure] for measure in ("both", "rows"))
            print(f"pairs / {arm} / {split}: both={both} correct_rows={rows}")
            cue, placement = groups[split]
            expected_success = (arm == "annotated_object"
                                or (arm == "nearest_object" and placement == "change_near")
                                or (arm == "role_rule" and cue == "mention"))
            pair_count = 8 if split.startswith("development-") else 4
            expected = (8 * pair_count, pair_count, 2 * pair_count, 0) if expected_success else (
                0, 0, 0, 4 * pair_count,
            )
            actual = counts["grounded"], both, rows, counts["evidence_wrong_status"]
            if arm == "annotated_object":
                assert actual == expected
            predictions = predictions and actual == expected

    annotated = totals["annotated_object"]
    assert annotated["grounded"] == 528
    assert annotated["evidence_wrong_status"] == annotated["unsupported"] == annotated["alias_unneeded"] == 0
    print("criterion_corpus_ready=True")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    summarize(*run_comparison(experiment_data(), audit_document))
