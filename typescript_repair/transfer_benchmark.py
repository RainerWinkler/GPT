"""Probe a saved RW-9 model on new range-filter cases without retraining."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import torch

from .generate_dataset import verify_programs
from .pipeline import repair_file, write_json
from .repair_cases import challenge_cases, model_input
from .repair_model import load


FIXTURES = Path(__file__).with_name("transfer_cases.json")


def previous_inputs(run):
    known = {model_input(case["source"]) for case in challenge_cases()}
    for split in ("train", "validation", "test"):
        path = run / f"{split}.jsonl"
        for line in path.read_text(encoding="utf-8").splitlines():
            known.add(model_input(json.loads(line)["source"]))
    return known


def judge(work, programs):
    if not programs:
        return {}
    work.mkdir()
    return verify_programs(work, programs)


def run_benchmark(run, work):
    fixture_bytes = FIXTURES.read_bytes()
    cases = json.loads(fixture_bytes)
    known = previous_inputs(run)
    for case in cases:
        source = model_input(case["source"])
        if source in known:
            raise ValueError(f"Transfer case {case['id']} repeats a previous model input.")
        known.add(source)

    _, checkpoint_epoch = load(run)
    originals = {case["id"]: (case["source"], case["tests"]) for case in cases}
    before = judge(work / "originals", originals)
    runtime = work / "repair"
    runtime.mkdir()
    results = []
    candidates = {}
    for case in cases:
        case_id = case["id"]
        original_correct = all(test["passed"] for test in before[case_id])
        if original_correct != case.get("original_correct", False):
            raise RuntimeError(f"Incorrect expected starting behavior in {case_id}.")
        input_path = runtime / "input.ts"
        output_path = runtime / f"{case_id}.ts"
        input_path.write_bytes(case["source"].encode("utf-8"))
        repair = repair_file(run, input_path, output_path)
        repair.pop("output", None)
        result = {"id": case_id, "group": case["group"], "original_correct": original_correct,
                  "repair": repair, "source": case["source"], "before": before[case_id]}
        if repair["status"] == "abstained":
            if output_path.exists():
                raise RuntimeError(f"Abstention unexpectedly published a file for {case_id}.")
        else:
            candidate = output_path.read_bytes().decode("utf-8")
            result["candidate"] = candidate
            candidates[case_id] = (candidate, case["tests"])
        results.append(result)

    after = judge(work / "candidates", candidates)
    groups = {}
    for result in results:
        case_id = result["id"]
        if case_id not in after:
            outcome = "abstained"
        else:
            result["after"] = after[case_id]
            if not all(test["passed"] for test in after[case_id]):
                outcome = "incorrect_output"
            elif not result["original_correct"]:
                outcome = "verified_repair"
            elif result["candidate"] == result["source"]:
                outcome = "verified_unchanged"
            else:
                outcome = "unnecessary_edit"
        result["outcome"] = outcome
        groups.setdefault(result["group"], Counter())[outcome] += 1

    return {"checkpoint_epoch": checkpoint_epoch,
            "checkpoint_sha256": hashlib.sha256((run / "model.pt").read_bytes()).hexdigest(),
            "fixture_sha256": hashlib.sha256(fixture_bytes).hexdigest(),
            "outcomes": dict(Counter(result["outcome"] for result in results)),
            "groups": groups, "cases": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True, help="Existing RW-9 training run")
    parser.add_argument("--output", type=Path, required=True, help="New JSON result file in an existing directory")
    args = parser.parse_args()
    torch.set_num_threads(1)
    try:
        if args.output.exists():
            raise FileExistsError(f"Benchmark output already exists: {args.output}")
        with TemporaryDirectory(prefix=".rw9-transfer-", dir=args.output.parent) as directory:
            work = Path(directory)
            result = run_benchmark(args.run, work)
            staged = work / "benchmark.json"
            write_json(staged, result)
            args.output.hardlink_to(staged)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        parser.exit(1, f"RW-9 transfer benchmark failed: {error}\n")
    print(json.dumps({key: result[key] for key in ("checkpoint_epoch", "outcomes", "groups")}, indent=2))


if __name__ == "__main__":
    main()
