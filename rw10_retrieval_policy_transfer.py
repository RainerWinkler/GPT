"""Compare a learned one-query policy with two rules on structured document cases."""

import argparse
from collections import Counter
from itertools import product
import json
from pathlib import Path
import sys
from time import perf_counter

import torch
from torch import nn


DATA = Path(__file__).with_name("reports") / "2027-01-01-rw-10-abruftransfer.json"
SEEDS = (11, 23, 37)
STEPS = 200


def buckets(targets, readings):
    """Count both target values for every possible reply."""
    counts = {}
    for target, reading in zip(targets, readings, strict=True):
        counts.setdefault(reading, [0, 0])[target] += 1
    return tuple(sorted(tuple(sorted(count)) for count in counts.values()))


def resolved_value(counts):
    return sum(larger for smaller, larger in counts if smaller == 0)


class RetrievalModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.score = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 1))

    def forward(self, counts):
        # Padding represents replies that cannot occur.
        present = counts[..., 1] > 0
        return (self.score(counts).squeeze(-1) * present).sum(dim=-1)


def fit(seed):
    rows = []
    labels = []
    for targets in product((0, 1), repeat=4):
        if sum(targets) != 2:
            continue
        for readings in product(("links", "rechts"), repeat=4):
            counts = buckets(targets, readings)
            rows.append(counts + ((0, 0),) * (2 - len(counts)))
            labels.append(resolved_value(counts))
    inputs = torch.tensor(rows, dtype=torch.float32)
    desired = torch.tensor(labels, dtype=torch.float32)
    torch.manual_seed(seed)
    model = RetrievalModel()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.02)
    for _ in range(STEPS):
        optimizer.zero_grad()
        loss = nn.functional.mse_loss(model(inputs), desired)
        loss.backward()
        optimizer.step()
    model.eval()
    with torch.inference_mode():
        mse = nn.functional.mse_loss(model(inputs), desired).item()
    info = {"examples": len(rows), "distinct_features": len(set(rows)), "mse": round(mse, 8),
            "parameters": sum(parameter.numel() for parameter in model.parameters())}
    return model, info


def choose(targets, candidates, score, threshold):
    if len(set(targets)) == 1 or not candidates:
        return None, {}
    scores = {
        tool: round(score(buckets(targets, candidates[tool])), 8)
        for tool in sorted(candidates)
    }
    best = max(scores, key=scores.__getitem__)
    return (best if scores[best] >= threshold else None), scores


def evaluate(cases, policy, *, reverse):
    results = {}
    totals = Counter()
    for case in cases:
        targets = case["targets"]
        world_order = list(range(len(targets)))
        tools = tuple(case["tools"])
        if reverse:
            world_order.reverse()
            tools = tools[::-1]
        bank = dict(zip(case["tools"], case["readings"], strict=True))
        available = {
            tool: [bank[tool][i] for i in world_order]
            for tool in tools if tool not in case.get("unavailable", ())
        }
        selection, scores = policy([targets[i] for i in world_order], available)
        expected = set(case["expected_solved"])
        replies = bank[selection] if selection is not None and not case.get("empty_delivery") else None
        solved = []
        decisions = []
        metrics = Counter()
        for index, truth in enumerate(targets):
            reply = replies[index] if replies else None
            possible = {target for i, target in enumerate(targets) if reply is None or replies[i] == reply}
            decision = next(iter(possible)) if len(possible) == 1 else None
            decisions.append({"reply": reply, "decision": decision})
            supported = decision == truth and possible == {truth}
            if supported:
                solved.append(index)
            metrics.update({
                "supported": int(supported),
                "unsupported": int(decision is not None and not supported),
                "correct_abstention": int(decision is None and index not in expected),
                "missed": int(decision is None and index in expected),
                "queries": int(selection is not None),
                "queries_without_solution": int(selection is not None and not supported),
                "unnecessary_queries": int(selection is not None and case["expected_tool"] is None),
                "empty_replies": int(selection is not None and reply is None),
            })
        results[case["id"]] = {
            "tool": selection, "scores": scores, "solved": solved,
            "decisions": decisions, "counts": dict(metrics),
        }
        totals.update(metrics)
    return results, dict(totals)


def check_reference(cases, results):
    for case in cases:
        result = results[case["id"]]
        if result["tool"] != case["expected_tool"] or result["solved"] != case["expected_solved"]:
            raise ValueError(f"Reference differs from hand table for {case['id']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    cases = json.loads(DATA.read_text(encoding="utf-8"))
    if len({case["id"] for case in cases}) != len(cases):
        raise ValueError("Duplicate case")
    policies = {
        "reference": lambda targets, candidates: choose(targets, candidates, resolved_value, 1),
        "distinct_replies": lambda targets, candidates: choose(targets, candidates, len, 2),
    }
    output = {"torch": torch.__version__, "training": {}, "arms": {}}
    for name, policy in policies.items():
        start = perf_counter()
        results, totals = evaluate(cases, policy, reverse=args.reverse)
        print(f"{name} evaluation_seconds={perf_counter() - start:.6f}", file=sys.stderr)
        if name == "reference":
            check_reference(cases, results)
        output["arms"][name] = {"cases": results, "totals": totals}

    for seed in SEEDS:
        start = perf_counter()
        model, info = fit(seed)
        print(f"seed={seed} fit_seconds={perf_counter() - start:.4f}", file=sys.stderr)
        start = perf_counter()
        with torch.inference_mode():
            def policy(targets, candidates):
                def score(counts):
                    return model(torch.tensor(counts, dtype=torch.float32)).item()

                return choose(targets, candidates, score, 0.5)

            results, totals = evaluate(cases, policy, reverse=args.reverse)
        print(f"seed={seed} evaluation_seconds={perf_counter() - start:.6f}", file=sys.stderr)
        name = f"model_{seed}"
        output["training"][name] = info
        output["arms"][name] = {"cases": results, "totals": totals}
    print(json.dumps(output, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
