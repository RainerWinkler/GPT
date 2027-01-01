"""Compare comma-based subject boundaries with fixed retrieval and time directions."""

import json
from collections import Counter
from functools import partial
from hashlib import sha256

from rw10_sorter_relation_extraction_audit import TOKEN, display, fixtures, passage_decisions, resolve, summarize
from rw10_sorter_relation_scope_audit import edges, relation_tokens
from rw10_sorter_subject_boundary_audit import AUXILIARIES, CORPUS as DEVELOPMENT, check_contrasts, extended_boundary
from rw10_sorter_temporal_coordination_audit import RULES, coordinated_filter


CORPUS = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-relativsatzgrenze.json")
RELATIVE_PRONOUNS = {"der", "die", "das", "den", "dem", "deren", "dessen", "denen"}
KINDS = ("plain", "relative", "parenthetical")
ACTIVE_PAIRS, CONTROL_PAIRS = 192, 320
ARMS = ("independent", "next_auxiliary", "skip_commas", "relative_commas", "given_subject")


def comma_subject(right: tuple[str, ...], relative_only: bool) -> tuple[str, ...]:
    end = next((i for i, word in enumerate(right) if word in AUXILIARIES or word == ","), len(right))
    if right[end:end + 1] != (",",):
        return right[:end]
    if "@" not in right[:end]:
        return ()
    close = next((i for i in range(end + 1, len(right)) if right[i] in {",", "nach"}), len(right))
    if right[close:close + 1] != (",",) or close == end + 1:
        return ()
    if relative_only and (right[end + 1] not in RELATIVE_PRONOUNS or right[close - 1] not in AUXILIARIES):
        return ()
    return right[:close + 1]


def comma_extension(left: tuple[str, ...], right: tuple[str, ...], relative_only: bool) -> bool:
    return extended_boundary(left, right, comma_subject(right, relative_only))


def predictions(tokens: tuple[str, ...], subject: tuple[str, ...]) -> dict[str, bool]:
    return {
        "independent": RULES["independent"](tokens),
        "next_auxiliary": coordinated_filter(tokens, partial(extended_boundary, subject=None)),
        "skip_commas": coordinated_filter(tokens, partial(comma_extension, relative_only=False)),
        "relative_commas": coordinated_filter(tokens, partial(comma_extension, relative_only=True)),
        "given_subject": coordinated_filter(tokens, partial(extended_boundary, subject=subject)),
    }


def check_development(development: list[dict]) -> None:
    assert len(development) == 2
    correct = Counter()
    for scenario in development:
        events = tuple(map(tuple, scenario["events"]))
        labels = {status: word for word, status in events}
        profiles, _ = check_contrasts(scenario, events, (labels["revoked"], labels["asserted"]))
        for key, status, sentence, subject in profiles:
            tokens, _ = relation_tokens(sentence, events)
            for arm, observed in predictions(tokens, subject).items():
                correct[arm] += observed == (status == "asserted")
                if observed != (status == "asserted"):
                    print(f"development_error / {arm} / {scenario['name']} / {key}")
    assert tuple(correct[arm] for arm in ARMS) == (4, 6, 8, 8, 8)
    print(f"development_frames_correct / 8: {dict(sorted(correct.items()))}")


def transfer_profiles(scenario: dict, events: tuple, forward: tuple[str, str]) -> list:
    prefix, subject, auxiliary, predicate = (scenario[key] for key in ("prefix", "subject", "auxiliary", "predicate"))
    assert auxiliary in AUXILIARIES
    profiles = []
    for kind in KINDS:
        onset = subject if kind == "plain" else f"{subject}, {scenario[kind]},"
        # A detached parenthetical follows the subject and belongs to neither argument of the time relation.
        annotated = onset if kind == "relative" else subject
        boundary = tuple("@" if word == forward[1] else word for word in TOKEN.findall(annotated.casefold()))
        assert boundary.count("@") == 1 and "nach" not in boundary

        asserted = f"{prefix} {onset} {auxiliary} {predicate}."
        opened = f"{prefix} {onset} {predicate} {auxiliary}."
        first, first_refs = relation_tokens(asserted, events)
        second, second_refs = relation_tokens(opened, events)
        assert first_refs == second_refs == forward[::-1]
        assert first.count("und") == second.count("und") == 1
        start = first.index("und") + 1
        end = start + len(TOKEN.findall(onset))
        assert first[start:start + len(boundary)] == second[start:start + len(boundary)] == boundary
        assert first[end] == auxiliary and second[end] == "nach"
        assert second == first[:end] + first[end + 1:-1] + (auxiliary, first[-1])
        if kind == "plain":
            plain, plain_boundary = first, boundary
        else:
            cut = start + len(plain_boundary)
            assert first[:cut] + first[end:] == plain
            assert first[cut] == first[end - 1] == "," and first[cut:end].count(",") == 2
        profiles.extend(((f"{kind}/aside", "asserted", asserted, boundary),
                         (f"{kind}/relation", "open", opened, boundary)))

    conditional = f"{prefix} {subject}, {scenario['condition']}, {auxiliary} {predicate}."
    condition_tokens, condition_refs = relation_tokens(conditional, events)
    question_tokens, question_refs = relation_tokens(scenario["question"], events)
    assert condition_refs == question_refs == forward[::-1]
    assert condition_tokens[start:start + len(plain_boundary)] == plain_boundary
    assert condition_tokens[start + len(plain_boundary):condition_tokens.index("nach")].count(",") == 2
    assert question_tokens[-1] == "?"
    profiles.extend((("external_condition", "open", conditional, plain_boundary),
                     ("direct_question", "open", scenario["question"], ())))
    return profiles


def build_transfer(corpus: list[dict], development: list[dict]) -> tuple:
    used_names = {scenario["name"] for scenario in development}
    used_events = {label for scenario in development for label, _ in scenario["events"]}
    groups, rows, gold, active = [], [], {}, set()
    assert len(corpus) == 2
    for revision, scenario in enumerate(corpus, 76):
        assert scenario["name"] not in used_names
        used_names.add(scenario["name"])
        events = tuple(map(tuple, scenario["events"]))
        assert len(events) == 2 and set(dict(events).values()) == {"asserted", "revoked"}
        assert used_events.isdisjoint(dict(events))
        used_events.update(dict(events))
        labels = {status: label for label, status in events}
        forward = labels["revoked"], labels["asserted"]
        for key, status, sentence, subject in transfer_profiles(scenario, events, forward):
            name = f"{scenario['name']}/{key}"
            if status == "asserted":
                active.add(name)
            frames = {status: {"sentences": [sentence]}, "revoked": {"sentences": [scenario["revoked"]]}}
            config, pairs = fixtures({**scenario, "frames": frames}, revision, events)
            groups.append(({**config, "name": name}, pairs))
            for frame_status, before, boundary in ((status, forward, subject), ("revoked", forward[::-1], ())):
                text, = frames[frame_status]["sentences"]
                tokens, refs = relation_tokens(text, events)
                expected_order = before if text.startswith("Nach ") else before[::-1]
                assert refs == expected_order
                assert resolve(events, edges(((frame_status != "open", before),))) == frame_status
                gold[name, frame_status] = frame_status
                rows.append((name, frame_status, events, tokens, before, boundary))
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

    arms = {arm: {} for arm in ARMS}
    for name, status, events, tokens, before, subject in rows:
        for arm, asserted in predictions(tokens, subject).items():
            observed = resolve(events, edges(((asserted, before),)))
            if observed != status:
                print(f"status_error / {arm} / {name}: {observed}/{status}")
            arms[arm][name, status] = observed

    totals = {}
    for arm, statuses in arms.items():
        exact = sum(status == observed for (_, status), observed in statuses.items())
        print(f"frames_total / {arm}: status_exact={exact}/{len(rows)}")
        for kind in KINDS:
            asides = [name for name in sorted(active) if name.endswith(f"/{kind}/aside")]
            complete = sum(statuses[name, "asserted"] == "asserted"
                           and statuses[name.removesuffix("/aside") + "/relation", "open"] == "open"
                           for name in asides)
            print(f"contrasts / {arm} / {kind}: {complete}/{len(asides)}")
        totals[arm] = summarize(display(arm, groups, passage_decisions(groups, statuses)), active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")

    selected, controls = totals["relative_commas"]
    baseline, _ = totals["independent"]
    choice_gain = selected["supported_choice"] - baseline["supported_choice"]
    criterion = (choice_gain > 0 and controls["decided_pairs"] == CONTROL_PAIRS
                 and all(counts["unsupported_binding"] == counts["unjustified_choice"] == 0
                         for counts in totals["relative_commas"]))
    print(f"relative_commas_vs_independent: choice_gain={choice_gain} criterion_met={criterion}")


if __name__ == "__main__":
    main()
