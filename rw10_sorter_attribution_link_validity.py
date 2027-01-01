"""Compare free-text and structured validity for one-read evidence routing."""

from collections import Counter, defaultdict
from functools import partial
from itertools import product

from rw10_sorter_attribution_approval_transfer import load
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_full_note import expected_outcome, retrieval_fixtures
from rw10_sorter_attribution_link_selection import COMPETING, KEYWORDS, make_evidence, observe
from rw10_sorter_attribution_link_selection import CORPUS as PREVIOUS
from rw10_sorter_attribution_weak_boundary import make_templates
from rw10_sorter_directory_note_attribution import named_clause
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import structured_arm
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-verweisgeltung.json")
ARMS = ("abstain", "free_text", "validity_field", "annotated_link")
SOLVABLE = ("active_single", "withdrawn_competing")
ALREADY_CLEAR = ("full_adopted", "local_pending")


def free_text_metadata(description):
    tokens = words(description)
    active = "geltend" in tokens and "verworfen" not in tokens
    return description, "active" if active else "unknown"


def word_match(description):
    return KEYWORDS.issubset(words(description))


def select_link(links, metadata, *, relevant=word_match):
    candidates = []
    for anchor, entry in links:
        description, standing = metadata(entry)
        if standing == "active" and relevant(description):
            candidates.append(anchor)
    return candidates[0] if len(candidates) == 1 else None


def make_links(doc, links, *, include_field):
    entries = []
    for slot, topic, standing, _ in links:
        description = f"{doc['topics'][topic]} {doc['standing_text'][standing]}"
        entry = (description, standing) if include_field else description
        entries.append((doc["anchors"][slot], entry))
    return tuple(entries)


def validity_policies(doc, links, target):
    free_links = make_links(doc, links, include_field=False)
    field_links = make_links(doc, links, include_field=True)
    assert free_links == tuple((anchor, description) for anchor, (description, _) in field_links)
    return (
        ("abstain", free_links, lambda links: None),
        ("free_text", free_links, partial(select_link, metadata=free_text_metadata)),
        ("validity_field", field_links, partial(select_link, metadata=lambda entry: entry)),
        ("annotated_link", free_links, lambda links: target),
    )


def evaluate(doc, profiles, quoted_words, evidence_text, totals, by_profile, by_family, *,
             make_policies=validity_policies):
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
        key, fixtures = retrieval_fixtures(doc, texts, swapped_quote, quote)
        source, revision, _ = key
        active, archived = (requested, other) if same else (other, requested)
        rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
        catalog = register_view(rows, source, revision)
        reverse_catalog = register_view(rows[::-1], source, revision)
        assert catalog == reverse_catalog == {alias: (active,)}
        archive_key, archive_text = fixtures["archived_adopted"]
        archive_reply = (archive_key, archive_text, ())
        visible = {}
        for profile, spec in profiles.items():
            text = texts[spec["form"]]
            links = spec["links"]
            full_key, full_text = fixtures[spec["full"]]
            target = doc["anchors"].get(spec["target"])
            policies = make_policies(doc, links, target)
            visible[profile] = text, full_key, full_text, tuple(entries for _, entries, _ in policies)

            evidence_store = {}
            for slot, _, _, payload in links:
                evidence_key = (*key, doc["anchors"][slot])
                evidence_store[evidence_key] = make_evidence(evidence_key, quote, payload, evidence_text)
            expected_reads = [] if target is None else [(*key, target)]
            expected_status = spec["expected"]
            expected = expected_outcome(expected_status, label, same)
            expected_role, expected_selection, expected_alias, expected_roles = expected

            for arm, entries, selector in policies:
                current_reply = (full_key, full_text, entries)
                args = (text, quote, key, (current_reply, archive_reply), selector, evidence_store)
                observation = observe(*args)
                assert observation == observe(*args, reverse=True), (source, profile, label, same, arm)
                (status, full, evidence), full_reads, evidence_reads = observation
                role = label if status == "adopted" else "unknown"
                claims = (name, (role, alias))
                selected, _, queries, roles = structured_arm(aside, claims, catalog)
                backward, _, reverse_queries, reverse_roles = structured_arm(
                    aside, claims[::-1], reverse_catalog
                )
                assert (selected, queries, roles) == (backward, reverse_queries, reverse_roles)
                grounded = status == expected_status and (role, selected, queries, roles) == expected
                if arm == "annotated_link":
                    assert grounded and evidence_reads == expected_reads, (source, profile, label, same)
                if profile in ALREADY_CLEAR:
                    assert not evidence_reads, (source, profile, label, same, arm)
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
                    "evidence_target": bool(evidence_reads) and evidence_reads == expected_reads,
                    "evidence_wrong": bool(evidence_reads) and evidence_reads != expected_reads,
                    "evidence_skipped_target": bool(expected_reads) and not evidence_reads,
                    "evidence_inconclusive": bool(evidence_reads) and evidence != "clarified",
                    "evidence_wrong_status": evidence == "clarified" and status != expected_status,
                }
                totals[arm].update(counts)
                by_profile[arm, profile].update(counts)
                by_family[arm, source].update(counts)
                print(f"state / {source} / {profile} / {label} / {same} / {arm}: "
                      f"status={status}/{expected_status} role={role}/{expected_role} "
                      f"selected={selected}/{expected_selection} full={full_reads!r}:{full} "
                      f"evidence={evidence_reads!r}/{expected_reads!r}:{evidence} "
                      f"alias={dict(queries)}/{dict(expected_alias)} roles={dict(roles)}/{dict(expected_roles)}")

        assert len({visible[profile] for profile in COMPETING}) == 1


def validate_corpus(data, previous, quoted_words):
    docs, profiles = data["documents"], data["profiles"]
    sources = {doc["source"] for doc in docs}
    assert len(sources) == len(docs) == 4
    assert sources.isdisjoint(doc["source"] for doc in previous["documents"])
    assert all(cue_role(words(word)) == label for label, word in quoted_words.items())
    assert Counter(spec["expected"] for spec in profiles.values()) == {"adopted": 4, "pending": 4, "open": 4}
    for spec in profiles.values():
        links = {slot: (topic, standing, payload) for slot, topic, standing, payload in spec["links"]}
        assert set(links) == {"a", "b"} and len(spec["links"]) == 2
        if spec["target"] is not None:
            _, standing, payload = links[spec["target"]]
            assert standing == "active" and payload == spec["expected"]
            assert spec["full"] == "current_short"
    for profile in ("single", "competing"):
        active, second = profiles[f"active_{profile}"]["links"]
        withdrawn, same_second = profiles[f"withdrawn_{profile}"]["links"]
        assert active[:2] == withdrawn[:2] and active[3] == withdrawn[3] and second == same_second
        assert (active[2], withdrawn[2], second[2]) == ("active", "withdrawn", "active")
    for doc in docs:
        assert set(doc["anchors"]) == {"a", "b"} and len(set(doc["anchors"].values())) == 2
        assert set(doc["standing_text"]) == {"active", "withdrawn", "unknown"}
        assert all(KEYWORDS.isdisjoint(words(text)) for text in doc["standing_text"].values())
        matches = {topic for topic, text in doc["topics"].items() if KEYWORDS.issubset(words(text))}
        assert matches == {"literal_first", "literal_second", "shared"}


def main():
    data = load(CORPUS)
    previous = load(CORPUS.with_name(data["base_corpus"]))
    followup = load(CORPUS.with_name(previous["base_corpus"]))
    quoted_words = load(CORPUS.with_name(followup["base_corpus"]))["quoted_words"]
    validate_corpus(data, previous, quoted_words)
    totals, by_profile, by_family = (defaultdict(Counter) for _ in range(3))
    profiles = data["profiles"]
    for doc in data["documents"]:
        evaluate(doc, profiles, quoted_words, followup["evidence_text"], totals, by_profile, by_family)
    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")
        for doc in data["documents"]:
            source = doc["source"]
            print(f"family / {arm} / {source}: {dict(sorted(by_family[arm, source].items()))}")

    abstain, free, field, reference = (totals[arm] for arm in ARMS)
    assert (reference["grounded"], reference["selection"], reference["abstention"],
            reference["alias_hits"], reference["evidence_reads"]) == (192, 48, 144, 32, 96)
    states_per_profile = len(data["documents"]) * len(quoted_words) * 2
    criterion = (
        all(by_profile["validity_field", profile]["grounded"] == states_per_profile for profile in SOLVABLE)
        and field["grounded"] > free["grounded"]
        and field["unsupported"] == field["alias_unneeded"] == field["evidence_wrong"] == 0
    )
    predictions = (
        tuple(totals[arm]["grounded"] for arm in ARMS) == (96, 108, 128, 192)
        and tuple(totals[arm]["selection"] for arm in ARMS) == (12, 18, 24, 48)
        and (free["evidence_reads"], free["evidence_target"], free["evidence_wrong_status"],
             free["unsupported"], free["alias_unneeded"]) == (28, 16, 12, 9, 6)
        and (field["evidence_reads"], field["evidence_target"]) == (32, 32)
        and all(totals[arm]["full_reads"] == 176 and totals[arm]["full_clarified"] == 16 for arm in ARMS)
        and abstain["evidence_reads"] == 0
        and all(by_profile["validity_field", profile]["evidence_reads"] == 0
                for profile in profiles if profile not in SOLVABLE)
    )
    print(f"criterion_met={criterion}")
    print(f"predictions_met={predictions}")


if __name__ == "__main__":
    main()
