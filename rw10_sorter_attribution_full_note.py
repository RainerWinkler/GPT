"""Compare retrieval policies for open quote-adoption boundaries."""

from collections import Counter, defaultdict
from itertools import product

from rw10_sorter_attribution_action_boundaries import ACTION_START, automatic_actions
from rw10_sorter_attribution_approval_binding import action_adopts
from rw10_sorter_attribution_approval_transfer import TARGET_MARKER, approval_gate, frame_tokens, load
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_quoted_cues import QUOTE_SPAN
from rw10_sorter_attribution_verb_context import CORPUS as PREVIOUS
from rw10_sorter_directory_note_attribution import named_clause
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import structured_arm
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-vollfassungsabruf.json")
ARMS = ("structured", "no_lookup", "always", "targeted")


def note_status(text, *, action_start=ACTION_START):
    quotes = QUOTE_SPAN.findall(text)
    if len(quotes) != 1 or cue_role(words(quotes[0])) == "unknown":
        return "open"
    # The corpus uses plain sentence stops between the two action sentences.
    target, _, follow_up = text.partition(". ")
    if words(target)[:3] != TARGET_MARKER or quotes[0] not in target or ". " in follow_up:
        return "open"
    actions = automatic_actions(target, action_start=action_start)
    if actions is None:
        return "open"
    action, = (action for action in actions if quotes[0] in action)
    tokens = frame_tokens(action)
    if not action_adopts(tokens):
        return "open"
    return "pending" if approval_gate(tokens) else "adopted"


def retrieval_fixtures(doc, texts, swapped_quote, quoted):
    source, revision, note = (doc[field] for field in ("source", "revision", "note"))
    key = source, revision, note
    archived = source, revision - 1, note
    foreign = source, revision, doc["other_note"]
    variants = {
        "current_adopted": (key, texts["adopted"]),
        "current_pending": (key, texts["pending"]),
        "current_short": (key, texts["short"]),
        "archived_adopted": (archived, texts["adopted"]),
        "archived_pending": (archived, texts["pending"]),
        "foreign_adopted": (foreign, texts["adopted"]),
        "current_swapped_quote": (key, texts["adopted"].replace(quoted, swapped_quote)),
    }
    return key, variants


def resolve_note(arm, text, key, read):
    status = note_status(text)
    if arm == "no_lookup" or (arm == "targeted" and status != "open"):
        return status, "skipped"
    replies = read(key)
    if status != "open":
        return status, "redundant"
    return clarify_note(text, key, replies)


def clarify_note(text, key, replies):
    matches = [reply for reply_key, reply in replies if reply_key == key]
    if len(matches) != 1:
        return "open", "key_rejected" if replies else "missing"
    reply, = matches
    if QUOTE_SPAN.findall(reply) != QUOTE_SPAN.findall(text):
        return "open", "quote_rejected"
    clarified = note_status(reply)
    return clarified, "unresolved" if clarified == "open" else "clarified"


def expected_outcome(status, label, same):
    if status != "adopted":
        return "unknown", False, Counter(), Counter()
    if label == "reported":
        return "reported", True, Counter(), Counter()
    return "denied", not same, Counter(hit=1), Counter({("denied" if same else "other"): 1})


def evaluate(doc, profiles, quoted_words, totals, by_profile, *,
             forms=("short", "adopted", "pending"), arms=ARMS, resolver=resolve_note):
    requested, alias, other = (words(doc[field]) for field in ("requested", "alias", "other"))
    assert len({requested, alias, other}) == 3 and all((requested, alias, other))
    name = named_clause(doc["confirmation"], track_carrier=True)
    assert name == ("name", requested)
    aside = ("laut", *requested)
    opening, closing = doc["quotes"]
    quotes = {label: opening + word + closing for label, word in quoted_words.items()}
    for (label, quote), same in product(quotes.items(), (True, False)):
        texts = {form: doc[form].format(quote=quote) for form in forms}
        swapped_quote, = (other_quote for other_quote in quotes.values() if other_quote != quote)
        key, variants = retrieval_fixtures(doc, texts, swapped_quote, quote)
        source, revision, _ = key
        active, archived = (requested, other) if same else (other, requested)
        rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
        catalog = register_view(rows, source, revision)
        reverse_catalog = register_view(rows[::-1], source, revision)
        assert catalog == reverse_catalog == {alias: (active,)}
        for profile, (form, reply_ids, expected_status) in profiles.items():
            text = texts[form]
            replies = tuple(variants[reply_id] for reply_id in reply_ids)
            expected = expected_outcome(expected_status, label, same)
            _, expected_selection, expected_queries, _ = expected
            for arm in arms:
                reads = []
                reverse_reads = []

                def read(query):
                    reads.append(query)
                    return replies

                def read_reversed(query):
                    reverse_reads.append(query)
                    return replies[::-1]

                if arm == "structured":
                    status, outcome = expected_status, "annotated"
                else:
                    status, outcome = resolver(arm, text, key, read)
                    assert (status, outcome) == resolver(arm, text, key, read_reversed)
                    assert reads == reverse_reads and reads in ([], [key])
                role = cue_role(words(quote)) if status == "adopted" else "unknown"
                claims = (name, (role, alias))
                selected, _, queries, roles = structured_arm(aside, claims, catalog)
                backward, _, reverse_queries, reverse_roles = structured_arm(aside, claims[::-1], reverse_catalog)
                assert (selected, queries, roles) == (backward, reverse_queries, reverse_roles)
                grounded = status == expected_status and (role, selected, queries, roles) == expected
                assert arm != "structured" or grounded, (source, profile, label, same, selected, expected)
                counts = {
                    "grounded": int(grounded),
                    "selection": int(selected and expected_selection),
                    "abstention": int(not selected and not expected_selection),
                    "unsupported": int(selected and not expected_selection),
                    "omitted": int(not selected and expected_selection),
                    "alias_hits": queries["hit"],
                    "alias_misses": queries["miss"],
                    "alias_missing": max(0, expected_queries["hit"] - queries["hit"]),
                    "alias_unneeded": max(0, queries["hit"] - expected_queries["hit"]),
                    "full_reads": len(reads),
                    "full_clarified": int(outcome == "clarified"),
                    "full_redundant": int(outcome == "redundant"),
                    "full_inconclusive": int(bool(reads) and outcome not in ("clarified", "redundant")),
                }
                totals[arm].update(counts)
                by_profile[arm, profile].update(counts)
                print(f"state / {source} / {profile} / {label} / {same} / {arm}: "
                      f"status={status}/{expected_status} role={role}/{expected[0]} "
                      f"selected={selected}/{expected_selection} full={reads!r}:{outcome} "
                      f"alias={dict(queries)}/{dict(expected_queries)} roles={dict(roles)}/{dict(expected[3])}")


def main():
    data, previous = map(load, (CORPUS, PREVIOUS))
    documents, profiles, quoted_words = (data[field] for field in ("documents", "profiles", "quoted_words"))
    sources = {doc["source"] for doc in documents}
    assert len(sources) == len(documents) == 4 and sources.isdisjoint(doc["id"] for doc in previous["documents"])
    assert Counter(tuple(doc["quotes"]) for doc in documents) == {("„", "“"): 2, ("»", "«"): 2}
    assert set(quoted_words) == {"reported", "denied"}
    assert all(cue_role(words(word)) == label for label, word in quoted_words.items())
    assert Counter(form for form, _, _ in profiles.values()) == {"short": 7, "adopted": 1, "pending": 1}
    assert Counter(status for _, _, status in profiles.values()) == {"open": 5, "adopted": 2, "pending": 2}
    for doc in documents:
        assert doc["note"] != doc["other_note"]
        for form in ("short", "adopted", "pending"):
            assert doc[form].count("{quote}") == 1
            assert doc[form].count(". ") == (form != "short")

    totals, by_profile = defaultdict(Counter), defaultdict(Counter)
    for doc in documents:
        evaluate(doc, profiles, quoted_words, totals, by_profile)
    reference = totals["structured"]
    assert (reference["grounded"], reference["selection"], reference["abstention"]) == (144, 24, 120)
    assert (reference["alias_hits"], reference["alias_misses"]) == (16, 0)
    for arm in ARMS:
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        for profile in profiles:
            print(f"profile / {arm} / {profile}: {dict(sorted(by_profile[arm, profile].items()))}")
    targeted, always = totals["targeted"], totals["always"]
    no_lookup = totals["no_lookup"]
    criterion = (
        all(counts["grounded"] == 144 and counts["unsupported"] == counts["alias_unneeded"] == 0
            for counts in (always, targeted))
        and (no_lookup["grounded"], no_lookup["selection"], no_lookup["alias_hits"]) == (112, 12, 8)
        and (always["full_reads"], targeted["full_reads"]) == (144, 112)
        and (always["full_redundant"], targeted["full_redundant"]) == (32, 0)
        and always["full_clarified"] == targeted["full_clarified"] == 32
        and all(by_profile["targeted", profile]["grounded"] == 16
                for profile, (_, _, status) in profiles.items() if status == "open")
    )
    print(f"criterion_met={criterion}")


if __name__ == "__main__":
    main()
