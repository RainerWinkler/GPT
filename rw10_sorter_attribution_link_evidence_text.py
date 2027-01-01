"""Compare how one row field is recovered from a retrieved evidence text."""

import re
from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_followup_evidence import CORPUS as FOLLOWUP
from rw10_sorter_attribution_link_comma_scope import BASE, CORPUS as COMMA
from rw10_sorter_attribution_link_evidence_row import CORPUS as PREVIOUS, check_reply, evaluate
from rw10_sorter_attribution_link_selection import make_evidence
from rw10_sorter_attribution_quoted_cues import QUOTE_SPAN


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-belegtextbindung.json")
ARMS = ("unique_id", "bound_id", "annotated")
NO_READ = ("periods", "full_adopted", "local_pending")
ROW_ID = r"[a-z]+-[0-9]+"
ROW_TOKEN = re.compile(rf"(?<![\w-]){ROW_ID}(?![\w-])")
STATUS_SENTENCE = re.compile(
    rf"(?:Für Zeile (?P<front>{ROW_ID}) gilt die Freigabe"
    rf"|Die Freigabe(?: zu Zeile (?P<inside>{ROW_ID}))? gilt)"
    r" für die (?P<action>Folgehandlung|Zitatübernahme)"
)


def status_statement(body, *, following_row=None, resolve_scope=None):
    sentences = [sentence.strip() for sentence in QUOTE_SPAN.sub("⟦Zitat⟧", body).split(".")[:-1]]
    matches = [(index, match) for index, sentence in enumerate(sentences)
               if (match := STATUS_SENTENCE.fullmatch(sentence))]
    if len(matches) != 1:
        return "", None
    (index, match), = matches
    row = match["front"] or match["inside"]
    if resolve_scope is not None:
        row = resolve_scope(row, sentences[index + 1:])
    elif row is None and following_row is not None and index + 1 < len(sentences):
        row = following_row(sentences[index + 1])
    return f"Die Freigabe gilt für die {match['action']}.", row


def unique_id(body):
    rows = set(ROW_TOKEN.findall(body))
    return next(iter(rows)) if len(rows) == 1 else None


def text_check(key, quote, replies, *, arm, expected_row, following_row=None, resolve_scope=None):
    fields = []
    for reply_key, cited, body, annotated in replies:
        statement, bound = status_statement(body, following_row=following_row, resolve_scope=resolve_scope)
        if arm == "unique_id":
            row = unique_id(body)
        elif arm == "bound_id":
            row = bound
        else:
            row = annotated
        fields.append((reply_key, cited, statement, row))
    return check_reply(key, quote, fields, expected_row=expected_row)


def checks(expected_row):
    return {arm: partial(text_check, arm=arm, expected_row=expected_row) for arm in ARMS}


def render(spec, wording, row_ids, plain):
    current_bound = wording["bound"].format(row=row_ids["current"])
    return spec["reply"].format(
        plain=plain,
        current_bound=current_bound,
        foreign_bound=wording["bound"].format(row=row_ids["foreign"]),
        copied=wording["copied"].format(statement=current_bound),
        subordinate=wording["subordinate"].format(**row_ids),
        reference=wording["reference"].format(**row_ids),
        aside=wording["aside"].format(**row_ids),
    )


def replies(key, quote, swapped_quote, payload, evidence_text, spec, row_ids, *,
            wording, render_reply=render):
    result = []
    for reply_key, cited, body in make_evidence(key, quote, payload, evidence_text):
        if reply_key != key:
            row = row_ids["current"]
            body = f"Die Freigabe zu Zeile {row} gilt für die Zitatübernahme."
        elif payload == "adopted":
            row = row_ids.get(spec["reply_row"])
            body = render_reply(spec, wording, row_ids, body)
            if spec.get("swap_quote"):
                cited = swapped_quote
        else:
            row = None
        result.append((reply_key, cited, body, row))
    return tuple(result)


def main():
    data = load(CORPUS)
    assert CORPUS.with_name(data["base_corpus"]) == PREVIOUS
    previous = load(PREVIOUS)
    comma, base, followup = load(COMMA), load(BASE), load(FOLLOWUP)
    descriptions = {**base["profiles"], **comma["profiles"]}
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    profiles = data["profiles"]
    read_profiles = set(profiles).difference(NO_READ)
    assert len(profiles) == 13 and len(read_profiles) == 10 and len(quoted_words) == 2
    assert {doc["source"] for doc in comma["documents"]} == data["wording"].keys() == previous["row_ids"].keys()
    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    for doc in comma["documents"]:
        source = doc["source"]
        row_ids, wording = previous["row_ids"][source], data["wording"][source]
        assert all(ROW_TOKEN.fullmatch(row) for row in row_ids.values())
        for profile in NO_READ:
            assert profiles[profile]["description"] == previous["profiles"][profile]["description"]
        for profile, spec in profiles.items():
            assert spec["reply_row"] in {"current", "foreign", None}
            if profile in read_profiles:
                body = render(spec, wording, row_ids, followup["evidence_text"]["follow_up"])
                statement, bound = status_statement(body)
                print(f"field / {source} / {profile}: unique={unique_id(body)} "
                      f"bound={bound} annotated={row_ids.get(spec['reply_row'])} "
                      f"status_recognized={bool(statement)} text={body}")
        fixture = {
            **doc,
            "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
            "standing_text": base["standing_text"],
        }
        evaluate(fixture, {**data, "row_ids": previous["row_ids"]}, descriptions, quoted_words,
                 followup["evidence_text"], totals, by_profile, make_checks=checks,
                 make_replies=partial(replies, wording=wording), read_profiles=read_profiles)

    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")

    raw, bound, annotated = (totals[arm] for arm in ARMS)
    assert all((counts["full_reads"], counts["full_clarified"], counts["evidence_reads"],
                counts["evidence_target"], counts["evidence_wrong"]) == (144, 12, 120, 96, 24)
               for counts in totals.values())
    assert annotated["grounded"] == 156, "annotated reference does not match the preassigned outcomes"
    assert all(counts["evidence_outcome_quote_rejected"] == counts["evidence_outcome_unresolved"] == 12
               for counts in totals.values())
    criterion = (
        raw["evidence_wrong_status"] > 0
        and bound["evidence_wrong_status"] == bound["unsupported"] == 0
        and all(by_profile["bound_id", profile]["evidence_clarified"] == 12
                for profile in ("relative_direct", "relative_foreign_mention"))
    )
    predictions = (
        criterion
        and [(counts["grounded"], counts["selection"], counts["unsupported"], counts["evidence_wrong_status"])
             for counts in (raw, bound, annotated)] == [(108, 27, 27, 36), (144, 27, 0, 0), (156, 36, 0, 0)]
        and all(by_profile["unique_id", profile]["evidence_wrong_status"] == 12
                for profile in ("relative_quote", "relative_subordinate", "independent_quote"))
        and by_profile["bound_id", "relative_reference"]["grounded"] == 0
    )
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
