"""Compare status cues inside and outside quotations at fixed clause boundaries."""

import re
from collections import Counter, defaultdict

from rw10_sorter_attribution_clause_scope import CUES, NEIGHBOR_MARKER, TARGET_MARKER, scoped_role
from rw10_sorter_attribution_quote_boundaries import CORPUS as PREVIOUS, CONDITIONS, QUOTE_PATTERN
from rw10_sorter_directory_note_attribution import load, named_clause
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_transfer import structured_arm
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-zitatwoerter.json")
QUOTE_SPAN = re.compile(QUOTE_PATTERN)
ARMS = ("frozen", "outside_quotes", "structured")
PAIR_CUES = {
    "sole_reported": ("reported", None),
    "sole_denied": ("denied", None),
    "conflict_moved_denied": ("denied", "reported"),
    "conflict_moved_reported": ("reported", "denied"),
}
STATUS_WORDS = set().union(*CUES.values())


def framed_cases(document):
    opening, closing = document["quotes"]
    neighbor = document["neighbor"]
    assert words(neighbor)[:3] == NEIGHBOR_MARKER
    assert not any(mark in neighbor for mark in '„“»«')
    for profile, pair in document["pairs"].items():
        moved_role, ambient_role = PAIR_CUES[profile]
        moved_cue = pair["moved_cue"]
        assert moved_cue in CUES[moved_role]
        outside, inside = (pair[variant]["target"] for variant in ("outside", "inside"))
        assert outside.replace(closing, "") == inside.replace(closing, "")
        assert outside.index(closing) < inside.index(closing)
        assert words(outside).count(moved_cue) == 1
        for variant in ("outside", "inside"):
            case = pair[variant]
            target = case["target"]
            assert words(target)[:3] == TARGET_MARKER
            assert [mark for mark in target if mark in '„“»«'] == [opening, closing]
            before, _, rest = target.partition(opening)
            quoted, _, after = rest.partition(closing)
            tokens = words(quoted)
            assert tokens and not any(tokens[index:index + 3] in (TARGET_MARKER, NEIGHBOR_MARKER)
                                      for index in range(len(tokens) - 2))
            assert (set(tokens) & STATUS_WORDS) == ({moved_cue} if variant == "inside" else set())
            visible_cues = set(words(before) + words(after)) & STATUS_WORDS
            ambient_cues = visible_cues - {moved_cue}
            assert len(ambient_cues) == int(ambient_role is not None)
            assert ambient_cues <= CUES.get(ambient_role, set())
            clauses = (target, neighbor) if document["target_first"] else (neighbor, target)
            yield variant, profile, clauses, case


def evaluate(document, controls, totals, groups):
    source, revision = document["id"], document["revision"]
    requested, alias, other = (words(document[key]) for key in ("requested", "alias", "other"))
    assert all((requested, alias, other)) and len({requested, alias, other}) == 3
    aside = ("laut", *requested)
    name = named_clause(document["confirmation"], track_carrier=True)
    denial = named_clause(document["denial"], track_carrier=True)
    assert name == ("name", requested) and denial == ("denied", alias)
    cases = list(framed_cases(document))
    assert len({clauses for _, _, clauses, _ in cases}) == len(cases) == 4
    cases.extend(("unframed", profile, (), case) for profile, case in controls.items())
    for variant, profile, clauses, case in cases:
        role = case["claim_role"]
        gold = (name,) if role is None else (name, (role, alias))
        observed = (name, denial) if profile == "direct" else (name,)
        claims = dict.fromkeys(ARMS, observed)
        if clauses:
            unquoted = tuple(QUOTE_SPAN.sub(" ", clause) for clause in clauses)
            claims["frozen"] = name, (scoped_role(clauses), denial[1])
            claims["outside_quotes"] = name, (scoped_role(unquoted), denial[1])
            print(f"frame / {source} / {variant} / {profile}: {clauses!r}")
        claims["structured"] = gold

        for condition, expected, active, archived in zip(
            CONDITIONS, case["selection"], (requested, other), (other, requested), strict=True
        ):
            rows = ((source, revision, alias, active), (source, revision - 1, alias, archived))
            catalog, reverse = (register_view(entries, source, revision) for entries in (rows, rows[::-1]))
            assert catalog == reverse == {alias: (active,)}
            gold_queries = {"hit": 1} if role == "denied" else {}
            alias_role = "denied" if condition == "active_requested" else "other"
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
                    "correct_selection": int(selected is not None and selected == expected),
                    "correct_abstention": int(selected is None and expected is None),
                    "unsupported_selection": int(selected is not None and selected != expected),
                    "omitted_selection": int(selected is None and expected is not None),
                    "correct_claims": int(observed == gold),
                    "correct_register": int(register_correct),
                    "register_hits": queries["hit"],
                    "register_misses": queries["miss"],
                    "unnecessary_hits": max(0, queries["hit"] - gold_queries.get("hit", 0)),
                    "missing_hits": max(0, gold_queries.get("hit", 0) - queries["hit"]),
                    "grounded_states": int(grounded),
                }
                totals[arm].update(counts)
                groups[variant, arm].update(counts)
                groups[variant, profile, arm].update(counts)
                print(f"state / {source} / {variant} / {profile} / {condition} / {arm}: "
                      f"selection={selected}/{expected} claims={observed!r}/{gold!r} "
                      f"alias_roles={dict(roles)}/{gold_roles} queries={dict(queries)}/{gold_queries}")


def main():
    corpus, previous = map(load, (CORPUS, PREVIOUS))
    documents, controls = corpus["documents"], corpus["controls"]
    ids = {doc["id"] for doc in documents}
    assert len(ids) == len(documents) == 4 and ids.isdisjoint(doc["id"] for doc in previous["documents"])
    quotes = (("„", "“"), ("»", "«"))
    assert Counter((tuple(doc["quotes"]), doc["target_first"]) for doc in documents) == {
        (marks, first): 1 for marks in quotes for first in (False, True)
    }
    for profile in PAIR_CUES:
        members = [doc for doc in documents if profile in doc["pairs"]]
        assert len(members) == 2 and {tuple(doc["quotes"]) for doc in members} == set(quotes)
        assert {doc["target_first"] for doc in members} == {False, True}
    assert controls.keys() == {"confirmation_only", "direct"}
    totals = {arm: Counter() for arm in ARMS}
    groups = defaultdict(Counter)
    for document in documents:
        evaluate(document, controls, totals, groups)
    reference = totals["structured"]
    assert (reference["correct_selection"], reference["correct_abstention"]) == (24, 24)
    assert (reference["register_hits"], reference["register_misses"], reference["grounded_states"]) == (16, 0, 48)
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    for key, counts in sorted(groups.items()):
        print(f"group / {' / '.join(key)}: {dict(sorted(counts.items()))}")
    criterion = (
        totals["outside_quotes"] == reference
        and all(groups[variant, "frozen"]["grounded_states"] == 16 for variant in ("outside", "unframed"))
        and all(groups["inside", profile, "outside_quotes"]["grounded_states"]
                > groups["inside", profile, "frozen"]["grounded_states"] for profile in PAIR_CUES)
    )
    print(f"criterion_met={criterion}")


if __name__ == "__main__":
    main()
