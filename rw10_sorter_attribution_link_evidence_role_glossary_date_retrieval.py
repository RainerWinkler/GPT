"""Compare gated and unconditional retrieval of glossary reference dates."""

import argparse
from collections import Counter
from datetime import date
from functools import partial

from rw10_sorter_attribution_link_evidence_role_glossary_deadlines import (
    CORPUS as BASE_DEADLINES, UNTIL, select_dated_revision,
)
from rw10_sorter_attribution_link_evidence_role_glossary_formulas import formula_candidates
from rw10_sorter_attribution_link_evidence_role_glossary_scope import (
    QUOTE_SPAN, REFERENCE, comparison_setup, evaluate_scenario, load,
)


PROFILES = BASE_DEADLINES.with_name("2027-01-01-rw-10-glossardatumsabruf.json")
STORE = BASE_DEADLINES.with_name("2027-01-01-rw-10-glossardatumsspeicher.json")
TARGETED, ALWAYS, NONE = "targeted", "always", "no_retrieval"
POLICIES = (TARGETED, ALWAYS, NONE)
ARMS = (*POLICIES, REFERENCE)


def read_metadata(anchor, *, queries, reverse_records):
    queries.append(anchor)
    records = load(STORE).get(anchor, [])
    return reversed(records) if reverse_records else records


def resolve_reference_date(records, note_id):
    stamps = set()
    for row in records:
        if row["note_id"] != note_id or row["field"] != "reference_date":
            continue
        value = row["value"]
        try:
            stamp = date.fromisoformat(value)
        except ValueError:
            return None, "invalid"
        if stamp.isoformat() != value:
            return None, "invalid"
        stamps.add(stamp)
    if not stamps:
        return None, "missing"
    if len(stamps) > 1:
        return None, "conflict"
    return stamps.pop(), "resolved"


def reference_date_for(arm, notice, note_id, anchor, read):
    needs_date = any(UNTIL.search(clause) for clause, _ in formula_candidates(notice, scoped=True))
    if arm == ALWAYS or (arm == TARGETED and needs_date):
        return resolve_reference_date(read(anchor), note_id)
    return None, "skipped"


def main(reverse_records):
    profiles = load(PROFILES)["profiles"]
    notices = load(BASE_DEADLINES)["notices"]
    assert len(profiles) == len({spec["anchor"] for spec in profiles.values()}) == 17
    assert set(spec["notice"] for spec in profiles.values()) == set(notices)
    assert sum(spec["needs_date"] for spec in profiles.values()) == 14
    assert sum(spec["needs_date"] and spec["revision"] is not None for spec in profiles.values()) == 5

    revisions, aliases, edit, inputs = comparison_setup(reverse_records)
    fields = {arm: Counter() for arm in ARMS}
    states = {arm: Counter() for arm in ARMS}
    reads = Counter()
    date_status = {arm: Counter() for arm in POLICIES}
    audit_ok = True
    complete = dict.fromkeys(ARMS, True)

    for name, spec in profiles.items():
        notice = notices[spec["notice"]]
        visible = QUOTE_SPAN.sub("⟦Zitat⟧", notice)
        selectors = {}
        for arm in POLICIES:
            queries = []
            stamp, status = reference_date_for(
                arm, visible, spec["note_id"], spec["anchor"],
                partial(read_metadata, queries=queries, reverse_records=reverse_records),
            )
            reads[arm] += len(queries)
            date_status[arm][status] += 1
            actual_date = stamp.isoformat() if stamp else None
            requested = arm == ALWAYS or (arm == TARGETED and spec["needs_date"])
            expected = ([spec["anchor"]], spec["date_status"], spec["date"]) if requested else ([], "skipped", None)
            audit_ok &= (queries, status, actual_date) == expected
            selectors[arm] = partial(select_dated_revision, reference_date=stamp)
            print(f"date_retrieval / {name} / {arm}: queries={queries} status={status} date={actual_date}")

        binding, result, chosen = evaluate_scenario(
            name, {**spec, "notice": notice}, revisions=revisions, aliases=aliases, edit=edit,
            inputs=inputs, selectors=selectors, label="date_decisions",
        )
        for arm in ARMS:
            fields[arm].update(binding[arm, name])
            states[arm].update(result[arm])
            complete[arm] &= (binding[arm, name] == binding[REFERENCE, name]
                              and result[arm] == result[REFERENCE]
                              and chosen[arm] == chosen[REFERENCE])

    for arm in ARMS:
        print(f"date_summary / {arm}: reads={reads[arm]} date_status={dict(date_status.get(arm, {}))} "
              f"fields={dict(fields[arm])} states={dict(states[arm])}")
    gain = fields[TARGETED]["correct_rows"] - fields[NONE]["correct_rows"]
    selection_gain = states[TARGETED]["selection"] - states[NONE]["selection"]
    safe = all(
        fields[arm]["unfounded_rows"] == 0
        and not any(states[arm][key] for key in ("evidence_wrong_status", "unsupported", "alias_unneeded"))
        for arm in ARMS
    )
    criterion = (audit_ok and all(complete[arm] for arm in (TARGETED, ALWAYS, REFERENCE)) and safe
                 and [reads[arm] for arm in ARMS] == [14, 17, 0, 0]
                 and gain == 320 and selection_gain == 480)
    print(f"date_summary / criterion_met={criterion} audit_ok={audit_ok} profile_match={complete} "
          f"safe={safe} binding_gain={gain} selection_gain={selection_gain}")
    return criterion


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse-records", action="store_true")
    raise SystemExit(0 if main(parser.parse_args().reverse_records) else 1)
