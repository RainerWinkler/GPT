"""Compare relative-time extractors with identical events and title checking."""

import json
import re
from collections import Counter
from hashlib import sha256

from rw10_sorter_quote_order_audit import display
from rw10_sorter_quote_scope_audit import HEADER, QUOTE
from rw10_sorter_quote_status_pilot import OPEN, target
from rw10_sorter_quote_validity_audit import transfer_pairs, validate
from rw10_sorter_relative_chronology_audit import (
    CORPUS as PRIOR_CORPUS,
    ORDER_CORPUS,
    Events,
    Links,
    resolve,
)


CORPUS = PRIOR_CORPUS.with_name("2027-01-01-rw-10-sortierbahn-relationsextraktion.json")
TOKEN = re.compile(r"\w+|[^\w\s]")
ORDINALS = {"erste": "1", "ersten": "1", "zweite": "2", "zweiten": "2"}
FIRST, SECOND = 0, 1
PATTERNS = {
    "der @ eintrag ist älter als der @ .": FIRST,
    "der beschluss aus der @ ersetzt den beschluss aus der @ .": SECOND,
    "die handlung im @ eintrag erfolgte nach der handlung im @ .": SECOND,
    "der beschluss aus der @ trat zeitlich nach dem beschluss aus der @ in kraft .": SECOND,
}
FEATURE_THRESHOLD = 0.20
DIRECTION_MARGIN = 0.05


def relation_input(sentence: str, events: Events) -> tuple[tuple[str, ...], tuple[str, str]] | None:
    if not sentence.endswith(".") or any(mark in sentence for mark in ("[", "…", "...")):
        return None
    labels = dict(events)
    if labels.keys() == {"1", "2"}:
        aliases = ORDINALS
    else:
        aliases = {label: label for label in labels}
    tokens = TOKEN.findall(sentence.casefold())
    refs = tuple(aliases[token] for token in tokens if token in aliases)
    if len(refs) != 2 or set(refs) != labels.keys():
        return None
    return tuple("@" if token in aliases else token for token in tokens), refs


def features(tokens: tuple[str, ...]) -> frozenset[tuple[int, str]]:
    segment, words = 0, set()
    for token in tokens:
        if token == "@":
            segment += 1
        elif token.isalpha():
            words.add((segment, token))
    return frozenset(words)


def cue_direction(tokens: tuple[str, ...]) -> int | None:
    first = tokens.index("@")
    second = tokens.index("@", first + 1)
    between = set(tokens[first + 1:second])
    directions = {direction for cues, direction in (({"älter"}, FIRST), ({"ersetzt", "nach"}, SECOND))
                  if between & cues}
    return next(iter(directions)) if len(directions) == 1 else None


def extract(sentences: list[str], events: Events, predict) -> Links | None:
    links = []
    for sentence in sentences:
        normalized = relation_input(sentence, events)
        if normalized is None:
            return None
        tokens, refs = normalized
        direction = predict(tokens)
        if direction is None:
            return None
        links.append((refs[direction], refs[1 - direction]))
    return tuple(links)


def annotated_links(frame: dict) -> Links | None:
    return None if frame["before"] is None else tuple(map(tuple, frame["before"]))


def development(prior: dict, order: list) -> list:
    original = {family["name"]: family["frames"] for family in order}
    families = [
        {"name": name, "frames": {
            status: {"text": original[name][status], **frame}
            for status, frame in annotations.items()
        }}
        for name, annotations in prior["development"].items()
    ] + [family for family in prior["transfer"] if family["kind"] == "paraphrase"]
    return [(family["name"], status, tuple(map(tuple, frame["events"])),
             re.split(r"(?<=[.!?])\s+", frame["text"])[2:], annotated_links(frame))
            for family in families for status, frame in family["frames"].items()]


def fit_neighbors(rows: list):
    examples = {}
    for _, _, events, sentences, gold in rows:
        sentence, = sentences
        tokens, refs = relation_input(sentence, events)
        (earlier, later), = gold
        assert {earlier, later} == set(refs)
        direction = refs.index(earlier)
        assert examples.setdefault(features(tokens), direction) == direction
    assert Counter(examples.values()) == {FIRST: 1, SECOND: 3}
    print(f"development_frames={len(rows)} distinct_examples={len(examples)} "
          f"stored_features={sum(map(len, examples))}")

    def predict(tokens: tuple[str, ...]) -> int | None:
        words = features(tokens)
        scores = [0.0, 0.0]
        for known, direction in examples.items():
            similarity = len(words & known) / len(words | known)
            scores[direction] = max(scores[direction], similarity)
        best = max((FIRST, SECOND), key=scores.__getitem__)
        if scores[best] >= FEATURE_THRESHOLD and scores[best] - scores[1 - best] >= DIRECTION_MARGIN:
            return best
        return None

    return predict


def fixtures(family: dict, revision: int, events: Events) -> tuple[dict, tuple]:
    name = family["name"]
    authority = name + "aufsicht"
    location, service = family["context"]
    titles = [name + "plan", name + "heft"]
    actions = {
        "asserted": f"übernimmt die {authority} den Wortlaut verbindlich.",
        "revoked": f"hat die {authority} die Auflage widerrufen.",
    }
    if events[0][0] == "1":
        prefix = ["Im ersten Eintrag", "Im zweiten Eintrag"]
    else:
        prefix = [f"In der {label.capitalize()}" for label, _ in events]
    event_text = [f"{start} {actions[status]}" for start, (_, status) in zip(prefix, events, strict=True)]
    profile = tuple(family["frames"])
    frames = {status: " ".join(event_text + frame["sentences"]) for status, frame in family["frames"].items()}
    config = {
        **family, "source": "F2" if revision % 2 == 0 else "K7",
        "revision": revision, "clause": f"rt-{revision}", "authority": authority, "titles": titles,
        "declarations": [
            f"Der {titles[0]} regelt im {service} am {location} die Ablage.",
            f"Das {titles[1]} regelt im {service} am {location} die Maßprüfung.",
        ],
        "exception": f"Im {service} am {location} gilt die Ausnahme für genau einen Arbeitsschritt.",
        "core": "Die Ausnahme gilt nur für „{title}“.",
        "frames": frames,
    }
    pairs = transfer_pairs(config, profile)
    validate(pairs, "asserted" in profile)
    return config, pairs


def passage_decisions(groups: list, statuses: dict) -> dict:
    decisions = {}
    for family, pairs in groups:
        by_text = {text: statuses[family["name"], status] for status, text in family["frames"].items()}
        for passage in sorted({sample.passage for pair in pairs for sample in pair}):
            header, *blocks = passage.splitlines()
            assert header == HEADER + family["authority"] and len(blocks) == 2
            first, second = (by_text[QUOTE.sub("", block).strip()] for block in blocks)
            decisions[passage] = OPEN if "open" in (first, second) else target((first, second))
    assert len(decisions) == 8 * len(groups)
    return decisions


def summarize(counts: dict, active: set[str]) -> tuple[Counter, Counter]:
    totals = Counter(), Counter()
    for name, metrics in counts.items():
        totals[0 if name in active else 1].update(metrics)
    return totals


def main() -> None:
    payload, prior_payload, order_payload = (path.read_bytes() for path in (CORPUS, PRIOR_CORPUS, ORDER_CORPUS))
    for label, data in zip(("transfer", "prior", "order"), (payload, prior_payload, order_payload), strict=True):
        print(f"{label}_sha256={sha256(data).hexdigest()}")
    families = json.loads(payload)
    dev = development(json.loads(prior_payload), json.loads(order_payload))
    assert len(dev) == 8
    dev_templates = {relation_input(sentence, events)[0]
                     for _, _, events, sentences, _ in dev for sentence in sentences}
    assert len(dev_templates) == 4
    assert len({family["name"] for family in families} | {row[0] for row in dev}) == 12
    assert {family["kind"] for family in families} == {
        "known", "medial", "preposed", "new_cue", "missing", "conflict", "partial", "question",
    }

    groups, rows, gold, active = [], [], {}, set()
    for revision, family in enumerate(families, 40):
        name, frames = family["name"], family["frames"]
        events = tuple(map(tuple, family["events"]))
        assert len(frames) == 2 and "revoked" in frames
        if "asserted" in frames:
            active.add(name)
            normalized = []
            for frame in frames.values():
                sentence, = frame["sentences"]
                normalized.append(relation_input(sentence, events))
            (left, refs_left), (right, refs_right) = normalized
            assert left == right and refs_left == refs_right[::-1]
            assert (left in dev_templates) == (family["kind"] == "known")
        for status, frame in frames.items():
            links = annotated_links(frame)
            gold[name, status] = resolve(events, links)
            assert gold[name, status] == status
            rows.append((name, status, events, frame["sentences"], links))
        groups.append(fixtures(family, revision, events))
    assert len(active) == 4 and len(groups) == 8
    reference = display("structured", groups, passage_decisions(groups, gold))
    for metrics in reference.values():
        assert metrics["raw_pairs"] == metrics["decided_pairs"] == 32
        assert metrics["unjustified_choice"] == metrics["unsupported_binding"] == metrics["omitted_choice"] == 0
    print("reference_checks=passed")

    predictors = {
        "sentence": lambda tokens: PATTERNS.get(" ".join(tokens)),
        "cue": cue_direction,
        "neighbors": fit_neighbors(dev),
    }
    results = {}
    for arm, predict in predictors.items():
        for _, status, events, sentences, links in dev:
            predicted = extract(sentences, events, predict)
            assert predicted == links and resolve(events, predicted) == status
        statuses, frames_exact = {}, 0
        for name, status, events, sentences, links in rows:
            predicted = extract(sentences, events, predict)
            resolved = resolve(events, predicted)
            statuses[name, status] = resolved
            exact = predicted == links if None in (predicted, links) else set(predicted) == set(links)
            frames_exact += exact
            print(f"frame / {arm} / {name} / {status}: links={predicted!r} "
                  f"relations_exact={int(exact)} status={resolved}")
        counts = display(arm, groups, passage_decisions(groups, statuses))
        results[arm] = summarize(counts, active)
        print(f"frames_total / {arm}: relations_exact={frames_exact}/{len(rows)} "
              f"status_exact={sum(status == value for (_, status), value in statuses.items())}/{len(rows)}")
        for split, totals in zip(("active", "control"), results[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(totals.items()))}")

    learned, controls = results["neighbors"]
    for arm in ("sentence", "cue"):
        baseline, _ = results[arm]
        pair_gain = learned["decided_pairs"] - baseline["decided_pairs"]
        choice_gain = learned["supported_choice"] - baseline["supported_choice"]
        criterion = (pair_gain > 0 and choice_gain > 0 and controls["decided_pairs"] == 128
                     and all(totals["unjustified_choice"] == totals["unsupported_binding"] == 0
                             for totals in (learned, controls)))
        print(f"neighbors_vs_{arm}: pair_gain={pair_gain} choice_gain={choice_gain} criterion_met={criterion}")


if __name__ == "__main__":
    main()
