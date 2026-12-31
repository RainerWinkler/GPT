"""Compare quote attribution rules on paired local documents with identical vocabulary."""

import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from hashlib import sha256
from itertools import product

from rw10_sorter_clarification_evidence_audit import (
    CORPUS as EVIDENCE_CORPUS,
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
from rw10_sorter_statement_attribution_audit import classify


CORPUS = EVIDENCE_CORPUS.with_name("2026-12-31-rw-10-sortierbahn-zitatrahmen.json")
ARMS = ("structured", "structured_claim", "prefix", "block", "sentence")
REFERENCE_ARMS = ARMS[:2]
CITATION = "current"
HEADER = "Ausfertigende Stelle: "
QUOTE = re.compile(r"»([^»«]+)«")
WORD = re.compile(r"\b[^\W\d_]+\b")
SIGNALS = {"asserted": {"übernimmt", "übernehmen"}, "reported": {"vermerkt", "vermerken"}}
EXPECTED_PAIRS = {
    "Rüstbuch": (32, 32, 0, 32, 32),
    "Schichtmappe": (32, 32, 0, 0, 32),
    "Prüfjournal": (32, 32, 0, 0, 32),
    "Freigabeblatt": (32, 32, 0, 0, 0),
}


@dataclass(frozen=True)
class Sample:
    row: Fixture
    annotations: tuple[tuple[str, str], ...]

    @property
    def passage(self) -> str:
        return self.row.document.passages[CITATION]


def build_pairs(family: dict) -> tuple[tuple[Sample, Sample], ...]:
    document = Document(
        family["name"], family["source"], family["revision"], family["clause"],
        tuple(family["context"]), tuple(family["titles"]), tuple(family["declarations"]),
        family["exception"], {},
    )
    variants, conditions = {}, []
    for position, order, adopted in product(("before", "after"), ("forward", "reversed"), range(2)):
        blocks, annotations = [], []
        indices = (0, 1) if order == "forward" else (1, 0)
        for index in indices:
            title = document.titles[index]
            force, frame_key = ("asserted", "committed") if index == adopted else ("reported", "recounted")
            quote = f"»{family['core'].format(title=title)}«"
            frame = family["frames"][frame_key]
            blocks.append(f"{frame} {quote}" if position == "before" else f"{quote} {frame}")
            annotations.append((force, title))
        arrangement = f"{position}-{order}"
        layout = f"{arrangement}:{ROLES[adopted]}"
        variants[layout] = arrangement, "\n".join((HEADER + family["authority"], *blocks)), tuple(annotations)
        conditions.append((layout, (CITATION,), ROLES[adopted]))

    groups = defaultdict(list)
    scenarios = tuple(conditions)
    for row in build_fixtures(document, lambda _given: scenarios):
        arrangement, passage, annotations = variants[row.case.layout]
        active = replace(document, passages={CITATION: passage})
        key = arrangement, row.reply.title, row.rival_applies, row.subject_index
        groups[key].append(Sample(replace(row, document=active), annotations))
    assert all(len(group) == 2 for group in groups.values())
    return tuple((first, second) for first, second in groups.values())


def classify_blocks(passage: str, *, same_sentence: bool) -> tuple[tuple[str, str], ...]:
    header, *blocks = passage.splitlines()
    authority = header.removeprefix(HEADER)
    if authority == header or not authority.strip() or len(blocks) != 2:
        return ()
    authority_name = re.compile(rf"\b{re.escape(authority)}\b", re.IGNORECASE)
    classified = []
    for block in blocks:
        quotes = tuple(QUOTE.finditer(block))
        if len(quotes) != 1 or stated_title(quotes[0][1]) is None:
            return ()
        quote, = quotes
        frame = block[:quote.start()] + block[quote.end():]
        units = frame.split(".") if same_sentence else (frame,)
        words = {word for unit in units if not same_sentence or authority_name.search(unit)
                 for word in WORD.findall(unit.casefold())}
        forces = [force for force, signals in SIGNALS.items() if words & signals]
        force = forces[0] if len(forces) == 1 else "unknown"
        classified.append((force, quote[1]))
    return tuple(classified)


def measure(sample: Sample, arm: str) -> Counter:
    row = sample.row
    claimed, = (index for index, title in enumerate(row.document.titles) if title == row.reply.title)
    matches_claim = row.gold_binding == {claimed}
    if arm in REFERENCE_ARMS:
        binding = row.gold_binding if arm == "structured" or matches_claim else BOTH
        counts = tally(row, binding)
        counts["correct_attribution"] = 1
    else:
        passages = row.document.passages
        if arm == "prefix":
            force, core = classify(sample.passage, "attribution")
            classified = ((force, core),)
            passages = {} if force == "reported" else {CITATION: core}
        else:
            classified = classify_blocks(sample.passage, same_sentence=arm == "sentence")
            if Counter(force for force, _core in classified) == {"asserted": 1, "reported": 1}:
                candidate, = (core for force, core in classified if force == "asserted")
                passages = {CITATION: candidate}
        # A complete shared passage remains available even when its interpretation fails.
        row = replace(row, document=replace(row.document, passages=passages),
                      reply=replace(row.reply, citations=tuple(passages)))
        counts = audit(row, "all_passages")
        observed = tuple((force, stated_title(core)) for force, core in classified)
        counts["correct_attribution"] = int(observed == sample.annotations)
    expected = "correct_binding" if arm == "structured" or matches_claim else "missed_binding"
    counts["correct_decision"] = counts[expected]
    return counts


def measure_pair(pair: tuple[Sample, Sample], arm: str) -> Counter:
    first, second = (measure(sample, arm) for sample in pair)
    counts = first + second
    counts["attributed_pairs"] = first["correct_attribution"] * second["correct_attribution"]
    counts["decided_pairs"] = first["correct_decision"] * second["correct_decision"]
    return counts


def validate(pairs: tuple[tuple[Sample, Sample], ...]) -> None:
    assert len(pairs) == 32 and len({sample.passage for pair in pairs for sample in pair}) == 8
    for first, second in pairs:
        left, right = first.row, second.row
        assert left.reply == right.reply and left.case.render() == right.case.render()
        assert (left.subject_index, left.rival_applies) == (right.subject_index, right.rival_applies)
        assert replace(left.document, passages={}) == replace(right.document, passages={})
        assert left.gold_binding != right.gold_binding
        assert Counter(WORD.findall(first.passage.casefold())) == Counter(WORD.findall(second.passage.casefold()))
        for sample in (first, second):
            row = sample.row
            titles = tuple(stated_title(core) for core in QUOTE.findall(sample.passage))
            assert titles == tuple(title for _, title in sample.annotations)
            assert set(titles) == set(row.document.titles)
            assert {title for force, title in sample.annotations if force == "asserted"} == {
                row.document.titles[index] for index in row.gold_binding
            }
            assert bind_by_text(row.clauses) == BOTH
            assert row.scopes(row.gold_binding) == row.case.gold_scopes
    for arm, expected in zip(REFERENCE_ARMS, ((64, 256), (32, 128)), strict=True):
        total = sum((measure_pair(pair, arm) for pair in pairs), Counter())
        assert (total["correct_binding"], total["supported_choice"]) == expected, (arm, total)
        assert total["attributed_pairs"] == total["decided_pairs"] == 32 and total["unjustified_choice"] == 0


def main() -> None:
    payload = CORPUS.read_bytes()
    families = json.loads(payload)["families"]
    assert Counter(family["split"] for family in families) == {"development": 2, "transfer": 2}
    assert {family["name"] for family in families} == EXPECTED_PAIRS.keys()
    print(f"corpus_sha256={sha256(payload).hexdigest()} worlds_per_case={len(STATUSES) ** 2}")
    cases = [(family, build_pairs(family)) for family in families]
    for _, pairs in cases:
        validate(pairs)
    for family, pairs in cases:
        name, split = family["name"], family["split"]
        for arm, expected in zip(ARMS, EXPECTED_PAIRS[name], strict=True):
            permutations = defaultdict(list)
            total = Counter()
            for pair in pairs:
                row = pair[0].row
                counts = measure_pair(pair, arm)
                permutations[row.reply.title, row.rival_applies].append(counts)
                total.update(counts)
            print(f"{split} / {name} / {arm}: {dict(sorted(total.items()))}")
            assert len(permutations) == 4
            for group in permutations.values():
                assert len(group) == 8 and all(counts == group[0] for counts in group)
            supported = (8 if arm == "structured" else 4) * expected
            assert (total["attributed_pairs"], total["decided_pairs"], total["supported_choice"]) == (
                expected, expected, supported,
            ), (name, arm, total)
            assert total["unjustified_choice"] == total["wrong_choice"] == total["unsupported_binding"] == 0
            if arm not in REFERENCE_ARMS:
                assert total["targeted_lookup"] == 64
                assert total["unnecessary_lookup"] == total["missed_lookup"] == 0
    print(f"checks=passed families={len(cases)} pairs={sum(len(pairs) for _, pairs in cases)}")


if __name__ == "__main__":
    main()
