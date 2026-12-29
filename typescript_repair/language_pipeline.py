"""Train and use the RW-9 text-guided repair model with up to 8,192 tokens."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import torch

from .generate_dataset import verify_programs
from .language_model import (
    CONTEXT_SIZE, POLICIES, TEST_TEMPLATES, apply_policy, cases_for, exact_context, load_language,
    save_language, train_language,
)
from .pipeline import write_json
from .repair_cases import acceptance_tests, parse_source, source_code


def repair_tests(lower, upper, expected):
    include_lower, include_upper = POLICIES[expected]
    return acceptance_tests(lower, upper, include_lower=include_lower, include_upper=include_upper)


def evaluate(model, work):
    note = "Review notes: the returned list keeps the original ordering and duplicates. Naming is stable.\n"
    cases = cases_for(TEST_TEMPLATES, 4020)
    programs = {}
    results = []
    for mode in ("short", "full"):
        for index, case in enumerate(cases):
            name = f"{mode}_{index}"
            lower = 4020 + case["template"] * 97
            source = source_code(lower, lower + 11, "omit_upper_bound")
            case = {**case, "source": source}
            context = exact_context(model, case, note) if mode == "full" else ""
            tokens = model.encode(source, case["instruction"], context)
            predicted = model.predict(tokens)
            expected = case["policy"]
            candidate = apply_policy(source, parse_source(source)[0], predicted)
            programs[name] = (candidate, repair_tests(lower, lower + 11, expected))
            results.append({"id": name, "mode": mode, "instruction": case["instruction"], "input_tokens": len(tokens),
                            "expected_policy": expected, "predicted_policy": predicted})
    checked = verify_programs(work, programs)
    for result in results:
        result["behavior_verified"] = all(test["passed"] for test in checked[result["id"]])
    summary = {}
    for mode in ("short", "full"):
        selected = [result for result in results if result["mode"] == mode]
        summary[mode] = {"cases": len(selected), "verified": sum(result["behavior_verified"] for result in selected),
                         "min_input_tokens": min(result["input_tokens"] for result in selected),
                         "max_input_tokens": max(result["input_tokens"] for result in selected)}
    return {"summary": summary, "cases": results}


def train_run(base, output, *, seed, epochs, long_rounds):
    if epochs < 1 or long_rounds < 1:
        raise ValueError("Training needs at least one short epoch and one full-context round.")
    output = output.resolve()
    if output.exists():
        raise FileExistsError(f"Run directory already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".rw9-language-", dir=output.parent) as directory:
        work = Path(directory)
        pending = work / "run"
        pending.mkdir()
        model, history, train_cases, val_cases, long_cases = train_language(base, seed, epochs, long_rounds)
        save_language(model, pending)
        write_json(pending / "config.json", {"seed": seed, "epochs": epochs, "long_rounds": long_rounds,
                                             "context_size": CONTEXT_SIZE, "parameters": sum(p.numel() for p in model.model.parameters()),
                                             "base_checkpoint_sha256": hashlib.sha256((base / "model.pt").read_bytes()).hexdigest()})
        write_json(pending / "history.json", history)
        write_json(pending / "data.json", {"train": train_cases, "validation": val_cases, "long_train": long_cases})
        checked = evaluate(load_language(pending), work)
        write_json(pending / "evaluation.json", checked)
        if output.exists():
            raise FileExistsError(f"Run directory already exists: {output}")
        pending.rename(output)
    return checked["summary"]


def repair_text(run, source_path, instruction, context, expected, output):
    source = source_path.read_bytes().decode("utf-8")
    try:
        match, lower, upper = parse_source(source)
        if not instruction.strip():
            raise ValueError("An instruction is required.")
        model = load_language(run)
        ids = model.encode(source, instruction, context)
    except ValueError as error:
        return {"status": "abstained", "reason": str(error)}
    policy = model.predict(ids)
    if policy != expected:
        return {"status": "abstained", "input_tokens": len(ids), "predicted_policy": policy,
                "reason": "Prediction disagrees with the independent expected policy."}
    candidate = apply_policy(source, match, policy)
    with TemporaryDirectory(prefix=".rw9-language-repair-", dir=output.parent) as directory:
        work = Path(directory)
        results = verify_programs(work, {"candidate": (candidate, repair_tests(lower, upper, expected))})["candidate"]
        if not all(test["passed"] for test in results):
            return {"status": "abstained", "input_tokens": len(ids), "reason": "Candidate failed behavior checks."}
        output.hardlink_to(work / "candidate.ts")
    return {"status": "unchanged" if candidate == source else "repaired", "input_tokens": len(ids),
            "predicted_policy": policy, "passed_tests": len(results), "output": str(output)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    train = commands.add_parser("train")
    train.add_argument("--base", type=Path, required=True)
    train.add_argument("--output", type=Path, required=True)
    train.add_argument("--seed", type=int, default=42)
    train.add_argument("--epochs", type=int, default=20)
    train.add_argument("--long-rounds", type=int, default=3)
    repair = commands.add_parser("repair")
    repair.add_argument("--run", type=Path, required=True)
    repair.add_argument("--source", type=Path, required=True)
    repair.add_argument("--instruction", required=True)
    repair.add_argument("--context", type=Path, help="Optional UTF-8 background file counted in the context limit")
    repair.add_argument("--expect", choices=POLICIES, required=True, help="Independent expectation used only for verification")
    repair.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    torch.set_num_threads(1)
    try:
        if args.command == "train":
            result = train_run(args.base, args.output, seed=args.seed, epochs=args.epochs, long_rounds=args.long_rounds)
        else:
            context = args.context.read_text(encoding="utf-8") if args.context else ""
            result = repair_text(args.run, args.source, args.instruction, context, args.expect, args.output)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        parser.exit(1, f"RW-9 language failed: {error}\n")
    print(json.dumps(result, indent=2))
    return 2 if result.get("status") == "abstained" else 0


if __name__ == "__main__":
    raise SystemExit(main())
