"""Measure transfer of the frozen directory-note reader to local documents."""

import json
from collections import Counter
from functools import partial
from hashlib import sha256
from pathlib import Path

from rw10_sorter_directory_note_attribution import named_clause
from rw10_sorter_directory_note_conflict import annotated_reading
from rw10_sorter_directory_note_revision import register_view
from rw10_sorter_directory_note_target import register_target, target_reading
from rw10_sorter_source_directory_audit import words


CORPUS = Path(__file__).with_name("reports") / "2027-01-01-rw-10-dokumenttransfer.json"
# Passage indices and register destinations for the active and archived revisions.
PROFILES = {
    "active_other": ((0, 1), "other", None),
    "archive_only": ((0, 1), None, "other"),
    "active_same": ((0, 1), "requested", "other"),
    "active_other_archive_same": ((0, 1), "other", "requested"),
    "reported": ((0, 2), "requested", "other"),
    "confirmation": ((0,), "requested", "other"),
    "denial_only": ((1,), "other", None),
}
EXPECTED_ALIAS_ROLES = {
    "active_other": "other",
    "archive_only": "unknown",
    "active_same": "denied",
    "active_other_archive_same": "other",
    "reported": None,
    "confirmation": None,
    "denial_only": "other",
}


def text_arm(aside, passages, catalog):
    accesses, roles = Counter(), Counter()
    resolve_target = partial(register_target, catalog, accesses)
    accepted = target_reading(aside, passages, resolve_target=resolve_target, roles=roles)
    claims = tuple(named_clause(passage, track_carrier=True) for passage in passages)
    return accepted, claims, accesses, roles


def structured_arm(aside, claims, catalog):
    accesses, roles = Counter(), Counter()
    relevant = []
    for role, mention in claims:
        if role == "denied":
            role = register_target(catalog, accesses, aside[1:], mention)
            roles[role] += 1
        if role != "other":
            relevant.append(role)
    return annotated_reading(aside, relevant), claims, accesses, roles


def evaluate(document, totals):
    source, revision = document["source"], document["revision"]
    requested, alias, other = (words(document[key]) for key in ("requested", "alias", "other"))
    aside = ("laut", *requested)
    assert len({requested, alias, other}) == 3
    passage_ids = tuple(document["passages"])
    assert passage_ids == tuple(document["annotations"]) and len(passage_ids) == 3
    confirmation, denial, reported = (document["passages"][key] for key in passage_ids)
    assert document["requested"] in confirmation and document["alias"] in denial
    assert reported.endswith(": " + denial)
    annotations = document["annotations"]
    assert tuple(entry["role"] for entry in annotations.values()) == ("name", "denied", "reported")
    assert all(entry["carrier"] for entry in annotations.values())
    assert document["expected_selection"].keys() == PROFILES.keys()
    targets = {"requested": requested, "other": other}

    for profile, (indices, active, archived) in PROFILES.items():
        ids = tuple(passage_ids[index] for index in indices)
        passages = tuple(document["passages"][key] for key in ids)
        claims = tuple((annotations[key]["role"], words(annotations[key]["target"])) for key in ids)
        assert all(mention == (requested if role == "name" else alias) for role, mention in claims)
        rows = tuple((source, entry_revision, alias, targets[destination])
                     for entry_revision, destination in ((revision, active), (revision - 1, archived))
                     if destination is not None)
        catalog = register_view(rows, source, revision)
        assert catalog == register_view(rows[::-1], source, revision)
        expected = document["expected_selection"][profile]
        alias_role = EXPECTED_ALIAS_ROLES[profile]
        expected_roles = {} if alias_role is None else {alias_role: 1}
        expected_access = {} if alias_role is None else {"miss" if alias_role == "unknown" else "hit": 1}

        for arm, reader, evidence in (("frozen", text_arm, passages), ("structured", structured_arm, claims)):
            accepted, observed, accesses, roles = reader(aside, evidence, catalog)
            reversed_acceptance, reversed_claims, reversed_accesses, reversed_roles = reader(
                aside, evidence[::-1], register_view(rows[::-1], source, revision)
            )
            assert (accepted, observed, accesses, roles) == (
                reversed_acceptance, reversed_claims[::-1], reversed_accesses, reversed_roles
            )
            assert not accepted or passage_ids[0] in ids
            selected = passage_ids[0] if accepted else None
            if arm == "structured":
                assert selected == expected and roles == expected_roles and accesses == expected_access
            counts = totals[arm]
            counts["correct_selection"] += selected is not None and selected == expected
            counts["correct_abstention"] += selected is None and expected is None
            counts["unsupported_selection"] += selected is not None and selected != expected
            counts["omitted_selection"] += selected is None and expected is not None
            counts["correct_claims"] += observed == claims
            counts["correct_alias_roles"] += roles == expected_roles
            counts["register_hit"] += accesses["hit"]
            counts["register_miss"] += accesses["miss"]
            print(f"{document['id']} / {profile} / {arm}: "
                  f"selection={selected}/{expected} claims={observed!r}/{claims!r} "
                  f"alias_roles={dict(roles)}/{expected_roles} queries={dict(accesses)}")


def main():
    payload = CORPUS.read_bytes()
    print(f"sha256 / {CORPUS.name}: {sha256(payload).hexdigest()}")
    documents = json.loads(payload)["documents"]
    assert len({document["source"] for document in documents}) == len(documents) == 2
    totals = {arm: Counter() for arm in ("frozen", "structured")}
    for document in documents:
        evaluate(document, totals)
    for arm, counts in totals.items():
        print(f"total / {arm}: {dict(sorted(counts.items()))}")
    reference = totals["structured"]
    assert (reference["correct_selection"], reference["correct_abstention"]) == (8, 6)
    print(f"transfer_criterion_met={totals['frozen'] == reference}")


if __name__ == "__main__":
    main()
