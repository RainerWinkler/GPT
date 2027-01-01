"""Compare fallback after inconclusive retrieval on new duration contrasts."""

import re
from collections import Counter, defaultdict

from rw10_sorter_attribution_action_boundaries import ARTICLE, FINITE_VERB, NOUN
from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_full_note import evaluate, note_status
from rw10_sorter_attribution_verb_context import NOMINAL, SUFFIX_VERB
from rw10_sorter_attribution_weak_boundary import CORPUS as PREVIOUS
from rw10_sorter_attribution_weak_boundary import FORMS, make_templates, resolve


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-dauermerkmale.json")
ARMS = ("structured", "weak_fallback", "weak_abstain", "duration_fallback")
DURATION_TAIL = r" (?:lang|hindurch|über)(?=$| (?:erst nach|nur bei)\b)"
DURATION_AWARE_START = re.compile(
    rf"{ARTICLE} {NOUN} (?:{FINITE_VERB}|{SUFFIX_VERB}(?= {NOMINAL}(?!{DURATION_TAIL})))"
)
TRANSITIVE_INSUFFICIENT = ("transitive_adopted_insufficient", "transitive_pending_insufficient")


def resolve_duration(arm, text, key, read):
    if arm != "duration_fallback":
        return resolve(arm, text, key, read)
    status, outcome = resolve("weak_abstain", text, key, read)
    if status == "open":
        status = note_status(text, action_start=DURATION_AWARE_START)
    return status, outcome


def main():
    data, previous = map(load, (CORPUS, PREVIOUS))
    documents, profiles, quoted_words = (data[field] for field in ("documents", "profiles", "quoted_words"))
    assert quoted_words == previous["quoted_words"]
    for field in ("source", "verb"):
        values = {doc[field] for doc in documents}
        assert len(values) == len(documents) == 4
        assert values.isdisjoint(doc[field] for doc in previous["documents"])
    assert Counter(tuple(doc["quotes"]) for doc in documents) == {("„", "“"): 2, ("»", "«"): 2}
    expected_profiles = dict(previous["profiles"])
    for profile, (form, reply_ids, status) in previous["profiles"].items():
        if form == "duration":
            expected_profiles[profile.replace("duration_", "unmarked_")] = ["unmarked", reply_ids, status]
    assert profiles == expected_profiles

    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    forms = (*FORMS, "unmarked")
    for doc in documents:
        marked = doc["duration"]
        unmarked = doc["unmarked_duration"]
        nominal = re.match(NOMINAL, marked)
        assert nominal and unmarked.startswith(nominal[0] + " ") and unmarked != marked
        templates = make_templates(doc)
        templates["unmarked"] = templates["duration"].replace(marked, unmarked)
        assert len(set(templates.values())) == len(forms)
        assert all(template.count("{quote}") == 1 for template in templates.values())
        evaluate({**doc, **templates}, profiles, quoted_words, totals, by_profile,
                 forms=forms, arms=ARMS, resolver=resolve_duration)

    reference = totals["structured"]
    assert (reference["grounded"], reference["selection"], reference["abstention"]) == (224, 60, 164)
    assert (reference["alias_hits"], reference["alias_misses"]) == (40, 0)
    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")

    abstain, duration = totals["weak_abstain"], totals["duration_fallback"]
    recovered_transitive = all(
        (by_profile["weak_abstain", profile]["grounded"], by_profile["duration_fallback", profile]["grounded"])
        == (0, 16) for profile in TRANSITIVE_INSUFFICIENT
    )
    marked_solved = all(
        by_profile["duration_fallback", profile]["grounded"] == 16
        for profile, (form, _, _) in profiles.items() if form == "duration"
    )
    equal_reads = len({totals[arm]["full_reads"] for arm in ARMS[1:]}) == 1
    criterion = (
        recovered_transitive and duration["selection"] - abstain["selection"] == 12
        and (duration["unsupported"], duration["alias_unneeded"]) == (0, 0)
        and equal_reads
    )
    predictions = (
        recovered_transitive and marked_solved
        and tuple(totals[arm]["grounded"] for arm in ARMS[1:]) == (192, 192, 208)
        and tuple(totals[arm]["unsupported"] for arm in ARMS[1:]) == (24, 0, 12)
        and by_profile["duration_fallback", "unmarked_insufficient"]["unsupported"] == 12
        and all((totals[arm]["full_reads"], totals[arm]["full_clarified"], totals[arm]["full_inconclusive"])
                == (192, 112, 80) for arm in ARMS[1:])
    )
    print(f"criterion_met={criterion}")
    print(f"criterion_marked_duration_met={marked_solved}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
