"""Compare length and cue rules for source asides with fixed retrieval."""

import json
from functools import partial
from hashlib import sha256

from rw10_sorter_neutral_aside_audit import CONDITIONS as DEVELOPMENT_CONDITIONS
from rw10_sorter_neutral_aside_audit import CORPUS as DEVELOPMENT
from rw10_sorter_neutral_aside_audit import aside_boundary, build_transfer, neutral_aside, profiles
from rw10_sorter_relation_extraction_audit import TOKEN, display, passage_decisions, resolve, summarize
from rw10_sorter_relation_scope_audit import edges, relation_tokens
from rw10_sorter_temporal_coordination_audit import coordinated_filter


CORPUS = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-quelleneinschuebe.json")
KINDS = ("plain", "short_source", "source_7", "source_8")
CONDITIONS = ("known_condition_7", "fresh_condition_7", "known_condition_8", "fresh_condition_8")
KNOWN_RESTRICTIONS = {(adverb.casefold(), "bei") for adverb in ("nur", "ausschließlich")}
ACTIVE_PAIRS, CONTROL_PAIRS = 256, 576


def longer_source(words: tuple[str, ...]) -> bool:
    return (2 <= len(words) <= 8 and words[0] == "laut" and all(word.isalpha() for word in words[1:]))


def length_aside(words: tuple[str, ...]) -> bool:
    return neutral_aside(words) or longer_source(words)


def cue_aside(words: tuple[str, ...]) -> bool:
    return length_aside(words) and not KNOWN_RESTRICTIONS.intersection(zip(words, words[1:]))


def predictions(tokens: tuple[str, ...], marked: tuple[str, ...]) -> dict[str, bool]:
    return {arm: coordinated_filter(tokens, partial(aside_boundary, neutral=rule))
            for arm, rule in (("baseline", neutral_aside), ("length", length_aside),
                              ("cue", cue_aside), ("marked", marked.__eq__))}


def check_development(development: list[dict]) -> None:
    checked = 0
    observed_cues = set()
    for scenario in development:
        events = tuple(map(tuple, scenario["events"]))
        labels = {status: word for word, status in events}
        forward = labels["revoked"], labels["asserted"]
        for kind, status, sentence, marked in profiles(scenario, events, forward):
            if not (kind.startswith("new_aside/") or kind in DEVELOPMENT_CONDITIONS):
                continue
            tokens, _ = relation_tokens(sentence, events)
            observed = predictions(tokens, marked)
            assert observed == {"baseline": False, "length": kind == "source_condition", "cue": False,
                                "marked": status == "asserted"}
            if kind == "source_condition":
                words = TOKEN.findall(scenario[kind].casefold())
                observed_cues.update(KNOWN_RESTRICTIONS.intersection(zip(words, words[1:])))
            print(f"development / {scenario['name']} / {kind}: {observed}")
            checked += 1
    assert checked == 10 and observed_cues == KNOWN_RESTRICTIONS


def transfer_profiles(scenario: dict, events: tuple, forward: tuple[str, str]):
    for kind in (*KINDS[1:], *CONDITIONS):
        words = TOKEN.findall(scenario[kind].casefold())
        length = 2 if kind == "short_source" else int(kind[-1])
        assert len(words) == length and words[0] == "laut" and all(word.isalpha() for word in words)
    yield from profiles(scenario, events, forward, kinds=KINDS, conditions=CONDITIONS, neutral_kinds=KINDS[1:])


def main() -> None:
    payload, development_payload = CORPUS.read_bytes(), DEVELOPMENT.read_bytes()
    for path, data in ((CORPUS, payload), (DEVELOPMENT, development_payload)):
        print(f"sha256 / {path.name}: {sha256(data).hexdigest()}")
    development = json.loads(development_payload)
    check_development(development)
    groups, rows, gold, active = build_transfer(json.loads(payload), development, profile_builder=transfer_profiles,
                                                first_revision=80)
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
        for form in ("known_condition", "fresh_condition"):
            conditions = [observed for (name, status), observed in statuses.items()
                          if status == "open" and name.split("/")[-1].startswith(form)]
            print(f"conditions / {arm} / {form}: {conditions.count('open')}/{len(conditions)}")
        totals[arm] = summarize(display(arm, groups, passage_decisions(groups, statuses)), active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")

    for arm in ("cue", "marked"):
        selected = totals[arm]
        gain = selected[0]["supported_choice"] - totals["baseline"][0]["supported_choice"]
        safe = (selected[1]["decided_pairs"] == CONTROL_PAIRS
                and all(row["unsupported_binding"] == row["unjustified_choice"] == 0 for row in selected))
        complete = selected[0]["decided_pairs"] == ACTIVE_PAIRS
        print(f"{arm}_vs_baseline: choice_gain={gain} safe={safe} complete={complete} "
              f"criterion_met={safe and (complete if arm == 'marked' else gain > 0)}")


if __name__ == "__main__":
    main()
