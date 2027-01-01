"""Evaluate a learned selector for reference dates in metadata prose."""

import argparse
import re
from collections import Counter
from functools import partial

import torch

from rw10_sorter_attribution_link_evidence_role_glossary_date_exclusion import (
    CORPUS as HISTORICAL, EXCLUSION, checked_cases as historical_cases, exclusion_metadata,
)
from rw10_sorter_attribution_link_evidence_role_glossary_date_text import (
    BASE_DEADLINES, DATE, FIELD, FIELD_WORD, PROFILES, STRUCTURED, evaluate_date_cases, text_metadata,
)
from rw10_sorter_attribution_link_evidence_role_glossary_scope import load
from rw10_sorter_directory_note_pilot import encode


CORPUS = PROFILES.with_name("2027-01-01-rw-10-glossardatumsselektor.json")
LEARNED = "learned"
PRESENT, ABSENT, SINGLE = "new_present", "new_absent_matched", "new_absent_single"
NEW_GROUPS = (PRESENT, ABSENT, SINGLE)
TEST_GROUPS = (*NEW_GROUPS, "historical_recognized", "historical_paraphrased", "historical_controls")
TRAIN_DATE = "2096-03-27"


def render(template, value):
    assert template.count("{date}") == 1 and template.endswith(".") and ". " not in template
    sentence = template.format(date=value)
    assert DATE.findall(sentence) == [value]
    return sentence


def sentence_features(sentence):
    words = re.findall(r"[^\W\d_]+", DATE.sub(" ", sentence).casefold())
    features = {("word", word) for word in words}
    for word in words:
        marked = "^" + word + "$"
        features.update(("char", marked[start:start + size])
                        for size in (3, 4, 5) for start in range(len(marked) - size + 1))
    return features


def split_examples(corpus):
    train, calibration = (
        [(render(template, TRAIN_DATE), role == "reference")
         for role in ("reference", "other") for template in corpus[split][role]]
        for split in ("train", "calibration")
    )
    test = {render(family[role], TRAIN_DATE) for family in corpus["test"].values()
            for role in ("reference", "replacement", "swapped_side", "fixed_side")}
    signatures = [{tuple(re.findall(r"\w+", DATE.sub("", text).casefold())) for text in sentences}
                  for sentences in ([text for text, _ in train], [text for text, _ in calibration], test)]
    assert [len(split) for split in signatures] == [24, 10, 13]
    assert len(set.union(*signatures)) == sum(map(len, signatures))
    assert Counter(gold for _, gold in train) == {True: 12, False: 12}
    assert Counter(gold for _, gold in calibration) == {True: 4, False: 6}
    return train, calibration


def fit(train, calibration, *, extract_features=sentence_features, label="date_selector_fit"):
    features = sorted(set().union(*(extract_features(text) for text, _ in train)))
    vocabulary = {feature: index for index, feature in enumerate(features)}
    inputs = encode([text for text, _ in train], extract_features, vocabulary)
    targets = torch.tensor([float(gold) for _, gold in train])
    model = torch.nn.Linear(len(vocabulary), 1)
    torch.nn.init.zeros_(model.weight)
    torch.nn.init.zeros_(model.bias)
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.03)
    for _ in range(100):
        optimizer.zero_grad()
        loss = torch.nn.functional.binary_cross_entropy_with_logits(model(inputs).flatten(), targets)
        loss.backward()
        optimizer.step()

    @torch.inference_mode()
    def scores(sentences):
        return model(encode(sentences, extract_features, vocabulary)).flatten().sigmoid().tolist()

    cal_scores = list(zip(scores([text for text, _ in calibration]),
                          [gold for _, gold in calibration], strict=True))
    threshold = max(0.5, max(score for score, gold in cal_scores if not gold))
    cal_accepted = Counter(gold for score, gold in cal_scores if score > threshold)
    cal_total = Counter(gold for _, gold in cal_scores)
    train_correct = sum((score > 0.5) == gold for score, (_, gold)
                        in zip(scores([text for text, _ in train]), train, strict=True))
    print(f"{label} / features={len(vocabulary)} parameters={len(vocabulary) + 1} "
          f"train_correct={train_correct}/{len(train)} threshold={threshold:.9f} "
          f"cal_positive={cal_accepted[True]}/{cal_total[True]} "
          f"cal_negative={cal_accepted[False]}/{cal_total[False]}")
    for number, (score, gold) in enumerate(cal_scores, 1):
        print(f"{label} / calibration={number} score={score:.9f} "
              f"reference={gold} accepted={score > threshold}")
    return scores, threshold, cal_accepted[True]


def test_cases(families, profiles):
    cases = []
    for name, family in families.items():
        specs = [profiles[profile] for profile in family["profiles"]]
        assert all(spec["date_status"] == "resolved" and spec["needs_date"] for spec in specs)
        assert specs[0]["revision"] is not None and specs[1]["revision"] is None
        assert specs[0]["notice"] == specs[1]["notice"]
        first, second = [spec["date"] for spec in specs]
        fixed = render(family["fixed_side"], "2027-01-12")
        missing = {**specs[0], "anchor": profiles["missing"]["anchor"], "date_status": "missing",
                   "date": None, "revision": None, "expected": "open"}
        replacement = render(family["replacement"], first)
        for profile, spec, other in zip(family["profiles"], specs, (second, first), strict=True):
            reference = render(family["reference"], spec["date"])
            side = render(family["swapped_side"], other)
            sentences = (reference, fixed, side)
            for order, ordered in (("forward", sentences), ("reverse", sentences[::-1])):
                text = " ".join(ordered)
                assert len(set(DATE.findall(text))) == 3 and not FIELD.search(text)
                cases.append((f"{name}/{profile}/{order}", PRESENT, spec, text))
                if spec is specs[0]:
                    absent = text.replace(reference, replacement)
                    assert absent != text and not FIELD.search(absent)
                    assert DATE.findall(absent) == DATE.findall(text)
                    cases.append((f"{name}/matched/{order}", ABSENT, missing, absent))
        cases.append((f"{name}/single", SINGLE, missing, replacement))
    assert Counter(group for _, group, _, _ in cases) == {PRESENT: 16, ABSENT: 8, SINGLE: 4}
    return cases


def learned_values(text, scores, threshold):
    sentences = [sentence for sentence in text.removesuffix(".").split(". ") if DATE.search(sentence)]
    if not sentences:
        return []
    return [value for sentence, score in zip(sentences, scores(sentences), strict=True)
            if score > threshold for value in DATE.findall(sentence)]


def main(reverse_records):
    torch.manual_seed(0)
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)

    corpus = load(CORPUS)
    profiles = load(PROFILES)["profiles"]
    cases = test_cases(corpus["test"], profiles)
    cases += [(f"historical/{name}", f"historical_{group}", spec, text)
              for name, group, spec, text in historical_cases(load(HISTORICAL), profiles)]
    assert len(cases) == len({name for name, *_ in cases}) == 52
    assert sum(spec["needs_date"] for _, _, spec, _ in cases) == 51

    scores, threshold, calibration_positive = fit(*split_examples(corpus))
    for name, family in corpus["test"].items():
        roles = ("reference", "replacement", "swapped_side", "fixed_side")
        candidates = [render(family[role], TRAIN_DATE) for role in roles]
        for role, score in zip(roles, scores(candidates), strict=True):
            print(f"date_selector_sentence / {name} / {role}: score={score:.9f} "
                  f"accepted={score > threshold}")

    accepted_values = {}

    def read_learned(anchor, *, queries, text, note_id):
        queries.append(anchor)
        values = learned_values(text, scores, threshold)
        accepted_values[anchor, text] = values
        return [{"note_id": note_id, "field": "reference_date", "value": value} for value in values]

    notices = load(BASE_DEADLINES)["notices"]
    readers = {FIELD_WORD: partial(text_metadata, arm=FIELD_WORD),
               EXCLUSION: exclusion_metadata, LEARNED: read_learned}
    dates, fields, states = evaluate_date_cases(cases, notices, reverse_records, readers, "date_selector")
    accepted = Counter()
    for name, group, spec, text in cases:
        values = accepted_values.get((spec["anchor"], text), [])
        accepted[group] += len(values)
        print(f"date_selector_rows / {name} / {spec['anchor']}: values={values}")
    for group in TEST_GROUPS:
        for arm in (*readers, STRUCTURED):
            print(f"date_selector_summary / {group} / {arm}: dates={dict(dates[group, arm])} "
                  f"fields={dict(fields[group, arm])} states={dict(states[group, arm])}")

    gain = states[PRESENT, LEARNED]["selection"] - states[PRESENT, FIELD_WORD]["selection"]
    safe = all(dates[group, LEARNED]["wrong_values"] == fields[group, LEARNED]["unfounded_rows"] == 0
               and not any(states[group, LEARNED][key] for key in
                           ("evidence_wrong_status", "unsupported", "alias_unneeded"))
               for group in NEW_GROUPS)
    absence = all(accepted[group] == 0 and
                  dates[group, LEARNED]["correct"] == dates[group, LEARNED]["complete_profiles"] == count
                  for group, count in ((ABSENT, 8), (SINGLE, 4)))
    recovery = calibration_positive > 0 and dates[PRESENT, LEARNED]["correct"] >= 8 and gain >= 192
    transfer = dates[PRESENT, LEARNED]["correct"] == dates[PRESENT, LEARNED]["complete_profiles"] == 16
    print(f"date_selector_summary / criterion_met={recovery and safe and absence} "
          f"recovery={recovery} safe={safe} absence={absence} transfer={transfer} gain={gain} "
          f"accepted_absent_matched={accepted[ABSENT]} accepted_absent_single={accepted[SINGLE]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-records", action="store_true")
    main(parser.parse_args().reverse_records)
