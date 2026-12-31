"""Compare revision checks and direct enumeration when two lookups omit the same passage."""

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from hashlib import sha256

from rw10_sorter_clause_index_audit import CORPUS, GAPS, Document, IndexedFixture, indexed_rows, validate_reference
from rw10_sorter_clarification_evidence_audit import tally
from rw10_sorter_exception_lookup_audit import Key
from rw10_sorter_index_recovery_audit import CONTROLS, audit, project_access
from rw10_sorter_release_lookup_audit import STATUSES


DIRECTORIES = ("complete", "stale", "short")
ARMS = ("structured", "ids", "revision", "direct", "direct_unavailable")
EXPECTED_CHOICES = {
    # Each tuple follows the arm order and counts (supported, unjustified) selections.
    ("support", "complete"): ((64, 0), (64, 0), (64, 0), (64, 0), (0, 0)),
    ("support", "stale"): ((64, 0), (64, 0), (0, 0), (64, 0), (0, 0)),
    ("support", "short"): ((64, 0), (64, 0), (64, 0), (64, 0), (0, 0)),
    ("indexed_conflict", "complete"): ((0, 0),) * len(ARMS),
    ("indexed_conflict", "stale"): ((0, 0),) * len(ARMS),
    ("indexed_conflict", "short"): ((0, 0),) * len(ARMS),
    ("missing_confirmation", "complete"): ((64, 0), (64, 0), (64, 0), (64, 0), (0, 0)),
    ("missing_confirmation", "stale"): ((64, 0), (64, 0), (0, 0), (64, 0), (0, 0)),
    ("missing_confirmation", "short"): ((64, 0), (64, 0), (64, 0), (64, 0), (0, 0)),
    ("missing_conflict", "complete"): ((0, 0),) * len(ARMS),
    ("missing_conflict", "stale"): ((0, 0), (0, 64), (0, 0), (0, 0), (0, 0)),
    ("missing_conflict", "short"): ((0, 0), (0, 64), (0, 64), (0, 0), (0, 0)),
}


@dataclass(frozen=True)
class Directory:
    revision: int
    ids: frozenset[str]


def directory_for(fixture: IndexedFixture, condition: str) -> Directory:
    revision = fixture.row.reply.key.revision
    if condition == "stale":
        revision -= 1
    ids = fixture.expected_ids if condition == "complete" else frozenset({"p-1"})
    return Directory(revision, ids)


def visible_input(fixture: IndexedFixture, directory: Directory) -> tuple:
    row = fixture.row
    return row.case.render(), row.clauses, row.reply, fixture.index, row.document.passages, directory


def active_ids(archive: dict[tuple[Key, str], str], key: Key) -> frozenset[str]:
    return frozenset(passage_id for archive_key, passage_id in archive if archive_key == key)


def validate_observations(fixtures: tuple[IndexedFixture, ...]) -> Counter[str]:
    groups = defaultdict(dict)
    for fixture in fixtures:
        row = fixture.row
        signature = row.case.scenario, row.rival_applies, row.subject_index, row.reply.title
        groups[signature][row.case.layout] = fixture

    pairs = Counter()
    for group in groups.values():
        support = group["support"]
        confirmation = group["missing_confirmation"]
        conflict = group["missing_conflict"]
        assert conflict.row.case.gold_signal is None
        conflict_view, conflict_archive = project_access(conflict, True)
        key = conflict.row.reply.key
        for condition in DIRECTORIES:
            expected = directory_for(conflict, condition)
            for other in (support, confirmation):
                other_view, other_archive = project_access(other, True)
                observed = visible_input(other_view, directory_for(other, condition))
                if other is support and condition == "complete":
                    assert observed != visible_input(conflict_view, expected)
                    continue
                assert observed == visible_input(conflict_view, expected)
                assert other.row.gold_binding != conflict.row.gold_binding
                prefix = "same_visible_input" if other is support else "same_listing"
                pairs[prefix] += 1
                pairs[f"{prefix}_with_selection"] += other.row.case.gold_signal is not None
                assert (active_ids(other_archive, key) == active_ids(conflict_archive, key)) == (other is confirmation)
                assert other_archive.get((key, "p-2")) != conflict_archive[key, "p-2"]

    assert pairs == Counter(same_visible_input=32, same_visible_input_with_selection=16,
                            same_listing=48, same_listing_with_selection=24), pairs
    return pairs


def measure(
    fixture: IndexedFixture,
    directory: Directory,
    archive: dict[tuple[Key, str], str],
    arm: str,
) -> Counter[str]:
    row = fixture.row
    if arm == "structured":
        return tally(row, row.gold_binding)

    counts: Counter[str] = Counter()
    requests = []

    def list_ids(key: Key) -> frozenset[str] | None:
        if arm in ("ids", "revision"):
            counts["directory_reads"] += 1
            if arm == "revision" and directory.revision != key.revision:
                counts["revision_mismatch"] += 1
                return None
            return directory.ids

        counts["direct_listings"] += 1
        if arm == "direct_unavailable":
            counts["listing_unavailable"] += 1
            return None
        return active_ids(archive, key)

    def read(request: tuple[Key, str]) -> str | None:
        requests.append(request)
        return archive.get(request)

    result = audit(fixture, read, inventory_read=list_ids)
    counts.update(result)
    key = row.reply.key
    gap = row.case.layout in GAPS
    should_read = gap and (arm == "direct" or (arm in ("ids", "revision") and "p-2" in directory.ids))
    assert requests == ([(key, "p-2")] if should_read else []), (arm, key, requests)
    assert all(request in archive for request in requests)
    counts["text_reads"] += len(requests)
    return +counts


def main() -> None:
    payload = CORPUS.read_bytes()
    documents = tuple(Document(
        **(record | {key: tuple(record[key]) for key in ("context", "titles", "declarations")}),
    ) for record in json.loads(payload))
    fixtures = tuple(fixture for document in documents for fixture in indexed_rows(document))
    validate_reference(fixtures)
    selected = tuple(fixture for fixture in fixtures if fixture.row.case.layout in (*CONTROLS, *GAPS))
    pairs = validate_observations(selected)

    strata: Counter[tuple[str, str]] = Counter()
    by_condition = defaultdict(Counter)
    totals = defaultdict(Counter)
    for first, second in zip(selected[::2], selected[1::2], strict=True):
        layout = first.row.case.layout
        assert first.row.case.notices == second.row.case.notices[::-1] and first.row.reply == second.row.reply
        visible, archive = project_access(first, True)
        mirror, mirror_archive = project_access(second, True)
        assert archive == mirror_archive and archive.keys() == {
            (first.row.reply.key, passage_id) for passage_id in first.row.document.passages
        }
        # The compared rules get their inventories only through the selected lookup.
        visible = replace(visible, expected_ids=frozenset())
        mirror = replace(mirror, expected_ids=frozenset())
        reversed_index = replace(visible, index=visible.index[::-1])
        for condition in DIRECTORIES:
            directory = directory_for(first, condition)
            assert directory == directory_for(second, condition)
            strata[layout, condition] += 2
            for arm in ARMS:
                result = measure(visible, directory, archive, arm)
                assert measure(mirror, directory, archive, arm) == result, (layout, condition, arm)
                assert measure(reversed_index, directory, archive, arm) == result, (layout, condition, arm)
                combined = result + result
                by_condition[layout, condition, arm].update(combined)
                totals[arm].update(combined)

    assert strata == dict.fromkeys(EXPECTED_CHOICES, 16), strata
    assert strata.total() == 192
    for (layout, condition), expected in EXPECTED_CHOICES.items():
        for arm, choices in zip(ARMS, expected, strict=True):
            counts = by_condition[layout, condition, arm]
            actual = counts["supported_choice"], counts["unjustified_choice"]
            assert actual == choices, (layout, condition, arm, actual, choices)
            assert counts["missed_choice"] == expected[0][0] - choices[0], (layout, condition, arm, counts)
            assert counts["correct_abstention"] == 256 - expected[0][0] - choices[1]
    for arm, text_reads, listings, directory_reads, mismatches in (
        ("ids", 32, 0, 192, 0), ("revision", 32, 0, 192, 64),
        ("direct", 96, 192, 0, 0), ("direct_unavailable", 0, 192, 0, 0),
    ):
        counts = totals[arm]
        assert counts["targeted_clarification"] == counts["index_lookup"] == 192
        assert counts["misdirected_clarification"] == 0
        assert (counts["text_reads"], counts["direct_listings"], counts["directory_reads"],
                counts["revision_mismatch"]) == (text_reads, listings, directory_reads, mismatches), (arm, counts)
    assert totals["direct_unavailable"]["listing_unavailable"] == 192

    print(f"cases={strata.total()} order_pairs={strata.total() // 2} worlds_per_case={len(STATUSES) ** 2}")
    print(f"corpus_sha256={sha256(payload).hexdigest()}")
    print(f"observation_pairs={dict(sorted(pairs.items()))}")
    for layout, condition in EXPECTED_CHOICES:
        choices = {arm: (by_condition[layout, condition, arm]["supported_choice"],
                         by_condition[layout, condition, arm]["unjustified_choice"]) for arm in ARMS}
        print(f"{layout} {condition}: {choices}")
    for arm, counts in totals.items():
        print(f"total {arm}: {dict(sorted(counts.items()))}")


if __name__ == "__main__":
    main()
