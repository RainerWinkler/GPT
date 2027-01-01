"""Test verification and fallback policies for weak quote-adoption boundaries."""

import re
from collections import Counter, defaultdict

from rw10_sorter_attribution_action_boundaries import ARTICLE, DELIMITER, FINITE_VERB, NOUN
from rw10_sorter_attribution_approval_transfer import TARGET_MARKER, approval_gate, load
from rw10_sorter_attribution_full_note import CORPUS as PREVIOUS
from rw10_sorter_attribution_full_note import clarify_note, evaluate, note_status
from rw10_sorter_attribution_verb_context import CONTEXT_START, NOMINAL, SUFFIX_VERB
from rw10_sorter_attribution_verb_context import CORPUS as CONTEXT_CORPUS
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-schwache-grenzen.json")
ARMS = ("structured", "no_lookup", "open_only", "weak_fallback", "weak_abstain")
FORMS = ("short", "transitive_adopted", "transitive_pending", "duration", "adopted", "pending")


def make_templates(doc):
    adoption = doc["adoption"]
    assert adoption.count("{gate}") == adoption.count("{quote}") == 1
    assert words(adoption)[:3] == TARGET_MARKER and doc["note"] != doc["other_note"]
    assert re.fullmatch(rf"{ARTICLE} {NOUN}", doc["subject"])
    assert re.fullmatch(SUFFIX_VERB, doc["verb"]) and not re.fullmatch(FINITE_VERB, doc["verb"])
    assert all(re.match(NOMINAL, doc[field]) for field in ("object", "duration"))
    assert approval_gate(words(doc["approval"]))
    follow_up = f"{doc['subject']} {doc['verb']}"
    transitive = f"{follow_up} {doc['object']}"
    expanded = f"{transitive[0].upper()}{transitive[1:]} {doc['duration']}"
    gate = " " + doc["approval"]
    adopted = adoption.format(gate="", quote="{quote}")
    pending = adoption.format(gate=gate, quote="{quote}")
    return {
        "short": adopted + DELIMITER + follow_up + gate,
        "transitive_adopted": adopted + DELIMITER + transitive + gate,
        "transitive_pending": pending + DELIMITER + transitive,
        "duration": adopted + DELIMITER + f"{follow_up} {doc['duration']}" + gate,
        "adopted": adopted + ". " + expanded + gate,
        "pending": pending + ". " + expanded,
    }


def resolve(arm, text, key, read):
    strong_status = note_status(text)
    if strong_status != "open":
        return strong_status, "skipped"
    local_status = note_status(text, action_start=CONTEXT_START)
    if arm == "no_lookup" or (arm == "open_only" and local_status != "open"):
        return local_status, "skipped"
    status, outcome = clarify_note(text, key, read(key))
    if status == "open" and arm == "weak_fallback":
        return local_status, outcome
    return status, outcome


def main():
    data, previous, context = map(load, (CORPUS, PREVIOUS, CONTEXT_CORPUS))
    documents, profiles, quoted_words = (data[field] for field in ("documents", "profiles", "quoted_words"))
    sources = {doc["source"] for doc in documents}
    verbs = {doc["verb"] for doc in documents}
    assert len(sources) == len(documents) == len(verbs) == 4
    assert sources.isdisjoint([doc["source"] for doc in previous["documents"]]
                              + [doc["id"] for doc in context["documents"]])
    assert verbs.isdisjoint(doc[field] for doc in context["documents"] for field in ("homograph", "intransitive"))
    assert Counter(tuple(doc["quotes"]) for doc in documents) == {("„", "“"): 2, ("»", "«"): 2}
    assert quoted_words == previous["quoted_words"]
    assert Counter(form for form, _, _ in profiles.values()) == {
        "short": 2, "transitive_adopted": 2, "transitive_pending": 2, "duration": 3, "adopted": 1, "pending": 1,
    }
    assert Counter(status for _, _, status in profiles.values()) == {"adopted": 4, "pending": 5, "open": 2}

    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    for doc in documents:
        templates = make_templates(doc)
        assert all(template.count("{quote}") == 1 for template in templates.values())
        assert len(set(templates.values())) == len(FORMS)
        evaluate({**doc, **templates}, profiles, quoted_words, totals, by_profile,
                 forms=FORMS, arms=ARMS, resolver=resolve)
    reference = totals["structured"]
    assert (reference["grounded"], reference["selection"], reference["abstention"]) == (176, 48, 128)
    assert (reference["alias_hits"], reference["alias_misses"]) == (32, 0)
    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")

    abstain, fallback = totals["weak_abstain"], totals["weak_fallback"]
    criterion = (
        all(by_profile["weak_abstain", profile]["grounded"] == 16
            for profile, (form, _, _) in profiles.items() if form == "duration")
        and (abstain["unsupported"], abstain["alias_unneeded"]) == (0, 0)
    )
    print(f"criterion_met={criterion}")
    predictions = (
        tuple(totals[arm]["grounded"] for arm in ARMS[1:]) == (128, 144, 160, 144)
        and tuple(totals[arm]["full_reads"] for arm in ARMS[1:]) == (0, 32, 144, 144)
        and all((counts["full_clarified"], counts["full_inconclusive"]) == (80, 64)
                for counts in (fallback, abstain))
        and (fallback["unsupported"], fallback["alias_unneeded"]) == (12, 8)
        and totals["open_only"]["selection"] - abstain["selection"] == 12
        and all(
            (by_profile["open_only", profile]["grounded"], by_profile["weak_abstain", profile]["grounded"])
            == expected
            for profile, expected in (
                ("duration_current_pending", (0, 16)), ("duration_insufficient", (0, 16)),
                ("transitive_adopted_insufficient", (16, 0)), ("transitive_pending_insufficient", (16, 0)),
            )
        )
    )
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
