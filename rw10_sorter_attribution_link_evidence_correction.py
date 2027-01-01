"""Test the frozen scope check on crossed correction and scope paraphrases."""

from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_conflict import (
    BASE,
    COMMA,
    CORPUS as CONFLICT_CORPUS,
    FOLLOWUP,
    NO_READ,
    PREVIOUS as REFERENCE_CORPUS,
    ROW_CORPUS,
    checks,
    evaluate,
    load,
    render,
    replies,
    scope_row,
    status_statement,
)


CORPUS = CONFLICT_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegberichtigung.json")
ARMS = ("explicit_scope", "annotated")
FORMS = tuple(product(("known", "new"), repeat=2))


def profile_name(hint, scope, direction):
    return f"{hint}_hint_{scope}_scope_{direction}"


def correction_profiles(data, wording, row_ids):
    for (hint, scope), (direction, spec) in product(FORMS, data["directions"].items()):
        first = wording["initial_scope"].format(row=row_ids[spec["first"]])
        second = wording[f"{scope}_scope"].format(row=row_ids[spec["second"]])
        yield profile_name(hint, scope, direction), {
            "description": "relative",
            "reply": f"{{plain}} {first} {wording[f'{hint}_hint']}{second}",
            "reply_row": spec["reply_row"],
            "expected_status": spec["expected_status"],
        }


def frozen_checks(expected_row):
    comparators = checks(expected_row)
    return {arm: comparators[arm] for arm in ARMS}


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
    controls["separate_note_to_foreign"] = data["separate_note_to_foreign"]
    known_scope = partial(scope_row, distinguish=True)
    plain = followup["evidence_text"]["follow_up"]
    states_per_profile = len(documents) * len(quoted_words) * 2
    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    for doc in documents:
        source = doc["source"]
        row_ids = row_data["row_ids"][source]
        wording = {**reference["forms"], **reference["wording"][source],
                   **conflict["forms"], **conflict["wording"][source]}
        forms = {**data["forms"], **data["wording"][source]}
        profiles = {**dict(correction_profiles(data, forms, row_ids)), **controls}
        read_profiles = set(profiles).difference(NO_READ)
        assert len(profiles) == 16 and len(read_profiles) == 13
        for direction in data["directions"]:
            profile = profiles[profile_name("known", "known", direction)]
            control = conflict["profiles"][f"correction_{direction}"]
            assert render(profile, wording, row_ids, plain) == render(control, wording, row_ids, plain)
        cases = {}
        for name, spec in profiles.items():
            assert spec["reply_row"] in {"current", "foreign", None}
            cases[name] = {**spec, "underlying_status": spec["expected_status"]}
            if name in read_profiles:
                body = render(spec, wording, row_ids, plain)
                statement, row = status_statement(body, resolve_scope=known_scope)
                print(f"field / {source} / {name}: scoped={row} annotated={row_ids.get(spec['reply_row'])} "
                      f"status_recognized={bool(statement)} text={body}")
        fixture = {
            **doc,
            "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
            "standing_text": base["standing_text"],
        }
        evaluate(fixture, {"profiles": cases, "row_ids": row_data["row_ids"]},
                 descriptions, quoted_words, followup["evidence_text"], totals, by_profile,
                 make_checks=frozen_checks, make_replies=partial(replies, wording=wording, render_reply=render),
                 read_profiles=read_profiles)

    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")

    scoped, annotated = (totals[arm] for arm in ARMS)
    assert annotated["grounded"] == len(profiles) * states_per_profile
    assert all((counts["full_reads"], counts["full_clarified"], counts["evidence_reads"],
                counts["evidence_target"], counts["evidence_wrong"]) == (180, 12, 156, 144, 12)
               for counts in totals.values())
    assert all(counts["evidence_outcome_quote_rejected"] == states_per_profile
               for counts in totals.values())
    baseline = by_profile["explicit_scope", profile_name("known", "known", "to_current")]
    baseline_foreign = by_profile["explicit_scope", profile_name("known", "known", "to_foreign")]
    single_changes = (("new", "known"), ("known", "new"))
    criterion = (
        baseline["grounded"] == baseline_foreign["grounded"] == states_per_profile
        and all(by_profile["explicit_scope", profile_name(hint, scope, "to_foreign")]["evidence_wrong_status"] > 0
                for hint, scope in single_changes)
    )
    predictions = (
        criterion
        and all(by_profile["explicit_scope", profile_name(hint, scope, "to_foreign")]["evidence_wrong_status"]
                == states_per_profile for hint, scope in FORMS[1:])
        and all(by_profile["explicit_scope", profile_name(hint, scope, "to_current")]["evidence_clarified"] == 0
                for hint, scope in FORMS[1:])
        and all(by_profile["explicit_scope", profile]["evidence_outcome_row_missing"] == states_per_profile
                for profile in ("paraphrased_correction", "separate_note_to_foreign"))
        and [(counts["grounded"], counts["selection"], counts["unsupported"],
              counts["evidence_wrong_status"], counts["alias_unneeded"])
             for counts in (scoped, annotated)] == [(108, 27, 27, 36, 18), (192, 63, 0, 0, 0)]
    )
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
