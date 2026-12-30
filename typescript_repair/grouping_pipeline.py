"""Generate grouping repairs, train an edit model, and verify its candidates."""

import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import torch

from .grouping_cases import (
    OPTIONS, SUITES, apply_action, behavior_tests, challenge_cases, check_programs, dataset_size, generate_cases, keyword_baseline,
    oracle, parse_source, visible_baseline,
)
from .grouping_model import load, model_prompt, train
from .pipeline import write_json


def benchmark(model, epoch, work, *, transfer=False, suite=None):
    suite = suite or ("transfer" if transfer else "original")
    cases = challenge_cases(suite=suite)
    programs = {}
    for index, case in enumerate(cases):
        tests = [case["visible"], *case["hidden"]]
        source = case["source"]
        programs[f"original_{index}"] = (source, tests)
        programs[f"reference_{index}"] = (apply_action(source, parse_source(source), case["action"]), tests)
    fixtures = work / "benchmark_fixtures"
    fixtures.mkdir()
    checked = check_programs(fixtures, programs)
    candidates = {}
    results = []
    for index, case in enumerate(cases):
        original = checked[f"original_{index}"]
        if all(test["passed"] for test in original) != (case["action"] == "keep"):
            raise RuntimeError(f"Unexpected original behavior in {case['id']}.")
        if not all(test["passed"] for test in checked[f"reference_{index}"]):
            raise RuntimeError(f"Reference repair failed in {case['id']}.")
        visible = original[0]
        action, token_count = model.predict({**case, "visible": visible})
        baseline = visible_baseline(visible)
        source = case["source"]
        keyword = keyword_baseline(source, case["instruction"], visible)
        parsed = parse_source(source)
        tests = behavior_tests(case["policy"]) + [case["visible"], *case["hidden"]]
        candidates[f"model_{index}"] = (apply_action(source, parsed, action), tests)
        candidates[f"baseline_{index}"] = (apply_action(source, parsed, baseline), tests)
        candidates[f"keyword_{index}"] = (apply_action(source, parsed, keyword), tests)
        results.append({"id": case["id"], "contrast_id": case.get("contrast_id"),
                        "instruction": case["instruction"], "expected_action": case["action"],
                        "model_action": action, "baseline_action": baseline, "keyword_action": keyword, "input_tokens": token_count,
                        "visible_passed_before": visible["passed"], "source": source,
                        "candidate": candidates[f"model_{index}"][0]})

    directory = work / "benchmark_candidates"
    directory.mkdir()
    checked = check_programs(directory, candidates)
    for index, result in enumerate(results):
        for label in ("model", "baseline", "keyword"):
            tests = checked[f"{label}_{index}"]
            unnecessary_edit = result["expected_action"] == "keep" and result[f"{label}_action"] != "keep"
            result[f"{label}_verified"] = all(test["passed"] for test in tests) and not unnecessary_edit
            result[f"{label}_failed_tests"] = [test["name"] for test in tests if not test["passed"]]
    repairs = [case for case in results if case["expected_action"] != "keep"]
    controls = [case for case in results if case["expected_action"] == "keep"]
    blind_repairs = [case for case in repairs if case["visible_passed_before"]]
    summary = {"checkpoint_epoch": epoch, "cases": len(results), "repair_cases": len(repairs), "correct_controls": len(controls),
               "repairs_with_passing_visible_test": len(blind_repairs),
               "model_repairs": sum(case["model_verified"] for case in repairs),
               "model_kept_correct": sum(case["model_verified"] for case in controls),
               "model_repairs_with_passing_visible_test": sum(case["model_verified"] for case in blind_repairs),
               "baseline_repairs": sum(case["baseline_verified"] for case in repairs),
               "baseline_kept_correct": sum(case["baseline_verified"] for case in controls),
               "baseline_repairs_with_passing_visible_test": sum(case["baseline_verified"] for case in blind_repairs),
               "keyword_repairs": sum(case["keyword_verified"] for case in repairs),
               "keyword_kept_correct": sum(case["keyword_verified"] for case in controls),
               "keyword_repairs_with_passing_visible_test": sum(case["keyword_verified"] for case in blind_repairs)}
    summary["model_only_repairs"] = sum(case["model_verified"] and not case["keyword_verified"] for case in repairs)
    summary["keyword_only_repairs"] = sum(case["keyword_verified"] and not case["model_verified"] for case in repairs)
    if suite == "contrast":
        groups = {case["contrast_id"] for case in results}
        summary["contrast_groups"] = len(groups)
        for label in ("model", "baseline", "keyword"):
            summary[f"{label}_complete_groups"] = sum(
                all(case[f"{label}_verified"] for case in results if case["contrast_id"] == group) for group in groups
            )
    return {"suite": suite, "summary": summary, "cases": results}


def run_training(output, *, seed, variants, validation_variants, epochs, batch_size,
                 diverse=False, budget_seconds=None, patience=None, min_epochs=1, base_run=None, paired=False):
    if min(variants, validation_variants, epochs, batch_size) < 1:
        raise ValueError("Training counts must be positive.")
    if budget_seconds is not None and (not math.isfinite(budget_seconds) or budget_seconds <= 0):
        raise ValueError("The time budget must be positive and finite.")
    if min_epochs < 1 or (patience is not None and patience < 1):
        raise ValueError("Plateau settings must be positive.")
    if paired and not diverse:
        raise ValueError("Paired training requires the diverse source recipe.")
    output = output.resolve()
    if output.exists():
        raise FileExistsError(f"Run directory already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".rw9-grouping-", dir=output.parent) as temp:
        work = Path(temp)
        fixtures = work / "fixtures"
        fixtures.mkdir()
        splits = generate_cases(fixtures, variants=variants, validation_variants=validation_variants, seed=seed,
                                diverse=diverse, paired=paired)
        run = work / "run"
        run.mkdir()
        for split, cases in splits.items():
            (run / f"{split}.jsonl").write_text("".join(json.dumps(case, ensure_ascii=False) + "\n" for case in cases),
                                                encoding="utf-8")
        write_json(run / "statistics.json", {
            split: {**dataset_size(cases),
                    "distinct_model_inputs": len({model_prompt(case, raw_source=diverse) for case in cases}),
                    "source_styles": dict(Counter(parse_source(case["source"])[0] for case in cases))}
            for split, cases in splits.items()
        })
        write_json(run / "config.json", {"seed": seed, "variants": variants, "validation_variants": validation_variants,
                                         "epochs": epochs, "batch_size": batch_size, "torch": str(torch.__version__),
                                         "threads": torch.get_num_threads(), "diverse": diverse,
                                         "paired": paired, "base_checkpoint_sha256": (
                                             hashlib.sha256((base_run / "model.pt").read_bytes()).hexdigest()
                                             if base_run is not None else None),
                                         "budget_seconds": budget_seconds, "patience": patience, "min_epochs": min_epochs})
        train(splits["train"], splits["validation"], run, seed=seed, epochs=epochs, batch_size=batch_size,
              raw_source=diverse, budget_seconds=budget_seconds, patience=patience, min_epochs=min_epochs,
              base_run=base_run, paired=paired)
        model, epoch = load(run)
        checked = benchmark(model, epoch, work, transfer=diverse, suite="contrast" if paired else None)
        write_json(run / "benchmark.json", checked)
        if paired:
            regression = work / "regression"
            regression.mkdir()
            write_json(run / "transfer-regression.json", benchmark(model, epoch, regression, suite="transfer"))
        if output.exists():
            raise FileExistsError(f"Run directory already exists: {output}")
        run.rename(output)
    return checked["summary"]


def parse_policy(argument):
    fields = argument.split(",")
    if len(fields) != len(OPTIONS) or any(value not in choices for value, choices in zip(fields, OPTIONS.values())):
        raise ValueError("Expected ORDER,DUPLICATES,EMPTY (first/sorted,keep/unique,none/placeholder).")
    return dict(zip(OPTIONS, fields))


def inventory(run, range_run=None, language_run=None):
    def training_rows(directory):
        return [json.loads(line) for line in (directory / "train.jsonl").read_text(encoding="utf-8").splitlines()]

    pools = {"grouping": training_rows(run)}
    if range_run is not None:
        pools["range"] = training_rows(range_run)
    if language_run is not None:
        data = json.loads((language_run / "data.json").read_text(encoding="utf-8"))
        pools["range_language"] = data["train"] + data["long_train"]
    rows = [case for pool in pools.values() for case in pool]
    config = json.loads((run / "config.json").read_text(encoding="utf-8"))
    distinct_prompts = {model_prompt(case, raw_source=config.get("diverse", False)) for case in pools["grouping"]}
    return {"by_training_pool": {name: dataset_size(pool) for name, pool in pools.items()},
            "total": dataset_size(rows), "grouping_distinct_model_inputs": len(distinct_prompts)}


def repair(run, source, instruction, policy, output, visible=None):
    try:
        parsed = parse_source(source)
        if not instruction.strip():
            raise ValueError("An instruction is required.")
    except ValueError as error:
        return {"status": "abstained", "reason": str(error)}
    rows = visible["input"] if visible is not None else [{"key": "sample", "value": "value"}]
    if not isinstance(rows, list) or not all(isinstance(row, dict) and isinstance(row.get("key"), str)
                                             and isinstance(row.get("value"), str) for row in rows):
        raise ValueError("Visible test input must be an array of rows with string key and value fields.")
    expected = oracle(rows, policy)
    if visible is not None and visible["expected"] != expected:
        raise ValueError("The visible test disagrees with the independent expected policy.")
    test = {"name": "visible", "input": rows, "expected": expected}
    model, _ = load(run)
    with TemporaryDirectory(prefix=".rw9-group-edit-", dir=output.parent) as temp:
        work = Path(temp)
        before = work / "before"
        before.mkdir()
        observed, = check_programs(before, {"original": (source, [test])})["original"]
        try:
            action, tokens = model.predict({"source": source, "instruction": instruction, "visible": observed})
        except ValueError as error:
            return {"status": "abstained", "reason": str(error)}
        candidate = apply_action(source, parsed, action)
        after = work / "after"
        after.mkdir()
        checks = check_programs(after, {"candidate": (candidate, [test, *behavior_tests(policy)])})["candidate"]
        failures = [item for item in checks if not item["passed"]]
        if failures:
            return {"status": "abstained", "action": action, "input_tokens": tokens, "failed_tests": failures}
        output.hardlink_to(after / "candidate.ts")
    return {"status": "unchanged" if action == "keep" else "repaired", "action": action, "input_tokens": tokens,
            "visible_passed_before": observed["passed"], "passed_tests": len(checks), "output": str(output)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    start = commands.add_parser("train")
    start.add_argument("--output", type=Path, required=True)
    start.add_argument("--seed", type=int, default=42)
    start.add_argument("--variants", type=int, default=16, help="Training variants per policy and edit")
    start.add_argument("--validation-variants", type=int, default=4)
    start.add_argument("--epochs", type=int, default=36)
    start.add_argument("--batch-size", type=int, default=16)
    start.add_argument("--diverse", action="store_true", help="Use multiple training styles and the unseen transfer suite")
    start.add_argument("--paired", action="store_true", help="Train with paired instructions and evaluate on the contrast suite")
    start.add_argument("--base-run", type=Path, help="Continue from this saved model and tokenizer with a new optimizer")
    start.add_argument("--budget-minutes", type=float, help="Stop training once this wall-time budget is reached")
    start.add_argument("--patience", type=int, help="Stop after this many epochs without a better validation action count")
    start.add_argument("--min-epochs", type=int, default=1, help="Run at least this many epochs before stopping on a plateau")
    evaluate = commands.add_parser("evaluate", help="Run the hand-authored benchmark on a saved model")
    evaluate.add_argument("--run", type=Path, required=True)
    evaluate.add_argument("--output", type=Path, required=True)
    evaluate.add_argument("--suite", choices=SUITES, default="original")
    demo = commands.add_parser("demo", help="Use a hand-authored case as interactive input")
    demo_cases = {case["id"]: case for suite in SUITES for case in challenge_cases(suite=suite)}
    demo.add_argument("--case", choices=demo_cases, required=True)
    use = commands.add_parser("repair")
    use.add_argument("--source", type=Path, required=True)
    use.add_argument("--instruction", required=True)
    use.add_argument("--expect", required=True, help="Independent policy ORDER,DUPLICATES,EMPTY")
    use.add_argument("--visible-test", type=Path, help="Optional JSON file with input and expected output")
    stats = commands.add_parser("inventory", help="Count actual training examples, words and TypeScript lines")
    stats.add_argument("--run", type=Path, required=True)
    stats.add_argument("--range-run", type=Path)
    stats.add_argument("--language-run", type=Path)
    for command in (demo, use):
        command.add_argument("--run", type=Path, required=True)
        command.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    torch.set_num_threads(1)
    try:
        if args.command == "train":
            result = run_training(args.output, seed=args.seed, variants=args.variants,
                                  validation_variants=args.validation_variants, epochs=args.epochs, batch_size=args.batch_size,
                                  diverse=args.diverse, budget_seconds=None if args.budget_minutes is None else args.budget_minutes * 60,
                                  patience=args.patience, min_epochs=args.min_epochs, base_run=args.base_run, paired=args.paired)
        elif args.command == "evaluate":
            if args.output.exists():
                raise FileExistsError(f"Benchmark output already exists: {args.output}")
            model, epoch = load(args.run)
            with TemporaryDirectory(prefix=".rw9-group-benchmark-", dir=args.output.parent) as temp:
                work = Path(temp)
                checked = benchmark(model, epoch, work, suite=args.suite)
                staged = work / "benchmark.json"
                write_json(staged, checked)
                args.output.hardlink_to(staged)
            result = checked["summary"]
        elif args.command == "demo":
            case = demo_cases[args.case]
            result = repair(args.run, case["source"], case["instruction"], case["policy"], args.output, case["visible"])
            result = {"case": case["id"], "instruction": case["instruction"], **result}
        elif args.command == "inventory":
            result = inventory(args.run, args.range_run, args.language_run)
        else:
            visible = json.loads(args.visible_test.read_text(encoding="utf-8")) if args.visible_test else None
            result = repair(args.run, args.source.read_bytes().decode("utf-8"), args.instruction,
                            parse_policy(args.expect), args.output, visible)
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.SubprocessError) as error:
        parser.exit(1, f"RW-9 grouping failed: {error}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 2 if result.get("status") == "abstained" else 0


if __name__ == "__main__":
    raise SystemExit(main())
