"""Compare field words and exclusion of secondary dates in metadata prose."""

import argparse
import re
from collections import Counter
from functools import partial

from rw10_sorter_attribution_link_evidence_role_glossary_date_retrieval import BASE_DEADLINES, PROFILES
from rw10_sorter_attribution_link_evidence_role_glossary_date_text import (
    DATE, FIELD, FIELD_WORD, ISO, STRUCTURED, evaluate_date_cases, text_metadata,
)
from rw10_sorter_attribution_link_evidence_role_glossary_scope import load


CORPUS = PROFILES.with_name("2027-01-01-rw-10-glossardatumsnebenfelder.json")
EXCLUSION = "exclude_side_fields"
ARMS = (FIELD_WORD, EXCLUSION, STRUCTURED)
GROUPS = ("recognized", "paraphrased", "controls")
SIDE_FIELD = re.compile(
    r"(?:Veröffentlicht|Archiviert|Zuletzt bearbeitet) wurde die Notiz am " + ISO
)


def exclusion_metadata(anchor, *, queries, text, note_id):
    rows = text_metadata(anchor, queries=queries, text=text, note_id=note_id, arm=FIELD_WORD)
    if rows:
        return rows
    sentences = text.removesuffix(".").split(". ")
    candidates = [
        value for sentence in sentences if not SIDE_FIELD.fullmatch(sentence)
        for value in DATE.findall(sentence)
    ]
    if len(candidates) != 1:
        return []
    return [{"note_id": note_id, "field": "reference_date", "value": candidates[0]}]


def checked_cases(corpus, profiles):
    pairs = corpus["pairs"]
    assert set(pairs) == {"g1_on", "g1_after", "competing_before", "competing_after"}
    cases = []
    for profile, parts in pairs.items():
        spec = profiles[profile]
        assert spec["needs_date"] and spec["date_status"] == "resolved"
        assert DATE.findall(parts["reference"]) == [spec["date"]]
        assert DATE.findall(parts["recognized"]) == DATE.findall(parts["paraphrased"])
        for group in GROUPS[:2]:
            sentences = (parts["reference"], parts["fixed"], parts[group])
            assert all(sentence.endswith(".") and ". " not in sentence for sentence in sentences)
            assert len({value for sentence in sentences for value in DATE.findall(sentence)}) == 3
            for order, ordered in (("reference_first", sentences), ("reference_last", sentences[::-1])):
                text = " ".join(ordered)
                assert len(DATE.findall(text)) == 3 and not FIELD.search(text)
                cases.append((f"{profile}/{group}_{order}", group, spec, text))

    for before, after in (("g1_on", "g1_after"), ("competing_before", "competing_after")):
        left, right = pairs[before], pairs[after]
        assert left["fixed"] == right["fixed"]
        for field in ("reference", "recognized", "paraphrased"):
            assert DATE.sub("DATE", left[field]) == DATE.sub("DATE", right[field])
        assert DATE.findall(left["reference"]) == DATE.findall(right["recognized"])
        assert DATE.findall(right["reference"]) == DATE.findall(left["recognized"])

    for name, case in corpus["controls"].items():
        cases.append((name, "controls", profiles[case["profile"]], case["text"]))
    assert Counter(group for _, group, _, _ in cases) == dict.fromkeys(GROUPS, 8)
    assert len({name for name, *_ in cases}) == 24
    assert sum(spec["needs_date"] for _, _, spec, _ in cases) == 23
    return cases


def main(reverse_records):
    cases = checked_cases(load(CORPUS), load(PROFILES)["profiles"])
    notices = load(BASE_DEADLINES)["notices"]
    readers = {FIELD_WORD: partial(text_metadata, arm=FIELD_WORD), EXCLUSION: exclusion_metadata}
    dates, fields, states = evaluate_date_cases(cases, notices, reverse_records, readers, "date_exclusion")
    for group in GROUPS:
        for arm in ARMS:
            print(f"date_exclusion_summary / {group} / {arm}: dates={dict(dates[group, arm])} "
                  f"fields={dict(fields[group, arm])} states={dict(states[group, arm])}")

    recognized = dates["recognized", EXCLUSION]
    gain = states["recognized", EXCLUSION]["selection"] - states["recognized", FIELD_WORD]["selection"]
    recovery = (recognized["correct"] == recognized["complete_profiles"] == 8 and gain == 384
                and states["recognized", EXCLUSION]["unsupported"] == 0)
    complete = all(dates[group, EXCLUSION]["correct"] == dates[group, EXCLUSION]["complete_profiles"] == 8
                   for group in GROUPS)
    safe = all(
        fields[group, EXCLUSION]["unfounded_rows"] == 0
        and not any(states[group, EXCLUSION][key] for key in (
            "evidence_wrong_status", "unsupported", "alias_unneeded",
        ))
        for group in GROUPS
    )
    lost = states["paraphrased", STRUCTURED]["selection"] - states["paraphrased", EXCLUSION]["selection"]
    print(f"date_exclusion_summary / recovery_met={recovery} criterion_met={complete and safe} "
          f"safe={safe} recognized_gain={gain} paraphrased_lost={lost} "
          f"control_unsupported={states['controls', EXCLUSION]['unsupported']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-records", action="store_true")
    main(parser.parse_args().reverse_records)
