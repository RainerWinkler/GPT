"""Generate and verify single-file TypeScript range-filter repairs for RW-9."""

import argparse
import hashlib
import json
from pathlib import Path
import random
import shutil
import subprocess
from tempfile import TemporaryDirectory


PROJECT = Path(__file__).resolve().parent
TSC = PROJECT / "node_modules" / "typescript" / "lib" / "tsc.js"
FAMILY = "inclusive_range_filter"
GENERATOR_VERSION = 1
MUTATIONS = {"omit_lower_bound": "lower_boundary", "omit_upper_bound": "upper_boundary"}


def source_code(lower, upper, mutation=None):
    above_lower = f"value {'>' if mutation == 'omit_lower_bound' else '>='} {lower}"
    below_upper = f"value {'<' if mutation == 'omit_upper_bound' else '<='} {upper}"
    return (
        "export function selectInRange(values: number[]): number[] {\n"
        f"    return values.filter(value => {above_lower} && {below_upper});\n"
        "}\n"
    )


def range_tests(lower, upper):
    return [
        {"name": "lower_boundary", "input": [lower - 1, lower, lower + 1], "expected": [lower, lower + 1]},
        {"name": "upper_boundary", "input": [upper + 1, upper, upper - 1], "expected": [upper, upper - 1]},
        {"name": "order_and_duplicates", "input": [upper - 1, lower + 1, upper - 1, lower - 1, upper + 1],
         "expected": [upper - 1, lower + 1, upper - 1]},
        {"name": "empty_input", "input": [], "expected": []},
    ]


def run_command(args, directory):
    result = subprocess.run(args, cwd=directory, capture_output=True, encoding="utf-8", timeout=60)
    if result.returncode:
        detail = (result.stdout + result.stderr).strip()
        raise RuntimeError(f"{Path(args[1]).name} exited with status {result.returncode}\n{detail}")
    return result.stdout.strip()


def verify_programs(work, programs, *, export_name="selectInRange"):
    """Type-check and run repository fixtures against a batch of supported programs."""
    node = shutil.which("node")
    if node is None or not TSC.is_file():
        raise RuntimeError("Node.js and the local compiler are required. Run npm ci --prefix typescript_repair.")
    fixtures = []
    for name, (source, tests) in programs.items():
        (work / f"{name}.ts").write_bytes(source.encode("utf-8"))
        fixtures.append({"name": name, "tests": tests})
    config = {
        "compilerOptions": {"strict": True, "noEmitOnError": True, "target": "ES2020",
                            "module": "CommonJS", "outDir": "compiled", "types": []},
        "include": ["*.ts"],
    }
    (work / "package.json").write_text('{"type":"commonjs"}', encoding="utf-8")
    (work / "tsconfig.json").write_text(json.dumps(config), encoding="utf-8")
    (work / "checks.json").write_text(json.dumps(fixtures), encoding="utf-8")
    run_command([node, str(TSC), "--project", "tsconfig.json"], work)
    return json.loads(run_command([node, str(PROJECT / "verify.cjs"), export_name], work))


def generate_dataset(output, *, seed=42, variants=4):
    """Publish a verified JSONL dataset and manifest in a new directory."""
    if variants < 1:
        raise ValueError("variants must be at least 1")
    output = Path(output).resolve()
    if output.exists():
        raise FileExistsError(f"Output directory already exists: {output}")
    node = shutil.which("node")
    if node is None or not TSC.is_file():
        raise RuntimeError("Node.js and the local compiler are required. Run npm ci --prefix typescript_repair.")

    rng = random.Random(seed)
    span = max(20, variants)
    ranges = [(lower, lower + rng.randint(3, 10)) for lower in rng.sample(range(-span, span + 1), variants)]
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".rw9-", dir=output.parent) as temp:
        work = Path(temp)
        programs = {}
        written = {}
        for variant, (lower, upper) in enumerate(ranges):
            tests = range_tests(lower, upper)
            for mutation in (None, *MUTATIONS):
                name = f"range_{variant}_{mutation or 'reference'}"
                source = source_code(lower, upper, mutation)
                written[variant, mutation] = (name, source)
                programs[name] = (source, tests)
        checked = verify_programs(work, programs)

        rows = []
        for variant, (lower, upper) in enumerate(ranges):
            name, reference = written[variant, None]
            if not all(test["passed"] for test in checked[name]):
                raise RuntimeError(f"Reference {name} failed its behavioral checks")
            for mutation, expected_failure in MUTATIONS.items():
                name, code = written[variant, mutation]
                failures = [test for test in checked[name] if not test["passed"]]
                if [test["name"] for test in failures] != [expected_failure]:
                    raise RuntimeError(f"{name} did not fail exactly the targeted check: {failures}")
                failure = failures[0]
                prompt = (
                    f"Repair selectInRange to keep all numbers from {lower} to {upper}, both inclusive. "
                    "Preserve order and duplicates. Return the corrected TypeScript file.\n\n"
                    f"Source:\n{code}\n"
                    "The TypeScript type check passed.\n"
                    f"Test {failure['name']} failed for input {failure['input']}. "
                    f"Expected {failure['expected']}, got {failure['actual']}.\n"
                )
                rows.append({
                    "id": f"rw9-{seed}-{lower}-{upper}-{mutation}",
                    "prompt": prompt,
                    "completion": reference,
                    "metadata": {"family": FAMILY, "mutation": mutation, "seed": seed,
                                 "variant": variant, "lower": lower, "upper": upper,
                                 "failed_test": expected_failure},
                })

        data = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows).encode("utf-8")
        checks = [test for results in checked.values() for test in results]
        manifest = {
            "generator_version": GENERATOR_VERSION,
            "family": FAMILY,
            "seed": seed,
            "variants": variants,
            "examples_by_mutation": dict.fromkeys(MUTATIONS, variants),
            "examples": len(rows),
            "typed_programs": len(programs),
            "behavioral_checks": len(checks),
            "observed_failures": sum(not test["passed"] for test in checks),
            "train_sha256": hashlib.sha256(data).hexdigest(),
            "node_version": subprocess.check_output([node, "--version"], cwd=work, text=True, timeout=10).strip(),
            "typescript_version": run_command([node, str(TSC), "--version"], work).removeprefix("Version "),
        }
        complete = work / "export"
        complete.mkdir()
        (complete / "train.jsonl").write_bytes(data)
        (complete / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        if output.exists():
            raise FileExistsError(f"Output directory already exists: {output}")
        complete.rename(output)
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New directory for train.jsonl and manifest.json")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--variants", type=int, default=4, help="Number of ranges; two repairs per range")
    args = parser.parse_args()
    try:
        manifest = generate_dataset(args.output, seed=args.seed, variants=args.variants)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        parser.exit(1, f"RW-9 dataset generation failed: {error}\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
