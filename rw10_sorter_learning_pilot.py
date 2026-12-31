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

from rw10_sorter_learning_audit import OMISSIONS, STYLES, Tokenizer, examples, lexemes
from rw10_sorter_method_cases import EXITS, choose_probe, conclude, worlds
from rw10_sorter_method_text import conclusion_prompt, parser_conclusion, parser_probe, probe_prompt
from rw10_sorter_protocol import READ_EXITS, score_conclusion
from rw7_model import Block

SEED = 1729
STEPS = 512
BATCH_PER_PHASE = 4
CONTEXT = 128
WIDTH = 384
PARAMETERS = 10_811_909
CHECKPOINT = Path(__file__).with_name("checkpoints") / "rw10-method-pilot-1729.pt"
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

    def encode(self, prompt):
        encoded = (*self.tokenizer.encode(prompt), self.readout)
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("check", "train", "evaluate"))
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
    encoded = {prompt: model.encode(prompt) for prompt in {row.prompt for row in rows}}
    assert len(tokenizer.units) == 55 and sum(p.numel() for p in model.parameters()) == PARAMETERS
    emit(mode=args.mode, seed=SEED, planned_steps=STEPS, parameters=PARAMETERS, torch=torch.__version__,
         threads=torch.get_num_threads(), longest_input=max(map(len, encoded.values())))

    if args.mode == "check":
        predicted = predict(model, rows, encoded)
        assert all(predicted[row.phase, row.prompt] in LABELS[row.phase] for row in rows)
        for row in complete:
            reference = parser_probe if row.phase == "probe" else parser_conclusion
            assert reference(row.prompt) == row.answer
        evaluate(rows, predicted)
        return
    if args.mode == "train":
        if CHECKPOINT.exists():
            raise FileExistsError(CHECKPOINT)
        train(model, train_rows, encoded)
        CHECKPOINT.parent.mkdir(exist_ok=True)
        temporary = CHECKPOINT.with_suffix(".pt.tmp")
        torch.save({"weights": model.state_dict(), "units": tokenizer.units}, temporary)
        temporary.replace(CHECKPOINT)
        emit(checkpoint=str(CHECKPOINT.relative_to(Path(__file__).parent)))
    else:
        saved = torch.load(CHECKPOINT, map_location="cpu", weights_only=True)
        if saved["units"] != tokenizer.units:
            raise ValueError("Checkpoint lexeme vocabulary differs from the training data")
        model.load_state_dict(saved["weights"], strict=True)
    evaluate(rows, predict(model, rows, encoded))


if __name__ == "__main__":
    main()
