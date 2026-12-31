"""Compare citation verification with retrieval and a trusted clause inventory."""

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from hashlib import sha256

from rw10_sorter_clarification_evidence_audit import (
    CORPUS as EVIDENCE_CORPUS,
    ROLES,
    CitedReply,
    Document,
    EvidenceCondition,
    Fixture,
    build_fixtures,
    clarify,
    tally,
)
from rw10_sorter_exception_binding_audit import bind_by_text
from rw10_sorter_exception_lookup_audit import Key
from rw10_sorter_release_lookup_audit import STATUSES


CORPUS = EVIDENCE_CORPUS.with_name("2026-12-31-rw-10-sortierbahn-klauselindex.json")
ARMS = ("structured", "no_lookup", "citations", "source_index", "clause_index", "with_inventory")
INDEX_ARMS = ARMS[3:]
OPEN = {"cited_conflict", "indexed_conflict", "missing_conflict"}
GAPS = {"missing_conflict", "missing_confirmation"}


@dataclass(frozen=True)
class IndexedFixture:
    row: Fixture
    index: tuple[tuple[str, Key], ...]
    expected_ids: frozenset[str]


def clause_conditions(given: str) -> tuple[EvidenceCondition, ...]:
    return (
        ("support", ("p-1",), given),
        ("cited_conflict", ("p-1", "p-2"), None),
        ("indexed_conflict", ("p-1",), None),
        ("foreign_clause", ("p-1",), given),
        ("missing_conflict", ("p-1",), None),
        ("missing_confirmation", ("p-1",), given),
    )


def indexed_rows(document: Document) -> tuple[IndexedFixture, ...]:
    rows = []
    for row in build_fixtures(document, clause_conditions):
        condition = row.case.layout
        given = ROLES[row.document.titles.index(row.reply.title)]
        other = ROLES[1 - ROLES.index(given)]
        key = row.reply.key
        passages = {"p-1": document.passages[f"direct_{given}"]}
        entries = [("p-1", key)]
        if condition != "support":
            secondary = f"confirm_{given}" if condition == "missing_confirmation" else f"direct_{other}"
            passages["p-2"] = document.passages[secondary]
            secondary_key = replace(key, clause=f"{key.clause}-anhang") if condition == "foreign_clause" else key
            entries.append(("p-2", secondary_key))

        # Freeze the independent inventory before simulating loss from the index.
        expected_ids = frozenset(passage_id for passage_id, passage_key in entries if passage_key == key)
        index = tuple(entries[:1] if condition in GAPS else entries)
        rows.append(IndexedFixture(replace(row, document=replace(document, passages=passages)), index, expected_ids))
    return tuple(rows)


def audit(fixture: IndexedFixture, arm: str) -> Counter[str]:
    row = fixture.row
    if arm == "structured":
        return tally(row, row.gold_binding)
    candidates = bind_by_text(row.clauses)
    if arm == "no_lookup":
        return tally(row, candidates)
    counts: Counter[str] = Counter()

    def read(key: Key) -> CitedReply | None:
        if key != row.reply.key:
            counts["unnecessary_clarification"] += 1
            return None
        counts["targeted_clarification"] += 1
        if arm == "citations":
            return row.reply

        counts["index_lookup"] += 1
        hits = []
        for passage_id, passage_key in fixture.index:
            if passage_key == key:
                counts["active_hits"] += 1
                hits.append(passage_id)
            elif arm == "source_index" and replace(passage_key, clause=key.clause) == key:
                counts["foreign_clause_hits"] += 1
                hits.append(passage_id)
        counts["additional_passages"] += len(set(hits).difference(row.reply.citations))
        if arm == "with_inventory" and frozenset(hits) != fixture.expected_ids:
            counts["inventory_mismatch"] += 1
            return None
        citations = tuple(dict.fromkeys((*row.reply.citations, *hits)))
        return replace(row.reply, citations=citations)

    binding = clarify(row, candidates, read, "all_passages")
    counts.update(tally(row, binding))
    return +counts


def validate_reference(fixtures: tuple[IndexedFixture, ...]) -> None:
    assert len(fixtures) == 96
    strata = Counter((item.row.case.scenario, item.row.case.layout) for item in fixtures)
    assert len(strata) == 12 and set(strata.values()) == {8}
    reference = defaultdict(Counter)
    pairs = defaultdict(dict)
    for item in fixtures:
        row = item.row
        assert row.scopes(row.gold_binding) == row.case.gold_scopes
        assert len(bind_by_text(row.clauses)) == 2
        assert set(row.reply.citations) <= row.document.passages.keys()
        assert {passage_id for passage_id, _ in item.index} <= row.document.passages.keys()
        reference[row.case.layout].update(tally(row, row.gold_binding))
        group = row.case.scenario, row.rival_applies, row.subject_index, row.reply.title
        pairs[group][row.case.layout] = item
    assert len(pairs) == 16 and all(len(group) == 6 for group in pairs.values())
    for group in pairs.values():
        conflict = group["missing_conflict"]
        confirmation = group["missing_confirmation"]
        assert conflict.index == confirmation.index and conflict.expected_ids == confirmation.expected_ids
        assert conflict.row.reply == confirmation.row.reply
        assert conflict.row.case.render() == confirmation.row.case.render()
        assert conflict.row.document.passages["p-1"] == confirmation.row.document.passages["p-1"]
        assert conflict.row.document.passages["p-2"] != confirmation.row.document.passages["p-2"]
        assert conflict.row.gold_binding != confirmation.row.gold_binding
    for condition, actual in reference.items():
        if condition in OPEN:
            expected = Counter(correct_open=16, scope_abstention=16, correct_abstention=256)
        else:
            expected = Counter(correct_binding=16, correct_query=8, scope_abstention=8,
                               supported_choice=64, correct_abstention=192)
        assert actual == expected, (condition, actual, expected)


def main() -> None:
    payload = CORPUS.read_bytes()
    documents = tuple(Document(
        **(record | {key: tuple(record[key]) for key in ("context", "titles", "declarations")}),
    ) for record in json.loads(payload))
    fixtures = tuple(fixture for document in documents for fixture in indexed_rows(document))
    validate_reference(fixtures)
    print(f"cases={len(fixtures)} order_pairs={len(fixtures) // 2} worlds_per_case={len(STATUSES) ** 2}")
    print(f"corpus_sha256={sha256(payload).hexdigest()}")

    by_condition = defaultdict(Counter)
    totals = defaultdict(Counter)
    for first, second in zip(fixtures[::2], fixtures[1::2], strict=True):
        assert first.row.case.notices == second.row.case.notices[::-1] and first.row.reply == second.row.reply
        assert first.index == second.index and first.expected_ids == second.expected_ids
        for arm in ARMS:
            first_counts, second_counts = audit(first, arm), audit(second, arm)
            assert first_counts == second_counts, (first.row.case.layout, arm, first_counts, second_counts)
            if arm in INDEX_ARMS:
                reordered = replace(first, index=first.index[::-1])
                assert audit(reordered, arm) == first_counts, (first.row.case.layout, arm)
            combined = first_counts + second_counts
            by_condition[first.row.case.layout, arm].update(combined)
            totals[arm].update(combined)
    for (condition, arm), counts in by_condition.items():
        print(f"{condition} {arm}: {dict(sorted(counts.items()))}")
    for arm, counts in totals.items():
        print(f"total {arm}: {dict(sorted(counts.items()))}")


if __name__ == "__main__":
    main()
