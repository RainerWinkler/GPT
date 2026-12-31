"""Measure targeted fallback reads for known gaps in a local clause index."""

import json
from collections import Counter, defaultdict
from collections.abc import Callable
from dataclasses import replace
from hashlib import sha256

from rw10_sorter_clause_index_audit import (
    CORPUS, GAPS, Document, IndexedFixture, indexed_rows, validate_reference,
)
from rw10_sorter_clarification_evidence_audit import CitedReply, clarify, tally
from rw10_sorter_exception_binding_audit import bind_by_text
from rw10_sorter_exception_lookup_audit import Key
from rw10_sorter_release_lookup_audit import STATUSES


CONTROLS = ("support", "indexed_conflict")
BackupRead = Callable[[tuple[Key, str]], str | None]
InventoryRead = Callable[[Key], frozenset[str] | None]


def project_access(
    fixture: IndexedFixture, available: bool,
) -> tuple[IndexedFixture, dict[tuple[Key, str], str]]:
    row = fixture.row
    key = row.reply.key
    visible_ids = set(row.reply.citations) | {passage_id for passage_id, _ in fixture.index}
    passages = row.document.passages
    visible = {passage_id: passages[passage_id] for passage_id in visible_ids}
    backup = {(key, passage_id): passages[passage_id] for passage_id in fixture.expected_ids
              if available or passage_id in visible_ids}
    return replace(fixture, row=replace(row, document=replace(row.document, passages=visible))), backup


def audit(
    fixture: IndexedFixture,
    backup_read: BackupRead | None = None,
    *,
    inventory_read: InventoryRead | None = None,
) -> Counter[str]:
    counts: Counter[str] = Counter()
    passages = dict(fixture.row.document.passages)
    row = replace(fixture.row, document=replace(fixture.row.document, passages=passages))

    def read(key: Key) -> CitedReply | None:
        if key != row.reply.key:
            counts["misdirected_clarification"] += 1
            return None
        counts["targeted_clarification"] += 1
        counts["index_lookup"] += 1
        hits = tuple(passage_id for passage_id, passage_key in fixture.index if passage_key == key)
        expected_ids = fixture.expected_ids if inventory_read is None else inventory_read(key)
        if expected_ids is None:
            return None
        missing = expected_ids.difference(hits)
        if missing:
            counts["index_gap"] += 1
        if set(hits).difference(expected_ids) or (missing and backup_read is None):
            return None

        recovered = []
        if backup_read is not None:
            for passage_id in sorted(missing):
                passage = backup_read((key, passage_id))
                if passage is not None:
                    passages[passage_id] = passage
                    recovered.append(passage_id)
        if len(recovered) != len(missing):
            return None

        citations = tuple(dict.fromkeys((*row.reply.citations, *hits, *recovered)))
        return replace(row.reply, citations=citations)

    binding = clarify(row, bind_by_text(row.clauses), read, "all_passages")
    counts.update(tally(row, binding))
    return counts


def measure(
    fixture: IndexedFixture, backup: dict[tuple[Key, str], str],
) -> tuple[Counter[str], Counter[str], Counter[str]]:
    requests = []

    def read(request: tuple[Key, str]) -> str | None:
        requests.append(request)
        return backup.get(request)

    result = audit(fixture, read)
    key = fixture.row.reply.key
    expected_requests = [(key, "p-2")] if fixture.row.case.layout in GAPS else []
    assert requests == expected_requests, (fixture.row.case.layout, requests)
    found = sum(request in backup for request in requests)
    result.update(Counter(backup_reads=len(requests), backup_hits=found, backup_misses=len(requests) - found))
    return tally(fixture.row, fixture.row.gold_binding), audit(fixture), +result


def main() -> None:
    payload = CORPUS.read_bytes()
    documents = tuple(Document(
        **(record | {key: tuple(record[key]) for key in ("context", "titles", "declarations")}),
    ) for record in json.loads(payload))
    fixtures = tuple(fixture for document in documents for fixture in indexed_rows(document))
    validate_reference(fixtures)
    strata: Counter[str] = Counter()
    by_condition = defaultdict(Counter)
    totals = defaultdict(Counter)
    for first, second in zip(fixtures[::2], fixtures[1::2], strict=True):
        layout = first.row.case.layout
        assert first.row.case.notices == second.row.case.notices[::-1] and first.row.reply == second.row.reply
        if layout not in (*CONTROLS, *GAPS):
            continue
        availability = (True, False) if layout in GAPS else (True,)
        first_visible, _ = project_access(first, True)
        for available in availability:
            condition = f"{layout}_{'available' if available else 'unavailable'}" if layout in GAPS else layout
            visible, backup = project_access(first, available)
            mirror, mirror_backup = project_access(second, available)
            assert visible == first_visible and backup == mirror_backup
            if layout in GAPS:
                assert visible.row.document.passages.keys() == {"p-1"}
                assert ((first.row.reply.key, "p-2") in backup) == available

            results = measure(visible, backup)
            assert measure(mirror, mirror_backup) == results, condition
            assert measure(replace(visible, index=visible.index[::-1]), backup) == results, condition
            strata[condition] += 2
            for arm, counts in zip(("structured", "abstain", "recover"), results, strict=True):
                pair_counts = counts + counts
                by_condition[condition, arm].update(pair_counts)
                totals[arm].update(pair_counts)

    assert len(strata) == 6 and set(strata.values()) == {16}
    case_count = strata.total()
    print(f"cases={case_count} order_pairs={case_count // 2} worlds_per_case={len(STATUSES) ** 2}")
    print(f"corpus_sha256={sha256(payload).hexdigest()}")
    for (condition, arm), counts in by_condition.items():
        print(f"{condition} {arm}: {dict(sorted(counts.items()))}")
    for arm, counts in totals.items():
        print(f"total {arm}: {dict(sorted(counts.items()))}")


if __name__ == "__main__":
    main()
