"""Measure a second, revision-bound retrieval after an inconclusive full note."""

from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_full_note import (
    clarify_note,
    expected_outcome,
    note_status,
    retrieval_fixtures,
)
from rw10_sorter_attribution_weak_boundary import make_templates
from rw10_sorter_directory_note_attribution import named_clause
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import structured_arm
from rw10_sorter_source_directory_audit import words


CORPUS = Path(__file__).with_name("reports") / "2027-01-01-rw-10-aussagestatus-freigabebelege.json"
ARMS = ("structured", "abstain", "followup")
CLARIFYING = ("current_follow_up", "current_adoption")
REJECTIONS = {
    "archived_only": "key_rejected",
    "conflicting_current": "key_rejected",
    "missing_evidence": "missing",
    "foreign_note": "key_rejected",
    "foreign_anchor": "key_rejected",
    "swapped_quote": "quote_rejected",
}
STATUSES = {
    "Die Freigabe gilt für die Folgehandlung.": "adopted",
    "Die Freigabe gilt für die Zitatübernahme.": "pending",
}


def clarify_evidence(key, quote, replies):
    matches = [(cited, evidence) for reply_key, cited, evidence in replies if reply_key == key]
    if len(matches) != 1:
        return "open", "key_rejected" if replies else "missing"
    (cited, evidence), = matches
    if cited != quote:
        return "open", "quote_rejected"
    status = STATUSES.get(evidence, "open")
    return status, "unresolved" if status == "open" else "clarified"


def resolve(arm, text, key, quote, read_full, read_evidence):
    status = note_status(text)
    if status != "open":
        return status, "skipped", "skipped"
    replies = read_full(key)
    status, full = clarify_note(text, key, [(reply_key, body) for reply_key, body, _ in replies])
    if arm == "abstain" or full != "unresolved":
        return status, full, "skipped"
    anchor, = (anchor for reply_key, _, anchor in replies if reply_key == key)
    if anchor is None:
        return status, full, "no_link"
    evidence_key = (*key, anchor)
    status, evidence = clarify_evidence(evidence_key, quote, read_evidence(evidence_key))
    return status, full, evidence


def fixture_evidence(key, foreign_note, quote, swapped_quote, statements):
    source, revision, note, anchor = key
    follow_up, adoption = (statements[name] for name in ("follow_up", "adoption"))
    archived = (source, revision - 1, note, anchor)
    return {
        "current_follow_up": (key, quote, follow_up),
        "current_adoption": (key, quote, adoption),
        "archived_follow_up": (archived, quote, follow_up),
        "archived_adoption": (archived, quote, adoption),
        "foreign_note": ((source, revision, foreign_note, anchor), quote, follow_up),
        "foreign_anchor": ((source, revision, note, anchor + "-other"), quote, follow_up),
        "swapped_quote": (key, swapped_quote, follow_up),
    }


def observe(arm, text, quote, key, full_replies, evidence_replies):
    full_reads, evidence_reads = [], []

    def read_full(query):
        full_reads.append(query)
        return full_replies

    def read_evidence(query):
        evidence_reads.append(query)
        return evidence_replies

    return resolve(arm, text, key, quote, read_full, read_evidence), full_reads, evidence_reads


def evaluate(doc, data, quoted_words, totals, by_profile):
    templates = make_templates(doc)
    templates["unmarked"] = templates["duration"].replace(doc["duration"], doc["unmarked_duration"])
    assert templates["unmarked"] != templates["duration"]
    requested, alias, other = (words(doc[field]) for field in ("requested", "alias", "other"))
    assert len({requested, alias, other}) == 3 and all((requested, alias, other))
    name = named_clause(doc["confirmation"], track_carrier=True)
    assert name == ("name", requested)
    opening, closing = doc["quotes"]
    quotes = {label: opening + word + closing for label, word in quoted_words.items()}
    for (label, quote), same in product(quotes.items(), (True, False)):
        text_by_form = {form: text.format(quote=quote) for form, text in templates.items()}
        swapped_quote, = (other_quote for other_quote in quotes.values() if other_quote != quote)
        key, full_fixtures = retrieval_fixtures(doc, text_by_form, swapped_quote, quote)
        source, revision, _ = key
        anchor = data["anchors"][source]
        evidence_key = (*key, anchor)
        evidence_fixtures = fixture_evidence(
            evidence_key, doc["other_note"], quote, swapped_quote, data["evidence_text"]
        )
        active, archived = (requested, other) if same else (other, requested)
        rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
        catalog = register_view(rows, source, revision)
        reverse_catalog = register_view(rows[::-1], source, revision)
        assert catalog == reverse_catalog == {alias: (active,)}

        for profile, spec in data["profiles"].items():
            text = text_by_form[spec["form"]]
            full_replies = tuple(
                (reply_key, body, anchor if spec["link"] and reply_key == key else None)
                for reply_key, body in (full_fixtures[reply_id] for reply_id in spec["full"])
            )
            evidence_replies = tuple(evidence_fixtures[reply_id] for reply_id in spec["evidence"])
            expected_status = spec["expected"]
            expected = expected_outcome(expected_status, label, same)
            for arm in ARMS:
                status, full, evidence = expected_status, "annotated", "skipped"
                full_reads, evidence_reads = [], []
                if arm != "structured":
                    observation = observe(arm, text, quote, key, full_replies, evidence_replies)
                    assert observation == observe(
                        arm, text, quote, key, full_replies[::-1], evidence_replies[::-1]
                    ), (source, profile, label, same, arm)
                    (status, full, evidence), full_reads, evidence_reads = observation
                    assert full_reads in ([], [key])
                    assert evidence_reads in ([], [evidence_key])

                role = label if status == "adopted" else "unknown"
                claims, aside = (name, (role, alias)), ("laut", *requested)
                selected, _, queries, roles = structured_arm(aside, claims, catalog)
                reversed_selected, _, reversed_queries, reversed_roles = structured_arm(
                    aside, claims[::-1], reverse_catalog
                )
                assert (selected, queries, roles) == (reversed_selected, reversed_queries, reversed_roles)
                grounded = status == expected_status and (role, selected, queries, roles) == expected
                assert arm != "structured" or grounded, (source, profile, label, same)
                _, expected_selection, expected_queries, _ = expected
                counts = {
                    "grounded": grounded,
                    "selection": selected and expected_selection,
                    "abstention": not selected and not expected_selection,
                    "unsupported": selected and not expected_selection,
                    "omitted": not selected and expected_selection,
                    "alias_hits": queries["hit"],
                    "alias_misses": queries["miss"],
                    "alias_missing": max(0, expected_queries["hit"] - queries["hit"]),
                    "alias_unneeded": max(0, queries["hit"] - expected_queries["hit"]),
                    "full_reads": len(full_reads),
                    "full_clarified": full == "clarified",
                    "full_inconclusive": bool(full_reads) and full != "clarified",
                    "evidence_reads": len(evidence_reads),
                    "evidence_clarified": evidence == "clarified",
                    "evidence_inconclusive": bool(evidence_reads) and evidence != "clarified",
                    "evidence_unneeded": bool(evidence_reads) and (
                        profile.startswith(("local_", "full_")) or profile == "no_link"
                    ),
                    f"evidence_outcome_{evidence}": 1,
                }
                totals[arm].update(counts)
                by_profile[arm, profile].update(counts)
                print(f"state / {source} / {profile} / {label} / {same} / {arm}: "
                      f"status={status}/{expected_status} role={role}/{expected[0]} "
                      f"selected={selected}/{expected_selection} full={full_reads!r}:{full} "
                      f"evidence={evidence_reads!r}:{evidence} "
                      f"alias={dict(queries)}/{dict(expected_queries)} roles={dict(roles)}/{dict(expected[3])}")


def main():
    data = load(CORPUS)
    base = load(CORPUS.with_name(data["base_corpus"]))
    profiles = data["profiles"]
    assert {doc["source"] for doc in base["documents"]} == data["anchors"].keys()
    assert len(base["documents"]) == len(set(data["anchors"].values())) == 4
    assert all(cue_role(words(word)) == label for label, word in base["quoted_words"].items())
    assert set(profiles) == {*CLARIFYING, *REJECTIONS, "no_link",
                             "full_adopted", "full_pending", "local_adopted", "local_pending"}
    for name in (*CLARIFYING, *REJECTIONS, "no_link"):
        spec = profiles[name]
        assert spec["form"] == "unmarked" and spec["full"] == ["current_short", "archived_adopted"]
        assert spec["link"] == (name != "no_link")
    assert Counter(spec["expected"] for spec in profiles.values()) == {"adopted": 3, "pending": 3, "open": 7}

    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    for doc in base["documents"]:
        evaluate(doc, data, base["quoted_words"], totals, by_profile)
    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")

    reference, abstain, followup = (totals[arm] for arm in ARMS)
    assert (reference["grounded"], reference["selection"], reference["abstention"],
            reference["alias_hits"], reference["alias_misses"]) == (208, 36, 172, 24, 0)
    criterion = (
        followup["grounded"] - abstain["grounded"] == 32
        and followup["selection"] - abstain["selection"] == 12
        and (followup["unsupported"], followup["alias_unneeded"], followup["alias_misses"]) == (0, 0, 0)
        and followup["evidence_unneeded"] == 0
        and all(by_profile["followup", name]["grounded"] == 16 for name in profiles)
        and all(by_profile["followup", name]["evidence_clarified"] == 16 for name in CLARIFYING)
        and all(by_profile["followup", name][f"evidence_outcome_{outcome}"] == 16
                for name, outcome in REJECTIONS.items())
        and (followup["evidence_reads"], followup["evidence_clarified"],
             followup["evidence_inconclusive"]) == (128, 32, 96)
    )
    predictions = (
        (abstain["grounded"], abstain["selection"], abstain["alias_hits"], abstain["evidence_reads"])
        == (176, 24, 16, 0)
        and (followup["grounded"], followup["selection"], followup["abstention"], followup["alias_hits"])
        == (208, 36, 172, 24)
        and all((counts["full_reads"], counts["full_clarified"], counts["full_inconclusive"])
                == (176, 32, 144) for counts in (abstain, followup))
        and by_profile["followup", "no_link"]["evidence_outcome_no_link"] == 16
    )
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
