"""Compare change binding with and without a local predicate-role glossary."""

import re
from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_distance import run_comparison
from rw10_sorter_attribution_link_evidence_object import CORRECTION, load, object_scope
from rw10_sorter_attribution_link_evidence_role_polarity import (
    CORPUS as TEST_CORPUS, PREDICATE_CORPUS, RULE, experiment_data, test_data,
)
from rw10_sorter_attribution_link_evidence_role_polarity_gaps import (
    CORPUS as GAP_CORPUS, REFERENCE, VARIANT_METRICS, audit_document,
)
from rw10_sorter_attribution_link_evidence_role_polarity_structure import (
    CORPUS as STRUCTURE_CORPUS, edit_structure, structured_release,
)


CORPUS = TEST_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-rollenglossar.json")
GLOSSARY = "glossary_lookup"


def glossary_change_slots(pairs, *, lookup):
    roles = {term: frozenset(lookup(term)) for term in dict.fromkeys(term for pair in pairs for term in pair)}
    return tuple(
        0 if (roles[first], roles[second]) == ({"change"}, {"mention"})
        else 1 if (roles[first], roles[second]) == ({"mention"}, {"change"})
        else None
        for first, second in pairs
    )


def edit_reply(reply, _variant, predicates, changed_object, *, text_variant, aliases):
    reply = edit_structure(reply, text_variant, predicates, changed_object)
    prefix, correction, rest = reply.partition(CORRECTION)
    front, comma, tail = rest.partition(",")
    assert correction and comma
    old_terms = set(predicates.values())
    changed_terms = []

    def replace(match):
        term = match[0]
        if term in old_terms:
            changed_terms.append(term)
            return aliases[term]
        return term

    front = re.sub(r"\w+", replace, front)
    assert Counter(changed_terms) == dict.fromkeys(old_terms, 2)
    return prefix + correction + front + comma + tail


def scenario_states(arm, name, totals, by_profile, splits):
    control = sum((by_profile[arm, label] for label in splits["controls"]), Counter())
    assert control["grounded"] == 144 and control["evidence_outcome_quote_rejected"] == 12
    profiles = [counts for (tested_arm, label), counts in by_profile.items()
                if tested_arm == arm and label.startswith(f"{name}/")]
    assert len(profiles) == 16
    counts = sum(profiles, Counter())
    assert counts["full_reads"] == counts["evidence_reads"] == counts["evidence_target"] == 64
    assert (totals[arm]["full_reads"], totals[arm]["evidence_reads"],
            totals[arm]["evidence_target"]) == (196, 172, 160)
    return {key: counts[key] for key in VARIANT_METRICS}


def main():
    corpus = load(CORPUS)
    aliases, original_entries = corpus["aliases"], corpus["entries"]
    variants = {**load(GAP_CORPUS)["variants"], **load(STRUCTURE_CORPUS)["variants"]}
    frames = load(TEST_CORPUS)["frames"]
    families = [
        {role: family[role] for role in ("change", "mention")}
        for family in load(PREDICATE_CORPUS)["families"].values()
    ]
    assert aliases.keys() == {term for predicates in families for term in predicates.values()}
    assert set(aliases.values()) == original_entries.keys() and aliases.keys().isdisjoint(original_entries)
    base = experiment_data()
    criterion = True
    for name, scenario in corpus["scenarios"].items():
        entries = {**original_entries, **scenario.get("entries", {})}
        for term in scenario.get("remove", ()):
            del entries[term]
        # Reverse record order for the second action order in each predicate family.
        lookups, fields, states = Counter(), defaultdict(Counter), defaultdict(Counter)
        edit = partial(edit_reply, text_variant=variants[scenario.get("text_variant", "complete")], aliases=aliases)
        for predicates, change_first in product(families, (True, False)):
            glossary = entries if change_first else {key: values[::-1] for key, values in entries.items()}

            def lookup(term):
                lookups[term] += 1
                return glossary.get(term, ())

            resolver = partial(glossary_change_slots, lookup=lookup)
            scopes = {
                RULE: partial(object_scope, changes_release=structured_release),
                GLOSSARY: partial(object_scope, changes_release=partial(structured_release, change_slots=resolver)),
            }
            audit = partial(audit_document, fronts=(), predicates=predicates, variants={name: scenario},
                            scopes=scopes, fields=fields, edit=edit)
            data = test_data(base, frames, predicates, change_first)
            totals, by_profile, _, splits = run_comparison(data, audit)
            for arm in (*scopes, REFERENCE):
                states[arm].update(scenario_states(arm, name, totals, by_profile, splits))

        correct = "correct_rows" if scenario["expected"] == "original" else "correct_abstentions"
        assert scenario["expected"] in {"original", "open"}
        fields[REFERENCE, name].update({"notes": 64, correct: 64})
        for arm in (*scopes, REFERENCE):
            bindings = fields[arm, name]
            assert bindings["notes"] == 64
            assert sum(bindings[key] for key in (
                "correct_rows", "unfounded_rows", "correct_abstentions", "missed_rows")) == 64
            print(f"glossary / {name} / {arm}: fields={dict(bindings)} states={dict(states[arm])}")
        error_metrics = ("evidence_wrong_status", "unsupported", "alias_unneeded")
        assert states[REFERENCE]["grounded"] == 256 and not any(states[REFERENCE][key] for key in error_metrics)
        assert set(lookups) <= set(aliases.values())
        print(f"glossary / {name} / lookup_calls={dict(sorted(lookups.items()))}")
        criterion &= (
            fields[GLOSSARY, name] == fields[REFERENCE, name]
            and states[GLOSSARY] == states[REFERENCE]
            and fields[RULE, name][correct] == (64 if correct == "correct_abstentions" else 0)
            and fields[RULE, name]["unfounded_rows"] == 0
            and bool(lookups) == (name != "ambiguous_list_boundary")
        )
    print(f"glossary / criterion_met={criterion}")


if __name__ == "__main__":
    main()
