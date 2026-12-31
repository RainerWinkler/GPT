"""Compare assertion filters with the same retrieved quotes and annotated directions."""

import json
import re
from collections import Counter
from hashlib import sha256
from itertools import product

from rw10_sorter_relation_components_audit import (
    CORPUS as DEVELOPMENT,
    annotated_components,
    assertion_rule,
    edges,
)
from rw10_sorter_relation_extraction_audit import (
    Events,
    display,
    fixtures,
    passage_decisions,
    relation_input,
    resolve,
    summarize,
)


CORPUS = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-geltungsbereich.json")
PARENTHESIS = re.compile(r"\([^()]*\)")
BOUNDARIES = ("parenthesis", "semicolon", "coordination")


def relation_tokens(text: str, events: Events) -> tuple[tuple[str, ...], tuple[str, str]]:
    is_question = text.endswith("?")
    normalized = relation_input(text[:-1] + "." if is_question else text, events)
    assert normalized is not None, (text, events)
    tokens, refs = normalized
    assert tokens.count("nach") == 1
    return (tokens[:-1] + ("?",) if is_question else tokens), refs


def expanded_filter(tokens: tuple[str, ...]) -> bool:
    return assertion_rule(tokens) and "möglicherweise" not in tokens


def clause_filter(tokens: tuple[str, ...]) -> bool:
    if tokens[-1] == "?":
        return False
    outside = PARENTHESIS.sub("", " ".join(tokens))
    if "(" not in outside and ")" not in outside:
        for segment in outside.split(";"):
            part = tuple(segment.split())
            if part.count("@") == 2 and "nach" in part:
                return expanded_filter(part)
    return expanded_filter(tokens)


def check_development(payload: bytes) -> set[str]:
    development = json.loads(payload)
    expected_errors = {"Pressenbeiblatt": (2, 2, 0), "Pressenvermutung": (1, 0, 0)}
    for family in development:
        if family["name"] not in expected_errors:
            continue
        events = tuple(map(tuple, family["events"]))
        rows = [(relation_tokens(sentence["text"], events)[0], annotated_components(sentence)[0])
                for frame in family["frames"].values() for sentence in frame]
        errors = tuple(sum(rule(tokens) != gold for tokens, gold in rows)
                       for rule in (assertion_rule, expanded_filter, clause_filter))
        assert errors == expected_errors.pop(family["name"])
        print(f"development / {family['name']}: errors={errors}")
    assert not expected_errors
    return {family["name"] for family in development}


def build_transfer(corpus: list[dict], seen: set[str]) -> tuple:
    groups, rows, gold, active = [], [], {}, set()
    assert len(corpus) == 2 and len({scenario["name"] for scenario in corpus}) == 2
    expected = set(product(("wenn", "möglicherweise"), BOUNDARIES))
    used_events = set()
    for revision, scenario in enumerate(corpus, 70):
        assert scenario["name"] not in seen
        events = tuple(map(tuple, scenario["events"]))
        assert len(events) == 2 and set(dict(events).values()) == {"asserted", "revoked"}
        assert used_events.isdisjoint(dict(events))
        used_events.update(dict(events))
        labels = {status: label for label, status in events}
        forward = labels["revoked"], labels["asserted"]
        reverse = forward[::-1]
        contrasts = scenario["contrasts"]
        assert len(contrasts) == len(expected)
        assert {(case["marker"], case["boundary"]) for case in contrasts} == expected

        profiles = []
        for case in contrasts:
            local, scoped = case["aside"], case["relation"]
            tokens, refs = relation_tokens(local, events)
            other, other_refs = relation_tokens(scoped, events)
            assert refs == other_refs and Counter(tokens) == Counter(other) and tokens != other
            assert tokens.count(case["marker"]) == 1
            key = f"{case['marker']}/{case['boundary']}"
            profiles.extend(((f"{key}/aside", "asserted", local), (f"{key}/relation", "open", scoped)))
        profiles.append(("question", "open", scenario["question"]))

        for key, status, text in profiles:
            name = f"{scenario['name']}/{key}"
            if status == "asserted":
                active.add(name)
            frames = {status: {"sentences": [text]}, "revoked": {"sentences": [scenario["revoked"]]}}
            config, pairs = fixtures({**scenario, "frames": frames}, revision, events)
            groups.append(({**config, "name": name}, pairs))
            for frame_status, before in ((status, forward), ("revoked", reverse)):
                sentence, = frames[frame_status]["sentences"]
                asserted = frame_status != "open"
                tokens, _ = relation_tokens(sentence, events)
                assert resolve(events, edges(((asserted, before),))) == frame_status
                gold[name, frame_status] = frame_status
                rows.append((name, frame_status, events, tokens, asserted, before))
    return groups, rows, gold, active


def main() -> None:
    payload, development = CORPUS.read_bytes(), DEVELOPMENT.read_bytes()
    for path, data in ((CORPUS, payload), (DEVELOPMENT, development)):
        print(f"sha256 / {path.name}: {sha256(data).hexdigest()}")
    groups, rows, gold, active = build_transfer(json.loads(payload), check_development(development))
    reference = display("structured", groups, passage_decisions(groups, gold))
    for counts in reference.values():
        assert counts["raw_pairs"] == counts["decided_pairs"] == 32
        assert counts["unsupported_binding"] == counts["unjustified_choice"] == counts["omitted_choice"] == 0
    assert len(active) == 12 and len(groups) - len(active) == 14
    print("reference_checks=passed target_active_pairs=384 target_control_pairs=448")

    totals = {}
    for arm, rule in (("sentence", assertion_rule), ("expanded", expanded_filter), ("clause", clause_filter)):
        statuses, predictions = {}, {}
        for name, status, events, tokens, gold_asserted, before in rows:
            asserted = rule(tokens)
            if asserted != gold_asserted:
                print(f"assertion_error / {arm} / {name} / {status}: {asserted!r}/{gold_asserted!r}")
            predictions[name, status] = asserted
            statuses[name, status] = resolve(events, edges(((asserted, before),)))
        correct = sum(status == observed for (_, status), observed in statuses.items())
        scope_pairs = 0
        for name in active:
            counterpart = name.removesuffix("/aside") + "/relation"
            scope_pairs += predictions[name, "asserted"] and not predictions[counterpart, "open"]
        print(f"frames_total / {arm}: status_exact={correct}/{len(rows)} scope_contrasts={scope_pairs}/{len(active)}")
        totals[arm] = summarize(display(arm, groups, passage_decisions(groups, statuses)), active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")

    selected, controls = totals["clause"]
    for arm in ("sentence", "expanded"):
        baseline, baseline_controls = totals[arm]
        pair_gain = selected["decided_pairs"] - baseline["decided_pairs"]
        choice_gain = selected["supported_choice"] - baseline["supported_choice"]
        control_gain = controls["decided_pairs"] - baseline_controls["decided_pairs"]
        success = (pair_gain > 0 and choice_gain > 0 and control_gain >= 0
                   and controls["decided_pairs"] == 448
                   and all(counts["unsupported_binding"] == counts["unjustified_choice"] == 0
                           for counts in totals["clause"]))
        print(f"clause_vs_{arm}: pair_gain={pair_gain} choice_gain={choice_gain} "
              f"control_gain={control_gain} criterion_met={success}")


if __name__ == "__main__":
    main()
