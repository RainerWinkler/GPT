"""Compare glossary lookup with and without a revision key from the note."""

import argparse
import re
from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_distance import run_comparison
from rw10_sorter_attribution_link_evidence_object import CORRECTION, load, object_scope
from rw10_sorter_attribution_link_evidence_role_glossary import (
    CORPUS as BASE_GLOSSARY, edit_reply, glossary_change_slots, scenario_states,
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


CORPUS = TEST_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-glossarrevisionen.json")
HEADERS = re.compile(r"(?:\[[^\[\]]*\] )*")
REVISION = re.compile(r"\[Glossar (G[0-9]+)\] ")
SCOPED, POOLED, PRIORITY = "revision_key", "pooled_roles", "fixed_priority"
ARMS = (SCOPED, POOLED, PRIORITY, REFERENCE)
BINDINGS = ("correct_rows", "unfounded_rows", "correct_abstentions", "missed_rows")


def revised_release(front, *, arm, revisions, lookups):
    assert front.startswith(CORRECTION)
    rest = front[len(CORRECTION):]
    header = HEADERS.match(rest)[0]
    front = CORRECTION + rest[len(header):]
    if arm == SCOPED:
        if not header:
            return structured_release(front)
        reference = REVISION.fullmatch(header)
        if reference is None or reference[1] not in revisions:
            return None
        selected = (reference[1],)
    elif arm == PRIORITY:
        selected = (min(revisions),)
    else:
        selected = tuple(revisions)

    def lookup(term):
        hits = []
        for revision in selected:
            lookups[arm][revision, term] += 1
            hits.extend(revisions[revision].get(term, ()))
        return hits

    return structured_release(front, change_slots=partial(glossary_change_slots, lookup=lookup))


def add_reference(reply, scenario, predicates, changed_object, *, variants, aliases):
    edited = edit_reply(reply, scenario, predicates, changed_object, aliases=aliases,
                        text_variant=variants[scenario.get("text_variant", "complete")])
    prefix, correction, rest = edited.partition(CORRECTION)
    assert correction and not rest.startswith("[")
    return prefix + correction + scenario["header"] + rest


def main(reverse_catalog):
    corpus = load(CORPUS)
    assert CORPUS.with_name(corpus["base_glossary"]) == BASE_GLOSSARY
    glossary = load(BASE_GLOSSARY)
    aliases, revisions = glossary["aliases"], corpus["revisions"]
    assert revisions["G1"] == glossary["entries"]
    assert revisions["G1"].keys() == revisions["G2"].keys() == set(aliases.values())
    assert all({*revisions["G1"][term], *revisions["G2"][term]} == {"change", "mention"}
               and len(revisions["G1"][term]) == len(revisions["G2"][term]) == 1
               for term in aliases.values())
    if reverse_catalog:
        revisions = dict(reversed(tuple(revisions.items())))
    variants = {**load(GAP_CORPUS)["variants"], **load(STRUCTURE_CORPUS)["variants"]}
    edit = partial(add_reference, variants=variants, aliases=aliases)
    frames = load(TEST_CORPUS)["frames"]
    families = [
        {role: family[role] for role in ("change", "mention")}
        for family in load(PREDICATE_CORPUS)["families"].values()
    ]
    base = experiment_data()
    base_scope = partial(object_scope, changes_release=structured_release)
    criterion = True
    for name, scenario in corpus["scenarios"].items():
        lookups, fields, states = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter)
        scopes = {
            arm: partial(object_scope, changes_release=partial(
                revised_release, arm=arm, revisions=revisions, lookups=lookups))
            for arm in ARMS if arm != REFERENCE
        }
        for predicates, change_first in product(families, (True, False)):
            data = test_data(base, frames, predicates, change_first)
            audit = partial(audit_document, fronts=(), predicates=predicates, variants={name: scenario},
                            scopes=scopes, fields=fields, edit=edit, base_scope=base_scope)
            totals, by_profile, _, splits = run_comparison(data, audit)
            for arm in ARMS:
                states[arm].update(scenario_states(arm, name, totals, by_profile, splits))

        binding = "correct_abstentions" if scenario["expected"] == "open" else "correct_rows"
        fields[REFERENCE, name].update(notes=64, **{binding: 64})
        for arm in ARMS:
            counts = fields[arm, name]
            assert counts["notes"] == sum(counts[key] for key in BINDINGS) == 64
            assert all(term in aliases.values() for _, term in lookups[arm])
            print(f"revisions / {name} / {arm}: fields={dict(counts)} states={dict(states[arm])} "
                  f"lookup_calls={sorted(lookups[arm].items())}")
        assert states[REFERENCE]["grounded"] == 256
        assert not any(states[REFERENCE][key] for key in ("evidence_wrong_status", "unsupported", "alias_unneeded"))
        expected_reads = {
            (revision, term): 288
            for case, revision in (("revision_g1", "G1"), ("revision_g2", "G2"))
            if name == case
            for term in aliases.values()
        }
        criterion &= (fields[SCOPED, name] == fields[REFERENCE, name]
                      and states[SCOPED] == states[REFERENCE] and lookups[SCOPED] == expected_reads)
    print(f"revisions / criterion_met={criterion}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-catalog", action="store_true")
    main(parser.parse_args().reverse_catalog)
