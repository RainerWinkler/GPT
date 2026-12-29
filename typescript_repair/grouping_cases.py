"""Source shapes, bounded edits, and fixtures for the TypeScript grouping task."""

from collections import Counter
from itertools import product
import json
from pathlib import Path
import random
import re
from string import Template

from .generate_dataset import verify_programs


OPTIONS = {"order": ("first", "sorted"), "duplicates": ("keep", "unique"), "empty": ("none", "placeholder")}
ACTIONS = ("keep", "order", "duplicates", "empty")
EXPORT = "groupRows"
PLACEHOLDER = [{"key": "unassigned", "values": []}]
PREFIX = """type Row = { key: string; value: string };
type Group = { key: string; values: string[] };

export function groupRows(rows: Row[]): Group[] {
"""
BUCKETS = Template(PREFIX + """    if (rows.length === 0) return $empty;
    const buckets = new Map<string, string[]>();
    for (const { key, value } of rows) {
        const bucket = buckets.get(key) ?? [];
        $duplicates
        buckets.set(key, bucket);
    }
    const keys = [...buckets.keys()];
    return $order;
}
""")
ENTRIES = Template(PREFIX + """    const groups = new Map<string, string[]>();
    for (const row of rows) {
        if (!groups.has(row.key)) groups.set(row.key, []);
        const items = groups.get(row.key)!;
        $duplicates
    }
    const result = Array.from(groups, ([key, values]) => ({ key, values }));
    if (result.length === 0) return $empty;
    return $order;
}
""")
STYLES = {
    "buckets": (BUCKETS, {
        "empty": ("[]", '[{ key: "unassigned", values: [] }]'),
        "duplicates": ("bucket.push(value);", "if (!bucket.includes(value)) bucket.push(value);"),
        "order": ("keys.map(key => ({ key, values: buckets.get(key)! }))",
                  "keys.sort().map(key => ({ key, values: buckets.get(key)! }))"),
    }),
    "entries": (ENTRIES, {
        "empty": ("[]", '[{ key: "unassigned", values: [] }]'),
        "duplicates": ("items.push(row.value);", "if (!items.includes(row.value)) items.push(row.value);"),
        "order": ("result", "result.sort((a, b) => a.key < b.key ? -1 : a.key > b.key ? 1 : 0)"),
    }),
}
TOKEN = re.compile(r'"[^"\n]*"|\$[a-z]+|[A-Za-z0-9_]+|===|=>|\?\?|\.\.\.|[^\s]')


def literal_pattern(text):
    return r"\s*".join(re.escape(token) + (r"(?![A-Za-z0-9_$])" if token.isalnum() else "")
                      for token in TOKEN.findall(text))


def style_pattern(template, slots):
    parts = []
    for token in TOKEN.findall(template.template):
        if token.startswith("$"):
            name = token[1:]
            alternatives = "|".join(literal_pattern(value) for value in slots[name])
            parts.append(f"(?P<{name}>{alternatives})")
        else:
            parts.append(literal_pattern(token))
    return re.compile(r"\s*" + r"\s*".join(parts) + r"\s*")


PATTERNS = {style: style_pattern(template, slots) for style, (template, slots) in STYLES.items()}


def source_for(style, policy):
    template, slots = STYLES[style]
    return template.substitute({name: slots[name][values.index(policy[name])] for name, values in OPTIONS.items()})


def parse_source(source):
    for style, pattern in PATTERNS.items():
        match = pattern.fullmatch(source)
        if match:
            slots = STYLES[style][1]
            policy = {name: values[1] if TOKEN.findall(match[name]) == TOKEN.findall(slots[name][1]) else values[0]
                      for name, values in OPTIONS.items()}
            return style, match, policy
    raise ValueError("Source does not match either supported groupRows implementation shape.")


def apply_action(source, parsed, action):
    if action == "keep":
        return source
    style, match, policy = parsed
    other_index = 1 - OPTIONS[action].index(policy[action])
    start, end = match.span(action)
    return source[:start] + STYLES[style][1][action][other_index] + source[end:]


def oracle(rows, policy):
    if not rows:
        return PLACEHOLDER if policy["empty"] == "placeholder" else []
    groups = {}
    for row in rows:
        values = groups.setdefault(row["key"], [])
        if policy["duplicates"] == "keep" or row["value"] not in values:
            values.append(row["value"])
    keys = sorted(groups, key=lambda key: key.encode("utf-16-be", "surrogatepass")) if policy["order"] == "sorted" else groups
    return [{"key": key, "values": groups[key]} for key in keys]


def rows_from(pairs):
    return [{"key": key, "value": value} for key, value in pairs]


def groups_from(pairs):
    return [{"key": key, "values": values} for key, values in pairs]


def behavior_tests(policy):
    fixtures = {"empty": [], "mixed": rows_from([("z", "2"), ("a", "1"), ("z", "2"), ("z", "3")]),
                "distinct_groups": rows_from([("__proto__", "x"), ("", "x"), ("a", "y"), ("", "x")]),
                "unicode": rows_from([("\ue000", "x"), ("😀", "y"), ("A", "z")])}
    return [{"name": name, "input": rows, "expected": oracle(rows, policy)} for name, rows in fixtures.items()]


def check_programs(directory, programs):
    return verify_programs(directory, programs, export_name=EXPORT)


TRAIN_WORDING = (
    (("Keep keys in first appearance order.", "Sort the group keys alphabetically."),
     ("Keep duplicate values.", "Keep only unique values in each group."),
     ("Return no groups for empty input.", "Return an unassigned group for empty input.")),
    (("Preserve the order in which the groups first appear.", "List groups in ascending key order."),
     ("Retain repeated values.", "Remove repeated values within a key."),
     ("Empty input should yield an empty result.", "Use one unassigned group if there are no rows.")),
    (("Keep the input order of group keys.", "Order the groups lexicographically by key."),
     ("Preserve every occurrence of a value.", "Deduplicate each group's value list."),
     ("Without input rows the result is empty.", "Without input rows emit the unassigned bucket.")),
    (("Each key appears in first-seen order.", "Produce the keys in sorted order."),
     ("Duplicates must remain in the output.", "Allow each distinct value only once per key."),
     ("Return an empty array when there are no rows.", "When there are no rows, output a group named unassigned.")),
    (("Erhalte die Reihenfolge des ersten Auftretens.", "Sortiere die Gruppen alphabetisch nach Schlüssel."),
     ("Duplikate beibehalten.", "Duplikate innerhalb jeder Gruppe entfernen."),
     ("Bei leerer Eingabe keine Gruppen zurückgeben.", "Bei leerer Eingabe die Gruppe unassigned zurückgeben.")),
    (("Die Schlüssel bleiben in Eingabereihenfolge.", "Die Schlüssel sollen lexikografisch sortiert sein."),
     ("Wiederholte Werte bleiben erhalten.", "Jeder Wert soll je Gruppe nur einmal vorkommen."),
     ("Ohne Zeilen bleibt das Ergebnis leer.", "Ohne Zeilen erwarte ich genau eine Gruppe unassigned.")),
    (("Gruppen stehen in der Reihenfolge, in der ihr Schlüssel zuerst vorkommt.", "Gruppen werden aufsteigend geordnet."),
     ("Mehrfach vorkommende Werte bleiben in der Liste.", "Einzigartige Werte pro Gruppe genügen."),
     ("Bei null Zeilen das leere Array liefern.", "Bei null Zeilen die Standardgruppe unassigned ausgeben.")),
    (("Sortiere die Schlüssel nicht, sondern behalte ihre erste Eingabeposition bei.", "Ordne die Schlüssel alphabetisch."),
     ("Auch gleiche Werte mehrfach ausgeben.", "Gleiche Werte pro Gruppe nur einmal ausgeben."),
     ("Fehlen alle Zeilen, bleibt die Liste der Gruppen leer.", "Fehlen alle Zeilen, verwende unassigned als Platzhalter.")),
)
VALIDATION_WORDING = (
    (("Keep first appearance order for group keys.", "Sort groups in ascending key order."),
     ("Preserve repeated values in a group.", "Keep only unique values per group."),
     ("For empty input return no groups.", "For empty input return an unassigned group.")),
    (("Gruppen folgen der Reihenfolge des ersten Auftretens.", "Gruppen nach Schlüssel alphabetisch sortieren."),
     ("Doppelte Werte beibehalten.", "Doppelte Werte innerhalb jeder Gruppe entfernen."),
     ("Ohne Eingabe soll das Ergebnis leer bleiben.", "Ohne Eingabe soll die Gruppe unassigned erscheinen.")),
)


def all_policies():
    return [dict(zip(OPTIONS, values)) for values in product(*OPTIONS.values())]


def diagnostic_text(visible):
    if visible["passed"]:
        return "The visible test passed."
    return "The visible test failed."


def generate_cases(work, *, variants, validation_variants, seed):
    rng = random.Random(seed)
    programs = {}
    splits = {}
    for split, count, templates in (("train", variants, TRAIN_WORDING),
                                    ("validation", validation_variants, VALIDATION_WORDING)):
        cases = []
        for desired in all_policies():
            for action in ACTIONS:
                for index in range(count):
                    case_id = f"{split}_{len(cases)}"
                    language = index % 2
                    half = len(templates) // 2
                    language_templates = templates[language * half:(language + 1) * half]
                    sentences = [rng.choice(language_templates)[dimension][OPTIONS[name].index(desired[name])]
                                 for dimension, name in enumerate(OPTIONS)]
                    rng.shuffle(sentences)
                    source = source_for("buckets", desired)
                    source = apply_action(source, parse_source(source), action)
                    key = f"{split[0]}{rng.randrange(100_000):05d}"
                    a, b = str(rng.randrange(100)), str(rng.randrange(100, 200))
                    if (index // 2) % 2 or action == "keep":
                        inputs = [(key, a), (key, b)]
                    elif action == "order":
                        inputs = [("z" + key, a), ("a" + key, b), ("z" + key, b)]
                    elif action == "duplicates":
                        inputs = [(key, a), (key, b), (key, a)]
                    else:
                        inputs = []
                    rows = rows_from(inputs)
                    source_action = parse_source(source)[2]
                    source_name = "source_" + "_".join(source_action.values())
                    _, collected = programs.setdefault(source_name, (source, []))
                    collected.append({"name": case_id, "input": rows, "expected": oracle(rows, desired)})
                    cases.append({"id": case_id, "source": source, "instruction": " ".join(sentences), "policy": desired,
                                  "action": action})
        splits[split] = cases

    for index, policy in enumerate(all_policies()):
        reference = source_for("buckets", policy)
        tests = behavior_tests(policy)
        programs[f"reference_{index}"] = (reference, tests)
        for action in ACTIONS[1:]:
            programs[f"mutation_{index}_{action}"] = (apply_action(reference, parse_source(reference), action), tests)

    checked = check_programs(work, programs)
    for index, _ in enumerate(all_policies()):
        if not all(test["passed"] for test in checked[f"reference_{index}"]):
            raise RuntimeError(f"Reference {index} failed its contract.")
        for action in ACTIONS[1:]:
            if all(test["passed"] for test in checked[f"mutation_{index}_{action}"]):
                raise RuntimeError(f"Mutation {index}/{action} escaped verification.")
    observations = {test["name"]: test for name, tests in checked.items() if name.startswith("source_") for test in tests}
    for cases in splits.values():
        for case in cases:
            case["visible"] = observations[case["id"]]
    return splits


def challenge_cases():
    raw = json.loads(Path(__file__).with_name("grouping_challenge.json").read_text(encoding="utf-8"))
    for case in raw:
        policy = dict(zip(OPTIONS, case.pop("contract")))
        original = dict(zip(OPTIONS, case.pop("original")))
        changes = [name for name in OPTIONS if policy[name] != original[name]]
        if len(changes) > 1:
            raise ValueError(f"Challenge case {case['id']} needs more than one edit.")
        case.update(policy=policy, action=changes[0] if changes else "keep", source=source_for("entries", original))
        for test in [case["visible"], *case["hidden"]]:
            test["input"] = rows_from(test["input"])
            test["expected"] = groups_from(test["expected"])
    return raw


def visible_baseline(visible):
    if visible["passed"]:
        return "keep"
    if not visible["input"]:
        return "empty"
    actual, expected = visible["actual"], visible["expected"]
    if {group["key"]: group["values"] for group in actual} == {group["key"]: group["values"] for group in expected}:
        return "order"
    return "duplicates"


def keyword_baseline(source, instruction, visible):
    current = parse_source(source)[2]
    desired = current.copy()
    keywords = {
        "order": ((r"first appearance|first-seen|input order|ersten auftretens|eingabereihenfolge", "first"),
                  (r"alphabet|ascending|lexikograf|sorted order|sort groups|sort the|sort by|sortier", "sorted")),
        "duplicates": ((r"unique|einzigartig|deduplicat|remove repeated|duplikate.*entfernen|doppelte werte.*entfernen", "unique"),
                       (r"keep duplicate|retain repeated|preserve.*duplicate|wiederholte werte beibehalten|doppelte werte beibehalten", "keep")),
        "empty": ((r"unassigned", "placeholder"), (r"empty|keine gruppen|ergebnis leer|leeres ergebnis", "none")),
    }
    for dimension, patterns in keywords.items():
        for pattern, value in patterns:
            if re.search(pattern, instruction, re.IGNORECASE):
                desired[dimension] = value
                break
    actions = [name for name in current if current[name] != desired[name]]
    if len(actions) == 1:
        return actions[0]
    return visible_baseline(visible)


def dataset_size(rows):
    sources = [case["source"] for case in rows]
    distinct_sources = set(sources)
    texts = [case.get("instruction", "") + " " + (diagnostic_text(case["visible"]) if "visible" in case else "")
             for case in rows]
    words = sum(len(re.findall(r"\b\w+\b", text)) for text in texts)
    return {"examples": len(rows), "text_words": words, "pages_at_250_words": round(words / 250, 1),
            "typescript_input_lines": sum(len(source.splitlines()) for source in sources),
            "nonblank_typescript_input_lines": sum(bool(line.strip()) for source in sources for line in source.splitlines()),
            "distinct_sources": len(distinct_sources),
            "distinct_typescript_lines": sum(len(source.splitlines()) for source in distinct_sources),
            "action_counts": dict(Counter(case["action"] for case in rows if "action" in case))}
