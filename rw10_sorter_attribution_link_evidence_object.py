"""Compare a word cue with an annotated correction object in matched replies."""

import re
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
    evaluate,
    load,
    render,
    replies,
    status_statement,
    text_check,
)
from rw10_sorter_attribution_link_evidence_row import check_reply
from rw10_sorter_attribution_link_evidence_row_guard import CORPUS as GUARD_CORPUS, FROZEN_SCOPE


CORPUS = CONFLICT_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-beleggeltungsobjekt.json")
ARMS = ("explicit_scope", "word_rule", "annotated_object")
RELEASE = re.compile(r"\bFreigabe\b", re.IGNORECASE)
WORDS = re.compile(r"\w+")


def object_scope(row, following, *, changes_release):
    scopes = []
    for sentence in following:
        front, comma, back = sentence.partition(",")
        new_rows, old_rows = ROW_TOKEN.findall(front), ROW_TOKEN.findall(back)
        if (sentence.startswith(CORRECTION) and comma and len(new_rows) == len(old_rows) == 1
                and new_rows != old_rows):
            change = changes_release(front)
            if change is None:
                return None
            if change:
                scopes.append(f"{CORRECTION}Diese Freigabe gilt ausschließlich für Zeile {new_rows[0]}")
        else:
            scopes.append(sentence)
    return FROZEN_SCOPE(row, scopes)


def word_scope(row, following):
    return object_scope(row, following, changes_release=lambda front: bool(RELEASE.search(front)))


def annotated_scope(scope_object):
    if scope_object is None:
        return FROZEN_SCOPE
    return partial(object_scope, changes_release=lambda _: scope_object == "release")


def object_replies(key, quote, swapped_quote, payload, evidence_text, spec, row_ids, *, wording):
    fields = replies(key, quote, swapped_quote, payload, evidence_text, spec, row_ids,
                     wording=wording, render_reply=render)
    return tuple((reply_key, cited, body, spec.get("scope_object") if reply_key == key else None)
                 for reply_key, cited, body, _ in fields)


def object_check(key, quote, replies, *, expected_row):
    fields = []
    for reply_key, cited, body, scope_object in replies:
        statement, row = status_statement(body, resolve_scope=annotated_scope(scope_object))
        fields.append((reply_key, cited, statement, row))
    return check_reply(key, quote, fields, expected_row=expected_row)


def comparison_checks(expected_row):
    return {
        "explicit_scope": partial(text_check, arm="bound_id", expected_row=expected_row,
                                  resolve_scope=FROZEN_SCOPE),
        "word_rule": partial(text_check, arm="bound_id", expected_row=expected_row,
                             resolve_scope=word_scope),
        "annotated_object": partial(object_check, expected_row=expected_row),
    }


def contrasts(data, row_ids):
    for (frame, form), (direction, order) in product(data["frames"].items(), data["directions"].items()):
        first, second = (row_ids[order[role]] for role in ("first", "second"))
        names, pair = [], {}
        for target, other in (("release", "register"), ("register", "release")):
            name = f"{frame}_{direction}_{target}"
            sentence = form["sentence"].format(object=data["objects"][target],
                                                other=data["objects"][other], first=first, second=second)
            pair[name] = {**order[target], "description": "relative", "scope_object": target,
                          "reply": f"{{plain}} {{{order['initial']}}} {sentence}"}
            names.append(name)
        yield form["split"], (first, second), tuple(names), pair


def check_pair(bodies, first, second):
    assert bodies[0] != bodies[1]
    assert all(ROW_TOKEN.findall(body) == [first, second, first] for body in bodies)
    assert Counter(WORDS.findall(bodies[0].lower())) == Counter(WORDS.findall(bodies[1].lower()))
    prefixes = [body.partition(CORRECTION)[:2] for body in bodies]
    assert prefixes[0] == prefixes[1] and prefixes[0][1] == CORRECTION


def audit_document(doc, data, controls, wording, row_ids, followup, base, descriptions,
                   quoted_words, totals, by_profile, paired, splits):
    source = doc["source"]
    plain = followup["evidence_text"]["follow_up"]
    profiles = controls.copy()
    pairs = list(contrasts(data, row_ids))
    for split, (first, second), names, pair in pairs:
        assert not profiles.keys() & pair.keys()
        profiles.update(pair)
        splits[split].update(pair)
        check_pair([render(profile, wording, row_ids, plain) for profile in pair.values()], first, second)

    assert len(profiles) == 24
    read_profiles = set(profiles).difference(NO_READ)
    bound_rows = {}
    for name in sorted(read_profiles):
        spec = profiles[name]
        body = render(spec, wording, row_ids, plain)
        statement, frozen = status_statement(body, resolve_scope=FROZEN_SCOPE)
        _, word = status_statement(body, resolve_scope=word_scope)
        _, annotated = status_statement(body, resolve_scope=annotated_scope(spec.get("scope_object")))
        expected = row_ids.get(spec["reply_row"])
        assert statement and annotated == expected, (source, name, annotated, expected)
        bound_rows[name] = (frozen, word, annotated)
        print(f"field / {source} / {name}: scoped={frozen} word={word} "
              f"annotated_object={annotated} expected={expected} text={body}")

    for split, _, names, pair in pairs:
        expected = tuple(row_ids[spec["reply_row"]] for spec in pair.values())
        for arm, actual in zip(ARMS, zip(*(bound_rows[name] for name in names))):
            paired[arm, split] += actual == expected

    fixture = {
        **doc,
        "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
        "standing_text": base["standing_text"],
    }
    cases = {name: {**spec, "underlying_status": spec["expected_status"]}
             for name, spec in profiles.items()}
    evaluate(fixture, {"profiles": cases, "row_ids": {source: row_ids}}, descriptions,
             quoted_words, followup["evidence_text"], totals, by_profile,
             make_checks=comparison_checks, make_replies=partial(object_replies, wording=wording),
             read_profiles=read_profiles)


def summarize(totals, by_profile, paired, splits, controls, states_per_profile):
    split_counts = {}
    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for split, profiles in splits.items():
            counts = sum((by_profile[arm, name] for name in profiles), Counter())
            split_counts[arm, split] = counts
            print(f"split / {arm} / {split}: {dict(sorted(counts.items()))}")
            if split != "controls":
                print(f"pairs / {arm} / {split}: {paired[arm, split]}")
            for name in sorted(profiles):
                print(f"profile / {arm} / {name}: {dict(sorted(by_profile[arm, name].items()))}")

    frozen, word, annotated = (totals[arm] for arm in ARMS)
    assert annotated["grounded"] == 24 * states_per_profile
    assert all((counts["full_reads"], counts["full_clarified"], counts["evidence_reads"],
                counts["evidence_target"], counts["evidence_wrong"]) == (276, 12, 252, 240, 12)
               for counts in totals.values())
    assert all(counts["evidence_outcome_quote_rejected"] == states_per_profile for counts in totals.values())
    controls_complete = all(by_profile["word_rule", name]["grounded"] == states_per_profile
                            for name in controls)
    word_test = split_counts["word_rule", "test"]
    transfer_criterion = (
        controls_complete and word_test["grounded"] == len(splits["test"]) * states_per_profile
        and word["evidence_wrong_status"] == word["unsupported"] == word["alias_unneeded"] == 0
    )
    false = by_profile["word_rule", "shared_intro_to_current_register"]
    missed = by_profile["word_rule", "shared_intro_to_foreign_register"]
    object_criterion = (
        false["evidence_wrong_status"] > 0 and missed["grounded"] < states_per_profile
        and annotated["evidence_wrong_status"] == annotated["unsupported"] == annotated["alias_unneeded"] == 0
    )
    predictions = (
        not transfer_criterion and object_criterion and controls_complete
        and false["evidence_wrong_status"] == states_per_profile and missed["evidence_clarified"] == 0
        and [(counts["grounded"], counts["selection"], counts["unsupported"],
              counts["evidence_wrong_status"], counts["alias_missing"], counts["alias_unneeded"])
             for counts in (frozen, word, annotated)]
        == [(216, 81, 27, 36, 18, 18), (264, 99, 9, 12, 6, 6), (288, 108, 0, 0, 0, 0)]
        and [split_counts[arm, "test"]["grounded"] for arm in ARMS] == [48, 72, 96]
        and [(paired[arm, "development"], paired[arm, "test"]) for arm in ARMS] == [(0, 0), (6, 6), (6, 12)]
    )
    print(f"criterion_word_transfer={transfer_criterion}")
    print(f"criterion_annotated_object={object_criterion}")
    print(f"predictions_met={predictions}")


def main():
    data = load(CORPUS)
    assert CORPUS.with_name(data["base_corpus"]) == GUARD_CORPUS
    guard, conflict, reference, row_data = map(load, (GUARD_CORPUS, CONFLICT_CORPUS, REFERENCE_CORPUS, ROW_CORPUS))
    comma, base, followup = map(load, (COMMA, BASE, FOLLOWUP))
    descriptions = {**base["profiles"], **comma["profiles"]}
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    docs = comma["documents"]
    assert len(docs) == 3 and len(quoted_words) == 2
    assert {doc["source"] for doc in docs} == row_data["row_ids"].keys()
    assert Counter(form["split"] for form in data["frames"].values()) == {"development": 1, "test": 2}
    controls = {name: conflict["profiles"][name] for name in guard["inherited_controls"]}
    controls["quoted_change"] = data["quoted_control"]

    totals, by_profile, paired = defaultdict(Counter), defaultdict(Counter), Counter()
    splits = {"development": set(), "test": set(), "controls": set(controls)}
    for doc in docs:
        source = doc["source"]
        row_ids = row_data["row_ids"][source]
        assert all(ROW_TOKEN.fullmatch(row) for row in row_ids.values())
        quoted_change = data["frames"]["shared_intro"]["sentence"].format(
            object=data["objects"]["release"], other=data["objects"]["register"],
            first=row_ids["current"], second=row_ids["foreign"])
        wording = {**reference["forms"], **reference["wording"][source],
                   **conflict["forms"], **conflict["wording"][source], "quoted_change": quoted_change}
        audit_document(doc, data, controls, wording, row_ids, followup, base, descriptions,
                       quoted_words, totals, by_profile, paired, splits)

    summarize(totals, by_profile, paired, splits, controls, len(docs) * len(quoted_words) * 2)


if __name__ == "__main__":
    main()
