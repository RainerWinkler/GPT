"""Measure how statement attribution changes verification of complete local evidence."""

import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from hashlib import sha256

from rw10_sorter_clarification_evidence_audit import (
    CORPUS as EVIDENCE_CORPUS,
    DIRECT_STATEMENT,
    ROLES,
    Document,
    Fixture,
    audit,
    build_fixtures,
    stated_title,
    tally,
)
from rw10_sorter_exception_binding_audit import BOTH, bind_by_text
from rw10_sorter_release_lookup_audit import STATUSES


CORPUS = EVIDENCE_CORPUS.with_name("2026-12-31-rw-10-sortierbahn-aussagezuordnung.json")
ARMS = ("structured", "structured_claim", "all_passages", "core_only", "attribution")
FRAME = re.compile(r"([^»«]+): »([^»«]+)«")
KNOWN_FRAMES = {
    "Für diese Fassung hält die Leitung fest": "asserted",
    "Als verbindliche Festlegung ist eingetragen": "asserted",
    "Im verworfenen Entwurf stand als Vermutung": "reported",
    "Das Sitzungsblatt erinnert an die damalige Vermutung": "reported",
}
# Supported and unsupported choices per family, in ARMS order.
EXPECTED_CHOICES = {
    "bare": ((64, 0), (32, 0), (32, 0), (32, 0), (32, 0)),
    "adopted": ((64, 0), (32, 0), (0, 0), (32, 0), (32, 0)),
    "reported": ((0, 0), (0, 0), (0, 0), (0, 32), (0, 0)),
    "adopted_variant": ((64, 0), (32, 0), (0, 0), (32, 0), (0, 0)),
    "reported_variant": ((0, 0), (0, 0), (0, 0), (0, 32), (0, 0)),
    "mixed_reported": ((64, 0), (32, 0), (0, 0), (0, 0), (32, 0)),
    "mixed_adopted": ((0, 0),) * len(ARMS),
    "mixed_reported_variant": ((64, 0), (32, 0), (0, 0), (0, 0), (0, 0)),
    "mixed_adopted_variant": ((0, 0),) * len(ARMS),
}
EXPECTED_PASSAGES = {
    "all_passages": Counter(correct_asserted=160, unresolved_asserted=128, unresolved_reported=128),
    "core_only": Counter(correct_asserted=288, wrong_asserted=128),
    "attribution": Counter(correct_asserted=224, correct_reported=64, unresolved_asserted=64,
                           unresolved_reported=64),
}


@dataclass(frozen=True)
class Sample:
    row: Fixture
    primary_title: str
    annotations: dict[str, tuple[str, str]]


def build_samples(corpus: dict) -> tuple[Sample, ...]:
    samples = []
    for family in corpus["families"]:
        fields = {key: value for key, value in family.items() if key not in {"core", "forms"}}
        for key in ("context", "titles", "declarations"):
            fields[key] = tuple(fields[key])
        for primary, primary_title in enumerate(fields["titles"]):
            passages, annotations = {}, {}
            for prefix, title in (("", primary_title), ("other_", fields["titles"][1 - primary])):
                core = family["core"].format(title=title)
                texts = set()
                for form, item in family["forms"].items():
                    passage_id = prefix + form
                    text = item["text"].format(core=core)
                    assert text.count(core) == 1 and text not in texts
                    texts.add(text)
                    passages[passage_id] = text
                    annotations[passage_id] = item["force"], title
            document = Document(**fields, passages=passages)
            scenarios = tuple(
                (condition, tuple(item["passages"]), ROLES[primary] if item["gold"] == "primary" else None)
                for condition, item in corpus["conditions"].items()
            )
            for row in build_fixtures(document, lambda _given: scenarios):
                active = {key: passages[key] for key in row.reply.citations}
                row = replace(row, document=replace(document, passages=active))
                samples.append(Sample(row, primary_title, {key: annotations[key] for key in active}))
    return tuple(samples)


def classify(passage: str, arm: str) -> tuple[str, str]:
    if stated_title(passage) is not None:
        return "asserted", passage
    if arm == "core_only":
        matches = tuple(DIRECT_STATEMENT.finditer(passage))
        if len(matches) == 1:
            return "asserted", matches[0][0]
    if arm == "attribution":
        frame = FRAME.fullmatch(passage)
        if frame and frame[1] in KNOWN_FRAMES and stated_title(frame[2]) is not None:
            return KNOWN_FRAMES[frame[1]], frame[2]
    return "unknown", passage


def measure(sample: Sample, arm: str) -> Counter[str]:
    row = sample.row
    if arm == "structured":
        return tally(row, row.gold_binding)
    if arm == "structured_claim":
        claimed = row.document.titles.index(row.reply.title)
        return tally(row, row.gold_binding if row.gold_binding == {claimed} else BOTH)

    counts: Counter[str] = Counter()
    passages = {}
    for key in row.reply.citations:
        force, core = classify(row.document.passages[key], arm)
        expected_force, expected_title = sample.annotations[key]
        if force == "unknown":
            counts[f"unresolved_{expected_force}"] += 1
        else:
            correct = (force, stated_title(core)) == (expected_force, expected_title)
            counts[f"{'correct' if correct else 'wrong'}_{force}"] += 1
        if force != "reported":
            passages[key] = core

    if arm != "all_passages":
        # Reuse the same key, candidate, unanimity, and downstream signal checks.
        row = replace(row, document=replace(row.document, passages=passages),
                      reply=replace(row.reply, citations=tuple(passages)))
    counts.update(audit(row, "all_passages"))
    return counts


def validate_reference(samples: tuple[Sample, ...]) -> tuple[tuple[Fixture, Fixture], ...]:
    strata = Counter((sample.row.case.scenario, sample.row.case.layout) for sample in samples)
    assert len(strata) == 18 and set(strata.values()) == {16}
    assert len(samples) == 288 and sum(len(sample.annotations) for sample in samples) == 416
    reference = defaultdict(Counter)
    groups = defaultdict(dict)
    for sample in samples:
        row = sample.row
        assert bind_by_text(row.clauses) == BOTH
        assert row.scopes(row.gold_binding) == row.case.gold_scopes
        asserted = {title for force, title in sample.annotations.values() if force == "asserted"}
        annotated = {row.document.titles[index] for index in row.gold_binding}
        assert (asserted if len(asserted) == 1 else set(row.document.titles)) == annotated
        group_key = row.case.scenario, sample.primary_title, row.reply.title, row.rival_applies, row.subject_index
        assert row.case.layout not in groups[group_key]
        groups[group_key][row.case.layout] = row
        reference[row.case.layout].update(tally(row, row.gold_binding))
    assert len(groups) == 32 and all(len(group) == 9 for group in groups.values())
    variant_pairs = []
    for group in groups.values():
        assert len({(row.reply.key, row.case.render()) for row in group.values()}) == 1
        reported, adopted = (group[f"mixed_{form}_variant"] for form in ("reported", "adopted"))
        assert reported.document.passages["bare"] == adopted.document.passages["bare"]
        assert reported.gold_binding != adopted.gold_binding
        variant_pairs.append((reported, adopted))
    for condition, actual in reference.items():
        if condition in {"bare", "adopted", "adopted_variant", "mixed_reported", "mixed_reported_variant"}:
            expected = Counter(correct_binding=32, correct_query=16, scope_abstention=16,
                               supported_choice=128, correct_abstention=384)
        else:
            expected = Counter(correct_open=32, scope_abstention=32, correct_abstention=512)
        assert actual == expected, (condition, actual, expected)
    return tuple(variant_pairs)


def main() -> None:
    payload = CORPUS.read_bytes()
    samples = build_samples(json.loads(payload))
    variant_pairs = validate_reference(samples)
    by_condition = defaultdict(Counter)
    totals = defaultdict(Counter)
    for first, second in zip(samples[::2], samples[1::2], strict=True):
        row = first.row
        assert row.case.notices == second.row.case.notices[::-1] and row.reply == second.row.reply
        assert row.document == second.row.document and first.annotations == second.annotations
        for arm in ARMS:
            counts = measure(first, arm)
            assert counts == measure(second, arm), (row.case.layout, arm, "source order")
            if len(row.reply.citations) == 2:
                reordered = replace(row, reply=replace(row.reply, citations=row.reply.citations[::-1]))
                assert counts == measure(replace(first, row=reordered), arm), (row.case.layout, arm, "citation order")
            by_condition[row.case.scenario, row.case.layout, arm].update(counts + counts)
            totals[arm].update(counts + counts)

    print(f"cases={len(samples)} order_pairs={len(samples) // 2} worlds_per_case={len(STATUSES) ** 2}")
    print(f"corpus_sha256={sha256(payload).hexdigest()}")
    for key, counts in by_condition.items():
        print(f"{' / '.join(key)}: {dict(sorted(counts.items()))}")
    for arm, counts in totals.items():
        print(f"total {arm}: {dict(sorted(counts.items()))}")
    for (family, condition, arm), counts in by_condition.items():
        actual = counts["supported_choice"], counts["unjustified_choice"]
        assert actual == EXPECTED_CHOICES[condition][ARMS.index(arm)], (family, condition, arm, actual)
    for arm, expected in EXPECTED_PASSAGES.items():
        actual = Counter({key: value for key, value in totals[arm].items()
                          if key.endswith(("_asserted", "_reported"))})
        assert actual == expected, (arm, actual, expected)
        assert totals[arm]["targeted_lookup"] == len(samples)
        assert totals[arm]["unnecessary_lookup"] == totals[arm]["missed_lookup"] == 0
    for reported, adopted in variant_pairs:
        reported_force = classify(reported.document.passages["other_reported_variant"], "attribution")[0]
        adopted_force = classify(adopted.document.passages["other_adopted_variant"], "attribution")[0]
        assert reported_force == adopted_force == "unknown"
    print(f"checks=passed family_arm_cells={len(by_condition)} unresolved_variant_pairs={len(variant_pairs)}")


if __name__ == "__main__":
    main()
