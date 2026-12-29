"""Supported TypeScript edits and checked experiment data."""

import json
from pathlib import Path
import random
import re

from .generate_dataset import MUTATIONS, range_tests, source_code, verify_programs


ACTIONS = ("unchanged", "include_lower", "include_upper")
MUTATION_ACTIONS = {"omit_lower_bound": "include_lower", "omit_upper_bound": "include_upper"}
INTEGER = r"-?(?:0|[1-9][0-9]{0,15})"
RANGE_FUNCTION = re.compile(
    r"\s*export\s+function\s+selectInRange\s*\(\s*values\s*:\s*number\s*\[\s*\]\s*"
    r"\)\s*:\s*number\s*\[\s*\]\s*\{\s*return\s+values\s*\.\s*filter\s*\(\s*"
    r"value\s*=>\s*value\s*(?P<lower_op>>=|>)\s*"
    rf"(?P<lower>{INTEGER})\s*&&\s*value\s*(?P<upper_op><=|<)\s*(?P<upper>{INTEGER})"
    r"\s*\)\s*;?\s*\}\s*",
    re.ASCII,
)


def parse_source(source):
    match = RANGE_FUNCTION.fullmatch(source)
    if match is None:
        raise ValueError("Expected one supported selectInRange function with integer literal bounds.")
    lower, upper = int(match["lower"]), int(match["upper"])
    safe_limit = 2**53 - 2
    if not -safe_limit <= lower <= upper <= safe_limit:
        raise ValueError("Bounds must be ordered safe integers with room for adjacent test values.")
    return match, lower, upper


def model_input(source):
    # Keep literals and operators. Differences in code layout do not change the model input.
    return " ".join(re.findall(r"[A-Za-z_][A-Za-z_0-9]*|-?[0-9]+|>=|<=|=>|&&|[^\s]", source))


def apply_action(source, match, action):
    if action == "unchanged":
        return source
    group = {"include_lower": "lower_op", "include_upper": "upper_op"}[action]
    if len(match[group]) != 1:
        return None
    return source[:match.end(group)] + "=" + source[match.end(group):]


def acceptance_tests(lower, upper, *, include_lower=True, include_upper=True):
    inputs = {
        "boundaries_and_neighbors": [upper + 1, lower, upper, lower - 1],
        "order_and_duplicates": [upper, lower, upper, lower - 1, lower],
        "interior_and_outside": [lower + (upper - lower) // 2, upper + 1, lower - 1],
        "empty_input": [],
    }
    first = lower if include_lower else lower + 1
    last = upper if include_upper else upper - 1
    return [{"name": name, "input": values, "expected": [v for v in values if first <= v <= last]}
            for name, values in inputs.items()]


def build_splits(work, seed, train_ranges, validation_ranges, test_ranges):
    sizes = {"train": train_ranges, "validation": validation_ranges, "test": test_ranges}
    if min(sizes.values()) < 1:
        raise ValueError("Each split needs at least one range.")
    rng = random.Random(seed)
    total = sum(sizes.values())
    span = max(120, total)
    lower_bounds = iter(rng.sample(range(-span, span + 1), total))
    splits = {}
    programs = {}
    expected_failures = {}
    for split, size in sizes.items():
        rows = []
        for index in range(size):
            lower = next(lower_bounds)
            upper = lower + rng.randint(3, 18)
            for mutation, action in ((None, "unchanged"), *MUTATION_ACTIONS.items()):
                case_id = f"{split}_{index}_{action}"
                source = source_code(lower, upper, mutation)
                programs[case_id] = (source, range_tests(lower, upper))
                expected_failures[case_id] = [] if mutation is None else [MUTATIONS[mutation]]
                rows.append({"id": case_id, "lower": lower, "upper": upper, "source": source, "action": action})
        splits[split] = rows

    results = verify_programs(work, programs)
    for case_id, tests in results.items():
        failures = [test["name"] for test in tests if not test["passed"]]
        if failures != expected_failures[case_id]:
            raise RuntimeError(f"Invalid repair example {case_id}: observed failures {failures}")
    return splits


def challenge_cases():
    path = Path(__file__).with_name("repair_challenge.json")
    return json.loads(path.read_text(encoding="utf-8"))
