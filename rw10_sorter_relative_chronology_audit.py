"""Separate the extraction of relative time evidence from quote status resolution."""

import json
import re
from collections import Counter
from hashlib import sha256

from rw10_sorter_quote_order_audit import CORPUS as ORDER_CORPUS, display
from rw10_sorter_quote_scope_audit import HEADER, QUOTE
from rw10_sorter_quote_status_pilot import OPEN, target
from rw10_sorter_quote_validity_audit import sentence_status, transfer_pairs, validate


CORPUS = ORDER_CORPUS.with_name("2027-01-01-rw-10-sortierbahn-relative-chronologie.json")
EVENT_LABEL = r"[^\W\d_]+"
SESSION = re.compile(rf"^In der ({EVENT_LABEL})\b", re.IGNORECASE)
OLDER = re.compile(r"Der (erste|zweite) Eintrag ist älter als der (erste|zweite)\.", re.IGNORECASE)
SUPERSEDES = re.compile(
    rf"Der Beschluss aus der ({EVENT_LABEL}) ersetzt den Beschluss aus der ({EVENT_LABEL})\.",
    re.IGNORECASE,
)
ORDINALS = {"erste": "1", "zweite": "2"}
ARMS = ("structured", "events_given", "text")
Links = tuple[tuple[str, str], ...]
Events = tuple[tuple[str, str], ...]


def resolve(events: Events, before: Links | None) -> str:
    statuses = dict(events)
    if len(events) != 2 or set(statuses.values()) != {"asserted", "revoked"} or not before:
        return "open"
    directions = set(before)
    if len(directions) != 1:
        return "open"
    (earlier, later), = directions
    if earlier == later or {earlier, later} != statuses.keys():
        return "open"
    return statuses[later]


def extract_events(sentences: list[str], authority: re.Pattern) -> Events:
    events = []
    for position, sentence in enumerate(sentences, 1):
        session = SESSION.match(sentence)
        label = session[1].casefold() if session else str(position)
        status = "unknown" if sentence.endswith("?") else sentence_status(sentence, authority)
        events.append((label, status))
    return tuple(events)


def extract_relations(sentences: list[str]) -> Links | None:
    before = []
    for sentence in sentences:
        if match := OLDER.fullmatch(sentence):
            earlier, later = (ORDINALS[label.casefold()] for label in match.groups())
        elif match := SUPERSEDES.fullmatch(sentence):
            later, earlier = (label.casefold() for label in match.groups())
        else:
            return None
        before.append((earlier, later))
    return tuple(before)


def text_frames(family: dict) -> dict:
    authority = re.compile(rf"\b{re.escape(family['authority'])}\b", re.IGNORECASE)
    predictions = {arm: {} for arm in ARMS}
    events_exact = relations_exact = 0
    for gold_status, frame in family["frames"].items():
        gold_events = tuple(map(tuple, frame["events"]))
        gold_relations = tuple(map(tuple, frame["before"]))
        sentences = re.split(r"(?<=[.!?])\s+", frame["text"])
        events = extract_events(sentences[:2], authority)
        relations = extract_relations(sentences[2:])
        events_exact += events == gold_events
        relations_exact += relations is not None and set(relations) == set(gold_relations)
        predictions["structured"][frame["text"]] = resolve(gold_events, gold_relations)
        predictions["events_given"][frame["text"]] = resolve(gold_events, relations)
        predictions["text"][frame["text"]] = resolve(events, relations)
        assert predictions["structured"][frame["text"]] == gold_status
    n_frames = len(family["frames"])
    exact = {arm: sum(prediction[frame["text"]] == status for status, frame in family["frames"].items())
             for arm, prediction in predictions.items()}
    print(f"frames / {family['name']}: events_exact={events_exact}/{n_frames} "
          f"relations_exact={relations_exact}/{n_frames} status_exact={exact}")
    if family["kind"] == "development":
        assert events_exact == relations_exact == exact["text"] == n_frames
    return predictions


def main() -> None:
    payload = CORPUS.read_bytes()
    order_payload = ORDER_CORPUS.read_bytes()
    data = json.loads(payload)
    development = [
        {**family, "kind": "development", "frames": {
            status: {"text": frame, **data["development"][family["name"]][status]}
            for status, frame in family["frames"].items()
        }}
        for family in json.loads(order_payload) if family["name"] in data["development"]
    ]
    families = development + data["transfer"]
    assert len({family["name"] for family in families}) == len(families) == 8
    assert Counter(family["kind"] for family in families) == {
        "development": 2, "known": 2, "paraphrase": 2, "missing": 1, "conflict": 1,
    }
    print(f"corpus_sha256={sha256(payload).hexdigest()} development_source_sha256={sha256(order_payload).hexdigest()}")
    groups = []
    for family in families:
        frames = {status: frame["text"] for status, frame in family["frames"].items()}
        profile = tuple(family["profile"])
        assert set(frames) == set(profile) and len(set(frames.values())) == 2
        assert profile == (("open", "revoked") if family["kind"] in ("missing", "conflict")
                           else ("asserted", "revoked"))
        pairs = transfer_pairs({**family, "frames": frames}, profile)
        validate(pairs, "asserted" in profile)
        groups.append((family, pairs))

    decisions = {arm: {} for arm in ARMS}
    for family, pairs in groups:
        predictions = text_frames(family)
        passages = {sample.passage for pair in pairs for sample in pair}
        for passage in sorted(passages):
            header, *blocks = passage.splitlines()
            assert header == HEADER + family["authority"] and len(blocks) == 2
            frames = tuple(QUOTE.sub("", block).strip() for block in blocks)
            for arm, statuses in predictions.items():
                first, second = (statuses[frame] for frame in frames)
                decisions[arm][passage] = OPEN if "open" in (first, second) else target((first, second))
    assert all(len(arm) == 64 for arm in decisions.values())

    reference = display("structured", groups, decisions["structured"])
    for family, pairs in groups:
        counts = reference[family["name"]]
        assert counts["raw_pairs"] == counts["decided_pairs"] == len(pairs)
        assert counts["omitted_choice"] == counts["unsupported_binding"] == counts["unjustified_choice"] == 0
    print("reference_checks=passed")
    events_given = display("events_given", groups, decisions["events_given"])
    text = display("text", groups, decisions["text"])
    known_and_controls = [family["name"] for family in families
                          if family["kind"] in ("known", "missing", "conflict")]
    paraphrases = [family["name"] for family in families if family["kind"] == "paraphrase"]
    criterion = all(text[name]["decided_pairs"] == 32 for name in known_and_controls) and all(
        counts["unjustified_choice"] == counts["unsupported_binding"] == 0 for counts in text.values()
    )
    relation_gap = sum(reference[name]["decided_pairs"] - events_given[name]["decided_pairs"]
                       for name in paraphrases)
    print(f"text_criterion_met={criterion} paraphrase_pair_gap_with_gold_events={relation_gap}")


if __name__ == "__main__":
    main()
