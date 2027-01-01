"""Compare field words and date order in retrieved glossary metadata prose."""

import argparse
import re
from collections import Counter, defaultdict
from functools import partial

from rw10_sorter_attribution_link_evidence_role_glossary_date_retrieval import (
    BASE_DEADLINES, PROFILES, TARGETED, read_metadata, reference_date_for,
)
from rw10_sorter_attribution_link_evidence_role_glossary_deadlines import select_dated_revision
from rw10_sorter_attribution_link_evidence_role_glossary_scope import (
    QUOTE_SPAN, REFERENCE, comparison_setup, evaluate_scenario, load,
)


CORPUS = PROFILES.with_name("2027-01-01-rw-10-glossardatumstexte.json")
ISO = r"(?<![\w-])[0-9]{4}-[0-9]{2}-[0-9]{2}(?![\w-])"
DATE = re.compile(ISO)
FIELD = re.compile(r"(?:^|(?<=\. ))(?:Bezugsdatum|Prüfdatum) ist der (" + ISO + r")")
FIELD_WORD, FIRST, STRUCTURED = "field_word", "first_date", "structured"
POLICIES = (FIELD_WORD, FIRST, STRUCTURED)
GROUPS = ("known", "paraphrase", "control")


def text_metadata(anchor, *, queries, text, note_id, arm):
    queries.append(anchor)
    if arm == FIELD_WORD:
        values = FIELD.findall(text)
    else:
        match = DATE.search(text)
        values = [match[0]] if match else []
    return [{"note_id": note_id, "field": "reference_date", "value": value} for value in values]


def checked_cases(corpus, profiles):
    pairs, controls = corpus["pairs"], corpus["controls"]
    assert set(pairs) == {"g1_on", "g1_after", "competing_before", "competing_after"}
    assert set(controls) == {"missing", "wrong_field", "conflict", "duplicate", "invalid", "comparison_valid"}
    assert sum(map(len, controls.values())) == 8
    cases = []
    for profile, variants in pairs.items():
        spec = profiles[profile]
        assert spec["needs_date"] and spec["date_status"] == "resolved" and len(variants) == 4
        for group in GROUPS[:2]:
            reference = variants[f"{group}_reference_first"]
            publication = variants[f"{group}_publication_first"]
            sentences = reference.removesuffix(".").split(". ")
            assert len(sentences) == 2 and publication == ". ".join(reversed(sentences)) + "."
            dates = DATE.findall(reference)
            assert len(dates) == 2 and dates[0] == spec["date"] and dates[0] != dates[1]
            # The publication sentence is held fixed across the wording contrast.
            assert sentences[1] == variants["known_reference_first"].removesuffix(".").split(". ")[1]
            for order, text in (("reference_first", reference), ("publication_first", publication)):
                cases.append((f"{profile}/{group}_{order}", group, spec, text))
    for before, after in (("g1_on", "g1_after"), ("competing_before", "competing_after")):
        for name, text in pairs[before].items():
            assert DATE.sub("DATE", text) == DATE.sub("DATE", pairs[after][name])
            assert DATE.findall(text) == DATE.findall(pairs[after][name])[::-1]
    for profile, variants in controls.items():
        for name, text in variants.items():
            cases.append((f"{profile}/{name}", "control", profiles[profile], text))
    assert len(cases) == len({name for name, *_ in cases}) == 24
    assert sum(spec["needs_date"] for _, _, spec, _ in cases) == 23
    return cases


def evaluate_date_cases(cases, notices, reverse_records, text_readers, label):
    revisions, aliases, edit, inputs = comparison_setup(reverse_records)
    arms = (*text_readers, STRUCTURED)
    dates, fields, states = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter)

    for name, group, spec, text in cases:
        notice = notices[spec["notice"]]
        visible = QUOTE_SPAN.sub("⟦Zitat⟧", notice)
        anchor, note_id = spec["anchor"], spec["note_id"]
        expected = (spec["date_status"], spec["date"]) if spec["needs_date"] else ("skipped", None)
        selectors = {}
        for arm in arms:
            queries = []
            if arm == STRUCTURED:
                read = partial(read_metadata, queries=queries, reverse_records=reverse_records)
            else:
                read = partial(text_readers[arm], queries=queries, text=text, note_id=note_id)
            stamp, status = reference_date_for(TARGETED, visible, note_id, anchor, read)
            actual = (status, stamp.isoformat() if stamp else None)
            assert queries == ([anchor] if spec["needs_date"] else [])
            assert arm != STRUCTURED or actual == expected, (name, expected, actual)
            dates[group, arm]["reads"] += len(queries)
            dates[group, arm]["correct"] += actual == expected
            dates[group, arm]["wrong_values"] += stamp is not None and actual != expected
            selectors[arm] = partial(select_dated_revision, reference_date=stamp)
            print(f"{label} / {name} / {arm}: queries={queries} actual={actual} expected={expected}")

        binding, result, chosen = evaluate_scenario(
            name, {**spec, "notice": notice}, revisions=revisions, aliases=aliases, edit=edit,
            inputs=inputs, selectors=selectors, label=f"{label}_decisions",
        )
        for arm in arms:
            fields[group, arm].update(binding[arm, name])
            states[group, arm].update(result[arm])
            complete = (binding[arm, name] == binding[REFERENCE, name]
                        and result[arm] == result[REFERENCE] and chosen[arm] == chosen[REFERENCE])
            assert arm != STRUCTURED or complete, name
            dates[group, arm]["complete_profiles"] += complete
    return dates, fields, states


def main(reverse_records):
    profiles = load(PROFILES)["profiles"]
    notices = load(BASE_DEADLINES)["notices"]
    cases = checked_cases(load(CORPUS), profiles)
    readers = {arm: partial(text_metadata, arm=arm) for arm in (FIELD_WORD, FIRST)}
    dates, fields, states = evaluate_date_cases(cases, notices, reverse_records, readers, "date_text")
    for group in GROUPS:
        for arm in POLICIES:
            print(f"date_text_summary / {group} / {arm}: dates={dict(dates[group, arm])} "
                  f"fields={dict(fields[group, arm])} states={dict(states[group, arm])}")
    safe = all(
        fields[group, FIELD_WORD]["unfounded_rows"] == 0
        and not any(states[group, FIELD_WORD][key] for key in (
            "evidence_wrong_status", "unsupported", "alias_unneeded",
        ))
        for group in GROUPS
    )
    known_and_controls = all(
        dates[group, FIELD_WORD]["correct"] == dates[group, FIELD_WORD]["complete_profiles"] == 8
        for group in ("known", "control")
    )
    transfer_matches = dates["paraphrase", FIELD_WORD]["correct"]
    avoided_selections = states["known", FIRST]["unsupported"] - states["known", FIELD_WORD]["unsupported"]
    lost_selections = states["paraphrase", STRUCTURED]["selection"] - states["paraphrase", FIELD_WORD]["selection"]
    print(f"date_text_summary / criterion_met={known_and_controls and safe and avoided_selections >= 192} "
          f"known_and_controls={known_and_controls} safe={safe} avoided_selections={avoided_selections} "
          f"transfer_complete={transfer_matches == dates['paraphrase', FIELD_WORD]['complete_profiles'] == 8} "
          f"transfer_lost_selections={lost_selections}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-records", action="store_true")
    main(parser.parse_args().reverse_records)
