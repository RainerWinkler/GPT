"""Compare row conflict checks with and without explicit changes of scope."""

import re
from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_link_evidence_reference import (
    BASE,
    COMMA,
    CORPUS as PREVIOUS,
    FOLLOWUP,
    NO_READ,
    ROW_CORPUS,
    ROW_ID,
    ROW_TOKEN,
    adjacent_row,
    evaluate,
    load,
    render,
    replies,
    status_statement,
    text_check,
)


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-beleggeltungskonflikt.json")
ARMS = ("adjacent_id", "block_conflict", "explicit_scope", "annotated")
EXPLICIT = ("correction_to_current", "correction_to_foreign",
            "separate_current_first", "separate_foreign_first")
RECOVERABLE = ("correction_to_current", "separate_current_first")
CORRECTION = "Berichtigung: "
SEPARATE_SCOPE = re.compile(
    rf"Eine andere, eigenständige Freigabe gilt ausschließlich für Zeile ({ROW_ID})"
)


def scope_row(row, following, *, distinguish):
    if row is None:
        if not following or (row := adjacent_row(following[0])) is None:
            return None
        following = following[1:]
    rows = {row}
    for sentence in following:
        if ordinary := adjacent_row(sentence):
            rows.add(ordinary)
        elif sentence.startswith(CORRECTION) and (corrected := adjacent_row(sentence[len(CORRECTION):])):
            if distinguish:
                rows = {corrected}
            else:
                rows.add(corrected)
        elif not distinguish and (separate := SEPARATE_SCOPE.fullmatch(sentence)):
            rows.add(separate[1])
    return next(iter(rows)) if len(rows) == 1 else None


def checks(expected_row):
    return {
        "adjacent_id": partial(text_check, arm="bound_id", expected_row=expected_row,
                               following_row=adjacent_row),
        "block_conflict": partial(text_check, arm="bound_id", expected_row=expected_row,
                                  resolve_scope=partial(scope_row, distinguish=False)),
        "explicit_scope": partial(text_check, arm="bound_id", expected_row=expected_row,
                                  resolve_scope=partial(scope_row, distinguish=True)),
        "annotated": partial(text_check, arm="annotated", expected_row=expected_row),
    }


def main():
    data = load(CORPUS)
    assert CORPUS.with_name(data["base_corpus"]) == PREVIOUS
    previous, row_data = load(PREVIOUS), load(ROW_CORPUS)
    comma, base, followup = load(COMMA), load(BASE), load(FOLLOWUP)
    descriptions = {**base["profiles"], **comma["profiles"]}
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    profiles = data["profiles"]
    read_profiles = set(profiles).difference(NO_READ)
    assert len(profiles) == 18 and len(read_profiles) == 15 and len(quoted_words) == 2
    assert {doc["source"] for doc in comma["documents"]} == data["wording"].keys() == row_data["row_ids"].keys()
    for profile in (*NO_READ, "direct", "intervening_approval", "independent_foreign"):
        assert profiles[profile] == previous["profiles"][profile]
    for spec in profiles.values():
        assert spec["reply_row"] in {"current", "foreign", None}
    cases = {name: {**spec, "underlying_status": spec["expected_status"]}
             for name, spec in profiles.items()}

    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    for doc in comma["documents"]:
        source = doc["source"]
        row_ids = row_data["row_ids"][source]
        assert all(ROW_TOKEN.fullmatch(row) for row in row_ids.values())
        wording = {**previous["forms"], **previous["wording"][source],
                   **data["forms"], **data["wording"][source]}
        for profile in profiles:
            if profile in read_profiles:
                spec = profiles[profile]
                body = render(spec, wording, row_ids, followup["evidence_text"]["follow_up"])
                statement, adjacent = status_statement(body, following_row=adjacent_row)
                _, blocked = status_statement(body, resolve_scope=partial(scope_row, distinguish=False))
                _, scoped = status_statement(body, resolve_scope=partial(scope_row, distinguish=True))
                print(f"field / {source} / {profile}: adjacent={adjacent} blocked={blocked} "
                      f"scoped={scoped} annotated={row_ids.get(spec['reply_row'])} "
                      f"status_recognized={bool(statement)} text={body}")
        fixture = {
            **doc,
            "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
            "standing_text": base["standing_text"],
        }
        evaluate(fixture, {"profiles": cases, "row_ids": row_data["row_ids"]},
                 descriptions, quoted_words, followup["evidence_text"], totals, by_profile,
                 make_checks=checks, make_replies=partial(replies, wording=wording, render_reply=render),
                 read_profiles=read_profiles)

    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")

    adjacent, blocked, scoped, annotated = (totals[arm] for arm in ARMS)
    states_per_profile = len(comma["documents"]) * len(quoted_words) * 2
    assert all((counts["full_reads"], counts["full_clarified"], counts["evidence_reads"],
                counts["evidence_target"], counts["evidence_wrong"]) == (204, 12, 180, 168, 12)
               for counts in totals.values())
    assert annotated["grounded"] == len(profiles) * states_per_profile
    assert all(counts["evidence_outcome_quote_rejected"] == states_per_profile
               for counts in totals.values())
    # All-or-none baseline profiles let the counts verify preservation state by state.
    assert all(by_profile["adjacent_id", profile]["grounded"] in (0, states_per_profile)
               for profile in profiles)
    criterion = (
        scoped["evidence_wrong_status"] == scoped["unsupported"] == scoped["alias_unneeded"] == 0
        and all(by_profile["explicit_scope", profile]["grounded"] == states_per_profile
                for profile in EXPLICIT)
        and all(by_profile["explicit_scope", profile]["grounded"] >= by_profile["adjacent_id", profile]["grounded"]
                for profile in profiles)
    )
    predictions = (
        criterion
        and [(counts["grounded"], counts["selection"], counts["unsupported"],
              counts["evidence_wrong_status"], counts["alias_unneeded"])
             for counts in (adjacent, blocked, scoped, annotated)]
        == [(144, 45, 36, 48, 24), (180, 36, 0, 0, 0), (204, 54, 0, 0, 0), (216, 63, 0, 0, 0)]
        and all(by_profile["explicit_scope", profile]["evidence_clarified"] == states_per_profile
                and by_profile["block_conflict", profile]["evidence_clarified"] == 0
                for profile in RECOVERABLE)
        and by_profile["explicit_scope", "paraphrased_correction"]["grounded"] == 0
    )
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
