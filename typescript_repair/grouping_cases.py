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
REDUCE = Template(PREFIX + """    if (rows.length === 0) return $empty;
    const groups = rows.reduce((memo, row) => {
        const values = memo.get(row.key) ?? [];
        $duplicates
        memo.set(row.key, values);
        return memo;
    }, new Map<string, string[]>());
    const keys = Array.from(groups.keys());
    return $order;
}
""")
INDEXED = Template(PREFIX + """    if (rows.length === 0) return $empty;
    const groups: Group[] = [];
    const indexes = new Map<string, number>();
    for (const row of rows) {
        if (!indexes.has(row.key)) {
            indexes.set(row.key, groups.length);
            groups.push({ key: row.key, values: [] });
        }
        const values = groups[indexes.get(row.key)!].values;
        $duplicates
    }
    return $order;
}
""")
SCAN = Template(PREFIX + """    if (rows.length === 0) return $empty;
    const result: Group[] = [];
    for (const { key, value } of rows) {
        let group = result.find(entry => entry.key === key);
        if (!group) {
            group = { key, values: [] };
            result.push(group);
        }
        $duplicates
    }
    return $order;
}
""")
FOR_EACH = Template(PREFIX + """    if (rows.length === 0) return $empty;
    const groups = new Map<string, Group>();
    rows.forEach(({ key, value }) => {
        const group = groups.get(key) ?? { key, values: [] };
        $duplicates
        groups.set(key, group);
    });
    const result = Array.from(groups.values());
    return $order;
}
""")
ALPHABETICAL = ".sort((a, b) => a.key < b.key ? -1 : a.key > b.key ? 1 : 0)"
EMPTY_RETURNS = ("[]", '[{ key: "unassigned", values: [] }]')
STYLES = {
    "buckets": (BUCKETS, {
        "empty": EMPTY_RETURNS,
        "duplicates": ("bucket.push(value);", "if (!bucket.includes(value)) bucket.push(value);"),
        "order": ("keys.map(key => ({ key, values: buckets.get(key)! }))",
                  "keys.sort().map(key => ({ key, values: buckets.get(key)! }))"),
    }),
    "entries": (ENTRIES, {
        "empty": EMPTY_RETURNS,
        "duplicates": ("items.push(row.value);", "if (!items.includes(row.value)) items.push(row.value);"),
        "order": ("result", "result" + ALPHABETICAL),
    }),
    "reduce": (REDUCE, {
        "empty": EMPTY_RETURNS,
        "duplicates": ("values.push(row.value);", "if (!values.includes(row.value)) values.push(row.value);"),
        "order": ("keys.map(key => ({ key, values: groups.get(key)! }))",
                  "keys.sort().map(key => ({ key, values: groups.get(key)! }))"),
    }),
    "indexed": (INDEXED, {
        "empty": EMPTY_RETURNS,
        "duplicates": ("values.push(row.value);", "if (!values.includes(row.value)) values.push(row.value);"),
        "order": ("groups", "groups" + ALPHABETICAL),
    }),
    "scan": (SCAN, {
        "empty": EMPTY_RETURNS,
        "duplicates": ("group.values.push(value);", "if (!group.values.includes(value)) group.values.push(value);"),
        "order": ("result", "result" + ALPHABETICAL),
    }),
    "for_each": (FOR_EACH, {
        "empty": EMPTY_RETURNS,
        "duplicates": ("group.values.push(value);", "if (!group.values.includes(value)) group.values.push(value);"),
        "order": ("result", "result" + ALPHABETICAL),
    }),
}
EXTENDED_TRAIN_STYLES = ("buckets", "reduce", "indexed")
EXTENDED_VALIDATION_STYLES = ("entries",)
TRANSFER_STYLE = "scan"
CONTRAST_STYLE = "for_each"
SUITES = {
    "original": ("grouping_challenge.json", "entries"),
    "transfer": ("grouping_transfer.json", TRANSFER_STYLE),
    "contrast": ("grouping_contrast.json", CONTRAST_STYLE),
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
EXTENDED_ENGLISH = (
    (("Do not alphabetize the result; keep the first encounter of each key.", "Do not retain input ordering for keys; alphabetize the groups."),
     ("Do not discard repeated items.", "Ensure a group never lists the same value twice."),
     ("An input of length zero produces zero groups.", "An input of length zero produces a single unassigned group.")),
    (("Whichever key arrives earliest must be listed earliest.", "Groups should follow the dictionary ordering of their keys."),
     ("Each occurrence must survive, even when two values match.", "Within a key, the first occurrence of a value is sufficient."),
     ("With no records there should be nothing to render.", "Even with no records there must be a bucket labeled unassigned.")),
    (("Reordering keys after collection would violate the contract.", "The result must be independent of the order in which keys arrived."),
     ("Repeated values are legitimate entries and stay visible.", "A second occurrence of the same value should be skipped."),
     ("Omit the unassigned bucket if there is no data.", "Keep an unassigned bucket if there is no data.")),
    (("If Z arrives before A, Z's group comes first.", "If Z arrives before A, A's group still comes first."),
     ("Within a group, two equal entries still count as two.", "Within a group, two equal entries collapse into one."),
     ("A zero-row request has an empty list of groups.", "The zero-row response includes one empty group called unassigned.")),
)
EXTENDED_GERMAN = (
    (("Die Schlüssel nach dem Sammeln nicht alphabetisch umsortieren.", "Die Schlüssel nach dem Sammeln alphabetisch anordnen."),
     ("Gleiche Einträge zählen einzeln und bleiben sichtbar.", "In derselben Gruppe zählt ein gleicher Eintrag nur einmal."),
     ("Ohne Daten entfällt die Gruppe unassigned.", "Ohne Daten bleibt die Gruppe unassigned sichtbar.")),
    (("Wer zuerst vorkommt, steht auch zuerst in der Gruppenliste.", "Die Gruppen folgen der Wörterbuchreihenfolge ihrer Schlüssel."),
     ("Auch Wiederholungen eines Werts gehören zur Liste.", "Bei Wiederholungen genügt das jeweils erste Vorkommen."),
     ("Bei null Datensätzen erwartet die Anzeige null Gruppen.", "Bei null Datensätzen erwartet die Anzeige die Gruppe unassigned.")),
    (("Die erste Fundstelle eines Schlüssels legt seinen Listenplatz fest.", "Der Listenplatz hängt nur vom Schlüssel ab und folgt der lexikalischen Ordnung."),
     ("Es sollen keine gleichen Werte gestrichen werden.", "Ein späterer gleicher Wert soll ignoriert werden."),
     ("Wenn die Eingabeliste leer ist, gibt es nichts anzuzeigen.", "Wenn die Eingabeliste leer ist, erscheint der Platzhalter unassigned.")),
    (("Kommt Z vor A an, muss Z in der Ausgabe vorne bleiben.", "Kommt Z vor A an, muss A in der Ausgabe trotzdem vorne stehen."),
     ("Zwei gleiche Eingaben unter demselben Schlüssel ergeben zwei Werte.", "Zwei gleiche Eingaben unter demselben Schlüssel ergeben einen Wert."),
     ("Eine Anfrage ohne Zeilen hat keine Gruppen.", "Eine Anfrage ohne Zeilen hat genau eine Gruppe namens unassigned.")),
)
EXTENDED_VALIDATION_WORDING = (
    (("The first record for a key decides its position.", "Compare keys as strings to decide the display order."),
     ("The multiplicity of each value must be preserved.", "Within a group, show one copy of each value."),
     ("A request with zero records returns nothing in the group list.", "Start an unassigned group on a request with zero records.")),
    (("Show groups as their keys are encountered.", "The smaller key belongs before the larger key."),
     ("Two matching entries stay separate.", "Two matching entries become a single entry per key."),
     ("Skip the unassigned group for no input.", "Use the unassigned group for no input.")),
    (("Der erste Datensatz eines Schlüssels bestimmt den Platz.", "Der kleinere Schlüssel bekommt den früheren Platz."),
     ("Zwei gleiche Einträge bleiben getrennt.", "Zwei gleiche Einträge werden zu einem Wert je Gruppe."),
     ("Eine Eingabe mit Länge null liefert null Gruppen.", "Eine Eingabe mit Länge null liefert die Gruppe unassigned.")),
    (("Die Gruppen entstehen in Folge der ersten Sichtung ihrer Schlüssel.", "Für den Listenplatz werden die Schlüssel als Zeichenfolgen verglichen."),
     ("Die Häufigkeit jedes Wertes bleibt erhalten.", "Für jeden gleichen Wert reicht eine Ausgabe innerhalb seiner Gruppe."),
     ("Für eine Eingabe ohne Zeilen entfällt der Platzhalter.", "Für eine Eingabe ohne Zeilen kommt der Platzhalter unassigned dazu.")),
)


def all_policies():
    return [dict(zip(OPTIONS, values)) for values in product(*OPTIONS.values())]


def diagnostic_text(visible):
    if visible["passed"]:
        return "The visible test passed."
    return "The visible test failed."


def instructions(rng, templates, desired):
    sentences = [rng.choice(templates)[dimension][OPTIONS[name].index(desired[name])]
                 for dimension, name in enumerate(OPTIONS)]
    rng.shuffle(sentences)
    return " ".join(sentences)


def paired_instruction(rng, context_rng, templates, desired, language, index, split):
    current = instructions(rng, templates, desired)
    if index % 4 == 3:
        return current
    previous = {name: context_rng.choice(values) for name, values in OPTIONS.items()}
    obsolete = instructions(context_rng, templates, previous)
    if split == "train":
        current_heading, obsolete_heading = (("Approved for this release.", "Old wording, superseded."),
                                              ("Für diese Version freigegeben.", "Alte Formulierung, überholt."))[language]
    else:
        current_heading, obsolete_heading = (("This is the operative contract.", "Archive quotation for comparison."),
                                              ("Diese Fassung ist verbindlich.", "Archivzitat zum Vergleich."))[language]
    sections = (f"{current_heading} {current}", f"{obsolete_heading} {obsolete}")
    return " ".join(sections if index % 4 == 0 else reversed(sections))


def generate_cases(work, *, variants, validation_variants, seed, diverse=False, paired=False):
    rng = random.Random(seed)
    programs = {}
    splits = {}
    train_wording = TRAIN_WORDING[:4] + EXTENDED_ENGLISH + TRAIN_WORDING[4:] + EXTENDED_GERMAN if diverse else TRAIN_WORDING
    val_wording = EXTENDED_VALIDATION_WORDING if diverse else VALIDATION_WORDING
    train_styles = EXTENDED_TRAIN_STYLES if diverse else ("buckets",)
    val_styles = EXTENDED_VALIDATION_STYLES if diverse else ("buckets",)
    for split, count, templates, styles in (("train", variants, train_wording, train_styles),
                                            ("validation", validation_variants, val_wording, val_styles)):
        cases = []
        for desired in all_policies():
            for action in ACTIONS:
                for index in range(count):
                    case_id = f"{split}_{len(cases)}"
                    language = index % 2
                    half = len(templates) // 2
                    language_templates = templates[language * half:(language + 1) * half]
                    style = styles[(index // 4) % len(styles)]
                    source = source_for(style, desired)
                    source = apply_action(source, parse_source(source), action)
                    source_action = parse_source(source)[2]
                    source_name = f"source_{style}_" + "_".join(source_action.values())
                    pair_id = f"{split}_{source_name}_{index}"
                    context_rng = random.Random(f"{seed}_{pair_id}") if paired else rng
                    if paired:
                        instruction = paired_instruction(rng, context_rng, language_templates, desired, language, index, split)
                    else:
                        instruction = instructions(rng, language_templates, desired)
                    if diverse and not paired and (index // 4) % 4 == 1:
                        previous = {name: rng.choice(values) for name, values in OPTIONS.items()}
                        intro, decision = (("Earlier discussion, now superseded.", "Apply this requirement."),
                                           ("Frühere Diskussion, inzwischen überholt.", "Diese Anforderung gilt jetzt."))[language]
                        instruction = f"{intro} {instructions(rng, language_templates, previous)} {decision} {instruction}"
                    key = f"{split[0]}{context_rng.randrange(100_000):05d}"
                    a, b = str(context_rng.randrange(100)), str(context_rng.randrange(100, 200))
                    if paired and (index // 2) % 4 == 0:
                        inputs = []
                    elif paired and (index // 2) % 4 == 1:
                        inputs = [("z" + key, a), ("a" + key, b), ("z" + key, a)]
                    elif paired or (index // 2) % 2 or action == "keep":
                        inputs = [(key, a), (key, b)]
                    elif action == "order":
                        inputs = [("z" + key, a), ("a" + key, b), ("z" + key, b)]
                    elif action == "duplicates":
                        inputs = [(key, a), (key, b), (key, a)]
                    else:
                        inputs = []
                    rows = rows_from(inputs)
                    _, collected = programs.setdefault(source_name, (source, []))
                    collected.append({"name": case_id, "input": rows, "expected": oracle(rows, desired)})
                    case = {"id": case_id, "source": source, "instruction": instruction, "policy": desired, "action": action}
                    if paired:
                        case["pair_id"] = pair_id
                    cases.append(case)
        splits[split] = cases

    if diverse:
        policy = {"order": "sorted", "duplicates": "unique", "empty": "placeholder"}
        original = {**policy, "duplicates": "keep"}
        instruction = (
            "Sortiere die Gruppen alphabetisch nach Schlüssel. Wenn derselbe Wert innerhalb einer Gruppe "
            "erneut vorkommt, überspringe ihn. Bei leerer Eingabe soll eine leere Gruppe namens unassigned zurückkommen."
        )
        rows = rows_from([("team", "read"), ("team", "read")])
        for style in train_styles:
            case_id = f"train_team_read_{style}"
            source = source_for(style, original)
            test = {"name": case_id, "input": rows, "expected": groups_from([("team", ["read"])])}
            programs[f"source_{case_id}"] = (source, [test])
            splits["train"].append({"id": case_id, "source": source, "instruction": instruction,
                                    "policy": policy, "action": "duplicates"})

    for style in dict.fromkeys(train_styles + val_styles):
        for index, policy in enumerate(all_policies()):
            reference = source_for(style, policy)
            tests = behavior_tests(policy)
            programs[f"reference_{style}_{index}"] = (reference, tests)
            for action in ACTIONS[1:]:
                programs[f"mutation_{style}_{index}_{action}"] = (apply_action(reference, parse_source(reference), action), tests)

    checked = check_programs(work, programs)
    for name, results in checked.items():
        if name.startswith("reference_") and not all(test["passed"] for test in results):
            raise RuntimeError(f"{name} failed its contract.")
        if name.startswith("mutation_") and all(test["passed"] for test in results):
            raise RuntimeError(f"{name} escaped verification.")
    observations = {test["name"]: test for name, tests in checked.items() if name.startswith("source_") for test in tests}
    for cases in splits.values():
        for case in cases:
            case["visible"] = observations[case["id"]]
    return splits


def challenge_cases(*, transfer=False, suite=None):
    suite = suite or ("transfer" if transfer else "original")
    filename, style = SUITES[suite]
    raw = json.loads(Path(__file__).with_name(filename).read_text(encoding="utf-8"))
    for case in raw:
        policy = dict(zip(OPTIONS, case.pop("contract")))
        original = dict(zip(OPTIONS, case.pop("original")))
        changes = [name for name in OPTIONS if policy[name] != original[name]]
        if len(changes) > 1:
            raise ValueError(f"Challenge case {case['id']} needs more than one edit.")
        case.update(policy=policy, action=changes[0] if changes else "keep", source=source_for(style, original))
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
