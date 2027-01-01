"""Compare evidence checks while keeping the relative-clause selector fixed."""

from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_followup_evidence import CORPUS as FOLLOWUP, clarify_evidence
from rw10_sorter_attribution_full_note import expected_outcome, retrieval_fixtures
from rw10_sorter_attribution_link_comma_scope import BASE, CORPUS as PREVIOUS, RELATIVE, make_policies
from rw10_sorter_attribution_link_selection import make_evidence, observe
from rw10_sorter_attribution_weak_boundary import make_templates
from rw10_sorter_directory_note_attribution import named_clause
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import structured_arm
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-belegzeilenbezug.json")
ARMS = ("legacy", "evidence_row")
READ_PROFILES = ("relative_match", "relative_foreign", "relative_missing",
                 "independent_foreign", "independent_missing")


def check_reply(key, quote, replies, *, expected_row=None):
    status, outcome = clarify_evidence(
        key, quote, [(reply_key, cited, body) for reply_key, cited, body, _ in replies]
    )
    if expected_row is None or outcome != "clarified":
        return status, outcome
    row, = (row for reply_key, _, _, row in replies if reply_key == key)
    if row is None:
        return "open", "row_missing"
    if row != expected_row:
        return "open", "row_mismatch"
    return status, outcome


def reply_fixtures(key, quote, swapped_quote, payload, evidence_text, spec, row_ids):
    return tuple(
        (reply_key, cited, body, row_ids.get(spec["reply_row"]) if reply_key == key else row_ids["current"])
        for reply_key, cited, body in make_evidence(key, quote, payload, evidence_text)
    )


def row_checks(expected_row):
    return dict(zip(ARMS, (check_reply, partial(check_reply, expected_row=expected_row))))


def evaluate(doc, data, descriptions, quoted_words, evidence_text, totals, by_profile, *,
             make_checks=row_checks, make_replies=reply_fixtures, read_profiles=READ_PROFILES):
    templates = make_templates(doc)
    templates["short"] = templates["duration"]
    source, revision = doc["source"], doc["revision"]
    requested, alias, other = (words(doc[field]) for field in ("requested", "alias", "other"))
    name = named_clause(doc["confirmation"], track_carrier=True)
    assert name == ("name", requested)
    aside = ("laut", *requested)
    opening, closing = doc["quotes"]
    quotes = {label: opening + word + closing for label, word in quoted_words.items()}
    row_ids = data["row_ids"][source]
    expected_row = row_ids["current"]
    assert expected_row != row_ids["foreign"]
    assert set(row_ids.values()).isdisjoint((*doc["anchors"].values(), doc["note"], doc["other_note"]))
    checks = make_checks(expected_row)

    for (label, quote), same in product(quotes.items(), (True, False)):
        texts = {form: text.format(quote=quote) for form, text in templates.items()}
        swapped_quote, = (candidate for candidate in quotes.values() if candidate != quote)
        key, fixtures = retrieval_fixtures(doc, texts, swapped_quote, quote)
        active, archived = (requested, other) if same else (other, requested)
        rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
        catalog = register_view(rows, source, revision)
        reverse_catalog = register_view(rows[::-1], source, revision)
        assert catalog == reverse_catalog == {alias: (active,)}
        archive_key, archive_text = fixtures["archived_adopted"]

        for profile, spec in data["profiles"].items():
            description = descriptions[spec["description"]]
            links = description["links"]
            target = doc["anchors"].get(description["target"])
            _, entries, selector = next(policy for policy in make_policies(doc, links, target)
                                        if policy[0] == RELATIVE)
            full_key, full_text = fixtures[description["full"]]
            full_replies = ((full_key, full_text, entries), (archive_key, archive_text, ()))
            reply_row = row_ids.get(spec["reply_row"])
            evidence_store = {}
            for slot, _, _, payload in links:
                evidence_key = (*key, doc["anchors"][slot])
                evidence_store[evidence_key] = make_replies(
                    evidence_key, quote, swapped_quote, payload, evidence_text, spec, row_ids
                )
            target_read = [(*key, target)] if target is not None else []
            frozen_read = [(*key, doc["anchors"]["b"])] if profile in read_profiles else []
            expected_status = spec["expected_status"]
            expected = expected_outcome(expected_status, label, same)

            args = (texts[description["form"]], quote, key, full_replies, selector, evidence_store)
            reference_trace = None
            for arm, check in checks.items():
                result = observe(*args, check_evidence=check)
                assert result == observe(*args, reverse=True, check_evidence=check)
                (status, full, evidence), full_reads, evidence_reads = result
                assert evidence_reads == frozen_read, (source, profile, label, same)
                trace = full, full_reads, evidence_reads
                if reference_trace is None:
                    reference_trace = trace
                assert trace == reference_trace

                role = label if status == "adopted" else "unknown"
                claims = (name, (role, alias))
                selected, _, queries, roles = structured_arm(aside, claims, catalog)
                reverse_selected, _, reverse_queries, reverse_roles = structured_arm(
                    aside, claims[::-1], reverse_catalog
                )
                assert (selected, queries, roles) == (reverse_selected, reverse_queries, reverse_roles)
                _, expected_selection, expected_queries, _ = expected
                counts = {
                    "grounded": status == expected_status and (role, selected, queries, roles) == expected,
                    "selection": selected and expected_selection,
                    "abstention": not selected and not expected_selection,
                    "unsupported": selected and not expected_selection,
                    "omitted": not selected and expected_selection,
                    "full_reads": len(full_reads),
                    "full_clarified": full == "clarified",
                    "evidence_reads": len(evidence_reads),
                    "evidence_target": bool(evidence_reads) and evidence_reads == target_read,
                    "evidence_wrong": bool(evidence_reads) and evidence_reads != target_read,
                    "evidence_clarified": evidence == "clarified",
                    "evidence_wrong_status": evidence == "clarified" and status != expected_status,
                    "alias_missing": max(0, expected_queries["hit"] - queries["hit"]),
                    "alias_unneeded": max(0, queries["hit"] - expected_queries["hit"]),
                    "underlying_status": status == spec["underlying_status"],
                    f"evidence_outcome_{evidence}": 1,
                }
                totals[arm].update(counts)
                by_profile[arm, profile].update(counts)
                print(f"state / {source} / {profile} / {label} / {same} / {arm}: "
                      f"row={reply_row} status={status}/{expected_status}/{spec['underlying_status']} "
                      f"role={role}/{expected[0]} selected={selected}/{expected_selection} "
                      f"full={full_reads!r}:{full} evidence={evidence_reads!r}/{target_read!r}:{evidence} "
                      f"alias={dict(queries)}/{dict(expected_queries)} roles={dict(roles)}/{dict(expected[3])}")


def main():
    data = load(CORPUS)
    previous_path = CORPUS.with_name(data["base_corpus"])
    assert previous_path == PREVIOUS
    previous = load(previous_path)
    base = load(BASE)
    followup = load(FOLLOWUP)
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    descriptions = {**base["profiles"], **previous["profiles"]}
    profiles = data["profiles"]
    docs = previous["documents"]
    assert {doc["source"] for doc in docs} == data["row_ids"].keys()
    assert set(profiles) == {*READ_PROFILES, "periods", "full_adopted", "local_pending"}
    for spec in profiles.values():
        assert spec["reply_row"] in {"current", "foreign", None}

    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    for doc in docs:
        fixture = {
            **doc,
            "topics": {topic: text for topic, (text, _) in doc["descriptions"].items()},
            "standing_text": base["standing_text"],
        }
        evaluate(fixture, data, descriptions, quoted_words, followup["evidence_text"], totals, by_profile)

    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")

    legacy, checked = (totals[arm] for arm in ARMS)
    states_per_profile = len(docs) * len(quoted_words) * 2
    criterion = (
        by_profile[ARMS[1], "relative_match"]["evidence_clarified"] == states_per_profile
        and legacy["evidence_wrong_status"] > 0
        and checked["evidence_wrong_status"] == checked["unsupported"] == 0
        and checked["grounded"] == len(profiles) * states_per_profile
    )
    predictions = (
        criterion
        and all((counts["full_reads"], counts["full_clarified"], counts["evidence_reads"],
                 counts["evidence_target"], counts["evidence_wrong"]) == (84, 12, 60, 36, 24)
                for counts in totals.values())
        and (legacy["grounded"], legacy["selection"], legacy["abstention"], legacy["unsupported"],
             legacy["evidence_wrong_status"], legacy["alias_unneeded"]) == (48, 18, 42, 36, 48, 24)
        and (checked["selection"], checked["abstention"], checked["evidence_clarified"],
             checked["evidence_outcome_row_mismatch"], checked["evidence_outcome_row_missing"])
        == (18, 78, 12, 24, 24)
        and (legacy["underlying_status"], checked["underlying_status"]) == (60, 84)
        and by_profile[ARMS[0], "relative_missing"]["underlying_status"] == states_per_profile
        and by_profile[ARMS[1], "relative_missing"]["underlying_status"] == 0
    )
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
