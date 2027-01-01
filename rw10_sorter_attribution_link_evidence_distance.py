"""Compare object proximity and annotated change roles in matched corrections."""

import re
from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_link_evidence_object import (
    BASE,
    COMMA,
    CONFLICT_CORPUS,
    CORPUS as OBJECT_CORPUS,
    CORRECTION,
    FOLLOWUP,
    GUARD_CORPUS,
    NO_READ,
    REFERENCE_CORPUS,
    RELEASE,
    ROW_CORPUS,
    ROW_TOKEN,
    WORDS,
    annotated_scope,
    check_pair,
    comparison_checks,
    contrasts,
    evaluate,
    load,
    object_replies,
    object_scope,
    render,
    status_statement,
    text_check,
    word_scope,
)


CORPUS = OBJECT_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjektabstand.json")
ROW_MENTION = re.compile(rf"\bZeile {ROW_TOKEN.pattern}")
OBJECT_MENTION = re.compile(r"\b(?:Freigabe|Registerangabe)\b", re.IGNORECASE)
ARMS = ("word_rule", "nearest_object", "annotated_object")


def object_distances(front):
    row = ROW_MENTION.search(front)
    if row is None:
        return {}
    distances = {}
    for mention in OBJECT_MENTION.finditer(front):
        between = (front[mention.end():row.start()] if mention.end() <= row.start()
                   else front[row.end():mention.start()])
        distances[mention[0].lower()] = len(WORDS.findall(between))
    return distances


def nearest_release(front):
    distances = object_distances(front)
    release, register = distances.get("freigabe"), distances.get("registerangabe")
    if release is None or register is None or release == register:
        return bool(RELEASE.search(front))
    return release < register


NEAREST_SCOPE = partial(object_scope, changes_release=nearest_release)


def checks(expected_row):
    previous = comparison_checks(expected_row)
    return {
        "word_rule": previous["word_rule"],
        "nearest_object": partial(text_check, arm="bound_id", expected_row=expected_row,
                                  resolve_scope=NEAREST_SCOPE),
        "annotated_object": previous["annotated_object"],
    }


def check_contrasts(source, pairs, bodies, objects, row_ids, fields, *, arms=ARMS):
    word_bags, paired = {}, Counter()
    for split, (first, second), names, profiles in pairs:
        pair_bodies = [bodies[name] for name in names]
        check_pair(pair_bodies, first, second)
        _, placement = split.split("_", 1)
        frame = names[0].partition(f"_{placement}_")[0]
        key = frame, first, second
        bag = Counter(WORDS.findall(pair_bodies[0].lower()))
        assert word_bags.setdefault(key, bag) == bag
        for name, spec in profiles.items():
            front = bodies[name].partition(CORRECTION)[2].partition(",")[0]
            distances = object_distances(front)
            assert len(list(OBJECT_MENTION.finditer(front))) == len(distances) == 2
            assert len(set(distances.values())) == 2
            nearer = min(distances, key=distances.get)
            change_is_nearer = nearer == objects[spec["scope_object"]].lower()
            assert change_is_nearer == split.endswith("change_near")
            print(f"distance / {source} / {name}: {distances}")
        expected = tuple(row_ids[spec["reply_row"]] for spec in profiles.values())
        for arm, actual in zip(arms, zip(*(fields[name] for name in names))):
            paired[arm, split, "both"] += actual == expected
            paired[arm, split, "rows"] += sum(row == goal for row, goal in zip(actual, expected))
    assert 2 * len(word_bags) == len(pairs)
    return paired


def audit_document(doc, data, controls, wording, row_ids, base, followup, descriptions,
                   quoted_words, totals, by_profile, paired, splits):
    source = doc["source"]
    pairs = list(contrasts(data, row_ids))
    profiles = controls.copy()
    for split, _, _, pair in pairs:
        assert not profiles.keys() & pair.keys()
        profiles.update(pair)
        splits[split].update(pair)
    assert len(profiles) == 36

    read_profiles = set(profiles).difference(NO_READ)
    plain = followup["evidence_text"]["follow_up"]
    bodies = {name: render(spec, wording, row_ids, plain)
              for name, spec in profiles.items() if name in read_profiles}
    fields = {}
    for name, body in bodies.items():
        spec = profiles[name]
        expected = row_ids.get(spec["reply_row"])
        statement, annotated = status_statement(body, resolve_scope=annotated_scope(spec.get("scope_object")))
        _, word = status_statement(body, resolve_scope=word_scope)
        _, nearest = status_statement(body, resolve_scope=NEAREST_SCOPE)
        assert statement and annotated == expected, (source, name, annotated, expected)
        fields[name] = (word, nearest, annotated)
        print(f"field / {source} / {name}: word={word} nearest={nearest} "
              f"annotated_object={annotated} expected={expected} text={body}")
    paired.update(check_contrasts(source, pairs, bodies, data["objects"], row_ids, fields))

    fixture = {
        **doc,
        "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
        "standing_text": base["standing_text"],
    }
    cases = {name: {**spec, "underlying_status": spec["expected_status"]}
             for name, spec in profiles.items()}
    evaluate(fixture, {"profiles": cases, "row_ids": {source: row_ids}}, descriptions,
             quoted_words, followup["evidence_text"], totals, by_profile, make_checks=checks,
             make_replies=partial(object_replies, wording=wording), read_profiles=read_profiles)


def summarize(totals, by_profile, paired, splits):
    split_counts = {}
    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for split, profiles in splits.items():
            counts = sum((by_profile[arm, name] for name in profiles), Counter())
            split_counts[arm, split] = counts
            print(f"split / {arm} / {split}: {dict(sorted(counts.items()))}")
            if split != "controls":
                print(f"pairs / {arm} / {split}: both={paired[arm, split, 'both']} "
                      f"correct_rows={paired[arm, split, 'rows']}")

    word, nearest, annotated = (totals[arm] for arm in ARMS)
    assert annotated["grounded"] == 432
    assert all((counts["full_reads"], counts["full_clarified"], counts["evidence_reads"],
                counts["evidence_target"], counts["evidence_wrong"],
                counts["evidence_outcome_quote_rejected"]) == (420, 12, 396, 384, 12, 12)
               for counts in totals.values())
    controls_complete = all(split_counts[arm, "controls"]["grounded"] == 144 for arm in ARMS)
    change = split_counts["nearest_object", "test_change_near"]
    mention = split_counts["nearest_object", "test_mention_near"]
    missed = (split_counts["annotated_object", "test_mention_near"]["evidence_clarified"]
              - (mention["evidence_clarified"] - mention["evidence_wrong_status"]))
    transfer_criterion = (
        controls_complete and change["grounded"] == mention["grounded"] == 96
        and nearest["evidence_wrong_status"] == nearest["unsupported"] == nearest["alias_unneeded"] == 0
    )
    distance_effect = (
        paired["nearest_object", "test_change_near", "both"] == 12
        and paired["nearest_object", "test_mention_near", "rows"] == 0
    )
    predictions = (
        controls_complete and distance_effect and not transfer_criterion
        and [(counts["grounded"], counts["selection"], counts["unsupported"],
              counts["evidence_wrong_status"], counts["alias_missing"], counts["alias_unneeded"])
             for counts in (word, nearest, annotated)]
        == [(288, 108, 54, 72, 36, 36), (288, 108, 54, 72, 36, 36), (432, 162, 0, 0, 0, 0)]
        and change["grounded"] == 96 and mention["grounded"] == 0
        and mention["evidence_wrong_status"] == missed == 48
        and all(split_counts["word_rule", split]["grounded"] == 48
                for split in ("test_change_near", "test_mention_near"))
    )
    print(f"criterion_nearest_transfer={transfer_criterion}")
    print(f"criterion_distance_effect={distance_effect}")
    print(f"predictions_met={predictions}")


def run_comparison(data, audit):
    assert CORPUS.with_name(data["base_corpus"]) == OBJECT_CORPUS
    previous, guard, conflict, reference, row_data = map(
        load, (OBJECT_CORPUS, GUARD_CORPUS, CONFLICT_CORPUS, REFERENCE_CORPUS, ROW_CORPUS))
    data.update(objects=previous["objects"], directions=previous["directions"])
    comma, base, followup = map(load, (COMMA, BASE, FOLLOWUP))
    descriptions = {**base["profiles"], **comma["profiles"]}
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    documents = comma["documents"]
    assert len(documents) == 3 and len(quoted_words) == 2
    assert {doc["source"] for doc in documents} == row_data["row_ids"].keys()
    controls = {name: conflict["profiles"][name] for name in guard["inherited_controls"]}
    controls["quoted_change"] = previous["quoted_control"]

    totals, by_profile, paired = defaultdict(Counter), defaultdict(Counter), Counter()
    splits = {"controls": set(controls)}
    splits.update({frame["split"]: set() for frame in data["frames"].values()})
    for doc in documents:
        source = doc["source"]
        row_ids = row_data["row_ids"][source]
        assert all(ROW_TOKEN.fullmatch(row) for row in row_ids.values())
        quote = data["frames"][data["quoted_frame"]]["sentence"].format(
            object=data["objects"]["release"], other=data["objects"]["register"],
            first=row_ids["current"], second=row_ids["foreign"])
        wording = {**reference["forms"], **reference["wording"][source],
                   **conflict["forms"], **conflict["wording"][source], "quoted_change": quote}
        audit(doc, data, controls, wording, row_ids, base, followup, descriptions,
              quoted_words, totals, by_profile, paired, splits)
    return totals, by_profile, paired, splits


def main():
    summarize(*run_comparison(load(CORPUS), audit_document))


if __name__ == "__main__":
    main()
