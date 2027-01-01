"""Compare a supplied source-phrase span with whole-aside annotation."""

import json
from functools import partial
from hashlib import sha256

from rw10_sorter_neutral_aside_audit import aside_boundary, build_transfer, neutral_aside, profiles
from rw10_sorter_relation_extraction_audit import TOKEN, display, passage_decisions, resolve, summarize
from rw10_sorter_relation_scope_audit import edges, relation_tokens
from rw10_sorter_source_aside_audit import CORPUS as DEVELOPMENT, KNOWN_RESTRICTIONS, cue_aside, transfer_profiles
from rw10_sorter_temporal_coordination_audit import coordinated_filter


CORPUS = DEVELOPMENT.with_name("2027-01-01-rw-10-sortierbahn-quellenphrase.json")
KINDS = ("plain", "short_source", "internal_cue", "internal_bare", "neutral_extra")
CONDITIONS = ("external_cue", "external_bare", "external_before")
DEVELOPMENT_SPANS = {
    "short_source": (0, 2), "source_7": (0, 7), "source_8": (0, 8),
    "known_condition_7": (0, 2), "fresh_condition_7": (0, 2),
    "known_condition_8": (0, 4), "fresh_condition_8": (0, 4),
}
ACTIVE_PAIRS, CONTROL_PAIRS = 320, 576


def matches_source(words: tuple[str, ...], span: tuple[int, int] | None) -> bool:
    return words[:1] == ("laut",) and span == (0, len(words))


def predictions(tokens: tuple[str, ...], marked: tuple[str, ...], span: tuple[int, int] | None) -> dict[str, bool]:
    return {arm: coordinated_filter(tokens, partial(aside_boundary, neutral=rule))
            for arm, rule in (("baseline", neutral_aside), ("cue", cue_aside),
                              ("source_span", partial(matches_source, span=span)), ("marked", marked.__eq__))}


def check_development(development: list[dict]) -> None:
    checked = 0
    for scenario in development:
        events = tuple(map(tuple, scenario["events"]))
        labels = {status: word for word, status in events}
        for key, status, sentence, marked in transfer_profiles(scenario, events, (labels["revoked"], labels["asserted"])):
            kind = key.split("/")[0]
            if kind not in DEVELOPMENT_SPANS:
                continue
            span = DEVELOPMENT_SPANS[kind]
            words = TOKEN.findall(scenario[kind].casefold())
            assert 0 < span[1] <= len(words) and words[0] == "laut"
            tokens, _ = relation_tokens(sentence, events)
            observed = predictions(tokens, marked, span)
            assert observed == {
                "baseline": kind == "short_source" and status == "asserted",
                "cue": status == "asserted" or kind.startswith("fresh_condition"),
                "source_span": status == "asserted",
                "marked": status == "asserted",
            }, (scenario["name"], key, observed)
            checked += 1
    assert checked == 20
    print(f"development_frames_checked={checked}")


def span_profiles(scenario: dict, events: tuple, forward: tuple[str, str]):
    spans = scenario["source_spans"]
    assert set(spans) == set(KINDS[1:] + CONDITIONS)
    for kind, (start, end) in spans.items():
        words = tuple(TOKEN.findall(scenario[kind].casefold()))
        assert len(words) == (2 if kind == "short_source" else 8) and all(word.isalpha() for word in words)
        assert words.count("laut") == 1 and 0 <= start < end <= len(words) and words[start] == "laut"
        source, residual = words[start:end], words[:start] + words[end:]
        assert ("bei" in source) == (kind in {"internal_cue", "internal_bare", "neutral_extra"})
        assert ("bei" in residual) == (kind in CONDITIONS)
        assert words.count("bei") == (kind != "short_source")
        assert bool(KNOWN_RESTRICTIONS.intersection(zip(words, words[1:]))) == (kind in {"internal_cue", "external_cue"})
        assert bool(residual) == (kind == "neutral_extra" or kind in CONDITIONS)
        assert (start > 0) == (kind in {"external_before", "neutral_extra"})
        print(f"annotation / {scenario['name']} / {kind}: source={' '.join(source)!r} residual={' '.join(residual)!r}")
    yield from profiles(scenario, events, forward, kinds=KINDS, conditions=CONDITIONS, neutral_kinds=KINDS[1:])


def main() -> None:
    payload, development_payload = CORPUS.read_bytes(), DEVELOPMENT.read_bytes()
    for path, data in ((CORPUS, payload), (DEVELOPMENT, development_payload)):
        print(f"sha256 / {path.name}: {sha256(data).hexdigest()}")
    corpus, development = json.loads(payload), json.loads(development_payload)
    check_development(development)
    groups, rows, gold, active = build_transfer(corpus, development, profile_builder=span_profiles, first_revision=82)
    reference = display("structured", groups, passage_decisions(groups, gold))
    for counts in reference.values():
        assert counts["raw_pairs"] == counts["decided_pairs"] == 32
        assert counts["unsupported_binding"] == counts["unjustified_choice"] == counts["omitted_choice"] == 0
    assert tuple(counts["decided_pairs"] for counts in summarize(reference, active)) == (ACTIVE_PAIRS, CONTROL_PAIRS)
    print("reference_checks=passed")

    spans = {scenario["name"]: scenario["source_spans"] for scenario in corpus}
    arms = {}
    for name, status, events, tokens, before, marked in rows:
        scenario, kind, *_ = name.split("/")
        span = tuple(spans[scenario][kind]) if "laut" in tokens else None
        for arm, asserted in predictions(tokens, marked, span).items():
            observed = resolve(events, edges(((asserted, before),)))
            if observed != status:
                print(f"status_error / {arm} / {name}: {observed}/{status}")
            arms.setdefault(arm, {})[name, status] = observed

    totals = {}
    for arm, statuses in arms.items():
        exact = sum(status == observed for (_, status), observed in statuses.items())
        print(f"frames_total / {arm}: status_exact={exact}/{len(rows)}")
        for kind in KINDS:
            complete = sum(statuses[f"{scenario}/{kind}/assertion", "asserted"] == "asserted"
                           and statuses[f"{scenario}/{kind}/question", "open"] == "open" for scenario in spans)
            print(f"contrasts / {arm} / {kind}: {complete}/{len(spans)}")
        for kind in CONDITIONS:
            opened = sum(statuses[f"{scenario}/{kind}", "open"] == "open" for scenario in spans)
            print(f"conditions / {arm} / {kind}: {opened}/{len(spans)}")
        totals[arm] = summarize(display(arm, groups, passage_decisions(groups, statuses)), active)
        for split, counts in zip(("active", "control"), totals[arm], strict=True):
            print(f"total / {arm} / {split}: {dict(sorted(counts.items()))}")

    baseline, _ = totals["baseline"]
    for arm in ("cue", "source_span", "marked"):
        selected, controls = totals[arm]
        gain = selected["supported_choice"] - baseline["supported_choice"]
        safe = (controls["decided_pairs"] == CONTROL_PAIRS
                and all(row["unsupported_binding"] == row["unjustified_choice"] == 0 for row in totals[arm]))
        complete = selected["decided_pairs"] == ACTIVE_PAIRS
        print(f"{arm}_vs_baseline: choice_gain={gain} safe={safe} complete={complete} "
              f"criterion_met={safe and (complete if arm == 'marked' else gain > 0)}")


if __name__ == "__main__":
    main()
