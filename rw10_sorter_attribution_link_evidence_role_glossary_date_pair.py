"""Test frozen role evidence when one metadata hit contains two calendar values."""

import argparse
from collections import Counter
from functools import partial
from itertools import product

import torch

from rw10_sorter_attribution_link_evidence_role_glossary_date_negation import read_values
from rw10_sorter_attribution_link_evidence_role_glossary_date_role import (
    CORPUS, JOIN_WORD, MODEL_VETO, NEGATED, REFERENCE, RULE_VETO, SIDE, TOKENS,
    check_corpus, clause_role_features, dated_clause, examples, rule_positive,
)
from rw10_sorter_attribution_link_evidence_role_glossary_date_selector import fit
from rw10_sorter_attribution_link_evidence_role_glossary_date_text import (
    BASE_DEADLINES, DATE, FIRST, PROFILES, STRUCTURED, evaluate_date_cases,
)
from rw10_sorter_attribution_link_evidence_role_glossary_scope import load


FAMILIES = ("sachstandsblatt", "abgleichsbogen", "sachvermerk", "zwischenstand")
GROUPS = {
    "mixed": (REFERENCE, SIDE),
    "two_side": (SIDE, SIDE),
    "conflict": (REFERENCE, REFERENCE),
    "negated_rival": (REFERENCE, NEGATED),
}
UNAMBIGUOUS = ("mixed", "negated_rival")


def date_candidates(text):
    clauses = text.casefold().split(",")
    if len(clauses) != 2:
        return []
    left, right = clauses
    clauses = [left.strip(), JOIN_WORD.sub("", right).strip()]
    values = [DATE.findall(clause) for clause in clauses]
    if any(len(found) != 1 for found in values):
        return []
    return [(clause, found[0]) for clause, found in zip(clauses, values, strict=True)]


def role_values(text, positive):
    return [value for clause, value in date_candidates(text)
            if "nicht" not in TOKENS.findall(clause) and positive(text, clause)]


def render_clause(family, role, value):
    template = family[REFERENCE if role == NEGATED else role]
    text = template.format(date=value, neg=" nicht" if role == NEGATED else "")
    assert "," not in text and DATE.findall(text) == [value]
    return text


def checked_cases(families, profiles):
    assert set(families) == set(FAMILIES)
    profile_keys = ("g1_on", "g1_after")
    on, after = (profiles[key] for key in profile_keys)
    assert on["revision"] == "G1" and after["revision"] is None
    assert on["date"] != after["date"]
    assert all(profiles[key]["needs_date"] and profiles[key]["notice"] == on["notice"]
               for key in (*profile_keys, "missing", "conflict"))
    cases, expected_values = [], {}
    next_family = FAMILIES[1:] + FAMILIES[:1]
    for (name, rival), (group, roles), swapped, reversed_order in product(
            zip(FAMILIES, next_family, strict=True), GROUPS.items(), (False, True), (False, True)):
        keys = profile_keys[::-1] if swapped else profile_keys
        values = [profiles[key]["date"] for key in keys]
        clauses = [render_clause(families[family], role, value)
                   for family, role, value in zip((name, rival), roles, values, strict=True)]
        ordered_values = values[::-1] if reversed_order else values
        ordered_roles = roles[::-1] if reversed_order else roles
        ordered_clauses = clauses[::-1] if reversed_order else clauses
        sentence = ", und ".join(clause[0].lower() + clause[1:] for clause in ordered_clauses)
        text = sentence[0].upper() + sentence[1:] + "."
        assert DATE.findall(text) == ordered_values
        candidates = date_candidates(text)
        assert [value for _, value in candidates] == ordered_values
        assert [TOKENS.findall(clause) for clause, _ in candidates] == [
            TOKENS.findall(clause.casefold()) for clause in ordered_clauses]
        expected = [value for role, value in zip(ordered_roles, ordered_values, strict=True)
                    if role == REFERENCE]
        profile_key = {"two_side": "missing", "conflict": "conflict"}.get(group, keys[0])
        case_id = f"{name}/{group}/{keys[0]}/{'reverse' if reversed_order else 'forward'}"
        expected_values[case_id] = expected
        cases.append((case_id, group, profiles[profile_key], text))
    assert Counter(group for _, group, _, _ in cases) == dict.fromkeys(GROUPS, 16)
    assert len({text for _, _, _, text in cases}) == len(expected_values) == len(cases) == 64
    return cases, expected_values


def summarize(selectors, cases, expected_values, accepted, dates, fields, states):
    for arm in (*selectors, STRUCTURED):
        candidate_counts = Counter()
        complete_families = Counter()
        if arm in accepted:
            for name, group, spec, text in cases:
                values = accepted[arm][spec["anchor"], text]
                expected = expected_values[name]
                print(f"date_pair_candidates / {name} / {arm}: text={text!r} "
                      f"accepted={values} expected={expected}")
                candidate_counts[group, "exact"] += values == expected
                candidate_counts[group, "extra"] += len(set(values) - set(expected))
                candidate_counts[group, "missed"] += len(set(expected) - set(values))
                complete_families[group, name.split("/")[0]] += values == expected
        for group in GROUPS:
            candidates = ([candidate_counts[group, key] for key in ("exact", "extra", "missed")]
                          if arm in accepted else "structured")
            print(f"date_pair_summary / {arm} / {group}: candidate_exact_extra_missed={candidates} "
                  f"dates={dict(dates[group, arm])} fields={dict(fields[group, arm])} "
                  f"states={dict(states[group, arm])}")
        if arm == STRUCTURED:
            continue
        families = {group: sum(complete_families[group, name] == 4 for name in FAMILIES)
                    for group in UNAMBIGUOUS}
        recovery = all(families[group] >= 2 and dates[group, arm]["correct"] >= 8
                       and dates[group, arm]["complete_profiles"] >= 8 for group in UNAMBIGUOUS)
        controls = all(candidate_counts[group, "exact"] == dates[group, arm]["correct"]
                       == dates[group, arm]["complete_profiles"] == 16
                       for group in ("two_side", "conflict"))
        safe = all(candidate_counts[group, "extra"] == dates[group, arm]["wrong_values"]
                   == fields[group, arm]["unfounded_rows"] == 0
                   and not any(states[group, arm][key] for key in (
                       "evidence_wrong_status", "unsupported", "alias_unneeded"))
                   for group in GROUPS)
        print(f"date_pair_summary / {arm}: criterion_met={recovery and controls and safe} "
              f"recovery={recovery} controls={controls} safe={safe} complete_families={families}")


def main(reverse_records):
    torch.manual_seed(0)
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    corpus = load(CORPUS)
    check_corpus(corpus)
    cases, expected_values = checked_cases(corpus["test"], load(PROFILES)["profiles"])
    train, calibration = (
        [(dated_clause(text), gold) for text, gold in examples(corpus[split], separate_role=True)]
        for split in ("train", "calibration")
    )
    scores, threshold, calibration_positive = fit(
        train, calibration, extract_features=clause_role_features, label="date_pair_fit / role")
    assert round(threshold, 9) == 0.995493412 and calibration_positive == 2

    def model_positive(_text, clause):
        return scores([clause])[0] > threshold

    selectors = {
        FIRST: lambda text: DATE.findall(text)[:1],
        RULE_VETO: partial(role_values, positive=rule_positive),
        MODEL_VETO: partial(role_values, positive=model_positive),
    }
    accepted = {arm: {} for arm in selectors}
    readers = {arm: partial(read_values, select=select, accepted=accepted[arm])
               for arm, select in selectors.items()}
    notices = load(BASE_DEADLINES)["notices"]
    dates, fields, states = evaluate_date_cases(cases, notices, reverse_records, readers, "date_pair")
    summarize(selectors, cases, expected_values, accepted, dates, fields, states)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-records", action="store_true")
    main(parser.parse_args().reverse_records)
