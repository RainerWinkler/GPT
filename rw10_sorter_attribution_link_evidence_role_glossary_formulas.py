"""Compare how local clause context affects the validity of glossary references."""

import argparse
import re
from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_role_glossary_scope import (
    CORPUS as BASE_SCOPE, GROUPS, LITERAL, NOTICE_END, QUOTE_SPAN, REFERENCE, REVISION_ID,
    comparison_setup, evaluate_scenario, load, select_revision,
)


CORPUS = BASE_SCOPE.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-glossarformeln.json")
TARGET = re.compile(r"\bfür die (?:Korrektur|Berichtigung)\b", re.IGNORECASE)
VALIDITY = re.compile(r"\b(?:gilt|maßgeblich|verbindlich)\b", re.IGNORECASE)
WITHDRAWAL = re.compile(r"\baufgehoben\b", re.IGNORECASE)
WORDS, CLAUSE = "word_cues", "clause_scope"


def formula_candidates(notice, *, scoped):
    for clause in notice.split("; "):
        if scoped and (":" in clause or WITHDRAWAL.search(clause)):
            continue
        ids = REVISION_ID.findall(clause)
        if len(ids) == 1 and TARGET.search(clause) and VALIDITY.search(clause):
            yield clause, ids[0]


def select_formula(notice, *, revisions, scoped):
    candidates = [revision for _, revision in formula_candidates(notice, scoped=scoped)]
    if len(candidates) == 1 and candidates[0] in revisions:
        return candidates[0]
    return None


def check_corpus(scenarios, revisions):
    assert set(revisions) == {"G1", "G2"}
    assert Counter(spec["group"] for spec in scenarios.values()) == {
        "development": 4, "transfer": 6, "control": 4,
    }
    pairs = defaultdict(list)
    for spec in scenarios.values():
        notice = spec["notice"]
        assert NOTICE_END not in notice and not set(",.!?") & set(notice)
        visible = QUOTE_SPAN.sub("⟦Zitat⟧", notice)
        assert REVISION_ID.findall(notice) == REVISION_ID.findall(visible) == ["G1", "G2"]
        clauses = visible.split("; ")
        assert [REVISION_ID.findall(clause) for clause in clauses] == [["G1"], ["G2"]]
        assert spec["revision"] is None or spec["revision"] in revisions
        if spec["group"] == "control":
            assert "pair" not in spec and spec["expected"] == "open"
        else:
            assert "text_variant" not in spec
            pairs[spec["pair"]].append(spec)

    assert len(pairs) == 5
    for a, b in pairs.values():
        assert a["group"] == b["group"]
        assert {a["revision"]: a["expected"], b["revision"]: b["expected"]} == {
            "G1": "original", "G2": "opposite",
        }
        a_clauses, b_clauses = (REVISION_ID.sub("G", spec["notice"]).split("; ") for spec in (a, b))
        assert a_clauses[0] != a_clauses[1] and a_clauses == b_clauses[::-1]


def main(reverse_catalog):
    corpus = load(CORPUS)
    assert CORPUS.with_name(corpus["base_scope"]) == BASE_SCOPE
    revisions, aliases, edit, inputs = comparison_setup(reverse_catalog)
    scenarios = corpus["scenarios"]
    check_corpus(scenarios, revisions)
    selectors = {
        LITERAL: partial(select_revision, arm=LITERAL),
        WORDS: partial(select_formula, scoped=False),
        CLAUSE: partial(select_formula, scoped=True),
    }
    arms = (*selectors, REFERENCE)
    bindings, decisions = defaultdict(Counter), defaultdict(Counter)
    complete = dict.fromkeys(GROUPS, True)
    for name, spec in scenarios.items():
        fields, states, selected = evaluate_scenario(
            name, spec, revisions=revisions, aliases=aliases, edit=edit, inputs=inputs,
            selectors=selectors, label="formulas",
        )
        group = spec["group"]
        for arm in arms:
            bindings[group, arm].update(fields[arm, name])
            decisions[group, arm].update(states[arm])
        complete[group] &= (fields[CLAUSE, name] == fields[REFERENCE, name]
                            and states[CLAUSE] == states[REFERENCE]
                            and selected[CLAUSE] == selected[REFERENCE])

    for group, arm in product(GROUPS, arms):
        print(f"formulas / {group} / {arm}: fields={dict(bindings[group, arm])} "
              f"states={dict(decisions[group, arm])}")
    safe = all(
        bindings[group, CLAUSE]["unfounded_rows"] == 0
        and not any(decisions[group, CLAUSE][key] for key in (
            "evidence_wrong_status", "unsupported", "alias_unneeded",
        ))
        for group in GROUPS
    )
    development_gain = bindings["development", CLAUSE]["correct_rows"] - bindings["development", WORDS]["correct_rows"]
    transfer_gain = bindings["transfer", CLAUSE]["correct_rows"] - bindings["transfer", LITERAL]["correct_rows"]
    criterion = (complete["development"] and complete["control"]
                 and development_gain >= 256 and transfer_gain >= 256 and safe)
    print(f"formulas / criterion_met={criterion} development_complete={complete['development']} "
          f"development_gain_over_word_cues={development_gain} transfer_gain_over_literal={transfer_gain} "
          f"transfer_complete={complete['transfer']} controls_complete={complete['control']} safe={safe}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-catalog", action="store_true")
    main(parser.parse_args().reverse_catalog)
