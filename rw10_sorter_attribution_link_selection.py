"""Compare one-read evidence routing from competing link descriptions."""

from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_followup_evidence import clarify_evidence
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


CORPUS = Path(__file__).with_name("reports") / "2027-01-01-rw-10-aussagestatus-verweisauswahl.json"
ARMS = ("abstain", "word_rule", "annotated_link")
KEYWORDS = {"freigabe", "zuordnung"}
COMPETING = ("tied_conflict", "indistinguishable_a", "indistinguishable_b")


def select_word_match(links):
    matches = [anchor for anchor, description in links if KEYWORDS.issubset(words(description))]
    return matches[0] if len(matches) == 1 else None


def resolve(text, quote, key, read_full, select_link, read_evidence, *, check_evidence=clarify_evidence):
    status = note_status(text)
    if status != "open":
        return status, "skipped", "skipped"

    replies = read_full(key)
    status, full = clarify_note(text, key, [(reply_key, body) for reply_key, body, _ in replies])
    if full != "unresolved":
        return status, full, "skipped"

    links, = (links for reply_key, _, links in replies if reply_key == key)
    anchor = select_link(links)
    if anchor is None:
        return status, full, "no_choice"

    assert anchor in dict(links)
    evidence_key = (*key, anchor)
    status, outcome = check_evidence(evidence_key, quote, read_evidence(evidence_key))
    return status, full, outcome


def observe(text, quote, key, full_replies, select_link, evidence_store, reverse=False, *,
            check_evidence=clarify_evidence):
    full_reads, evidence_reads = [], []

    def read_full(query):
        full_reads.append(query)
        if reverse:
            return tuple((row_key, body, links[::-1]) for row_key, body, links in reversed(full_replies))
        return full_replies

    def read_evidence(query):
        evidence_reads.append(query)
        replies = evidence_store[query]
        return replies[::-1] if reverse else replies

    result = resolve(text, quote, key, read_full, select_link, read_evidence, check_evidence=check_evidence)
    assert full_reads in ([], [key])
    assert len(evidence_reads) <= 1
    return result, full_reads, evidence_reads


def make_evidence(key, quote, payload, evidence_text):
    source, revision, note, anchor = key
    archived = (source, revision - 1, note, anchor)
    adopted, pending = (evidence_text[name] for name in ("follow_up", "adoption"))
    return {
        "adopted": ((archived, quote, pending), (key, quote, adopted)),
        "pending": ((key, quote, pending), (archived, quote, adopted)),
        "archived_adopted": ((archived, quote, adopted),),
        "unresolved": ((key, quote, "Der Randvermerk wurde neu abgeschrieben."),),
    }[payload]


def evaluate(doc, data, quoted_words, evidence_text, totals, by_profile):
    templates = make_templates(doc)
    templates["short"] = templates["duration"]
    requested, alias, other = (words(doc[field]) for field in ("requested", "alias", "other"))
    assert len({requested, alias, other}) == 3 and all((requested, alias, other))
    name = named_clause(doc["confirmation"], track_carrier=True)
    assert name == ("name", requested)
    aside = ("laut", *requested)
    opening, closing = doc["quotes"]
    quotes = {label: opening + word + closing for label, word in quoted_words.items()}

    for (label, quote), same in product(quotes.items(), (True, False)):
        texts = {form: text.format(quote=quote) for form, text in templates.items()}
        swapped_quote, = (candidate for candidate in quotes.values() if candidate != quote)
        key, full_fixtures = retrieval_fixtures(doc, texts, swapped_quote, quote)
        source, revision, _ = key
        active, archived = (requested, other) if same else (other, requested)
        rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
        catalog = register_view(rows, source, revision)
        reverse_catalog = register_view(rows[::-1], source, revision)
        assert catalog == reverse_catalog == {alias: (active,)}
        visible_inputs = {}
        for profile, spec in data["profiles"].items():
            text = texts[spec["form"]]
            links = tuple((doc["anchors"][slot], doc["descriptions"][description])
                          for slot, description, _ in spec["links"])
            full_key, full_text = full_fixtures[spec["full"]]
            archive_key, archive_text = full_fixtures["archived_adopted"]
            full_replies = ((full_key, full_text, links), (archive_key, archive_text, ()))
            visible_inputs[profile] = text, full_replies
            evidence_store = {
                (*key, doc["anchors"][slot]): make_evidence(
                    (*key, doc["anchors"][slot]), quote, payload, evidence_text
                )
                for slot, _, payload in spec["links"]
            }
            target = doc["anchors"].get(spec["target"])
            expected_query = [] if target is None else [(*key, target)]
            expected_status = spec["expected"]
            expected = expected_outcome(expected_status, label, same)
            expected_role, expected_selection, expected_alias, expected_roles = expected

            selectors = (lambda links: None, select_word_match, lambda links: target)
            for arm, select_link in zip(ARMS, selectors):
                args = (text, quote, key, full_replies, select_link, evidence_store)
                observation = observe(*args)
                assert observation == observe(*args, reverse=True), (source, profile, label, same, arm)
                (status, full, evidence), full_reads, evidence_reads = observation
                role = label if status == "adopted" else "unknown"
                claims = (name, (role, alias))
                selected, _, queries, roles = structured_arm(aside, claims, catalog)
                reversed_selection, _, reversed_queries, reversed_roles = structured_arm(
                    aside, claims[::-1], reverse_catalog
                )
                assert (selected, queries, roles) == (reversed_selection, reversed_queries, reversed_roles)
                grounded = status == expected_status and (role, selected, queries, roles) == expected
                if arm == "annotated_link":
                    assert grounded and evidence_reads == expected_query, (source, profile, label, same)
                counts = {
                    "grounded": grounded,
                    "selection": selected and expected_selection,
                    "abstention": not selected and not expected_selection,
                    "unsupported": selected and not expected_selection,
                    "alias_hits": queries["hit"],
                    "alias_misses": queries["miss"],
                    "alias_missing": max(0, expected_alias["hit"] - queries["hit"]),
                    "alias_unneeded": max(0, queries["hit"] - expected_alias["hit"]),
                    "full_reads": len(full_reads),
                    "full_clarified": full == "clarified",
                    "evidence_reads": len(evidence_reads),
                    "evidence_target": bool(evidence_reads) and evidence_reads == expected_query,
                    "evidence_wrong": bool(evidence_reads) and evidence_reads != expected_query,
                    "evidence_skipped_target": bool(expected_query) and not evidence_reads,
                    "evidence_inconclusive": bool(evidence_reads) and evidence != "clarified",
                    "evidence_wrong_status": evidence == "clarified" and status != expected_status,
                    "evidence_unneeded": bool(evidence_reads) and profile in ("full_adopted", "local_pending"),
                }
                totals[arm].update(counts)
                by_profile[arm, profile].update(counts)
                print(f"state / {source} / {profile} / {label} / {same} / {arm}: "
                      f"status={status}/{expected_status} role={role}/{expected_role} "
                      f"selected={selected}/{expected_selection} full={full_reads!r}:{full} "
                      f"evidence={evidence_reads!r}/{expected_query!r}:{evidence} "
                      f"alias={dict(queries)}/{dict(expected_alias)} roles={dict(roles)}/{dict(expected_roles)}")

        assert len({visible_inputs[profile] for profile in COMPETING}) == 1


def validate_corpus(data, previous, quoted_words):
    docs, profiles = data["documents"], data["profiles"]
    sources = {doc["source"] for doc in docs}
    assert len(sources) == len(docs) == 4 and sources.isdisjoint(previous["anchors"])
    assert all(cue_role(words(word)) == label for label, word in quoted_words.items())
    assert Counter(spec["expected"] for spec in profiles.values()) == {"adopted": 5, "pending": 4, "open": 2}
    for spec in profiles.values():
        payloads = {slot: payload for slot, _, payload in spec["links"]}
        assert len(payloads) == len(spec["links"]) in (2, 3)
        if spec["target"] is not None:
            assert spec["full"] == "current_short" and payloads[spec["target"]] == spec["expected"]
    for doc in docs:
        assert len(set(doc["anchors"].values())) == len(doc["anchors"]) == 3
        assert set(doc["descriptions"]) == {"literal", "paraphrase", "near", "other", "draft", "shared"}


def main():
    data = load(CORPUS)
    previous = load(CORPUS.with_name(data["base_corpus"]))
    quoted_words = load(CORPUS.with_name(previous["base_corpus"]))["quoted_words"]
    validate_corpus(data, previous, quoted_words)
    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    for doc in data["documents"]:
        evaluate(doc, data, quoted_words, previous["evidence_text"], totals, by_profile)
    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in data["profiles"]:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")

    abstain, rule, reference = (totals[arm] for arm in ARMS)
    assert (reference["grounded"], reference["selection"], reference["abstention"],
            reference["alias_hits"], reference["evidence_reads"]) == (176, 60, 116, 40, 112)
    gain = rule["grounded"] - abstain["grounded"]
    available = reference["grounded"] - abstain["grounded"]
    criterion = 2 * gain >= available and rule["unsupported"] == rule["alias_unneeded"] == 0
    predictions = (
        (abstain["grounded"], abstain["selection"], abstain["evidence_reads"]) == (64, 12, 0)
        and (rule["grounded"], rule["selection"], rule["unsupported"], rule["alias_unneeded"])
        == (96, 24, 12, 8)
        and (rule["evidence_reads"], rule["evidence_target"], rule["evidence_inconclusive"],
             rule["evidence_wrong_status"]) == (80, 32, 32, 16)
        and all((totals[arm]["full_reads"], totals[arm]["full_clarified"],
                 totals[arm]["evidence_unneeded"], totals[arm]["alias_misses"])
                == (160, 16, 0, 0) for arm in ARMS)
        and all(by_profile["word_rule", profile]["evidence_reads"] == 0 for profile in COMPETING)
        and by_profile["word_rule", "draft_decoy"]["evidence_wrong_status"] == 16
    )
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
