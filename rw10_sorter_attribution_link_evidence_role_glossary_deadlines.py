"""Audit absolute glossary deadlines against independently annotated bindings."""

import argparse
import re
from collections import Counter, defaultdict
from datetime import date
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_role_glossary_formulas import (
    CLAUSE, CORPUS as BASE_FORMULAS, formula_candidates, select_formula,
)
from rw10_sorter_attribution_link_evidence_role_glossary_scope import (
    NOTICE_END, QUOTE_SPAN, REFERENCE, REVISION_ID, comparison_setup, evaluate_scenario, load,
)


CORPUS = BASE_FORMULAS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-glossarfristen.json")
GROUPS = ("deadline", "control")
DATED = "date_scope"
UNTIL = re.compile(r"\bbis\b", re.IGNORECASE)
DEADLINE = re.compile(r" \(nur bis einschließlich ([0-9]{4}-[0-9]{2}-[0-9]{2})\)$")


def select_dated_revision(notice, *, revisions, reference_date):
    active = []
    for clause, revision in formula_candidates(notice, scoped=True):
        if UNTIL.search(clause):
            match = DEADLINE.search(clause)
            if reference_date is None or match is None:
                # An unresolved candidate can still compete with an unbounded one.
                return None
            try:
                deadline = date.fromisoformat(match[1])
            except ValueError:
                return None
            if reference_date > deadline:
                continue
        active.append(revision)
    if len(active) == 1 and active[0] in revisions:
        return active[0]
    return None


def check_corpus(notices, scenarios, revisions):
    assert set(revisions) == {"G1", "G2"}
    assert len(set(notices.values())) == len(notices) == 4
    assert Counter(spec["group"] for spec in scenarios.values()) == {"deadline": 6, "control": 7}
    for notice in notices.values():
        assert NOTICE_END not in notice and not set(",.!?") & set(notice)
        visible = QUOTE_SPAN.sub("⟦Zitat⟧", notice)
        assert [REVISION_ID.findall(clause) for clause in visible.split("; ")] == [["G1"], ["G2"]]

    seen_dates = defaultdict(set)
    for spec in scenarios.values():
        notice_key, stamp = spec["notice"], spec["reference_date"]
        assert notice_key in notices and stamp not in seen_dates[notice_key]
        assert stamp is None or date.fromisoformat(stamp).isoformat() == stamp
        seen_dates[notice_key].add(stamp)
        assert {None: "open", "G1": "original", "G2": "opposite"}[spec["revision"]] == spec["expected"]
    before, on, after = "2027-01-14", "2027-01-15", "2027-01-16"
    assert seen_dates == {
        "deadline_g1": {before, on, after, None},
        "deadline_g2": {before, on, after},
        "comparison_deadline": {before, after, None},
        "competing": {before, after, None},
    }


def main(reverse_catalog):
    corpus = load(CORPUS)
    assert CORPUS.with_name(corpus["base_formulas"]) == BASE_FORMULAS
    revisions, aliases, edit, inputs = comparison_setup(reverse_catalog)
    notices, scenarios = corpus["notices"], corpus["scenarios"]
    check_corpus(notices, scenarios, revisions)
    arms = (CLAUSE, DATED, REFERENCE)
    bindings, decisions = defaultdict(Counter), defaultdict(Counter)
    complete = dict.fromkeys(GROUPS, True)

    for name, scenario in scenarios.items():
        stamp = scenario["reference_date"]
        selectors = {
            CLAUSE: partial(select_formula, scoped=True),
            DATED: partial(select_dated_revision, reference_date=date.fromisoformat(stamp) if stamp else None),
        }
        spec = {**scenario, "notice": notices[scenario["notice"]]}
        print(f"deadlines / {name} / reference_date={stamp or 'missing'}")
        fields, states, selected = evaluate_scenario(
            name, spec, revisions=revisions, aliases=aliases, edit=edit, inputs=inputs,
            selectors=selectors, label="deadlines",
        )
        group = spec["group"]
        for arm in arms:
            bindings[group, arm].update(fields[arm, name])
            decisions[group, arm].update(states[arm])
        complete[group] &= (fields[DATED, name] == fields[REFERENCE, name]
                            and states[DATED] == states[REFERENCE]
                            and selected[DATED] == selected[REFERENCE])

    for group, arm in product(GROUPS, arms):
        print(f"deadlines / {group} / {arm}: fields={dict(bindings[group, arm])} "
              f"states={dict(decisions[group, arm])}")
    safe = all(
        bindings[group, DATED]["unfounded_rows"] == 0
        and not any(decisions[group, DATED][key] for key in ("evidence_wrong_status", "unsupported", "alias_unneeded"))
        for group in GROUPS
    )
    avoided_bindings = sum(
        bindings[group, CLAUSE]["unfounded_rows"] - bindings[group, DATED]["unfounded_rows"]
        for group in GROUPS
    )
    criterion = all(complete.values()) and safe and avoided_bindings >= 192
    print(f"deadlines / criterion_met={criterion} deadline_complete={complete['deadline']} "
          f"controls_complete={complete['control']} safe={safe} avoided_unfounded_rows={avoided_bindings}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-catalog", action="store_true")
    main(parser.parse_args().reverse_catalog)
