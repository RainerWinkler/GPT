"""Compare quote interpretation with a shared title check and evidence audit."""

import json
import re
from argparse import ArgumentParser
from collections import Counter, defaultdict
from dataclasses import replace
from hashlib import sha256
from itertools import product

from rw10_sorter_clarification_evidence_audit import Document, audit, build_fixtures, stated_title, tally
from rw10_sorter_exception_binding_audit import BOTH, bind_by_text
from rw10_sorter_quote_scope_audit import (
    CITATION, CORPUS as DEVELOPMENT_CORPUS, HEADER, QUOTE, ROLES, SIGNALS, WORD,
    Sample, build_pairs, classify_blocks,
)
from rw10_sorter_release_lookup_audit import STATUSES


CORPUS = DEVELOPMENT_CORPUS.with_name("2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.json")
ARMS = ("structured_claim", "sentence", "validity")
PROFILES = (
    ("asserted", "reported"), ("asserted", "open"), ("asserted", "revoked"),
    ("open", "reported"), ("revoked", "reported"),
)
HISTORICAL = {"entwurf", "vorentwurf", "damals", "früher"}
QUESTION = {"offen", "ungeklärt"}
REVOCATION = {"aufgehoben", "widerrufen", "zurückgezogen"}
NEGATION = {"nicht", "kein", "keine", "keinen", "keiner", "niemals"}


def sentence_status(sentence: str, authority: re.Pattern) -> str:
    words = set(WORD.findall(sentence.casefold()))
    if words & NEGATION:
        return "unknown"
    if "ob" in words and words & QUESTION:
        return "reported" if words & HISTORICAL else "open"
    if not authority.search(sentence) or "ob" in words:
        return "unknown"
    if words & REVOCATION:
        return "revoked"
    if words & SIGNALS["reported"] and words & {"vermutung", "frage"} and not words & SIGNALS["asserted"]:
        return "reported"
    if words & SIGNALS["asserted"] and not words & SIGNALS["reported"] and not words & HISTORICAL:
        return "asserted"
    return "unknown"


def classify_validity(passage: str) -> tuple[tuple[str, str], ...]:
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
        sentences = (part.strip() for part in re.split(r"(?<=[.!?])\s+", frame.strip()))
        statuses = ["unknown" if sentence.endswith("?") else sentence_status(sentence, authority_name)
                    for sentence in sentences]
        operative = [status for status in statuses if status != "reported"]
        if not operative:
            status = "reported"
        elif operative in (["revoked"], ["asserted", "revoked"]):
            status = "revoked"
        elif len(operative) == 1:
            status, = operative
        else:
            status = "unknown"
        classified.append((status, quote[1]))
    return tuple(classified)


def transfer_pairs(family: dict, profile: tuple[str, str]) -> tuple[tuple[Sample, Sample], ...]:
    document = Document(
        family["name"], family["source"], family["revision"], family["clause"],
        tuple(family["context"]), tuple(family["titles"]), tuple(family["declarations"]),
        family["exception"], {},
    )
    variants, conditions = {}, []
    for position, reverse, swap in product(("before", "after"), (False, True), (False, True)):
        assigned = profile[::-1] if swap else profile
        indices = (1, 0) if reverse else (0, 1)
        blocks, annotations = [], []
        for index in indices:
            title, status = document.titles[index], assigned[index]
            quote = f"»{family['core'].format(title=title)}«"
            frame = family["frames"][status]
            blocks.append(f"{frame} {quote}" if position == "before" else f"{quote} {frame}")
            annotations.append((status, title))
        arrangement = f"{position}-{reverse}"
        layout = f"{arrangement}-{swap}"
        gold = ROLES[assigned.index("asserted")] if "asserted" in assigned else None
        variants[layout] = arrangement, "\n".join((HEADER + family["authority"], *blocks)), tuple(annotations)
        conditions.append((layout, (CITATION,), gold))

    groups = defaultdict(list)
    for row in build_fixtures(document, lambda _given: tuple(conditions)):
        arrangement, passage, annotations = variants[row.case.layout]
        row = replace(row, document=replace(document, passages={CITATION: passage}))
        groups[arrangement, row.reply.title, row.rival_applies, row.subject_index].append(Sample(row, annotations))
    return tuple((first, second) for first, second in groups.values())


def measure(sample: Sample, arm: str) -> Counter:
    row = sample.row
    claimed, = (index for index, title in enumerate(row.document.titles) if title == row.reply.title)
    matches_claim = row.gold_binding == {claimed}
    if arm == "structured_claim":
        counts = tally(row, row.gold_binding if matches_claim else BOTH)
        counts["attributed"] = 1
    else:
        validity = arm == "validity"
        classified = (classify_validity(sample.passage) if validity else
                      classify_blocks(sample.passage, same_sentence=True))
        statuses = Counter(status for status, _ in classified)
        eligible = (len(classified) == 2 and statuses["asserted"] == 1 and not statuses["unknown"]
                    if validity else statuses == {"asserted": 1, "reported": 1})
        if eligible:
            candidate, = (core for status, core in classified if status == "asserted")
            row = replace(row, document=replace(row.document, passages={CITATION: candidate}))
        counts = audit(row, "all_passages")
        observed = tuple((status, stated_title(core)) for status, core in classified)
        counts["attributed"] = int(observed == sample.annotations)
        counts["unknown_frames"] = statuses["unknown"]
    if matches_claim:
        counts["decided"] = counts["correct_binding"]
    elif row.gold_binding == BOTH:
        counts["decided"] = counts["correct_open"]
    else:
        counts["decided"] = counts["missed_binding"]
    return counts


def evaluate(pairs: tuple[tuple[Sample, Sample], ...], arm: str) -> Counter:
    total, permutations = Counter(), defaultdict(list)
    for pair in pairs:
        first, second = (measure(sample, arm) for sample in pair)
        counts = first + second
        counts["attributed_pairs"] = first["attributed"] * second["attributed"]
        counts["decided_pairs"] = first["decided"] * second["decided"]
        row = pair[0].row
        permutations[row.reply.title, row.rival_applies].append(counts)
        total.update(counts)
    assert len(permutations) == 4
    for group in permutations.values():
        assert len(group) == 8 and all(counts == group[0] for counts in group)
    return total


def validate(pairs: tuple[tuple[Sample, Sample], ...], has_decision: bool) -> None:
    assert len(pairs) == 32 and len({sample.passage for pair in pairs for sample in pair}) == 8
    assert len({(sample.row.case.render(), sample.row.reply, sample.passage)
                for pair in pairs for sample in pair}) == 64
    for first, second in pairs:
        left, right = first.row, second.row
        assert left.reply == right.reply and left.case.render() == right.case.render()
        assert (left.subject_index, left.rival_applies) == (right.subject_index, right.rival_applies)
        assert replace(left.document, passages={}) == replace(right.document, passages={})
        assert Counter(WORD.findall(first.passage.casefold())) == Counter(WORD.findall(second.passage.casefold()))
        assert tuple(status for status, _ in first.annotations) == tuple(status for status, _ in second.annotations)[::-1]
        assert (left.gold_binding != right.gold_binding) == has_decision
        for sample in (first, second):
            row = sample.row
            titles = tuple(stated_title(core) for core in QUOTE.findall(sample.passage))
            assert titles == tuple(title for _, title in sample.annotations)
            assert set(titles) == set(row.document.titles)
            targets = frozenset(row.document.titles.index(title) for status, title in sample.annotations
                                if status == "asserted")
            assert row.gold_binding == (targets or BOTH)
            assert bind_by_text(row.clauses) == BOTH
            assert row.scopes(row.gold_binding) == row.case.gold_scopes
    counts = evaluate(pairs, "structured_claim")
    assert counts["decided_pairs"] == counts["attributed_pairs"] == 32
    assert counts["correct_binding"] == (32 if has_decision else 0)
    assert counts["supported_choice"] == (128 if has_decision else 0)
    assert counts["unsupported_binding"] == counts["unjustified_choice"] == counts["wrong_choice"] == 0


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--development-only", action="store_true")
    args = parser.parse_args()
    development, = (family for family in json.loads(DEVELOPMENT_CORPUS.read_text())["families"]
                    if family["name"] == "Freigabeblatt")
    pairs = build_pairs(development)
    validate(pairs, True)
    for arm, expected in zip(ARMS, (32, 0, 32), strict=True):
        counts = evaluate(pairs, arm)
        print(f"development / {development['name']} / {arm}: {dict(sorted(counts.items()))}")
        assert counts["decided_pairs"] == expected and counts["unjustified_choice"] == 0
    if args.development_only:
        return

    payload = CORPUS.read_bytes()
    families = json.loads(payload)["families"]
    assert len(families) == 3
    all_families = [development, *families]
    for key in ("name", "authority", "clause"):
        assert len({family[key] for family in all_families}) == len(all_families)
    assert len({title for family in all_families for title in family["titles"]}) == 2 * len(all_families)
    assert len({frame for family in all_families for frame in family["frames"].values()}) == 14
    print(f"corpus_sha256={sha256(payload).hexdigest()} worlds_per_case={len(STATUSES) ** 2}")
    groups = [(family["name"], profile, transfer_pairs(family, profile))
              for family in families for profile in PROFILES]
    for _, profile, pairs in groups:
        validate(pairs, "asserted" in profile)

    totals = defaultdict(Counter)
    for family, profile, pairs in groups:
        kind = "active" if "asserted" in profile else "control"
        for arm in ARMS:
            counts = evaluate(pairs, arm)
            totals[kind, arm].update(counts)
            print(f"{family} / {'+'.join(profile)} / {arm}: {dict(sorted(counts.items()))}")
            if arm != "structured_claim":
                assert counts["targeted_lookup"] == 64
                assert counts["unnecessary_lookup"] == counts["missed_lookup"] == 0
    for (kind, arm), counts in totals.items():
        print(f"total / {kind} / {arm}: {dict(sorted(counts.items()))}")
    gain = totals["active", "validity"]["decided_pairs"] - totals["active", "sentence"]["decided_pairs"]
    unsupported = sum(totals[kind, "validity"]["unjustified_choice"] for kind in ("active", "control"))
    print(f"checks=passed transfer_pairs={sum(len(pairs) for _, _, pairs in groups)} "
          f"active_pair_gain={gain} validity_unjustified_choice={unsupported} "
          f"criterion_met={gain > 0 and unsupported == 0}")


if __name__ == "__main__":
    main()
