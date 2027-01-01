"""Compare a structured change rule with a ranker gated by the same checks."""

import re
from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_link_evidence_distance import OBJECT_MENTION, run_comparison
from rw10_sorter_attribution_link_evidence_object import RELEASE, load, object_scope
from rw10_sorter_attribution_link_evidence_role_polarity import (
    CORPUS as TEST_CORPUS, PILOT_CORPUS, PREDICATE_CORPUS, RULE,
    experiment_data, polarity_release, test_data,
)
from rw10_sorter_attribution_link_evidence_role_polarity_gaps import (
    CORPUS as GAP_CORPUS, REFERENCE, VARIANT_METRICS, audit_document, edit_action_list, edit_note,
)
from rw10_sorter_attribution_link_evidence_role_polarity_learning import (
    CORPUS as DEVELOPMENT_CORPUS, JOINT, learned_scopes,
)
from rw10_sorter_attribution_link_evidence_role_predicates import CHANGE_TO_MENTION


CORPUS = TEST_CORPUS.with_name("2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetsstruktur.json")
STRUCTURE = "change_structure"
GATED = "gated_ranker"
ACTION_LIST = re.compile(r" (\w+)(?: \(([^()/]*)\))? / (\w+)(?: \(([^()/]*)\))?")
BETWEEN_LISTS = re.compile(r" (?:und|sowie) [^/()]+ ")


def known_change_slots(pairs):
    return tuple(
        0 if CHANGE_TO_MENTION.get(first) == second
        else 1 if CHANGE_TO_MENTION.get(second) == first
        else None
        for first, second in pairs
    )


def structured_release(front, *, change_slots=known_change_slots):
    objects = list(OBJECT_MENTION.finditer(front))
    if len(objects) < 2:
        return polarity_release(front)
    if len(objects) != 2 or objects[0][0].casefold() == objects[1][0].casefold():
        return None

    pairs, marks = [], []
    for candidate, end in zip(objects, (objects[1].start(), len(front)), strict=True):
        span = front[candidate.end():end]
        actions = ACTION_LIST.match(span)
        if actions is None:
            return None
        remainder = span[actions.end():]
        if candidate == objects[0]:
            if BETWEEN_LISTS.fullmatch(remainder) is None:
                return None
        elif remainder:
            return None

        first, first_marker, second, second_marker = actions.groups()
        pairs.append((first, second))
        marks.append((first_marker, second_marker))

    slots = change_slots(pairs)
    if None in slots:
        return None
    markers = [mark[slot] for mark, slot in zip(marks, slots, strict=True)]
    if set(markers) != {"ja", "nein"}:
        return None
    changed = objects[markers.index("ja")]
    return bool(RELEASE.fullmatch(changed[0]))


def gated_release(front, *, rank):
    if structured_release(front) is None:
        return None
    return rank(front)


def reversed_actions(actions):
    first, second = actions.strip().split(" / ")
    return f" {second} / {first}"


def edit_structure(reply, variant, predicates, changed_object):
    if "edits" not in variant:
        return edit_note(reply, variant, predicates, changed_object)
    for edit in variant["edits"]:
        if edit.get("reverse"):
            reply = edit_action_list(reply, edit["object"], changed_object, reversed_actions)
        elif "suffix" in edit:
            suffix = edit["suffix"].format(**predicates)
            reply = edit_action_list(reply, edit["object"], changed_object, lambda actions: actions + suffix)
        else:
            reply = edit_note(reply, edit, predicates, changed_object)
    return reply


def main():
    gaps, new = load(GAP_CORPUS)["variants"], load(CORPUS)["variants"]
    assert len(gaps) == 7 and len(new) == 6 and not gaps.keys() & new.keys()
    variants = {**gaps, **new}
    base = experiment_data()
    frames = load(TEST_CORPUS)["frames"]
    families = load(PREDICATE_CORPUS)["families"]
    development = load(DEVELOPMENT_CORPUS)["development_fronts"]
    objects = tuple(load(PILOT_CORPUS.with_name(base["base_corpus"]))["objects"].values())
    fields, states = defaultdict(Counter), defaultdict(Counter)
    arms = (STRUCTURE, GATED, JOINT, RULE, REFERENCE)
    for (family, predicates), change_first in product(families.items(), (True, False)):
        fronts, learned = learned_scopes(development, family, predicates, objects)
        rank = learned[JOINT].keywords["changes_release"]
        scopes = {
            STRUCTURE: partial(object_scope, changes_release=structured_release),
            GATED: partial(object_scope, changes_release=partial(gated_release, rank=rank)),
            JOINT: learned[JOINT],
            RULE: partial(object_scope, changes_release=polarity_release),
        }
        audit = partial(audit_document, fronts=fronts, predicates=predicates, variants=variants,
                        scopes=scopes, fields=fields, edit=edit_structure)
        totals, by_profile, _, splits = run_comparison(test_data(base, frames, predicates, change_first), audit)
        for arm in arms:
            control = sum((by_profile[arm, name] for name in splits["controls"]), Counter())
            assert control["grounded"] == 144 and control["evidence_outcome_quote_rejected"] == 12
            case_reads = 64 * len(variants)
            assert (totals[arm]["full_reads"], totals[arm]["evidence_reads"], totals[arm]["evidence_target"]) == (
                case_reads + 132, case_reads + 108, case_reads + 96)
            for variant in variants:
                profiles = [counts for (tested_arm, name), counts in by_profile.items()
                            if tested_arm == arm and name.startswith(f"{variant}/")]
                assert len(profiles) == 16
                counts = sum(profiles, Counter())
                assert counts["full_reads"] == counts["evidence_reads"] == counts["evidence_target"] == 64
                if arm == REFERENCE or variant == "complete":
                    assert counts["grounded"] == 64
                    assert not any(counts[key] for key in ("evidence_wrong_status", "unsupported", "alias_unneeded"))
                states[arm, variant].update({key: counts[key] for key in VARIANT_METRICS})

    for variant, arm in product(variants, arms):
        goal = "correct_rows" if variants[variant]["expected"] == "original" else "correct_abstentions"
        counts = fields[arm, variant]
        if arm == REFERENCE:
            counts.update({"notes": 64, goal: 64})
        assert counts["notes"] == 64
        assert sum(counts[key] for key in (
            "correct_rows", "unfounded_rows", "correct_abstentions", "missed_rows")) == 64
        print(f"structure / {variant} / {arm}: fields={dict(counts)} states={dict(states[arm, variant])}")

    for arm in arms:
        bindings = sum((fields[arm, variant] for variant in variants), Counter())
        decisions = sum((states[arm, variant] for variant in variants), Counter())
        print(f"structure / total / {arm}: fields={dict(bindings)} states={dict(decisions)}")
    structure_complete = all(states[STRUCTURE, variant]["grounded"] == 256 for variant in variants)
    structure_fields = all(fields[STRUCTURE, variant] == fields[REFERENCE, variant] for variant in variants)
    gate_abstains = all(fields[GATED, variant]["correct_abstentions"] == 64
                        for variant, spec in variants.items() if spec["expected"] == "open")
    swapped_read_abstentions = fields[GATED, "read_polarities_swapped"]["missed_rows"]
    print(f"structure / criterion_met={structure_complete and structure_fields} "
          f"gate_abstains_on_open={gate_abstains} gated_swapped_read_abstentions={swapped_read_abstentions}")


if __name__ == "__main__":
    main()
