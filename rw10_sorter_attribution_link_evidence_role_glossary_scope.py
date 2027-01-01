"""Compare correction-scope cues with first mention in prose revision references."""

import argparse
import re
from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_quoted_cues import QUOTE_SPAN
from rw10_sorter_attribution_link_evidence_distance import run_comparison
from rw10_sorter_attribution_link_evidence_object import CORRECTION, load, object_scope
from rw10_sorter_attribution_link_evidence_role_glossary import edit_reply, scenario_states
from rw10_sorter_attribution_link_evidence_role_glossary_revisions import (
    BASE_GLOSSARY, BINDINGS, CORPUS as REVISION_CORPUS, SCOPED, revised_release,
)
from rw10_sorter_attribution_link_evidence_role_polarity import (
    CORPUS as TEST_CORPUS, PREDICATE_CORPUS, experiment_data, test_data,
)
from rw10_sorter_attribution_link_evidence_role_polarity_gaps import (
    CORPUS as GAP_CORPUS, REFERENCE, audit_document,
)
from rw10_sorter_attribution_link_evidence_role_polarity_structure import (
    CORPUS as STRUCTURE_CORPUS, structured_release,
)


CORPUS = TEST_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-glossargeltung.json")
NOTICE_START = "Glossarhinweise: "
NOTICE_END = "; Korrekturtext: "
REVISION_ID = re.compile(r"\bG[0-9]+\b")
CORRECTION_SCOPE = re.compile(r"Für die Korrektur gilt (G[0-9]+)")
LITERAL, FIRST = "literal_scope", "first_mention"
SELECTORS = (LITERAL, FIRST)
ARMS = (*SELECTORS, REFERENCE)
GROUPS = ("development", "transfer", "control")


def select_revision(notice, arm, revisions):
    if arm == LITERAL:
        candidates = [
            match[1] for clause in notice.split("; ")
            if (match := CORRECTION_SCOPE.fullmatch(clause))
        ]
        candidate = candidates[0] if len(candidates) == 1 else None
    else:
        assert arm == FIRST
        match = REVISION_ID.search(notice)
        candidate = match[0] if match else None
    return candidate if candidate in revisions else None


def prose_release(front, *, select, revisions, lookups):
    assert front.startswith(CORRECTION)
    rest = front[len(CORRECTION):]
    if not rest.startswith(NOTICE_START):
        return structured_release(front)
    notice, separator, correction_text = rest[len(NOTICE_START):].partition(NOTICE_END)
    if not separator:
        return None
    revision = select(notice, revisions=revisions)
    if revision is None:
        return None
    keyed_front = f"{CORRECTION}[Glossar {revision}] {correction_text}"
    return revised_release(keyed_front, arm=SCOPED, revisions=revisions, lookups=lookups)


def add_notice(reply, scenario, predicates, changed_object, *, variants, aliases):
    variant = variants[scenario.get("text_variant", "complete")]
    edited = edit_reply(reply, scenario, predicates, changed_object, aliases=aliases, text_variant=variant)
    prefix, correction, rest = edited.partition(CORRECTION)
    assert correction and not rest.startswith(NOTICE_START)
    return prefix + correction + NOTICE_START + scenario["notice"] + NOTICE_END + rest


def check_corpus(scenarios, revisions):
    pairs = defaultdict(list)
    assert Counter(spec["group"] for spec in scenarios.values()) == {
        "development": 2, "transfer": 6, "control": 4,
    }
    for spec in scenarios.values():
        notice = spec["notice"]
        assert not any(char in notice for char in ",.!?")
        assert NOTICE_END not in notice
        ids = REVISION_ID.findall(notice)
        assert ids in (["G1", "G2"], ["G1", "G3"])
        assert spec["revision"] is None or (spec["revision"] in revisions and spec["revision"] in ids)
        if spec["group"] == "control":
            assert "pair" not in spec and spec["expected"] == "open"
        else:
            assert "text_variant" not in spec
            pairs[spec["pair"]].append(spec)
    assert len(pairs) == 4
    for a, b in pairs.values():
        assert a["group"] == b["group"]
        assert {a["revision"]: a["expected"], b["revision"]: b["expected"]} == {
            "G1": "original", "G2": "opposite",
        }
        assert REVISION_ID.findall(a["notice"]) == REVISION_ID.findall(b["notice"]) == ["G1", "G2"]
        assert a["notice"] != b["notice"]
        assert Counter(re.findall(r"\w+", a["notice"])) == Counter(re.findall(r"\w+", b["notice"]))


def evaluate_scenario(name, spec, *, revisions, aliases, edit, inputs, selectors, label="scope"):
    fields, states = defaultdict(Counter), defaultdict(Counter)
    lookups = {arm: {SCOPED: Counter()} for arm in selectors}
    arms = (*selectors, REFERENCE)
    scopes = {
        arm: partial(object_scope, changes_release=partial(
            prose_release, select=select, revisions=revisions, lookups=lookups[arm]))
        for arm, select in selectors.items()
    }
    for predicates, data in inputs:
        audit = partial(
            audit_document, fronts=(), predicates=predicates, variants={name: spec},
            scopes=scopes, fields=fields, edit=edit,
            base_scope=partial(object_scope, changes_release=structured_release),
        )
        totals, by_profile, _, splits = run_comparison(data, audit)
        for arm in arms:
            states[arm].update(scenario_states(arm, name, totals, by_profile, splits))

    binding = "correct_abstentions" if spec["expected"] == "open" else "correct_rows"
    fields[REFERENCE, name].update(notes=64, **{binding: 64})
    assert states[REFERENCE]["grounded"] == 256
    assert not any(states[REFERENCE][key] for key in ("evidence_wrong_status", "unsupported", "alias_unneeded"))

    # Match the quotation masking applied by status_statement in the end-to-end audit.
    visible_notice = QUOTE_SPAN.sub("⟦Zitat⟧", spec["notice"])
    selected = {arm: select(visible_notice, revisions=revisions) for arm, select in selectors.items()}
    selected[REFERENCE] = spec["revision"]
    for arm in arms:
        counts = fields[arm, name]
        assert counts["notes"] == sum(counts[key] for key in BINDINGS) == 64
        reads = lookups[arm][SCOPED] if arm in selectors else {}
        expected_reads = {}
        if arm in selectors and selected[arm] and "text_variant" not in spec:
            expected_reads = {(selected[arm], term): 288 for term in aliases.values()}
        assert reads == expected_reads
        print(f"{label} / {name} / {arm}: revision={selected[arm]} fields={dict(counts)} "
              f"states={dict(states[arm])} lookup_calls={sorted(reads.items())}")
    return fields, states, selected


def comparison_setup(reverse_catalog):
    revisions = load(REVISION_CORPUS)["revisions"]
    aliases = load(BASE_GLOSSARY)["aliases"]
    if reverse_catalog:
        revisions = dict(reversed(tuple(revisions.items())))
    variants = {**load(GAP_CORPUS)["variants"], **load(STRUCTURE_CORPUS)["variants"]}
    edit = partial(add_notice, variants=variants, aliases=aliases)
    frames = load(TEST_CORPUS)["frames"]
    families = [
        {role: family[role] for role in ("change", "mention")}
        for family in load(PREDICATE_CORPUS)["families"].values()
    ]
    base = experiment_data()
    inputs = [
        (predicates, test_data(base, frames, predicates, change_first))
        for predicates, change_first in product(families, (True, False))
    ]
    return revisions, aliases, edit, inputs


def main(reverse_catalog):
    corpus = load(CORPUS)
    assert CORPUS.with_name(corpus["base_revisions"]) == REVISION_CORPUS
    revisions, aliases, edit, inputs = comparison_setup(reverse_catalog)
    scenarios = corpus["scenarios"]
    check_corpus(scenarios, revisions)
    selectors = {arm: partial(select_revision, arm=arm) for arm in SELECTORS}
    bindings, decisions = defaultdict(Counter), defaultdict(Counter)
    complete = dict.fromkeys(GROUPS, True)
    for name, spec in scenarios.items():
        fields, states, selected = evaluate_scenario(
            name, spec, revisions=revisions, aliases=aliases, edit=edit, inputs=inputs, selectors=selectors,
        )
        group = spec["group"]
        for arm in ARMS:
            bindings[group, arm].update(fields[arm, name])
            decisions[group, arm].update(states[arm])
        complete[group] &= (fields[LITERAL, name] == fields[REFERENCE, name]
                            and states[LITERAL] == states[REFERENCE]
                            and selected[LITERAL] == selected[REFERENCE])

    for group, arm in product(GROUPS, ARMS):
        print(f"scope / {group} / {arm}: fields={dict(bindings[group, arm])} "
              f"states={dict(decisions[group, arm])}")
    advantage = bindings["development", LITERAL]["correct_rows"] - bindings["development", FIRST]["correct_rows"]
    safe = all(
        bindings[group, LITERAL]["unfounded_rows"] == 0
        and not any(decisions[group, LITERAL][key] for key in (
            "evidence_wrong_status", "unsupported", "alias_unneeded",
        ))
        for group in GROUPS
    )
    print(f"scope / criterion_met={complete['development'] and complete['control'] and advantage >= 64 and safe} "
          f"transfer_complete={complete['transfer']} development_advantage={advantage} safe={safe}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-catalog", action="store_true")
    main(parser.parse_args().reverse_catalog)
