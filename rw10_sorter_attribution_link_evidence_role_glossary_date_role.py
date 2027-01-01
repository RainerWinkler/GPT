"""Separate date-role evidence from a veto for local negation."""

import argparse
import re
from collections import Counter
from functools import partial
from itertools import product

import torch

from rw10_sorter_attribution_link_evidence_role_glossary_date_negation import (
    ORDERS, REFERENCE_CUES, clause_rule, pair, read_values, scoped_features,
)
from rw10_sorter_attribution_link_evidence_role_glossary_date_selector import (
    TRAIN_DATE, fit, learned_values, sentence_features,
)
from rw10_sorter_attribution_link_evidence_role_glossary_date_text import (
    BASE_DEADLINES, DATE, PROFILES, STRUCTURED, evaluate_date_cases,
)
from rw10_sorter_attribution_link_evidence_role_glossary_scope import load


CORPUS = PROFILES.with_name("2027-01-01-rw-10-glossardatumsrolle.json")
REFERENCE, NEGATED, SIDE, SIDE_NEGATED = "reference", "negated", "side", "side_negated"
GROUPS = (REFERENCE, NEGATED, SIDE, SIDE_NEGATED)
RULE, SCOPED = "clause_rule", "scoped"
RULE_ROLE, RULE_VETO = "rule_role", "rule_veto"
MODEL_ROLE, MODEL_VETO = "model_role", "model_veto"
SCOPE_WORDS = {"fristprüfung", "geltungsabgleich", "wirksamkeit", "stichtagsprüfung"}
ROLE_CUES = {cue.casefold() for cue in REFERENCE_CUES}
TOKENS = re.compile(r"[^\W\d_]+")
JOIN_WORD = re.compile(r"^\s*(?:und|doch|aber)\s+")


def dated_clause(text):
    clauses = text.casefold().split(",")
    if len(clauses) != 2 or len(DATE.findall(text)) != 1:
        return ""
    if DATE.search(clauses[0]):
        return clauses[0]
    return JOIN_WORD.sub("", clauses[1])


def role_features(text):
    return clause_role_features(dated_clause(text))


def clause_role_features(clause):
    masked = DATE.sub(" kalenderwert ", clause)
    words = [word for word in TOKENS.findall(masked) if word != "nicht"]
    return sentence_features(" ".join(words)) | {
        ("role_bigram", left, right) for left, right in zip(words, words[1:])
    }


def rule_positive(_text, clause):
    words = set(TOKENS.findall(clause))
    return (bool(words & ROLE_CUES) and bool(words & SCOPE_WORDS)
            and bool(re.search(r"\bvom\s+" + DATE.pattern, clause)))


def role_values(text, *, positive, veto):
    clause = dated_clause(text)
    if not clause or (veto and "nicht" in TOKENS.findall(clause)):
        return []
    return DATE.findall(clause) if positive(text, clause) else []


def family_pair(family, role, date, order):
    return pair({"dated": family[role], "other": family["other"], "join": family["join"]},
                date, order)


def check_corpus(corpus):
    assert set(corpus) == {"train", "calibration", "test"}
    assert [len(corpus[split]) for split in ("train", "calibration", "test")] == [4, 3, 4]
    names = [name for families in corpus.values() for name in families]
    assert len(set(names)) == len(names)
    clauses = set()
    for families in corpus.values():
        for family in families.values():
            cue = {family["cue"].casefold()}
            assert cue <= ROLE_CUES
            assert not (set(TOKENS.findall(family["other"].casefold())) & ROLE_CUES)
            for role in (REFERENCE, SIDE):
                texts = [text for order in ORDERS for text in family_pair(family, role, TRAIN_DATE, order)]
                affirmative_clause = dated_clause(texts[0]).strip()
                assert set(TOKENS.findall(affirmative_clause)) & ROLE_CUES == cue, (family, role)
                assert affirmative_clause not in clauses
                clauses.add(affirmative_clause)
                assert all(role_features(text) == role_features(texts[0]) for text in texts)
    observed_scope = {word for family in corpus["train"].values()
                      for word in TOKENS.findall(family[REFERENCE].casefold())}
    assert SCOPE_WORDS <= observed_scope


def examples(families, *, separate_role):
    orders = ORDERS[:1] if separate_role else ORDERS
    return [(text, role == REFERENCE and index == 0)
            for family, role, order in product(families.values(), (REFERENCE, SIDE), orders)
            for index, text in enumerate(family_pair(family, role, TRAIN_DATE, order))
            if not separate_role or index == 0]


def checked_cases(families, profiles):
    cases = []
    for name, family in families.items():
        active, inactive = (profiles[key] for key in family["profiles"])
        assert active["notice"] == inactive["notice"]
        assert active["revision"] and inactive["revision"] is None
        assert all(spec["needs_date"] and spec["date_status"] == "resolved" for spec in (active, inactive))
        assert active["date"] != inactive["date"]
        for key, order, role in product(family["profiles"], ORDERS, (REFERENCE, SIDE)):
            spec = profiles[key]
            missing = {**profiles["missing"], "notice": spec["notice"], "note_id": spec["note_id"]}
            for text, group in zip(family_pair(family, role, spec["date"], order),
                                   (role, NEGATED if role == REFERENCE else SIDE_NEGATED), strict=True):
                gold = spec if group == REFERENCE else missing
                cases.append((f"{name}/{key}/{order}/{group}", group, gold, text))
    assert len({name for name, *_ in cases}) == 64
    assert Counter(group for _, group, _, _ in cases) == dict.fromkeys(GROUPS, 16)
    return cases


def compare_families(families, selectors, scoped_scores, role_scores):
    for name, family in families.items():
        for role, order in product((REFERENCE, SIDE), ORDERS):
            texts = family_pair(family, role, TRAIN_DATE, order)
            acceptance = {arm: [bool(select(text)) for text in texts] for arm, select in selectors.items()}
            for plain, gated in ((RULE_ROLE, RULE_VETO), (MODEL_ROLE, MODEL_VETO)):
                assert acceptance[gated] == [acceptance[plain][0], False]
            scores = {arm: [round(score, 9) for score in score_fn(texts)]
                      for arm, score_fn in ((SCOPED, scoped_scores), (MODEL_ROLE, role_scores))}
            print(f"date_role_family / {name} / {role} / {order}: "
                  f"accepted={acceptance} scores={scores} expected={[role == REFERENCE, False]}")


def summarize(selectors, cases, accepted, dates, fields, states, calibration):
    for arm in (*selectors, STRUCTURED):
        counts = Counter(group for _, group, spec, text in cases
                         if arm in accepted and accepted[arm][spec["anchor"], text])
        for group in GROUPS:
            observed = counts[group] if arm in accepted else "structured"
            print(f"date_role_summary / {arm} / {group}: accepted={observed} "
                  f"dates={dict(dates[group, arm])} fields={dict(fields[group, arm])} "
                  f"states={dict(states[group, arm])}")
        if arm == STRUCTURED:
            continue
        safe = all(dates[group, arm]["wrong_values"] == fields[group, arm]["unfounded_rows"] == 0
                   and not any(states[group, arm][key] for key in
                               ("evidence_wrong_status", "unsupported", "alias_unneeded"))
                   for group in GROUPS)
        absence = all(counts[group] == 0
                      and dates[group, arm]["correct"] == dates[group, arm]["complete_profiles"] == 16
                      for group in GROUPS[1:])
        families = Counter(name.split("/")[0] for name, group, spec, text in cases
                           if group == REFERENCE
                           and accepted[arm][spec["anchor"], text] == [spec["date"]])
        complete = sum(count == 4 for count in families.values())
        gain = states[REFERENCE, arm]["selection"] - states[REFERENCE, SCOPED]["selection"]
        recovered = (complete >= 2 and gain >= 192 and dates[REFERENCE, arm]["correct"] >= 8
                     and dates[REFERENCE, arm]["complete_profiles"] >= 8)
        criterion = safe and absence and recovered and calibration.get(arm, True)
        print(f"date_role_summary / {arm}: criterion_met={criterion} safe={safe} absence={absence} "
              f"recovered={recovered} calibration={calibration.get(arm, True)} "
              f"complete_families={complete}/4 gain_over_scoped={gain}")


def main(reverse_records):
    torch.manual_seed(0)
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    corpus = load(CORPUS)
    check_corpus(corpus)
    cases = checked_cases(corpus["test"], load(PROFILES)["profiles"])
    splits = (corpus["train"], corpus["calibration"])
    scoped_scores, scoped_threshold, scoped_positive = fit(
        *(examples(split, separate_role=False) for split in splits),
        extract_features=scoped_features, label="date_role_fit / scoped")
    role_scores, role_threshold, role_positive = fit(
        *(examples(split, separate_role=True) for split in splits),
        extract_features=role_features, label="date_role_fit / role")

    def model_positive(text, _clause):
        return role_scores([text])[0] > role_threshold

    selectors = {
        RULE: clause_rule,
        SCOPED: partial(learned_values, scores=scoped_scores, threshold=scoped_threshold),
        RULE_ROLE: partial(role_values, positive=rule_positive, veto=False),
        RULE_VETO: partial(role_values, positive=rule_positive, veto=True),
        MODEL_ROLE: partial(role_values, positive=model_positive, veto=False),
        MODEL_VETO: partial(role_values, positive=model_positive, veto=True),
    }
    compare_families(corpus["test"], selectors, scoped_scores, role_scores)
    accepted = {arm: {} for arm in selectors}
    readers = {arm: partial(read_values, select=select, accepted=accepted[arm])
               for arm, select in selectors.items()}
    notices = load(BASE_DEADLINES)["notices"]
    dates, fields, states = evaluate_date_cases(cases, notices, reverse_records, readers, "date_role")
    calibration = {SCOPED: scoped_positive >= 2, MODEL_ROLE: role_positive >= 1, MODEL_VETO: role_positive >= 1}
    summarize(selectors, cases, accepted, dates, fields, states, calibration)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-records", action="store_true")
    main(parser.parse_args().reverse_records)
