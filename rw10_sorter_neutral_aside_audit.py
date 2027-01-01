"""Compare neutral-aside detection with fixed retrieval and time directions."""

import json
from functools import partial
from hashlib import sha256

from rw10_sorter_relation_extraction_audit import TOKEN, display, fixtures, passage_decisions, resolve, summarize
from rw10_sorter_relation_scope_audit import edges, relation_tokens
from rw10_sorter_relative_subject_audit import CORPUS as DEVELOPMENT
from rw10_sorter_relative_subject_audit import comma_extension, comma_subject, transfer_profiles
from rw10_sorter_subject_boundary_audit import AUXILIARIES, extended_boundary
from rw10_sorter_temporal_coordination_audit import coordinated_filter


CORPUS = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.json")
KINDS = ("plain", "relative", "known_aside", "new_aside")
CONDITIONS = ("finite_condition", "verbless_condition", "source_condition")
ACTIVE_PAIRS, CONTROL_PAIRS = 256, 512


def neutral_aside(words: tuple[str, ...]) -> bool:
    match words:
        case "laut", source:
            return source.isalpha()
        case ("der" | "die" | "das"), role, "hat", "das", word, "vermerkt":
            return role.isalpha() and word.isalpha()
    return False


def aside_boundary(left: tuple[str, ...], right: tuple[str, ...], neutral) -> bool:
    subject = comma_subject(right, relative_only=True)
    if not subject:
        candidate = comma_subject(right, relative_only=False)
        if candidate[-1:] == (",",) and neutral(candidate[candidate.index(",") + 1:-1]):
            subject = candidate
    return extended_boundary(left, right, subject)


def predictions(tokens: tuple[str, ...], marked: tuple[str, ...]) -> dict[str, bool]:
    return {
        "relative_commas": coordinated_filter(tokens, partial(comma_extension, relative_only=True)),
        "skip_commas": coordinated_filter(tokens, partial(comma_extension, relative_only=False)),
        "text_aside": coordinated_filter(tokens, partial(aside_boundary, neutral=neutral_aside)),
        "marked_aside": coordinated_filter(tokens, partial(aside_boundary, neutral=marked.__eq__)),
    }


def check_development(development: list[dict]) -> None:
    assert len(development) == 2
    profiles = 0
    for scenario in development:
        events = tuple(map(tuple, scenario["events"]))
        labels = {status: word for word, status in events}
        forward = labels["revoked"], labels["asserted"]
        for key, status, sentence, _ in transfer_profiles(scenario, events, forward):
            if not (key.startswith("parenthetical/") or key == "external_condition"):
                continue
            marked = tuple(TOKEN.findall(scenario["parenthetical"].casefold())) if key.startswith("parenthetical/") else ()
            tokens, _ = relation_tokens(sentence, events)
            observed = predictions(tokens, marked)
            assert observed == {
                "relative_commas": False,
                "skip_commas": status == "asserted" or key == "external_condition",
                "text_aside": status == "asserted",
                "marked_aside": status == "asserted",
            }
            profiles += 1
            print(f"development / {scenario['name']} / {key}: {observed}")
    assert profiles == 6


def profiles(scenario: dict, events: tuple, forward: tuple[str, str], *,
             kinds=KINDS, conditions=CONDITIONS, neutral_kinds=("known_aside", "new_aside")):
    prefix, subject, auxiliary, predicate = (scenario[key] for key in ("prefix", "subject", "auxiliary", "predicate"))
    assert auxiliary in AUXILIARIES
    plain, _ = relation_tokens(f"{prefix} {subject} {auxiliary} {predicate}.", events)
    assert plain.count("und") == 1
    cut = plain.index("und") + 1 + len(TOKEN.findall(subject))
    assert plain[cut] == auxiliary and plain.index("@") < cut < plain.index("nach")
    for kind in (*kinds, *conditions):
        phrase = "" if kind == "plain" else scenario[kind]
        words = tuple(TOKEN.findall(phrase.casefold()))
        assert not {",", "nach", "und"}.intersection(words)
        insertion = (",", *words, ",") if words else ()
        lead = f"{prefix} {subject}, {phrase}," if words else f"{prefix} {subject}"
        end = cut + len(insertion)
        asserted = f"{lead} {auxiliary} {predicate}."
        first, refs = relation_tokens(asserted, events)
        assert refs == forward[::-1] and first == plain[:cut] + insertion + plain[cut:]
        if kind in conditions:
            yield kind, "open", asserted, ()
            continue

        opened = f"{lead} {predicate} {auxiliary}."
        second, second_refs = relation_tokens(opened, events)
        assert second_refs == refs and second[end] == "nach"
        assert second == first[:end] + first[end + 1:-1] + (auxiliary, first[-1])
        marked = words if kind in neutral_kinds else ()
        yield f"{kind}/assertion", "asserted", asserted, marked
        yield f"{kind}/question", "open", opened, marked

    question, refs = relation_tokens(scenario["question"], events)
    assert question[-1] == "?" and refs == forward[::-1]
    yield "direct_question", "open", scenario["question"], ()


def build_transfer(corpus: list[dict], development: list[dict], *, profile_builder=profiles, first_revision=78) -> tuple:
    used_names = {scenario["name"] for scenario in development}
    used_events = {label for scenario in development for label, _ in scenario["events"]}
    groups, rows, gold, active = [], [], {}, set()
    assert len(corpus) == 2
    for revision, scenario in enumerate(corpus, first_revision):
        assert scenario["name"] not in used_names
        used_names.add(scenario["name"])
        events = tuple(map(tuple, scenario["events"]))
        assert len(events) == 2 and set(dict(events).values()) == {"asserted", "revoked"}
        assert used_events.isdisjoint(dict(events))
        used_events.update(dict(events))
        labels = {status: label for label, status in events}
        forward = labels["revoked"], labels["asserted"]
        for key, status, sentence, marked in profile_builder(scenario, events, forward):
            name = f"{scenario['name']}/{key}"
            if status == "asserted":
                active.add(name)
            frames = {status: {"sentences": [sentence]}, "revoked": {"sentences": [scenario["revoked"]]}}
            config, pairs = fixtures({**scenario, "frames": frames}, revision, events)
            groups.append(({**config, "name": name}, pairs))
            for frame_status, before, neutral in ((status, forward, marked), ("revoked", forward[::-1], ())):
                text, = frames[frame_status]["sentences"]
                tokens, refs = relation_tokens(text, events)
                expected_order = before if text.startswith("Nach ") else before[::-1]
                assert refs == expected_order
                assert resolve(events, edges(((frame_status != "open", before),))) == frame_status
                gold[name, frame_status] = frame_status
                rows.append((name, frame_status, events, tokens, before, neutral))
    return groups, rows, gold, active


def safe(counts: tuple) -> bool:
    return (counts[1]["decided_pairs"] == CONTROL_PAIRS
            and all(row["unsupported_binding"] == row["unjustified_choice"] == 0 for row in counts))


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

    arms = {}
    for name, status, events, tokens, before, marked in rows:
        for arm, asserted in predictions(tokens, marked).items():
            observed = resolve(events, edges(((asserted, before),)))
            if observed != status:
                print(f"status_error / {arm} / {name}: {observed}/{status}")
            arms.setdefault(arm, {})[name, status] = observed

    totals = {}
    for arm, statuses in arms.items():
        exact = sum(status == observed for (_, status), observed in statuses.items())
        print(f"frames_total / {arm}: status_exact={exact}/{len(rows)}")
        for kind in KINDS:
            names = [name for name in sorted(active) if name.endswith(f"/{kind}/assertion")]
            complete = sum(statuses[name, "asserted"] == "asserted"
                           and statuses[name.removesuffix("/assertion") + "/question", "open"] == "open"
                           for name in names)
            print(f"contrasts / {arm} / {kind}: {complete}/{len(names)}")
        totals[arm] = summarize(display(arm, groups, passage_decisions(groups, statuses)), active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")

    marked = totals["marked_aside"]
    print(f"marked_aside_complete={safe(marked) and marked[0]['decided_pairs'] == ACTIVE_PAIRS}")
    selected = totals["text_aside"]
    choice_gain = selected[0]["supported_choice"] - totals["relative_commas"][0]["supported_choice"]
    print(f"text_aside_vs_relative_commas: choice_gain={choice_gain} criterion_met={choice_gain > 0 and safe(selected)}")


if __name__ == "__main__":
    main()
