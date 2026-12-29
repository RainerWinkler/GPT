"""Generate data, train a repair model, and verify its TypeScript edits."""

import argparse
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import torch

from .generate_dataset import verify_programs
from .repair_cases import acceptance_tests, apply_action, build_splits, challenge_cases, parse_source
from .repair_model import load, train


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def baseline_action(match):
    # A hand-written comparator rule is a strong baseline for this restricted grammar.
    if match["lower_op"] == ">":
        return "include_lower"
    if match["upper_op"] == "<":
        return "include_upper"
    return "unchanged"


def evaluate_cases(model, cases, work):
    work.mkdir()
    actions = model.predict([case["source"] for case in cases])
    programs = {}
    for index, (case, action) in enumerate(zip(cases, actions)):
        source = case["source"]
        match, lower, upper = parse_source(source)
        tests = acceptance_tests(lower, upper) + case.get("tests", [])
        programs[f"original_{index}"] = (source, tests)
        programs[f"baseline_{index}"] = (apply_action(source, match, baseline_action(match)), tests)
        candidate = apply_action(source, match, action)
        if candidate is not None:
            programs[f"model_{index}"] = (candidate, tests)

    results = verify_programs(work, programs)
    predictions = []
    for index, (case, action) in enumerate(zip(cases, actions)):
        original_passes = all(test["passed"] for test in results[f"original_{index}"])
        if original_passes != (case["action"] == "unchanged"):
            raise RuntimeError(f"Evaluation fixture {case['id']} has unexpected original behavior.")
        checked = results.get(f"model_{index}", [])
        verified = bool(checked) and all(test["passed"] for test in checked)
        predictions.append({"id": case["id"], "expected_action": case["action"], "model_action": action,
                            "verified": verified,
                            "baseline_verified": all(test["passed"] for test in results[f"baseline_{index}"])})
    bugs = [case for case in predictions if case["expected_action"] != "unchanged"]
    clean = [case for case in predictions if case["expected_action"] == "unchanged"]
    return {"cases": len(predictions), "action_correct": sum(p["expected_action"] == p["model_action"] for p in predictions),
            "verified_repairs": sum(p["verified"] for p in bugs), "repair_cases": len(bugs),
            "verified_unchanged": sum(p["verified"] and p["model_action"] == "unchanged" for p in clean),
            "clean_cases": len(clean), "baseline_verified": sum(p["baseline_verified"] for p in predictions),
            "predictions": predictions}


def evaluate_run(run, work):
    model, epoch = load(run)
    cases = [json.loads(line) for line in (run / "test.jsonl").read_text(encoding="utf-8").splitlines()]
    return {"checkpoint_epoch": epoch,
            "held_out_ranges": evaluate_cases(model, cases, work / "generated"),
            "authored_cases": evaluate_cases(model, challenge_cases(), work / "authored")}


def run_pipeline(output, *, seed=42, epochs=20, batch_size=16, train_ranges=64, validation_ranges=12, test_ranges=12):
    output = Path(output).resolve()
    if output.exists():
        raise FileExistsError(f"Run directory already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".rw9-run-", dir=output.parent) as temp:
        work = Path(temp)
        fixtures = work / "fixtures"
        fixtures.mkdir()
        splits = build_splits(fixtures, seed, train_ranges, validation_ranges, test_ranges)
        run = work / "run"
        run.mkdir()
        for split, cases in splits.items():
            (run / f"{split}.jsonl").write_text("".join(json.dumps(case) + "\n" for case in cases), encoding="utf-8")
        write_json(run / "config.json", {"seed": seed, "epochs": epochs, "batch_size": batch_size,
                                         "ranges": {"train": train_ranges, "validation": validation_ranges,
                                                    "test": test_ranges}, "torch": str(torch.__version__),
                                         "device": "cpu", "threads": torch.get_num_threads()})
        history = train(splits["train"], splits["validation"], run, seed=seed, epochs=epochs, batch_size=batch_size)
        write_json(run / "history.json", history)
        evaluation = evaluate_run(run, work)
        write_json(run / "evaluation.json", evaluation)
        if output.exists():
            raise FileExistsError(f"Run directory already exists: {output}")
        run.rename(output)
    return evaluation


def repair_file(run, source_path, output):
    source = source_path.read_bytes().decode("utf-8")
    try:
        match, lower, upper = parse_source(source)
    except ValueError as error:
        return {"status": "abstained", "reason": str(error)}
    model, _ = load(run)
    try:
        action, = model.predict([source])
    except ValueError as error:
        return {"status": "abstained", "reason": str(error)}
    candidate = apply_action(source, match, action)
    if candidate is None:
        return {"status": "abstained", "action": action, "reason": "The predicted edit is inapplicable."}
    with TemporaryDirectory(prefix=".rw9-repair-", dir=output.parent) as directory:
        work = Path(directory)
        tests = acceptance_tests(lower, upper)
        results = verify_programs(work, {"candidate": (candidate, tests)})["candidate"]
        failures = [test for test in results if not test["passed"]]
        if failures:
            return {"status": "abstained", "action": action, "failed_tests": failures}
        output.hardlink_to(work / "candidate.ts")
    return {"status": "unchanged" if action == "unchanged" else "repaired", "action": action,
            "output": str(output), "passed_tests": len(results)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threads", type=int, default=1, help="PyTorch CPU threads")
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="Generate splits, train, and evaluate")
    run.add_argument("--output", type=Path, required=True)
    run.add_argument("--seed", type=int, default=42)
    run.add_argument("--epochs", type=int, default=20)
    run.add_argument("--batch-size", type=int, default=16)
    run.add_argument("--train-ranges", type=int, default=64)
    run.add_argument("--validation-ranges", type=int, default=12)
    run.add_argument("--test-ranges", type=int, default=12)
    evaluate = commands.add_parser("evaluate", help="Re-run the saved and authored evaluations")
    evaluate.add_argument("--run", type=Path, required=True)
    repair = commands.add_parser("repair", help="Predict and verify a single-file edit")
    repair.add_argument("--run", type=Path, required=True)
    repair.add_argument("--source", type=Path, required=True)
    repair.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.threads < 1:
        parser.error("--threads must be positive")
    torch.set_num_threads(args.threads)
    try:
        if args.command == "run":
            result = run_pipeline(args.output, seed=args.seed, epochs=args.epochs, batch_size=args.batch_size,
                                  train_ranges=args.train_ranges, validation_ranges=args.validation_ranges,
                                  test_ranges=args.test_ranges)
        elif args.command == "evaluate":
            with TemporaryDirectory(prefix=".rw9-evaluate-", dir=args.run.parent) as directory:
                result = evaluate_run(args.run, Path(directory))
        else:
            result = repair_file(args.run, args.source, args.output)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        parser.exit(1, f"RW-9 failed: {error}\n")
    if args.command != "repair":
        for key in ("held_out_ranges", "authored_cases"):
            del result[key]["predictions"]
    print(json.dumps(result, indent=2))
    return 2 if result.get("status") == "abstained" else 0


if __name__ == "__main__":
    raise SystemExit(main())
