"""Audit whether frozen polarity scores can support selective binding."""

from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_distance import OBJECT_MENTION, run_comparison
from rw10_sorter_attribution_link_evidence_object import (
    CORRECTION, NO_READ, ROW_TOKEN, evaluate, load, object_scope, render, replies,
    status_statement, text_check,
)
from rw10_sorter_attribution_link_evidence_role_polarity import (
    ACTIONS, CORPUS as TEST_CORPUS, METRICS, PILOT_CORPUS, PREDICATE_CORPUS, RULE,
    experiment_data, pairs, polarity_release, test_data,
)
from rw10_sorter_attribution_link_evidence_role_polarity_learning import (
    CORPUS as DEVELOPMENT_CORPUS, JOINT, learned_scopes,
)


CORPUS = TEST_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetsluecken.json")
REFERENCE = "annotated_object"
VARIANT_METRICS = (*METRICS, "evidence_clarified", "evidence_outcome_row_mismatch",
                   "full_reads", "evidence_reads", "evidence_target")


def edit_action_list(reply, target, changed_object, transform):
    prefix, correction, rest = reply.partition(CORRECTION)
    front, comma, tail = rest.partition(",")
    assert correction and comma
    mentions = list(OBJECT_MENTION.finditer(front))
    assert len(mentions) == 2 and len({match[0] for match in mentions}) == 2
    assert target in {"changed", "mentioned"}
    changed = target == "changed"
    mention, = (match for match in mentions if (match[0] == changed_object) == changed)
    actions = ACTIONS.match(front, mention.end())
    assert actions is not None
    new_front = front[:actions.start()] + transform(actions[0]) + front[actions.end():]
    assert ROW_TOKEN.findall(new_front) == ROW_TOKEN.findall(front)
    return prefix + correction + new_front + comma + tail


def edit_note(reply, variant, predicates, changed_object):
    if "replacement" not in variant:
        return reply
    predicate = predicates[variant["predicate"]]
    original = f"{predicate} ({variant['marker']})"
    marker = variant["replacement"]
    replacement = f"{predicate} ({marker})" if marker else predicate

    def replace_marker(actions):
        assert actions.count(original) == 1
        return actions.replace(original, replacement)

    return edit_action_list(reply, variant["object"], changed_object, replace_marker)


def audit_document(doc, data, controls, wording, row_ids, base, followup, descriptions,
                   quoted_words, totals, by_profile, _paired, _splits, *,
                   fronts, predicates, variants, scopes, fields, edit=edit_note, base_scope=None):
    source = doc["source"]
    profiles = controls.copy()
    plain = followup["evidence_text"]["follow_up"]
    if data["archive_splits"][source] == "test":
        for _, _, names, specs, _ in pairs(data, fronts, predicates):
            for name, spec in zip(names, specs, strict=True):
                complete_body = render(spec, wording, row_ids, plain)
                original_row = row_ids[spec["reply_row"]]
                statement, row = status_statement(complete_body, resolve_scope=base_scope or scopes[RULE])
                assert statement and row == original_row
                for variant_name, variant in variants.items():
                    reply = edit(spec["reply"], variant, predicates, data["objects"][spec["scope_object"]])
                    case = {**spec, "reply": reply}
                    if variant["expected"] == "open":
                        case.update(reply_row=None, expected_status="open")
                    elif variant["expected"] == "opposite":
                        opposite = {"current": "foreign", "foreign": "current"}[spec["reply_row"]]
                        status = {"current": "adopted", "foreign": "open"}[opposite]
                        case.update(reply_row=opposite, expected_status=status)
                    else:
                        assert variant["expected"] == "original"
                    profile = f"{variant_name}/{name}"
                    assert profile not in profiles
                    profiles[profile] = case
                    body = render(case, wording, row_ids, plain)
                    goal = row_ids.get(case["reply_row"])
                    assert (body == complete_body) == (variant_name == "complete")
                    assert ROW_TOKEN.findall(body) == ROW_TOKEN.findall(complete_body)
                    actual = {}
                    for arm, scope in scopes.items():
                        seen_statement, bound = status_statement(body, resolve_scope=scope)
                        assert seen_statement == statement
                        counts = fields[arm, variant_name]
                        counts["notes"] += 1
                        counts["correct_rows"] += goal is not None and bound == goal
                        counts["unfounded_rows"] += bound is not None and bound != goal
                        counts["correct_abstentions"] += bound is None and goal is None
                        counts["missed_rows"] += bound is None and goal is not None
                        actual[arm] = bound
                    print(f"field / {source} / {profile}: expected={goal} actual={actual} text={body}")

    def checks(expected_row):
        return {
            **{arm: partial(text_check, arm="bound_id", expected_row=expected_row, resolve_scope=scope)
               for arm, scope in scopes.items()},
            REFERENCE: partial(text_check, arm="annotated", expected_row=expected_row),
        }

    fixture = {
        **doc,
        "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
        "standing_text": base["standing_text"],
    }
    cases = {name: {**spec, "underlying_status": spec["expected_status"]} for name, spec in profiles.items()}
    evaluate(fixture, {"profiles": cases, "row_ids": {source: row_ids}}, descriptions,
             quoted_words, followup["evidence_text"], totals, by_profile, make_checks=checks,
             make_replies=partial(replies, wording=wording, render_reply=render),
             read_profiles=set(profiles).difference(NO_READ))


def main():
    variants = load(CORPUS)["variants"]
    base = experiment_data()
    templates = load(TEST_CORPUS)["frames"]
    families = load(PREDICATE_CORPUS)["families"]
    development = load(DEVELOPMENT_CORPUS)["development_fronts"]
    objects = tuple(load(PILOT_CORPUS.with_name(base["base_corpus"]))["objects"].values())
    fields, states = defaultdict(Counter), defaultdict(Counter)
    arms = (JOINT, RULE, REFERENCE)
    for (family, predicates), change_first in product(families.items(), (True, False)):
        fronts, learned = learned_scopes(development, family, predicates, objects)
        scopes = {JOINT: learned[JOINT], RULE: partial(object_scope, changes_release=polarity_release)}
        data = test_data(base, templates, predicates, change_first)
        audit = partial(audit_document, fronts=fronts, predicates=predicates,
                        variants=variants, scopes=scopes, fields=fields)
        totals, by_profile, _, splits = run_comparison(data, audit)
        for arm in arms:
            control = sum((by_profile[arm, name] for name in splits["controls"]), Counter())
            assert control["grounded"] == 144 and control["evidence_outcome_quote_rejected"] == 12
            assert (totals[arm]["full_reads"], totals[arm]["evidence_reads"],
                    totals[arm]["evidence_target"]) == (580, 556, 544)
            for variant in variants:
                profiles = [counts for (tested_arm, name), counts in by_profile.items()
                            if tested_arm == arm and name.startswith(f"{variant}/")]
                assert len(profiles) == 16
                counts = sum(profiles, Counter())
                assert counts["full_reads"] == counts["evidence_reads"] == counts["evidence_target"] == 64
                if arm == REFERENCE or variant == "complete":
                    assert counts["grounded"] == 64
                    assert not any(counts[key] for key in ("evidence_wrong_status", "unsupported", "alias_unneeded"))
                states[arm, variant].update({key: counts[key] for key in VARIANT_METRICS})

    for variant, arm in product(variants, arms):
        field_counts = fields[arm, variant] if arm != REFERENCE else Counter(
            notes=64, correct_rows=64 * (variants[variant]["expected"] == "original"),
            correct_abstentions=64 * (variants[variant]["expected"] == "open"))
        assert field_counts["notes"] == 64
        assert sum(field_counts[key] for key in (
            "correct_rows", "unfounded_rows", "correct_abstentions", "missed_rows")) == 64
        print(f"gaps / {variant} / {arm}: fields={dict(field_counts)} states={dict(states[arm, variant])}")

    retains = all(fields[JOINT, variant]["correct_rows"] == 64
                  for variant in ("read_missing", "read_conflict"))
    abstains = all(fields[JOINT, variant]["correct_abstentions"] == 64
                   for variant, spec in variants.items() if spec["expected"] == "open")
    grounded = all(states[JOINT, variant]["grounded"] == 256 for variant in variants)
    print(f"gaps / criterion_met={retains and abstains and grounded} retained_read_variants={retains} "
          f"abstained_on_ambiguous_changes={abstains}")


if __name__ == "__main__":
    main()
