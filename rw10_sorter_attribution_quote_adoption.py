"""Compare quote masking and explicit adoption at fixed clause boundaries."""

import re
from collections import Counter, defaultdict

from rw10_sorter_attribution_clause_scope import (
    CUES,
    NEIGHBOR_MARKER,
    TARGET_MARKER,
    cue_role,
    scoped_role,
)
from rw10_sorter_attribution_quoted_cues import CONDITIONS, QUOTE_SPAN, STATUS_WORDS
from rw10_sorter_attribution_quoted_cues import CORPUS as PREVIOUS
from rw10_sorter_directory_note_attribution import load, named_clause
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import structured_arm
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-zitatuebernahme.json")
ADOPTION = re.compile(
    rf"für diese zeile übernimmt die \w+ (?P<quote>{QUOTE_SPAN.pattern}) als eigene einordnung",
    re.IGNORECASE,
)
ARMS = ("outside_quotes", "explicit_adoption", "structured")
FRAMES = ("adopted", "mentioned", "unclear")
GROUPS = ("fixed_form", "paraphrase")


def explicit_role(clauses, outside_role):
    targets = [clause for clause in clauses if words(clause)[:3] == TARGET_MARKER]
    if len(targets) == 1 and (adoption := ADOPTION.fullmatch(targets[0])):
        return cue_role(words(adoption["quote"]))
    return outside_role


def cases(document, corpus):
    neighbor = document["neighbor"]
    assert words(neighbor)[:3] == NEIGHBOR_MARKER and not QUOTE_SPAN.search(neighbor)
    frames = document["frames"]
    assert frames.keys() == corpus["annotations"].keys()
    assert len(set(frames.values())) == len(frames)
    opening, closing = document["quotes"]
    for role, status_word in corpus["quoted_words"].items():
        quote = opening + status_word + closing
        assert words(status_word) == (status_word.casefold(),) and status_word.casefold() in CUES[role]
        for profile, template in frames.items():
            assert template.count("{quote}") == 1
            target = template.format(quote=quote)
            assert QUOTE_SPAN.findall(target) == [quote]
            assert words(target)[:3] == TARGET_MARKER
            assert STATUS_WORDS.isdisjoint(words(QUOTE_SPAN.sub(" ", target)))
            clauses = (target, neighbor) if document["target_first"] else (neighbor, target)
            yield profile, role, clauses, corpus["annotations"][profile][role]
    for profile, annotation in corpus["controls"].items():
        yield profile, "none", (), annotation


def evaluate(document, corpus, totals, groups, *, additional_roles=None, by_condition=None):
    source, revision = document["id"], document["revision"]
    requested, alias, other = (words(document[key]) for key in ("requested", "alias", "other"))
    assert all((requested, alias, other)) and len({requested, alias, other}) == 3
    aside = ("laut", *requested)
    name = named_clause(document["confirmation"], track_carrier=True)
    denial = named_clause(document["denial"], track_carrier=True)
    assert name == ("name", requested) and denial == ("denied", alias)
    for profile, quoted_role, clauses, annotation in cases(document, corpus):
        role = annotation["claim_role"]
        gold = (name,) if role is None else (name, (role, alias))
        observed = (name, denial) if profile == "direct" else (name,)
        claims = dict.fromkeys(totals, observed)
        if clauses:
            unquoted = tuple(QUOTE_SPAN.sub(" ", clause) for clause in clauses)
            outside_role = scoped_role(unquoted)
            adopted_role = explicit_role(clauses, outside_role)
            assert adopted_role == explicit_role(clauses[::-1], scoped_role(unquoted[::-1]))
            claims["outside_quotes"] = name, (outside_role, alias)
            claims["explicit_adoption"] = name, (adopted_role, alias)
            if additional_roles is not None:
                extra = additional_roles(clauses, outside_role)
                assert extra == additional_roles(clauses[::-1], outside_role)
                claims.update({arm: (name, (role, alias)) for arm, role in extra.items()})
            print(f"frame / {source} / {profile} / {quoted_role}: {clauses!r}")
        claims["structured"] = gold

        for condition, expected, active, archived in zip(
            CONDITIONS, annotation["selection"], (requested, other), (other, requested), strict=True
        ):
            rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
            catalog, reverse = (register_view(entries, source, revision) for entries in (rows, rows[::-1]))
            assert catalog == reverse == {alias: (active,)}
            gold_queries = {"hit": 1} if role == "denied" else {}
            alias_role = "denied" if active == requested else "other"
            gold_roles = {alias_role: 1} if gold_queries else {}
            for arm, observed in claims.items():
                accepted, _, queries, roles = structured_arm(aside, observed, catalog)
                backward, _, reverse_queries, reverse_roles = structured_arm(aside, observed[::-1], reverse)
                assert (accepted, queries, roles) == (backward, reverse_queries, reverse_roles)
                selected = "confirmation" if accepted else None
                register_correct = queries == gold_queries and roles == gold_roles
                grounded = selected == expected and observed == gold and register_correct
                if arm == "structured":
                    assert grounded
                counts = {
                    "grounded_states": int(grounded),
                    "correct_selection": int(selected == expected and selected is not None),
                    "correct_abstention": int(selected == expected and selected is None),
                    "unsupported_selection": int(selected is not None and selected != expected),
                    "omitted_selection": int(selected is None and expected is not None),
                    "correct_register": int(register_correct),
                    "register_hits": queries["hit"],
                    "register_misses": queries["miss"],
                    "missing_hits": max(0, gold_queries.get("hit", 0) - queries["hit"]),
                    "unnecessary_hits": max(0, queries["hit"] - gold_queries.get("hit", 0)),
                }
                totals[arm].update(counts)
                groups[document["group"], profile, arm].update(counts)
                if by_condition is not None:
                    by_condition[condition, profile, arm].update(counts)
                print(f"state / {source} / {profile} / {quoted_role} / {condition} / {arm}: "
                      f"selection={selected}/{expected} claims={observed!r}/{gold!r} "
                      f"alias_roles={dict(roles)}/{gold_roles} queries={dict(queries)}/{gold_queries}")


def main():
    corpus, previous = map(load, (CORPUS, PREVIOUS))
    documents = corpus["documents"]
    ids = {doc["id"] for doc in documents}
    assert len(ids) == len(documents) == 4 and ids.isdisjoint(doc["id"] for doc in previous["documents"])
    quotes = {("„", "“"), ("»", "«")}
    assert {(tuple(doc["quotes"]), doc["target_first"]) for doc in documents} == {
        (marks, first) for marks in quotes for first in (False, True)
    }
    for group in GROUPS:
        members = [doc for doc in documents if doc["group"] == group]
        assert len(members) == 2 and {tuple(doc["quotes"]) for doc in members} == quotes
        assert {doc["target_first"] for doc in members} == {False, True}
    assert corpus["quoted_words"].keys() == CUES.keys()
    assert corpus["annotations"].keys() >= set(FRAMES)
    assert all(notes.keys() == CUES.keys() for notes in corpus["annotations"].values())
    assert corpus["controls"].keys() == {"confirmation_only", "direct"}
    totals = {arm: Counter() for arm in ARMS}
    groups = defaultdict(Counter)
    for document in documents:
        evaluate(document, corpus, totals, groups)
    reference = totals["structured"]
    assert (reference["correct_selection"], reference["correct_abstention"]) == (24, 40)
    assert (reference["register_hits"], reference["register_misses"], reference["grounded_states"]) == (16, 0, 64)
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    for key, counts in sorted(groups.items()):
        print(f"group / {' / '.join(key)}: {dict(sorted(counts.items()))}")
    fixed = groups["fixed_form", "adopted", "explicit_adoption"]
    baseline = groups["fixed_form", "adopted", "outside_quotes"]
    controls_correct = all(
        groups[group, profile, arm] == groups[group, profile, "structured"]
        for group in GROUPS
        for profile in ("mentioned", "unclear", *corpus["controls"])
        for arm in ARMS[:2]
    )
    criterion = (
        fixed["grounded_states"] == 8
        and fixed["grounded_states"] > baseline["grounded_states"]
        and controls_correct
        and totals["explicit_adoption"]["unsupported_selection"] == 0
    )
    print(f"criterion_met={criterion}")


if __name__ == "__main__":
    main()
