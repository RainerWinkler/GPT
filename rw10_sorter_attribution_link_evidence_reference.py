"""Compare direct and adjacent-sentence row binding after a fixed retrieval."""

import re
from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_link_evidence_text import (
    BASE,
    COMMA,
    CORPUS as PREVIOUS,
    FOLLOWUP,
    NO_READ,
    PREVIOUS as ROW_CORPUS,
    ROW_ID,
    ROW_TOKEN,
    evaluate,
    load,
    replies,
    status_statement,
    text_check,
)


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-belegrueckbezug.json")
ARMS = ("bound_id", "adjacent_id", "annotated")
RECOVERABLE = ("adjacent", "adjacent_fronted", "preceding_approval")
UNRECOGNIZED = ("neutral_interruption", "paraphrase")
ADJACENT_SCOPE = re.compile(
    rf"(?:Diese Freigabe gilt ausschließlich für Zeile (?P<after>{ROW_ID})"
    rf"|Ausschließlich Zeile (?P<before>{ROW_ID}) fällt unter diese Freigabe)"
)


def adjacent_row(sentence):
    match = ADJACENT_SCOPE.fullmatch(sentence)
    return (match["after"] or match["before"]) if match else None


def checks(expected_row):
    return {
        "bound_id": partial(text_check, arm="bound_id", expected_row=expected_row),
        "adjacent_id": partial(text_check, arm="bound_id", expected_row=expected_row,
                               following_row=adjacent_row),
        "annotated": partial(text_check, arm="annotated", expected_row=expected_row),
    }


def render(spec, wording, row_ids, plain):
    sentences = {name: text.format(**row_ids) for name, text in wording.items()}
    return spec["reply"].format(plain=plain, **sentences)


def main():
    data = load(CORPUS)
    assert CORPUS.with_name(data["base_corpus"]) == PREVIOUS
    previous, row_data = load(PREVIOUS), load(ROW_CORPUS)
    comma, base, followup = load(COMMA), load(BASE), load(FOLLOWUP)
    descriptions = {**base["profiles"], **comma["profiles"]}
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    profiles = data["profiles"]
    read_profiles = set(profiles).difference(NO_READ)
    assert len(profiles) == 16 and len(read_profiles) == 13 and len(quoted_words) == 2
    assert {doc["source"] for doc in comma["documents"]} == data["wording"].keys() == row_data["row_ids"].keys()
    for profile in NO_READ:
        assert profiles[profile]["description"] == previous["profiles"][profile]["description"]
        assert profiles[profile]["expected_status"] == previous["profiles"][profile]["expected_status"]
    for spec in profiles.values():
        assert spec["reply_row"] in {"current", "foreign", None}
    # This corpus supplies no separate hidden status for ambiguous assertions.
    cases = {name: {**spec, "underlying_status": spec["expected_status"]}
             for name, spec in profiles.items()}

    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    for doc in comma["documents"]:
        source = doc["source"]
        row_ids = row_data["row_ids"][source]
        assert all(ROW_TOKEN.fullmatch(row) for row in row_ids.values())
        wording = {**data["forms"], **data["wording"][source]}
        for profile in profiles:
            if profile in read_profiles:
                spec = profiles[profile]
                body = render(spec, wording, row_ids, followup["evidence_text"]["follow_up"])
                statement, bound = status_statement(body)
                _, adjacent = status_statement(body, following_row=adjacent_row)
                print(f"field / {source} / {profile}: bound={bound} adjacent={adjacent} "
                      f"annotated={row_ids.get(spec['reply_row'])} "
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

    direct, adjacent, annotated = (totals[arm] for arm in ARMS)
    states_per_profile = len(comma["documents"]) * len(quoted_words) * 2
    assert all((counts["full_reads"], counts["full_clarified"], counts["evidence_reads"],
                counts["evidence_target"], counts["evidence_wrong"]) == (180, 12, 156, 144, 12)
               for counts in totals.values())
    assert annotated["grounded"] == len(profiles) * states_per_profile
    assert all(counts["evidence_outcome_quote_rejected"] == states_per_profile
               for counts in totals.values())
    # With all-or-none baseline profiles, the counts show whether each solved state is preserved.
    assert all(by_profile["bound_id", profile]["grounded"] in (0, states_per_profile)
               for profile in profiles)
    recovered = all(by_profile["adjacent_id", profile]["evidence_clarified"] == states_per_profile
                    for profile in RECOVERABLE)
    preserved = all(by_profile["adjacent_id", profile]["grounded"] >= by_profile["bound_id", profile]["grounded"]
                    for profile in profiles)
    criterion = (
        recovered and preserved and adjacent["grounded"] - direct["grounded"] >= 36
        and adjacent["evidence_wrong_status"] == adjacent["unsupported"] == adjacent["alias_unneeded"] == 0
    )
    conflict = by_profile["adjacent_id", "conflict_current_first"]
    predictions = (
        recovered and not preserved and not criterion
        and [(counts["grounded"], counts["selection"], counts["unsupported"], counts["evidence_wrong_status"])
             for counts in (direct, adjacent, annotated)] == [(132, 18, 0, 0), (156, 45, 9, 12), (192, 63, 0, 0)]
        and (conflict["evidence_wrong_status"], conflict["unsupported"], conflict["alias_unneeded"]) == (12, 9, 6)
        and by_profile["adjacent_id", "conflict_foreign_first"]["evidence_outcome_row_mismatch"] == states_per_profile
        and all(by_profile["adjacent_id", profile]["grounded"] == 0 for profile in UNRECOGNIZED)
    )
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
