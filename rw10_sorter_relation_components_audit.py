"""Audit assertion and direction separately for relative time in RW-10 quotes."""

import json
from collections import Counter
from hashlib import sha256

from rw10_sorter_quote_order_audit import display
from rw10_sorter_relation_extraction_audit import (
    CORPUS as EXTRACTION_CORPUS,
    FIRST,
    ORDER_CORPUS,
    PATTERNS,
    PRIOR_CORPUS,
    SECOND,
    Events,
    Links,
    annotated_links,
    cue_direction,
    development,
    extract,
    fixtures,
    passage_decisions,
    relation_input,
    resolve,
    summarize,
)


CORPUS = EXTRACTION_CORPUS.with_name("2027-01-01-rw-10-sortierbahn-aussage-und-richtung.json")
NON_ASSERTION = {"ob", "wenn", "falls"}
GRAMMAR_CONTROLS = {"direct_question", "indirect_question", "condition"}
POSITIONS = {"medial", "preposed"}


def assertion_rule(tokens: tuple[str, ...]) -> bool:
    return tokens[-1] != "?" and NON_ASSERTION.isdisjoint(tokens)


def position_rule(tokens: tuple[str, ...]) -> int | None:
    if tokens.count("nach") == 1 and tokens.index("nach") < tokens.index("@"):
        return FIRST
    return cue_direction(tokens)


def observed_components(text: str, events: Events) -> tuple[bool | None, tuple[str, str] | None]:
    # Keep question punctuation available to the assertion rule, while reusing reference extraction.
    is_question = text.endswith("?")
    normalized = relation_input(text[:-1] + "." if is_question else text, events)
    if normalized is None:
        return None, None
    tokens, refs = normalized
    asserted = assertion_rule(tokens[:-1] + ("?",) if is_question else tokens)
    direction = position_rule(tokens)
    return asserted, None if direction is None else (refs[direction], refs[1 - direction])


def annotated_components(sentence: dict) -> tuple[bool | None, tuple[str, str] | None]:
    before = sentence["before"]
    return sentence["asserts"], None if before is None else tuple(before)


def edges(components) -> Links | None:
    links = []
    for asserted, before in components:
        if asserted is None or (asserted and before is None):
            return None
        if asserted:
            links.append(before)
    return tuple(links)


def check_development(prior: bytes, order: bytes, extraction: bytes) -> set[str]:
    names = set()
    for name, _, events, sentences, links in development(json.loads(prior), json.loads(order)):
        names.add(name)
        assert edges(observed_components(text, events) for text in sentences) == links
    expected = {"Umlaufnotiz": "preposed", "Klärungsvermerk": "question"}
    for family in json.loads(extraction):
        if family["name"] not in expected:
            continue
        assert family["kind"] == expected.pop(family["name"])
        names.add(family["name"])
        events = tuple(map(tuple, family["events"]))
        for frame in family["frames"].values():
            assert edges(observed_components(text, events) for text in frame["sentences"]) == annotated_links(frame)
    assert not expected and len(names) == 6
    print("development_checks=passed families=6 frames=12")
    return names


def check_contrasts(families: list[dict]) -> None:
    counts = Counter(family["kind"] for family in families)
    assert counts == {
        "medial": 2, "preposed": 2, "local_condition": 1, "direct_question": 1,
        "indirect_question": 1, "condition": 1, "uncertainty": 1, "missing": 1,
        "conflict": 1, "partial": 1,
    }
    medials = {family["scenario"]: family for family in families if family["kind"] == "medial"}
    assert medials.keys() == {"freigabe", "beschluss"}
    for family in families:
        base = medials[family["scenario"]]
        assert family["events"] == base["events"]
        frames, base_frames = family["frames"], base["frames"]
        events = tuple(map(tuple, family["events"]))
        if family["kind"] in {"preposed", "local_condition"}:
            for status, rows in frames.items():
                sentence, = rows
                base_sentence, = base_frames[status]
                tokens, refs = relation_input(sentence["text"], events)
                base_tokens, base_refs = relation_input(base_sentence["text"], events)
                assert annotated_components(sentence) == annotated_components(base_sentence)
                assert (tokens.index("nach") < tokens.index("@")) == (family["kind"] == "preposed")
                if family["kind"] == "preposed":
                    assert refs == base_refs[::-1] and Counter(tokens) == Counter(base_tokens)
        if family["kind"] in GRAMMAR_CONTROLS | {"uncertainty"}:
            sentence, = frames["open"]
            base_sentence, = base_frames["asserted"]
            assert frames["revoked"] == base_frames["revoked"]
            assert sentence["asserts"] is False and base_sentence["asserts"] is True
            assert sentence["before"] == base_sentence["before"]
            text = sentence["text"]
            tokens, refs = relation_input(text[:-1] + ".", events)
            base_tokens, base_refs = relation_input(base_sentence["text"], events)
            assert refs == base_refs
            for sequence in (tokens, base_tokens):
                first = sequence.index("@")
                assert sequence.count("nach") == 1 and first < sequence.index("nach") < sequence.index("@", first + 1)


def main() -> None:
    sources = (CORPUS, PRIOR_CORPUS, ORDER_CORPUS, EXTRACTION_CORPUS)
    payload, prior, order, extraction = (path.read_bytes() for path in sources)
    for path, data in zip(sources, (payload, prior, order, extraction), strict=True):
        print(f"sha256 / {path.name}: {sha256(data).hexdigest()}")
    dev_names = check_development(prior, order, extraction)
    families = json.loads(payload)
    names = {family["name"] for family in families}
    assert len(names) == len(families) and names.isdisjoint(dev_names)
    check_contrasts(families)

    groups, rows, gold, active = [], [], {}, set()
    for revision, family in enumerate(families, 50):
        name, frames = family["name"], family["frames"]
        events = tuple(map(tuple, family["events"]))
        assert len(frames) == 2 and "revoked" in frames
        if "asserted" in frames:
            active.add(name)
            (left,), (right,) = frames["asserted"], frames["revoked"]
            left_tokens, left_refs = relation_input(left["text"], events)
            right_tokens, right_refs = relation_input(right["text"], events)
            assert left_tokens == right_tokens and left_refs == right_refs[::-1]
            assert " ".join(left_tokens) not in PATTERNS
        for status, sentences in frames.items():
            annotations = [annotated_components(sentence) for sentence in sentences]
            for asserted, before in annotations:
                assert (asserted is None) == (before is None)
                if before is not None:
                    assert type(asserted) is bool and len(before) == 2 and set(before) == dict(events).keys()
            links = edges(annotations)
            assert resolve(events, links) == status
            gold[name, status] = status
            rows.append((name, status, events, [sentence["text"] for sentence in sentences], annotations, links))
        groups.append(fixtures({**family, "frames": {
            status: {"sentences": [sentence["text"] for sentence in sentences]}
            for status, sentences in frames.items()
        }}, revision, events))

    reference = display("structured", groups, passage_decisions(groups, gold))
    for metrics in reference.values():
        assert metrics["raw_pairs"] == metrics["decided_pairs"] == 32
        assert metrics["unjustified_choice"] == metrics["unsupported_binding"] == metrics["omitted_choice"] == 0
    assert len(active) == 5 and len(groups) - len(active) == 7
    print("reference_checks=passed target_active_pairs=160 target_control_pairs=224")

    statuses = {arm: {} for arm in ("sentence", "cue", "gold_assertion", "gold_direction", "combined")}
    exact_edges = Counter()
    diagnostic = Counter()
    for name, status, events, sentences, annotations, gold_links in rows:
        observed = [observed_components(text, events) for text in sentences]
        for (asserted, before), (gold_asserted, gold_before) in zip(observed, annotations, strict=True):
            diagnostic["sentences"] += 1
            diagnostic["assertion_exact"] += asserted == gold_asserted
            if gold_before is not None:
                diagnostic["directions_visible"] += 1
                diagnostic["direction_exact"] += before == gold_before
            if asserted != gold_asserted or before != gold_before:
                print(f"component_error / {name} / {status}: "
                      f"assertion={asserted!r}/{gold_asserted!r} direction={before!r}/{gold_before!r}")
        predictions = {
            "sentence": extract(sentences, events, lambda tokens: PATTERNS.get(" ".join(tokens))),
            "cue": extract(sentences, events, cue_direction),
            "gold_assertion": edges((gold_asserted, before) for (_, before), (gold_asserted, _) in
                                    zip(observed, annotations, strict=True)),
            "gold_direction": edges((asserted, gold_before) for (asserted, _), (_, gold_before) in
                                    zip(observed, annotations, strict=True)),
            "combined": edges(observed),
        }
        for arm, links in predictions.items():
            resolved = resolve(events, links)
            statuses[arm][name, status] = resolved
            exact_edges[arm] += links == gold_links
            print(f"frame / {arm} / {name} / {status}: links={links!r} status={resolved}")
    print(f"components: {dict(sorted(diagnostic.items()))}")

    per_family = {}
    totals = {}
    for arm, frame_statuses in statuses.items():
        correct = sum(status == observed for (_, status), observed in frame_statuses.items())
        print(f"frames_total / {arm}: links_exact={exact_edges[arm]}/{len(rows)} status_exact={correct}/{len(rows)}")
        per_family[arm] = display(arm, groups, passage_decisions(groups, frame_statuses))
        totals[arm] = summarize(per_family[arm], active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")

    for arm, kinds in (("gold_assertion", POSITIONS), ("gold_direction", GRAMMAR_CONTROLS)):
        checks = [per_family[arm][family["name"]]["decided_pairs"] == 32
                  for family in families if family["kind"] in kinds]
        print(f"{arm}_criterion_met={all(checks)} profiles_correct={sum(checks)}/{len(checks)}")
    combined_active, combined_control = totals["combined"]
    for arm in ("sentence", "cue"):
        baseline, _ = totals[arm]
        pair_gain = combined_active["decided_pairs"] - baseline["decided_pairs"]
        choice_gain = combined_active["supported_choice"] - baseline["supported_choice"]
        criterion = (pair_gain > 0 and choice_gain > 0 and combined_control["decided_pairs"] == 224
                     and all(counts["unjustified_choice"] == counts["unsupported_binding"] == 0
                             for counts in totals["combined"]))
        print(f"combined_vs_{arm}: pair_gain={pair_gain} choice_gain={choice_gain} criterion_met={criterion}")


if __name__ == "__main__":
    main()
