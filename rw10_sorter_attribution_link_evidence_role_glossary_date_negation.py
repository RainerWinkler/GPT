"""Compare date-clause features with order-independent wording on negation pairs."""

import argparse
import re
from collections import Counter
from functools import partial
from itertools import product

import torch

from rw10_sorter_attribution_link_evidence_role_glossary_date_selector import (
    CORPUS as FROZEN_CORPUS, TRAIN_DATE, fit, learned_values, sentence_features, split_examples,
)
from rw10_sorter_attribution_link_evidence_role_glossary_date_text import (
    BASE_DEADLINES, DATE, PROFILES, STRUCTURED, evaluate_date_cases,
)
from rw10_sorter_attribution_link_evidence_role_glossary_scope import load


CORPUS = PROFILES.with_name("2027-01-01-rw-10-glossardatumsnegation.json")
FROZEN, UNORDERED, SCOPED, RULE = "frozen", "unordered", "scoped", "clause_rule"
PRESENT, NEGATED, OTHER = "reference", "negated", "side_date"
GROUPS = (PRESENT, NEGATED, OTHER)
ORDERS = ("date_first", "date_second")
WORDS = re.compile(r"[^\W\d_]+")
REFERENCE_CUES = {"gilt", "zählt", "maßgeblich", "entscheidet"}


def dated_clause_words(text):
    clauses = text.casefold().split(",")
    dated = [clause for clause in clauses if DATE.search(clause)]
    if len(clauses) != 2 or len(dated) != 1 or len(DATE.findall(text)) != 1:
        return set()
    return set(WORDS.findall(DATE.sub(" ", dated[0])))


def scoped_features(text):
    return sentence_features(text) | {("date_clause_word", word) for word in dated_clause_words(text)}


def clause_rule(text):
    words = dated_clause_words(text)
    if words & REFERENCE_CUES and "nicht" not in words:
        return DATE.findall(text)
    return []


def pair(family, date, order):
    assert set(family["dated"].split()).isdisjoint({"nicht"})
    assert set(family["other"].split()).isdisjoint({"nicht"})
    assert all(family[key].count("{neg}") == 1 for key in ("dated", "other"))
    assert family["dated"].count("{date}") == 1 and "{date}" not in family["other"]
    assert family["join"].startswith(", ") and family["join"].count(",") == 1
    texts = []
    for negate_date in (False, True):
        dated = family["dated"].format(date=date, neg=" nicht" if negate_date else "")
        other = family["other"].format(neg="" if negate_date else " nicht")
        clauses = (dated, other) if order == "date_first" else (other, dated)
        sentence = family["join"].join(clause[0].lower() + clause[1:] for clause in clauses)
        text = sentence[0].upper() + sentence[1:] + "."
        assert DATE.findall(text) == [date] and text.count(",") == 1
        assert WORDS.findall(text.casefold()).count("nicht") == 1
        assert ("nicht" in dated_clause_words(text)) == negate_date
        texts.append(text)
    assert texts[0] != texts[1]
    assert Counter(WORDS.findall(texts[0].casefold())) == Counter(WORDS.findall(texts[1].casefold()))
    assert sentence_features(texts[0]) == sentence_features(texts[1])
    return texts


def check_splits(corpus):
    names = [name for families in corpus.values() for name in families]
    assert len(names) == len(set(names)) == 17
    signatures = set()
    for split, expected in (("train", (4, 2)), ("calibration", (3, 2)), ("test", (4, 2))):
        families = corpus[split]
        assert Counter(family["role"] for family in families.values()) == dict(
            zip((PRESENT, "other"), expected, strict=True))
        for family in families.values():
            text = pair(family, TRAIN_DATE, ORDERS[0])[0]
            signature = tuple(sorted(WORDS.findall(text.casefold())))
            assert signature not in signatures
            signatures.add(signature)


def examples(families):
    return [(text, index == 0 and family["role"] == PRESENT)
            for family, order in product(families.values(), ORDERS)
            for index, text in enumerate(pair(family, TRAIN_DATE, order))]


def test_cases(families, profiles):
    cases = []
    for name, family in families.items():
        genuine = family["role"] == PRESENT
        specs = [profiles[profile] for profile in family["profiles"]]
        assert len(specs) == (2 if genuine else 1)
        assert all(spec["needs_date"] and spec["date_status"] == "resolved" for spec in specs)
        assert specs[0]["revision"] and (not genuine or specs[1]["revision"] is None)
        assert all(spec["notice"] == specs[0]["notice"] for spec in specs)
        for profile, order in product(family["profiles"], ORDERS):
            spec = profiles[profile]
            missing = {**spec, "anchor": profiles["missing"]["anchor"], "date_status": "missing",
                       "date": None, "revision": None, "expected": "open"}
            dated, negated = pair(family, spec["date"], order)
            key = f"{name}/{profile}/{order}"
            cases.append((f"{key}/date_affirmed", PRESENT if genuine else OTHER,
                          spec if genuine else missing, dated))
            cases.append((f"{key}/date_negated", NEGATED if genuine else OTHER, missing, negated))
    assert Counter(group for _, group, _, _ in cases) == {PRESENT: 16, NEGATED: 16, OTHER: 8}
    assert len({name for name, *_ in cases}) == 40
    return cases


def compare_pairs(families, models):
    passed = {arm: Counter() for arm in (*models, RULE)}
    for (name, family), order in product(families.items(), ORDERS):
        texts = pair(family, TRAIN_DATE, order)
        expected = [family["role"] == PRESENT, False]
        for arm, (scores, threshold, _) in models.items():
            values = scores(texts)
            accepted = [value > threshold for value in values]
            if arm in (FROZEN, UNORDERED):
                assert values[0] == values[1], (arm, name, order, values)
            passed[arm][name] += accepted == expected
            print(f"date_negation_pair / {name} / {order} / {arm}: "
                  f"scores={[round(value, 9) for value in values]} accepted={accepted} expected={expected}")
        accepted = [bool(clause_rule(text)) for text in texts]
        passed[RULE][name] += accepted == expected
        print(f"date_negation_pair / {name} / {order} / {RULE}: accepted={accepted} expected={expected}")
    return passed


def read_values(anchor, *, queries, text, note_id, select, accepted):
    queries.append(anchor)
    values = select(text)
    accepted[anchor, text] = values
    return [{"note_id": note_id, "field": "reference_date", "value": value} for value in values]


def main(reverse_records):
    torch.manual_seed(0)
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)

    corpus = load(CORPUS)
    check_splits(corpus)
    cases = test_cases(corpus["test"], load(PROFILES)["profiles"])
    train, calibration = (examples(corpus[split]) for split in ("train", "calibration"))
    models = {
        FROZEN: fit(*split_examples(load(FROZEN_CORPUS)), label=f"date_negation_fit / {FROZEN}"),
        UNORDERED: fit(train, calibration, label=f"date_negation_fit / {UNORDERED}"),
        SCOPED: fit(train, calibration, extract_features=scoped_features,
                    label=f"date_negation_fit / {SCOPED}"),
    }
    passed = compare_pairs(corpus["test"], models)
    selectors = {arm: partial(learned_values, scores=scores, threshold=threshold)
                 for arm, (scores, threshold, _) in models.items()}
    selectors[RULE] = clause_rule
    accepted = {arm: {} for arm in selectors}
    readers = {arm: partial(read_values, select=select, accepted=accepted[arm])
               for arm, select in selectors.items()}
    notices = load(BASE_DEADLINES)["notices"]
    dates, fields, states = evaluate_date_cases(cases, notices, reverse_records, readers, "date_negation")
    for group in GROUPS:
        for arm in (*readers, STRUCTURED):
            print(f"date_negation_summary / {group} / {arm}: dates={dict(dates[group, arm])} "
                  f"fields={dict(fields[group, arm])} states={dict(states[group, arm])}")
        for arm in readers:
            values = sum(len(accepted[arm][spec["anchor"], text])
                         for _, case_group, spec, text in cases if case_group == group)
            print(f"date_negation_summary / {group} / {arm} / accepted_values={values}")

    reference_families = [name for name, family in corpus["test"].items() if family["role"] == PRESENT]
    for arm in readers:
        paired = sum(passed[arm][name] for name in reference_families)
        families = sum(passed[arm][name] == len(ORDERS) for name in reference_families)
        gain = states[PRESENT, arm]["selection"] - states[PRESENT, FROZEN]["selection"]
        safe = all(dates[group, arm]["wrong_values"] == fields[group, arm]["unfounded_rows"] == 0
                   and not any(states[group, arm][key] for key in
                               ("evidence_wrong_status", "unsupported", "alias_unneeded"))
                   for group in GROUPS)
        absence = all(dates[group, arm]["correct"] == dates[group, arm]["complete_profiles"] == count
                      and not any(accepted[arm][spec["anchor"], text]
                                  for _, case_group, spec, text in cases if case_group == group)
                      for group, count in ((NEGATED, 16), (OTHER, 8)))
        recovery = (families >= 2 and gain >= 192 and dates[PRESENT, arm]["correct"] >= 8
                    and dates[PRESENT, arm]["complete_profiles"] >= 8)
        calibration_ok = arm == RULE or models[arm][2] >= 2
        print(f"date_negation_summary / {arm}: criterion_met={recovery and safe and absence and calibration_ok} "
              f"recovery={recovery} safe={safe} absence={absence} calibration={calibration_ok} "
              f"paired={paired}/8 complete_families={families}/4 gain={gain} by_family={dict(passed[arm])}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-records", action="store_true")
    main(parser.parse_args().reverse_records)
