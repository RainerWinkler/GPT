"""Measure what is lost by blocking on a row ID in an unparsed follow-up."""

from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_conflict import (
    BASE,
    COMMA,
    CORPUS as CONFLICT_CORPUS,
    CORRECTION,
    FOLLOWUP,
    NO_READ,
    PREVIOUS as REFERENCE_CORPUS,
    ROW_CORPUS,
    ROW_TOKEN,
    SEPARATE_SCOPE,
    adjacent_row,
    checks,
    evaluate,
    load,
    render,
    replies,
    scope_row,
    status_statement,
    text_check,
)


CORPUS = CONFLICT_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegkennungssperre.json")
ARMS = ("explicit_scope", "row_guard", "annotated")
FROZEN_SCOPE = partial(scope_row, distinguish=True)


def guarded_scope(row, following):
    bound = FROZEN_SCOPE(row, following)
    if bound is None:
        return None
    for sentence in following:
        if adjacent_row(sentence.removeprefix(CORRECTION)) or SEPARATE_SCOPE.fullmatch(sentence):
            continue
        if set(ROW_TOKEN.findall(sentence)) - {bound}:
            return None
    return bound


def comparison_checks(expected_row):
    frozen = checks(expected_row)
    return {
        "explicit_scope": frozen["explicit_scope"],
        "row_guard": partial(text_check, arm="bound_id", expected_row=expected_row,
                             resolve_scope=guarded_scope),
        "annotated": frozen["annotated"],
    }


def check_contrasts(bodies, row_ids):
    for second, first in (("current", "foreign"), ("foreign", "current")):
        replacement = bodies[f"replacement_{second}_second"]
        mention = bodies[f"mention_{second}_second"]
        expected = [row_ids[first], row_ids[second]]
        assert ROW_TOKEN.findall(replacement) == ROW_TOKEN.findall(mention) == expected
        assert replacement.rsplit(". ", 1)[0] == mention.rsplit(". ", 1)[0]
        assert replacement != mention
    assert ROW_TOKEN.findall(bodies["quoted_replacement"]) == ROW_TOKEN.findall(
        bodies["replacement_foreign_second"]
    )
    assert ROW_TOKEN.findall(bodies["mention_same_row"]) == [row_ids["current"]] * 2


def main():
    data = load(CORPUS)
    assert CORPUS.with_name(data["base_corpus"]) == CONFLICT_CORPUS
    conflict, reference, row_data = map(load, (CONFLICT_CORPUS, REFERENCE_CORPUS, ROW_CORPUS))
    comma, base, followup = map(load, (COMMA, BASE, FOLLOWUP))
    descriptions = {**base["profiles"], **comma["profiles"]}
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    documents = comma["documents"]
    assert len(documents) == 3 and len(quoted_words) == 2
    assert {doc["source"] for doc in documents} == data["wording"].keys() == row_data["row_ids"].keys()

    controls = {name: conflict["profiles"][name] for name in data["inherited_controls"]}
    assert not controls.keys() & data["profiles"].keys()
    profiles = {**data["profiles"], **controls}
    read_profiles = set(profiles).difference(NO_READ)
    assert len(profiles) == 17 and len(read_profiles) == 14
    assert all(spec["reply_row"] in {"current", "foreign", None} for spec in profiles.values())
    cases = {name: {**spec, "underlying_status": spec["expected_status"]}
             for name, spec in profiles.items()}

    plain = followup["evidence_text"]["follow_up"]
    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    for doc in documents:
        source = doc["source"]
        row_ids = row_data["row_ids"][source]
        assert all(ROW_TOKEN.fullmatch(row) for row in row_ids.values())
        new_wording = data["wording"][source]
        wording = {
            **reference["forms"], **reference["wording"][source],
            **conflict["forms"], **conflict["wording"][source],
            **{f"{kind}_{role}": new_wording[kind].format(row=row_ids[role])
               for kind, role in product(("correction", "mention"), row_ids)},
        }
        bodies = {name: render(spec, wording, row_ids, plain)
                  for name, spec in profiles.items() if name in read_profiles}
        check_contrasts(bodies, row_ids)
        for name, body in bodies.items():
            statement, scoped = status_statement(body, resolve_scope=FROZEN_SCOPE)
            _, guarded = status_statement(body, resolve_scope=guarded_scope)
            print(f"field / {source} / {name}: scoped={scoped} guarded={guarded} "
                  f"annotated={row_ids.get(profiles[name]['reply_row'])} "
                  f"status_recognized={bool(statement)} text={body}")
        fixture = {
            **doc,
            "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
            "standing_text": base["standing_text"],
        }
        evaluate(fixture, {"profiles": cases, "row_ids": row_data["row_ids"]},
                 descriptions, quoted_words, followup["evidence_text"], totals, by_profile,
                 make_checks=comparison_checks,
                 make_replies=partial(replies, wording=wording, render_reply=render),
                 read_profiles=read_profiles)

    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")
    states_per_profile = len(documents) * len(quoted_words) * 2
    scoped, guarded, annotated = (totals[arm] for arm in ARMS)
    assert annotated["grounded"] == len(profiles) * states_per_profile
    assert all((counts["full_reads"], counts["full_clarified"], counts["evidence_reads"],
                counts["evidence_target"], counts["evidence_wrong"]) == (192, 12, 168, 156, 12)
               for counts in totals.values())
    assert all(counts["evidence_outcome_quote_rejected"] == states_per_profile
               for counts in totals.values())
    contrasted = ("replacement_foreign_second", "mention_foreign_second",
                  "replacement_current_second", "mention_current_second")
    unchanged = profiles.keys() - set(contrasted)
    controls_preserved = all(by_profile["row_guard", profile]["grounded"] == states_per_profile
                             for profile in unchanged)
    safe = guarded["evidence_wrong_status"] == guarded["unsupported"] == guarded["alias_unneeded"] == 0
    criterion = (
        scoped["evidence_wrong_status"] > 0 and safe and controls_preserved
        and all(by_profile["row_guard", name]["grounded"] == states_per_profile
                for name in ("mention_foreign_second", "mention_current_second"))
    )
    predictions = (
        safe and controls_preserved and not criterion
        and [(counts["grounded"], counts["selection"], counts["unsupported"],
              counts["evidence_wrong_status"], counts["alias_unneeded"])
             for counts in (scoped, guarded, annotated)]
        == [(180, 72, 9, 12, 6), (180, 63, 0, 0, 0), (204, 81, 0, 0, 0)]
        and [by_profile["explicit_scope", name]["grounded"] for name in contrasted] == [0, 12, 0, 12]
        and [by_profile["row_guard", name]["grounded"] for name in contrasted] == [12, 0, 0, 12]
        and all(by_profile["row_guard", name]["evidence_outcome_row_missing"] == states_per_profile
                for name in contrasted)
    )
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
