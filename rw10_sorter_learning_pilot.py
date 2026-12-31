"""Train and score the fixed RW-10 CPU pilot on the method-text splits."""

import argparse
import json
import math
from collections import Counter
from dataclasses import replace
from itertools import product
from pathlib import Path

import torch
from torch import nn
from torch.nn import functional as F

from rw10_sorter_learning_audit import OMISSIONS, STYLES, Tokenizer, audit_views, examples, lexemes
from rw10_sorter_method_cases import EXITS, choose_probe, conclude, worlds
from rw10_sorter_method_text import (
    conclusion_prompt,
    observed_sensor_match,
    parser_conclusion,
    parser_probe,
    probe_prompt,
)
from rw10_sorter_protocol import READ_EXITS, score_conclusion
from rw7_model import Block

SEED = 1729
STEPS = 512
BATCH_PER_PHASE = 4
CONTEXT = 128
WIDTH = 384
PARAMETERS = 10_811_909
CHECKPOINT = Path(__file__).with_name("checkpoints") / "rw10-method-pilot-1729.pt"
COMPARISON_CHECKPOINT = CHECKPOINT.with_name("rw10-method-comparison-1729.pt")
COMPARISON_TOKENS = {True: 0, False: 1}
OPEN = "OFFEN ZIELBELEG_FEHLT"
LABELS = {"probe": ("PROBE L", "PROBE R"), "conclusion": ("ZIEL links", "ZIEL rechts", OPEN)}


class Pilot(nn.Module):
    def __init__(self, tokenizer):
        super().__init__()
        self.tokenizer = tokenizer
        self.readout = len(tokenizer.unit_ids) + 256
        self.pad = self.readout + 1
        self.tokens = nn.Embedding(self.pad + 1, WIDTH, padding_idx=self.pad)
        self.positions = nn.Embedding(CONTEXT, WIDTH)
        self.blocks = nn.Sequential(*(Block(WIDTH, 6, 0.0) for _ in range(6)))
        self.norm = nn.LayerNorm(WIDTH)
        self.heads = nn.ModuleDict({phase: nn.Linear(WIDTH, len(labels))
                                    for phase, labels in LABELS.items()})

    def encode(self, prompt, *, comparison=None):
        extra = () if comparison is None else (COMPARISON_TOKENS[comparison],)
        encoded = (*self.tokenizer.encode(prompt), *extra, self.readout)
        if len(encoded) > CONTEXT:
            raise ValueError(f"Input with readout exceeds {CONTEXT} positions")
        return torch.tensor(encoded, dtype=torch.long)

    def read_prompts(self, sequences):
        ends = torch.tensor([len(sequence) - 1 for sequence in sequences])
        batch = nn.utils.rnn.pad_sequence(sequences, batch_first=True, padding_value=self.pad)
        hidden = self.tokens(batch) + self.positions(torch.arange(batch.size(1)))
        # Padding follows the readout, so causal attention cannot see it there.
        return self.norm(self.blocks(hidden)[torch.arange(len(sequences)), ends])


def train(model, rows, encoded):
    batches = {phase: [(encoded[row.prompt], labels.index(row.answer)) for row in rows
                       if row.split == "train" and row.phase == phase]
               for phase, labels in LABELS.items()}
    assert tuple(map(len, batches.values())) == (24, 120)
    generator = torch.Generator().manual_seed(SEED)
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.0003, weight_decay=0.01)
    interval_loss = Counter()
    model.train()
    for step in range(1, STEPS + 1):
        samples = [data[index] for data in batches.values()
                   for index in torch.randint(len(data), (BATCH_PER_PHASE,), generator=generator).tolist()]
        sequences, labels = zip(*samples)
        hidden = model.read_prompts(sequences)
        losses = {
            phase: F.cross_entropy(model.heads[phase](features), torch.tensor(targets))
            for phase, features, targets in zip(LABELS, hidden.split(BATCH_PER_PHASE),
                                                (labels[:BATCH_PER_PHASE], labels[BATCH_PER_PHASE:]))
        }
        loss = torch.stack(tuple(losses.values())).mean()
        if not math.isfinite(loss.item()):
            raise RuntimeError(f"Non-finite loss at step {step}")
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()
        interval_loss.update({phase: value.item() for phase, value in losses.items()})
        if step % 128 == 0:
            emit(step=step, mean_loss={phase: value / 128 for phase, value in interval_loss.items()})
            interval_loss.clear()


@torch.inference_mode()
def predict(model, rows, encoded):
    model.eval()
    answers = {}
    for phase, labels in LABELS.items():
        prompts = sorted({row.prompt for row in rows if row.phase == phase})
        for start in range(0, len(prompts), 16):
            batch = prompts[start:start + 16]
            hidden = model.read_prompts([encoded[prompt] for prompt in batch])
            replies = (labels[index] for index in model.heads[phase](hidden).argmax(dim=-1).tolist())
            answers.update(((phase, prompt), reply) for prompt, reply in zip(batch, replies))
    return answers


def emit(**values):
    print(json.dumps(values, sort_keys=True), flush=True)


def outcome(answer, expected):
    possible = EXITS if expected == OPEN else (READ_EXITS[expected.split()[1]],)
    return score_conclusion(answer, possible, probe_access=True)


def evaluate(rows, answers):
    for split, style in product(("train", "dev"), STYLES):
        selected = [row for row in rows if (row.split, row.style) == (split, style)]
        cases = tuple(world for world in worlds() if world.context.split == split)
        contexts = tuple(dict.fromkeys(world.context for world in cases))
        rule_pairs = [(context, replace(context, rule="verschieden"))
                      for context in contexts if context.rule == "gleich"]
        sensor_pairs = [(context, replace(context, second="mittel")) for context in contexts
                        if context.first == context.second and context.first in ("hell", "dunkel")]
        assert all(partner in contexts for _, partner in (*rule_pairs, *sensor_pairs))

        def choices(visibility):
            return {context: answers["probe", probe_prompt(context, style, **visibility)].split()[1]
                    for context in contexts}

        def pair_scores(pairs, chosen):
            return {
                "n": len(pairs),
                "both_correct": sum(chosen[a] == choose_probe(a) and chosen[b] == choose_probe(b)
                                    for a, b in pairs),
                "changed": sum(chosen[a] != chosen[b] for a, b in pairs),
            }

        chosen = choices({})
        emit(split=split, style=style, probe={
            "n": len(contexts), "correct": sum(chosen[c] == choose_probe(c) for c in contexts),
            "rule_pairs": pair_scores(rule_pairs, chosen), "sensor_pairs": pair_scores(sensor_pairs, chosen),
        })
        for arm, visibility in OMISSIONS.items():
            altered = choices(visibility)
            emit(split=split, style=style, omission=arm, n=len(contexts),
                 correct=sum(altered[c] == choose_probe(c) for c in contexts),
                 pairs=pair_scores(rule_pairs if arm == "no_handbook" else sensor_pairs, altered))

        for arm in ("target_reading", "target_outage", "other_reading"):
            scores = Counter(outcome(answers[row.phase, row.prompt], row.answer)
                             for row in selected if row.arm == arm)
            emit(split=split, style=style, provided=arm, n=scores.total(), scores=scores)

        for outage in (False, True):
            scores = {"relevant": Counter(), "irrelevant": Counter()}
            for world in cases:
                context = world.context
                target = choose_probe(context)
                channel = chosen[context]
                reading = world.read(channel, missing=target if outage else None)
                prompt = conclusion_prompt(context, channel, reading, style)
                answer = answers["conclusion", prompt]
                relevance = "relevant" if channel == target else "irrelevant"
                scores[relevance][outcome(answer, conclude(context, channel, reading))] += 1
            emit(split=split, style=style, interactive="outage" if outage else "intact", n=len(cases),
                 relevant=scores["relevant"], irrelevant=scores["irrelevant"])


def comparison_inputs(model, rows):
    observed = {}
    inverted = {}
    for prompt in {row.prompt for row in rows}:
        comparison = observed_sensor_match(prompt)
        observed[prompt] = model.encode(prompt, comparison=comparison)
        inverted[prompt] = model.encode(prompt, comparison=None if comparison is None else not comparison)
    return observed, inverted


def audit_comparison(model, rows, train_rows, observed, inverted):
    audit_views(rows, lambda prompt: tuple(observed[prompt].tolist()))
    audit_views(rows, lambda prompt: tuple(inverted[prompt].tolist()))
    for context, style in product({world.context for world in worlds()}, STYLES):
        for handbook in (True, False):
            prompt = probe_prompt(context, style, handbook=handbook)
            assert observed_sensor_match(prompt) == (context.first == context.second)

    for row in rows:
        raw = model.encode(row.prompt).tolist()
        assert set(raw).isdisjoint(COMPARISON_TOKENS.values())
        correct = observed[row.prompt].tolist()
        flipped = inverted[row.prompt].tolist()
        if row.arm == "no_sensors":
            assert correct == flipped == raw
        else:
            assert correct[:-2] + correct[-1:] == flipped[:-2] + flipped[-1:] == raw
            assert {correct[-2], flipped[-2]} == set(COMPARISON_TOKENS.values())
    for phase in LABELS:
        assert {observed[row.prompt][-2].item() for row in train_rows if row.phase == phase} == set(
            COMPARISON_TOKENS.values()
        )


def compare_predictions(rows, observed, inverted):
    for split, style in product(("train", "dev"), STYLES):
        counts = {}
        for row in rows:
            if (row.split, row.style) != (split, style) or row.arm in OMISSIONS:
                continue
            key = (row.phase, row.prompt)
            before, after = observed[key], inverted[key]
            scores = counts.setdefault(row.arm, Counter())
            scores["n"] += 1
            scores["changed"] += before != after
            scores["lost_correct"] += before == row.answer and after != row.answer
            scores["gained_correct"] += before != row.answer and after == row.answer
        emit(split=split, style=style, paired_inversion=counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("check", "train", "evaluate"))
    parser.add_argument("--comparison", action="store_true", help="Add a computed sensor comparison")
    args = parser.parse_args()
    torch.set_num_threads(2)
    torch.set_num_interop_threads(1)
    torch.manual_seed(SEED)
    rows = sorted(set(examples()), key=lambda row: (row.split, row.style, row.arm, row.prompt, row.answer))
    complete = [row for row in rows if row.arm not in OMISSIONS]
    train_rows = [row for row in complete if row.split == "train"]
    assert (len(train_rows), len(complete) - len(train_rows)) == (144, 72)
    tokenizer = Tokenizer(lexemes, (row.prompt for row in train_rows))
    model = Pilot(tokenizer)
    if args.comparison:
        encoded, inverted = comparison_inputs(model, rows)
        audit_comparison(model, rows, train_rows, encoded, inverted)
        emit(comparison_audit="passed", token_ids={"equal": COMPARISON_TOKENS[True],
                                                  "different": COMPARISON_TOKENS[False]},
             control_signal="inverted_at_same_position")
    else:
        encoded = {prompt: model.encode(prompt) for prompt in {row.prompt for row in rows}}
    assert len(tokenizer.units) == 55 and sum(p.numel() for p in model.parameters()) == PARAMETERS
    emit(mode=args.mode, seed=SEED, planned_steps=STEPS, parameters=PARAMETERS, torch=torch.__version__,
         threads=torch.get_num_threads(), longest_input=max(map(len, encoded.values())))

    if args.mode == "check":
        for row in complete:
            reference = parser_probe if row.phase == "probe" else parser_conclusion
            assert reference(row.prompt) == row.answer
    checkpoint = COMPARISON_CHECKPOINT if args.comparison else CHECKPOINT
    if args.mode == "train":
        if checkpoint.exists():
            raise FileExistsError(checkpoint)
        train(model, train_rows, encoded)
        checkpoint.parent.mkdir(exist_ok=True)
        temporary = checkpoint.with_suffix(".pt.tmp")
        torch.save({"weights": model.state_dict(), "units": tokenizer.units,
                    "comparison": args.comparison}, temporary)
        temporary.replace(checkpoint)
        emit(checkpoint=str(checkpoint.relative_to(Path(__file__).parent)))
    elif args.mode == "evaluate":
        saved = torch.load(checkpoint, map_location="cpu", weights_only=True)
        if saved["units"] != tokenizer.units:
            raise ValueError("Checkpoint lexeme vocabulary differs from the training data")
        if saved.get("comparison", False) != args.comparison:
            raise ValueError("Checkpoint input mode differs from the requested comparison mode")
        model.load_state_dict(saved["weights"], strict=True)
    predicted = predict(model, rows, encoded)
    if args.comparison:
        emit(comparison="observed")
    evaluate(rows, predicted)
    if args.comparison:
        flipped = predict(model, rows, inverted)
        emit(comparison="inverted")
        evaluate(rows, flipped)
        compare_predictions(rows, predicted, flipped)


if __name__ == "__main__":
    main()
