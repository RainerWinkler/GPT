"""Compare raw and annotated action boundaries with fixed quote-adoption logic."""

import re
from collections import Counter, defaultdict

from rw10_sorter_attribution_action_input import CORPUS as PREVIOUS
from rw10_sorter_attribution_approval_binding import DELIMITER, action_adopts
from rw10_sorter_attribution_approval_transfer import (
    ANNOTATIONS,
    REFERENCE_ARMS,
    TARGET_MARKER,
    approval_gate,
    evaluate,
    frame_tokens,
    load,
)
from rw10_sorter_attribution_clause_scope import cue_role
from rw10_sorter_attribution_quoted_cues import QUOTE_SPAN
from rw10_sorter_source_directory_audit import words


CORPUS = PREVIOUS.with_name("2027-01-01-rw-10-aussagestatus-handlungsgrenzen.json")
CONNECTORS = re.compile(rf"{QUOTE_SPAN.pattern}|(?P<connector>{re.escape(DELIMITER)})")
ARTICLE = r"(?:der|die|das)"
NOUN = r"[A-ZÄÖÜ]\w*"
FINITE_VERB = r"(?:übernimmt|prüft|sichtet|registriert|versiegelt)\b"
ACTION_START = re.compile(rf"{ARTICLE} {NOUN} {FINITE_VERB}")
INSERTION = re.compile(r"zwar [^,]+,")
ANNOTATED_BOUNDARY = DELIMITER + "|"
PAIRS = {"coordinated": ("adopted", "unclear"), "insertion": ("insertion_adopted", "insertion_pending")}
PROFILES = {
    "adopted": "adopted",
    "unclear": "unclear",
    "insertion_adopted": "adopted",
    "insertion_pending": "unclear",
    "mentioned": "mentioned",
    "ambiguous": "unclear",
    "transfer": "adopted",
}
ARMS = ("connector_split", "automatic_boundary", "annotated_boundary")


def automatic_actions(target, *, action_start=ACTION_START):
    actions = []
    start = 0
    for match in CONNECTORS.finditer(target):
        if match.group("connector") is None:
            continue
        if action_start.match(target, match.end()):
            actions.append(target[start:match.start()])
            start = match.end()
        elif not INSERTION.match(target, match.end()):
            return None
    actions.append(target[start:])
    return tuple(actions)


def segmentations(target, annotations):
    return {
        "connector_split": tuple(target.split(DELIMITER)),
        "automatic_boundary": automatic_actions(target),
        "annotated_boundary": annotations[target],
    }


def adoption_role(actions, outside):
    if actions is None:
        return outside
    quoted = [action for action in actions if QUOTE_SPAN.search(action)]
    if len(quoted) != 1:
        return outside
    action, = quoted
    tokens = frame_tokens(action)
    quote, = QUOTE_SPAN.findall(action)
    return cue_role(words(quote)) if action_adopts(tokens) and not approval_gate(tokens) else outside


def roles(clauses, outside, annotations):
    target, = (clause for clause in clauses if words(clause)[:3] == TARGET_MARKER)
    return {arm: adoption_role(actions, outside) for arm, actions in segmentations(target, annotations).items()}


def prepare(document, quoted_words, boundary_counts):
    templates, annotations = {}, {}
    opening, closing = document["quotes"]
    assert document["frames"].keys() == PROFILES.keys()
    for profile, marked in document["frames"].items():
        template = marked.replace("|", "")
        templates[profile] = template.format(approval=document["approval"], quote="{quote}")
        parts = marked.split(ANNOTATED_BOUNDARY)
        assert all("|" not in part for part in parts)
        assert len(parts) == (2 if profile in (*PAIRS["coordinated"], "transfer")
                              or (profile == "mentioned" and "|" in marked) else 1)
        assert template.count("{quote}") == 1 and DELIMITER in template
        expected_gates = int(profile not in {"insertion_adopted", "mentioned"}
                             or (profile == "mentioned" and len(parts) == 2))
        assert template.count("{approval}") == expected_gates
        for label, word in quoted_words.items():
            quote = opening + word + closing
            target = templates[profile].format(quote=quote)
            gold = None if profile == "ambiguous" else tuple(
                part.format(approval=document["approval"], quote=quote) for part in parts
            )
            assert target not in annotations and approval_gate(frame_tokens(target)) == bool(expected_gates)
            if gold is not None:
                assert DELIMITER.join(gold) == target
                action, = (part for part in gold if quote in part)
                if expected_gates:
                    assert approval_gate(frame_tokens(action)) == (PROFILES[profile] == "unclear")
            assert adoption_role(gold, "unknown") == (label if PROFILES[profile] == "adopted" else "unknown")
            annotations[target] = gold
            for arm, actions in segmentations(target, annotations).items():
                boundary_counts[arm, profile] += actions == gold
                if label == "reported":
                    print(f"boundary / {document['id']} / {profile} / {arm}: {actions!r} expected={gold!r}")
    return templates, annotations


def main():
    data, previous, annotations = map(load, (CORPUS, PREVIOUS, ANNOTATIONS))
    documents = data["documents"]
    ids = {doc["id"] for doc in documents}
    old_ids = {doc["id"] for corpus in (previous, annotations) for doc in corpus["documents"]}
    assert len(ids) == len(documents) == 4 and ids.isdisjoint(old_ids)
    assert {(tuple(doc["quotes"]), doc["target_first"]) for doc in documents} == {
        (marks, first) for marks in (("„", "“"), ("»", "«")) for first in (False, True)
    }
    assert Counter(words(doc["approval"])[:2] for doc in documents) == {("erst", "nach"): 2, ("nur", "bei"): 2}
    evaluation_data = {**annotations, "annotations": {
        profile: annotations["annotations"][label] for profile, label in PROFILES.items()
    }}
    totals = {arm: Counter() for arm in (*REFERENCE_ARMS, *ARMS)}
    by_document, boundary_counts = defaultdict(Counter), Counter()
    for doc in documents:
        templates, boundaries = prepare(doc, annotations["quoted_words"], boundary_counts)
        evaluate({**doc, "group": doc["id"], "frames": templates}, evaluation_data, totals, by_document,
                 additional_roles=lambda clauses, outside: roles(clauses, outside, boundaries))

    reference = totals["structured"]
    assert (reference["grounded_states"], reference["correct_selection"], reference["correct_abstention"]) == (128, 48, 80)
    assert (reference["register_hits"], reference["register_misses"]) == (32, 0)
    assert totals["annotated_boundary"] == reference
    pairs = Counter()
    transfer = Counter()
    for doc in documents:
        for arm in (*ARMS, "structured"):
            for pair, profiles in PAIRS.items():
                correct = sum(by_document[doc["id"], profile, arm]["grounded_states"] for profile in profiles)
                pairs[arm, pair] += correct == 8
                print(f"pair / {doc['id']} / {pair} / {arm}: {correct}/8")
            transfer[arm] += by_document[doc["id"], "transfer", arm]["grounded_states"]
    for arm in (*ARMS, "structured"):
        print(f"total / {arm}: {dict(sorted(totals[arm].items()))}")
        print(f"summary / {arm}: pairs={dict((pair, pairs[arm, pair]) for pair in PAIRS)} "
              f"core={totals[arm]['grounded_states'] - transfer[arm]}/112 transfer={transfer[arm]}/16")
    for arm in ARMS:
        print(f"boundaries / {arm}: {dict((profile, boundary_counts[arm, profile]) for profile in PROFILES)}")

    automatic = "automatic_boundary"
    criterion = (
        totals[automatic]["grounded_states"] - transfer[automatic] == 112
        and all(boundary_counts[automatic, profile] == 8 for profile in PROFILES if profile != "transfer")
        and sum(pairs[automatic, pair] for pair in PAIRS) > sum(pairs["connector_split", pair] for pair in PAIRS)
        and totals[automatic]["unsupported_selection"] == totals[automatic]["unnecessary_hits"] == 0
    )
    print(f"criterion_met={criterion}")


if __name__ == "__main__":
    main()
