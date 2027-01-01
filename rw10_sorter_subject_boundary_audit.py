"""Compare auxiliary search and supplied subject boundaries with fixed time directions."""

import json
from functools import partial
from hashlib import sha256

from rw10_sorter_relation_extraction_audit import TOKEN, display, fixtures, passage_decisions, resolve, summarize
from rw10_sorter_relation_scope_audit import edges, relation_tokens
from rw10_sorter_temporal_coordination_audit import (
    CORPUS as DEVELOPMENT,
    RULES,
    SCOPE_MARKERS,
    comma_boundary,
    coordinated_filter,
    has_relation,
    independent_boundary,
)


CORPUS = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-satzgliedgrenze.json")
AUXILIARIES = {"ist", "sind", "war", "waren", "hat", "haben", "wurde", "wurden"}
DEVELOPMENT_SUBJECTS = {
    "Hubjournal": "die abnahme aus der @",
    "Rastjournal": "die letzte freigabe aus der @",
}
ACTIVE_PAIRS, CONTROL_PAIRS = 192, 256


def extended_boundary(left: tuple[str, ...], right: tuple[str, ...], subject: tuple[str, ...] | None) -> bool:
    if independent_boundary(left, right):
        return True
    if not (comma_boundary(left, right) and has_relation(right) and "ob" in left
            and SCOPE_MARKERS.isdisjoint(left) and right[0] in {"der", "die", "das"}):
        return False
    if subject is None:
        end = next((index for index, word in enumerate(right) if word in AUXILIARIES), len(right))
    else:
        if not subject or right[:len(subject)] != subject:
            return False
        end = len(subject)
    return right.index("@") < end < right.index("nach") and right[end] in AUXILIARIES


def predictions(tokens: tuple[str, ...], subject: tuple[str, ...]) -> dict[str, bool]:
    return {
        "independent": RULES["independent"](tokens),
        "next_auxiliary": coordinated_filter(tokens, partial(extended_boundary, subject=None)),
        "given_subject": coordinated_filter(tokens, partial(extended_boundary, subject=subject)),
    }


def check_development(development: list[dict]) -> None:
    assert len(development) == 2
    for scenario in development:
        tokens, _ = relation_tokens(scenario["long_subject"], tuple(map(tuple, scenario["events"])))
        subject = tuple(DEVELOPMENT_SUBJECTS[scenario["name"]].split())
        right = tokens[tokens.index("und") + 1:]
        assert right[:len(subject)] == subject and right[len(subject)] in AUXILIARIES
        observed = predictions(tokens, subject)
        assert observed == {"independent": False, "next_auxiliary": True, "given_subject": True}
        print(f"development / {scenario['name']}: {observed}")


def check_contrasts(scenario: dict, events: tuple, forward: tuple[str, str]) -> tuple[list, tuple[str, ...]]:
    profiles = []
    plain_subject, plain_aside = (), ()
    assert [case["kind"] for case in scenario["contrasts"]] == ["plain", "relative"]
    for case in scenario["contrasts"]:
        kind = case["kind"]
        subject = tuple("@" if word == forward[1] else word for word in TOKEN.findall(case["subject"].casefold()))
        assert subject.count("@") == 1 and "nach" not in subject
        if kind == "plain":
            assert AUXILIARIES.isdisjoint(subject) and "," not in subject
        else:
            assert subject[:len(plain_subject)] == plain_subject
            insertion = subject[len(plain_subject):]
            assert insertion[0] == insertion[-1] == "," and insertion.count(",") == 2
            assert sum(word in AUXILIARIES for word in insertion) == 1
        aside, relation = case["aside"], case["relation"]
        first, first_refs = relation_tokens(aside, events)
        second, second_refs = relation_tokens(relation, events)
        assert first_refs == second_refs == forward[::-1]
        assert first.count("und") == second.count("und") == 1
        start = first.index("und") + 1
        end = start + len(subject)
        assert first[start:end] == second[start:end] == subject
        assert first[end] in AUXILIARIES and second[end] == "nach"
        assert second == first[:end] + first[end + 1:-1] + (first[end], first[-1])
        if kind == "plain":
            plain_subject, plain_aside = subject, first
        else:
            assert first[:end - len(insertion)] + first[end:] == plain_aside
        profiles.extend(((f"{kind}/aside", "asserted", aside, subject),
                         (f"{kind}/relation", "open", relation, subject)))
    return profiles, plain_subject


def build_transfer(corpus: list[dict], development: list[dict]) -> tuple:
    used_names = {scenario["name"] for scenario in development}
    used_events = {label for scenario in development for label, _ in scenario["events"]}
    groups, rows, gold, active = [], [], {}, set()
    assert len(corpus) == 2
    for revision, scenario in enumerate(corpus, 74):
        assert scenario["name"] not in used_names
        used_names.add(scenario["name"])
        events = tuple(map(tuple, scenario["events"]))
        assert len(events) == 2 and set(dict(events).values()) == {"asserted", "revoked"}
        assert used_events.isdisjoint(dict(events))
        used_events.update(dict(events))
        labels = {status: label for label, status in events}
        forward = labels["revoked"], labels["asserted"]
        profiles, plain_subject = check_contrasts(scenario, events, forward)
        profiles.extend((key, status, scenario[key], subject) for key, status, subject in
                        (("short", "asserted", ("die", "@")), ("shared_condition", "open", plain_subject),
                         ("direct_question", "open", ())))

        for key, status, sentence, subject in profiles:
            name = f"{scenario['name']}/{key}"
            if status == "asserted":
                active.add(name)
            frames = {status: {"sentences": [sentence]}, "revoked": {"sentences": [scenario["revoked"]]}}
            config, pairs = fixtures({**scenario, "frames": frames}, revision, events)
            groups.append(({**config, "name": name}, pairs))
            for frame_status, before, boundary in ((status, forward, subject), ("revoked", forward[::-1], ())):
                text, = frames[frame_status]["sentences"]
                tokens, _ = relation_tokens(text, events)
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

    arms = {arm: {} for arm in ("independent", "next_auxiliary", "given_subject")}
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
        for kind in ("plain", "relative"):
            asides = [name for name in sorted(active) if name.endswith(f"/{kind}/aside")]
            complete = sum(statuses[name, "asserted"] == "asserted"
                           and statuses[name.removesuffix("/aside") + "/relation", "open"] == "open"
                           for name in asides)
            print(f"contrasts / {arm} / {kind}: {complete}/{len(asides)}")
        totals[arm] = summarize(display(arm, groups, passage_decisions(groups, statuses)), active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")

    selected, controls = totals["given_subject"]
    baseline, _ = totals["independent"]
    choice_gain = selected["supported_choice"] - baseline["supported_choice"]
    criterion = (choice_gain > 0 and controls["decided_pairs"] == CONTROL_PAIRS
                 and all(counts["unsupported_binding"] == counts["unjustified_choice"] == 0
                         for counts in totals["given_subject"]))
    print(f"given_subject_vs_independent: choice_gain={choice_gain} criterion_met={criterion}")


if __name__ == "__main__":
    main()
