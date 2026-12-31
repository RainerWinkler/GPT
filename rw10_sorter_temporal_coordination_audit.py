"""Compare coordination boundaries while holding retrieval and direction fixed."""

import json
import re
from collections import Counter
from functools import partial
from hashlib import sha256
from itertools import pairwise

from rw10_sorter_relation_extraction_audit import (
    display,
    fixtures,
    passage_decisions,
    resolve,
    summarize,
)
from rw10_sorter_relation_scope_audit import (
    CORPUS as DEVELOPMENT,
    PARENTHESIS,
    clause_filter,
    edges,
    expanded_filter,
    relation_tokens,
)


CORPUS = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-zeitkoordination.json")
SCOPE_MARKERS = {"wenn", "falls", "möglicherweise"}
INDEPENDENT_START = re.compile(r"(?:nach )?(?:der|die|das|dem) @ (?:ist|sind|war|waren|hat|haben|wurde|wurden)\b")
CONTRASTS = {"ob/short", "ob/insertion", "wenn", "falls"}
ACTIVE_PAIRS, CONTROL_PAIRS = 320, 384


def has_relation(part: tuple[str, ...]) -> bool:
    return part.count("@") == 2 and "nach" in part


def comma_boundary(left: tuple[str, ...], right: tuple[str, ...]) -> bool:
    return bool(left and right and left[-1] == ",")


def independent_boundary(left: tuple[str, ...], right: tuple[str, ...]) -> bool:
    if not comma_boundary(left, right):
        return False
    if has_relation(left):
        return right[0] in SCOPE_MARKERS
    return (has_relation(right) and "ob" in left and SCOPE_MARKERS.isdisjoint(left)
            and bool(INDEPENDENT_START.match(" ".join(right))))


def coordinated_filter(tokens: tuple[str, ...], boundary) -> bool:
    if tokens[-1] == "?":
        return False
    outside = PARENTHESIS.sub("", " ".join(tokens))
    if "(" not in outside and ")" not in outside:
        for segment in outside.split(";"):
            part = tuple(segment.split())
            if not has_relation(part):
                continue
            cuts = [-1, *(i for i, word in enumerate(part)
                          if word == "und" and boundary(part[:i], part[i + 1:])), len(part)]
            for start, end in pairwise(cuts):
                piece = part[start + 1:end]
                if has_relation(piece):
                    return expanded_filter(piece)
    return clause_filter(tokens)


RULES = {
    "clause": clause_filter,
    "all_und": partial(coordinated_filter, boundary=lambda left, right: True),
    "comma_und": partial(coordinated_filter, boundary=comma_boundary),
    "independent": partial(coordinated_filter, boundary=independent_boundary),
}


def check_development(development: list[dict]) -> None:
    counts = Counter()
    contrasts = 0
    for scenario in development:
        events = tuple(map(tuple, scenario["events"]))
        for case in scenario["contrasts"]:
            if case["boundary"] != "coordination":
                continue
            contrasts += 1
            for key, expected in (("aside", True), ("relation", False)):
                tokens, _ = relation_tokens(case[key], events)
                for arm, rule in RULES.items():
                    counts[arm] += rule(tokens) == expected
    assert contrasts == 4 and counts == {"clause": 4, "all_und": 8, "comma_und": 8, "independent": 8}
    print(f"development_frames={2 * contrasts} correct={dict(counts)}")


def build_transfer(corpus: list[dict], development: list[dict]) -> tuple:
    used_names = {scenario["name"] for scenario in development}
    used_events = {label for scenario in development for label, _ in scenario["events"]}
    groups, rows, gold, active = [], [], {}, set()
    assert len(corpus) == 2
    for revision, scenario in enumerate(corpus, 72):
        assert scenario["name"] not in used_names
        used_names.add(scenario["name"])
        events = tuple(map(tuple, scenario["events"]))
        assert len(events) == 2 and set(dict(events).values()) == {"asserted", "revoked"}
        assert used_events.isdisjoint(dict(events))
        used_events.update(dict(events))
        labels = {status: label for label, status in events}
        forward = labels["revoked"], labels["asserted"]

        assert len(scenario["contrasts"]) == len(CONTRASTS)
        assert {case["kind"] for case in scenario["contrasts"]} == CONTRASTS
        profiles = []
        for case in scenario["contrasts"]:
            aside, relation = case["aside"], case["relation"]
            tokens, refs = relation_tokens(aside, events)
            other, other_refs = relation_tokens(relation, events)
            assert refs == other_refs and tokens != other
            assert tokens.count("und") == other.count("und") == 1
            assert Counter(word for word in tokens if word != ",") == Counter(word for word in other if word != ",")
            assert tokens.count(",") - other.count(",") == (case["kind"] != "ob/insertion")
            profiles.extend(((f"{case['kind']}/aside", "asserted", aside),
                             (f"{case['kind']}/relation", "open", relation)))
        profiles.extend((key, status, scenario[key]) for key, status in
                        (("shared_condition", "open"), ("direct_question", "open"), ("long_subject", "asserted")))

        for key, status, sentence in profiles:
            name = f"{scenario['name']}/{key}"
            if status == "asserted":
                active.add(name)
            frames = {status: {"sentences": [sentence]}, "revoked": {"sentences": [scenario["revoked"]]}}
            config, pairs = fixtures({**scenario, "frames": frames}, revision, events)
            groups.append(({**config, "name": name}, pairs))
            for frame_status, before in ((status, forward), ("revoked", forward[::-1])):
                text, = frames[frame_status]["sentences"]
                asserted = frame_status != "open"
                tokens, _ = relation_tokens(text, events)
                assert resolve(events, edges(((asserted, before),))) == frame_status
                gold[name, frame_status] = frame_status
                rows.append((name, frame_status, events, tokens, asserted, before))
    return groups, rows, gold, active


def main() -> None:
    payload, development_payload = CORPUS.read_bytes(), DEVELOPMENT.read_bytes()
    for path, data in ((CORPUS, payload), (DEVELOPMENT, development_payload)):
        print(f"sha256 / {path.name}: {sha256(data).hexdigest()}")
    development = json.loads(development_payload)
    check_development(development)
    groups, rows, gold, active = build_transfer(json.loads(payload), development)
    reference = display("structured", groups, passage_decisions(groups, gold))
    for counts in reference.values():
        assert counts["raw_pairs"] == counts["decided_pairs"] == 32
        assert counts["unsupported_binding"] == counts["unjustified_choice"] == counts["omitted_choice"] == 0
    assert tuple(counts["decided_pairs"] for counts in summarize(reference, active)) == (ACTIVE_PAIRS, CONTROL_PAIRS)
    print("reference_checks=passed")

    totals = {}
    for arm, rule in RULES.items():
        statuses = {}
        for name, status, events, tokens, expected, before in rows:
            asserted = rule(tokens)
            if asserted != expected:
                print(f"assertion_error / {arm} / {name} / {status}: {asserted!r}/{expected!r}")
            statuses[name, status] = resolve(events, edges(((asserted, before),)))
        exact = sum(status == observed for (_, status), observed in statuses.items())
        contrast_names = [name for name in sorted(active) if name.endswith("/aside")]
        complete = sum(statuses[name, "asserted"] == "asserted"
                       and statuses[name.removesuffix("/aside") + "/relation", "open"] == "open"
                       for name in contrast_names)
        print(f"frames_total / {arm}: status_exact={exact}/{len(rows)} scope_contrasts={complete}/{len(contrast_names)}")
        totals[arm] = summarize(display(arm, groups, passage_decisions(groups, statuses)), active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")

    selected, controls = totals["independent"]
    baseline, _ = totals["clause"]
    pair_gain = selected["decided_pairs"] - baseline["decided_pairs"]
    choice_gain = selected["supported_choice"] - baseline["supported_choice"]
    criterion = (pair_gain > 0 and choice_gain > 0 and controls["decided_pairs"] == CONTROL_PAIRS
                 and all(counts["unsupported_binding"] == counts["unjustified_choice"] == 0
                         for counts in totals["independent"]))
    print(f"independent_vs_clause: pair_gain={pair_gain} choice_gain={choice_gain} criterion_met={criterion}")


if __name__ == "__main__":
    main()
