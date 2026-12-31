"""Compare a clarification key check with verification of cited local passages."""

import json
import re
from collections import Counter, defaultdict
from collections.abc import Callable
from dataclasses import dataclass, replace
from hashlib import sha256
from itertools import product
from pathlib import Path

from rw10_sorter_exception_binding_audit import Clauses, bind_by_text, evaluate
from rw10_sorter_exception_lookup_audit import Key, Reply
from rw10_sorter_release_lookup_audit import STATUSES
from rw10_sorter_source_revision_audit import score
from rw10_sorter_source_scope_audit import SOURCE_IDS, TARGETS_BY_SOURCE, Scope
from rw10_sorter_source_scope_text_audit import Case, Notice
from rw10_sorter_source_scope_text_rules import Applicability


CORPUS = Path(__file__).with_name("reports") / "2026-12-31-rw-10-sortierbahn-klarstellungsbelege.json"
DIRECT_STATEMENT = re.compile(
    r"(?:Die Ausnahme gilt nur für „([^“]+)“|Unter den Vorbehalt fällt allein „([^“]+)“)\."
)
ARMS = ("structured", "no_lookup", "key_only", "all_passages", "recognized_only")
ROLES = ("sort", "check")

# Independent applicability and source-role annotations, in subject/rival order.
GOLD: dict[tuple[str | None, bool], tuple[Applicability, Applicability, int | None]] = {
    ("sort", False): ("excluded", "excluded", None),
    ("sort", True): ("excluded", "applies", 1),
    ("check", False): ("applies", "excluded", 0),
    ("check", True): ("applies", "applies", None),
    (None, False): ("unknown", "excluded", None),
    (None, True): ("unknown", "applies", None),
}


@dataclass(frozen=True)
class Document:
    name: str
    source: str
    revision: int
    clause: str
    context: Scope
    titles: tuple[str, str]
    declarations: tuple[str, str]
    exception: str
    passages: dict[str, str]


@dataclass(frozen=True)
class CitedReply(Reply):
    citations: tuple[str, ...]


@dataclass(frozen=True)
class Fixture:
    document: Document
    clauses: Clauses
    case: Case
    subject_index: int
    rival_applies: bool
    gold_binding: frozenset[int]
    reply: CitedReply

    def scopes(self, binding: frozenset[int]) -> tuple[Applicability, Applicability]:
        subject = evaluate(self.clauses, self.case.context, binding)
        rival = "applies" if self.rival_applies else "excluded"
        return (subject, rival) if self.subject_index == 0 else (rival, subject)


EvidenceCondition = tuple[str, tuple[str, ...], str | None]


def cited_conditions(given: str) -> tuple[EvidenceCondition, ...]:
    other = ROLES[1 - ROLES.index(given)]
    direct, contrary = f"direct_{given}", f"direct_{other}"
    # The last column annotates what the passages establish, independently of the parser.
    return (
        ("direct", (direct,), given),
        ("repeat", ("repeat",), None),
        ("incidental", (f"incidental_{given}",), None),
        ("conflict", (direct, contrary), None),
        ("paraphrase", (f"paraphrase_{given}",), given),
        ("mixed_conflict", (direct, f"paraphrase_{other}"), None),
        ("opposite", (contrary,), other),
    )


def build_fixtures(
    document: Document,
    conditions_for: Callable[[str], tuple[EvidenceCondition, ...]] = cited_conditions,
) -> tuple[Fixture, ...]:
    rival_id, = (source for source in SOURCE_IDS if source != document.source)
    subject = Notice(document.source, " ".join((*document.declarations, document.exception)),
                     "Ablagezeichen", TARGETS_BY_SOURCE[document.source, False])
    clauses = Clauses(document.declarations, 0, document.context, document.exception, document.context)
    key = Key(document.source, document.revision, document.context, document.clause)
    rows = []
    for given, rival_applies in product(ROLES, (False, True)):
        rival_text = "Die Konkurrenz gilt hier." if rival_applies else "Die Konkurrenz gilt nur am Probepult."
        rival = Notice(rival_id, rival_text, "Fachzeichen", TARGETS_BY_SOURCE[rival_id, False])
        notices = subject, rival
        for condition, citations, gold in conditions_for(given):
            first, second, gold_index = GOLD[gold, rival_applies]
            gold_source = gold_signal = None
            gold_choices = dict.fromkeys(STATUSES)
            if gold_index is not None:
                notice = notices[gold_index]
                gold_source, gold_signal = notice.source_id, notice.signal
                gold_choices["occurred"], gold_choices["excluded"] = TARGETS_BY_SOURCE[gold_source, False]
            case = Case(document.name, condition, document.context, notices, (first, second),
                        gold_source, gold_signal, gold_choices)
            gold_binding = frozenset((0, 1)) if gold is None else frozenset((ROLES.index(gold),))
            reply = CitedReply(key, document.titles[ROLES.index(given)], citations)
            row = Fixture(document, clauses, case, 0, rival_applies, gold_binding, reply)
            mirror = replace(case, notices=(rival, subject), gold_scopes=(second, first))
            rows.extend((row, replace(row, case=mirror, subject_index=1)))
    return tuple(rows)


def stated_title(passage: str) -> str | None:
    match = DIRECT_STATEMENT.fullmatch(passage)
    return (match[1] or match[2]) if match else None


def clarify(
    row: Fixture,
    candidates: frozenset[int],
    read: Callable[[Key], CitedReply | None],
    arm: str,
) -> frozenset[int]:
    if row.scopes(candidates).count("unknown") != 1:
        return candidates
    document, case = row.document, row.case
    key = Key(case.notices[row.subject_index].source_id, document.revision, case.context, document.clause)
    reply = read(key)
    if reply is None or reply.key != key:
        return candidates
    matched = frozenset(index for index in candidates if document.titles[index] == reply.title)
    if len(matched) != 1:
        return candidates
    if arm == "key_only":
        return matched

    stated = tuple(stated_title(document.passages.get(citation, "")) for citation in reply.citations)
    considered = tuple(title for title in stated if title is not None) if arm == "recognized_only" else stated
    return matched if considered and set(considered) == {reply.title} else candidates


def tally(row: Fixture, binding: frozenset[int]) -> Counter[str]:
    counts = score(row.case, row.scopes(binding))
    if len(binding) == 1:
        counts["correct_binding" if binding == row.gold_binding else "unsupported_binding"] += 1
    else:
        counts["correct_open" if binding == row.gold_binding else "missed_binding"] += 1
    return counts


def validate_reference(rows: tuple[Fixture, ...]) -> None:
    assert len(rows) == 112
    strata = Counter((row.case.scenario, row.case.layout) for row in rows)
    assert len(strata) == 14 and set(strata.values()) == {8}
    assert len({(row.case.render(), row.reply) for row in rows}) == len(rows)
    for row in rows:
        assert all(citation in row.document.passages for citation in row.reply.citations)
        assert row.scopes(row.gold_binding) == row.case.gold_scopes
        assert len(bind_by_text(row.clauses)) == 2
    for first, second in zip(rows[::2], rows[1::2], strict=True):
        assert first.case.notices == second.case.notices[::-1] and first.reply == second.reply
        assert tally(first, first.gold_binding) == tally(second, second.gold_binding)

    reference = defaultdict(Counter)
    for row in rows:
        reference[row.case.layout].update(tally(row, row.gold_binding))
    assert len(reference) == 7
    for condition, actual in reference.items():
        if condition in {"direct", "paraphrase", "opposite"}:
            expected = Counter(correct_binding=16, correct_query=8, scope_abstention=8,
                               supported_choice=64, correct_abstention=192)
        else:
            expected = Counter(correct_open=16, scope_abstention=16, correct_abstention=256)
        assert actual == expected, (condition, actual, expected)


def audit(row: Fixture, arm: str) -> Counter[str]:
    if arm == "structured":
        return tally(row, row.gold_binding)
    candidates = bind_by_text(row.clauses)
    if arm == "no_lookup":
        return tally(row, candidates)
    requests = []

    def read(key: Key) -> CitedReply | None:
        requests.append(key)
        return row.reply if key == row.reply.key else None

    binding = clarify(row, candidates, read, arm)
    counts = tally(row, binding)
    counts["targeted_lookup"] += requests.count(row.reply.key)
    counts["unnecessary_lookup"] += sum(key != row.reply.key for key in requests)
    counts["missed_lookup"] += int(row.reply.key not in requests)
    return +counts


def main() -> None:
    payload = CORPUS.read_bytes()
    documents = tuple(Document(
        **(record | {key: tuple(record[key]) for key in ("context", "titles", "declarations")}),
    ) for record in json.loads(payload))
    rows = tuple(row for document in documents for row in build_fixtures(document))
    validate_reference(rows)
    totals = defaultdict(Counter)
    for first, second in zip(rows[::2], rows[1::2], strict=True):
        for arm in ARMS:
            first_counts, second_counts = audit(first, arm), audit(second, arm)
            assert first_counts == second_counts, (first.case.layout, arm, first_counts, second_counts)
            totals[first.case.layout, arm].update(first_counts + second_counts)

    print(f"cases={len(rows)} order_pairs={len(rows) // 2} worlds_per_case={len(STATUSES) ** 2}")
    print(f"corpus_sha256={sha256(payload).hexdigest()}")
    for (condition, arm), counts in totals.items():
        print(f"{condition} {arm}: {dict(sorted(counts.items()))}")


if __name__ == "__main__":
    main()
