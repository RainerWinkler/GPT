"""A small PyTorch model that selects a bounded TypeScript grouping edit."""

from collections import Counter
import hashlib
import json
import math
from pathlib import Path
from time import perf_counter

import torch
from tokenizers import Tokenizer
from tokenizers.models import BPE
from tokenizers.pre_tokenizers import ByteLevel
from tokenizers.trainers import BpeTrainer
from torch.nn import functional as F

from rw7_model import GPTLanguageModel

from .grouping_cases import ACTIONS, OPTIONS, diagnostic_text, parse_source, source_for


TOKENS = [f"[GROUP_{name.upper()}]" for name in OPTIONS]
PAD = "[PAD]"
FORMAT_VERSION = 2


def model_prompt(case, *, raw_source=False):
    _, _, policy = parse_source(case["source"])
    test = case["visible"]
    observation = {key: test[key] for key in ("input", "expected", "actual")}
    facts = " ".join(f"{key}={value}" for key, value in policy.items())
    header = "TypeScript" if raw_source else "Normalized TypeScript"
    code = case["source"] if raw_source else source_for("buckets", policy)
    return (f"{header}\n{code}\nObserved implementation\n{facts}\n"
            f"{diagnostic_text(test)}\n{json.dumps(observation, ensure_ascii=False, separators=(',', ':'))}\n"
            f"Instruction\n{case['instruction']}\n")


def policy_indices(policy):
    return [options.index(policy[dimension]) for dimension, options in OPTIONS.items()]


def action_policies(source):
    current = policy_indices(parse_source(source)[2])
    candidates = [current]
    for index in range(len(OPTIONS)):
        candidate = current.copy()
        candidate[index] = 1 - candidate[index]
        candidates.append(candidate)
    return candidates


def action_scores(scores, candidates):
    policy_scores = scores.log_softmax(dim=-1).unsqueeze(1).expand(-1, len(ACTIONS), -1, -1)
    return policy_scores.gather(-1, candidates.unsqueeze(-1)).squeeze(-1).sum(dim=-1)


class GroupingModel:
    def __init__(self, model, tokenizer, config, *, raw_source=False):
        self.model = model
        self.tokenizer = tokenizer
        self.config = config
        self.raw_source = raw_source
        self.marker_ids = [tokenizer.token_to_id(token) for token in TOKENS]
        self.label_ids = [tokenizer.token_to_id(token) for token in ("[POLICY_0]", "[POLICY_1]")]

    def encode(self, case):
        ids = self.tokenizer.encode(model_prompt(case, raw_source=self.raw_source)).ids
        ids.extend(self.marker_ids)
        if len(ids) > self.model.block_size:
            raise ValueError(f"Input uses {len(ids)} tokens. The limit is {self.model.block_size}.")
        return ids

    def scores(self, sequences):
        last = torch.tensor([len(row) - 1 for row in sequences])
        inputs = torch.full((len(last), last.max().item() + 1), self.tokenizer.token_to_id(PAD), dtype=torch.long)
        for index, ids in enumerate(sequences):
            inputs[index, :len(ids)] = torch.tensor(ids)
        # All three comparisons use the existing vocabulary projection. Slot-specific marker positions
        # let the model learn these decisions independently before edits are constrained to one change.
        positions = last.unsqueeze(1) - torch.arange(len(OPTIONS) - 1, -1, -1)
        features = self.model.hidden_states(inputs)[torch.arange(len(last)).unsqueeze(1), positions]
        head = self.model.lm_head
        return F.linear(features, head.weight[self.label_ids], head.bias[self.label_ids])

    @torch.inference_mode()
    def predict(self, case):
        self.model.eval()
        ids = self.encode(case)
        decisions = action_scores(self.scores([ids]), torch.tensor([action_policies(case["source"])]))
        return ACTIONS[decisions.argmax().item()], len(ids)


def initialize(train_cases, raw_source, base_run):
    if base_run is not None:
        grouped, _ = load(base_run)
        if grouped.raw_source != raw_source:
            raise ValueError("The base checkpoint's input format must match the requested training mode.")
        return grouped
    tokenizer = Tokenizer(BPE(unk_token="[UNK]"))
    tokenizer.pre_tokenizer = ByteLevel(add_prefix_space=False)
    trainer = BpeTrainer(vocab_size=640, initial_alphabet=ByteLevel.alphabet(),
                         special_tokens=[PAD, "[UNK]", "[POLICY_0]", "[POLICY_1]", *TOKENS], show_progress=False)
    tokenizer.train_from_iterator((model_prompt(case, raw_source=raw_source) for case in train_cases),
                                  trainer=trainer, length=len(train_cases))
    config = dict(vocab_size=tokenizer.get_vocab_size(), block_size=640 if raw_source else 512, n_embd=64, n_head=4,
                  n_layer=2, dropout=0.0)
    return GroupingModel(GPTLanguageModel(**config), tokenizer, config, raw_source=raw_source)


def validation_metrics(grouped, validation, batch_size):
    grouped.model.eval()
    correct = 0
    losses = 0.0
    pair_sizes = Counter(pair for _, _, _, _, pair in validation if pair is not None)
    correct_in_pair = Counter()
    with torch.inference_mode():
        for start in range(0, len(validation), batch_size):
            ids, labels, actions, candidates, pairs = zip(*validation[start:start + batch_size])
            scores = grouped.scores(ids)
            matches = action_scores(scores, torch.tensor(candidates)).argmax(dim=-1) == torch.tensor(actions)
            correct += matches.sum().item()
            correct_in_pair.update(pair for pair, match in zip(pairs, matches.tolist()) if match and pair is not None)
            losses += F.cross_entropy(scores.reshape(-1, 2), torch.tensor(labels).flatten(), reduction="sum").item()
    complete = sum(correct_in_pair[pair] == size for pair, size in pair_sizes.items())
    return {"validation_correct": correct, "validation_cases": len(validation), "validation_complete_pairs": complete,
            "validation_pairs": len(pair_sizes), "validation_loss": losses / (len(validation) * len(OPTIONS))}


def save_grouping(grouped, run, epoch, tokenizer_sha256):
    path = run / "model.pt.tmp"
    torch.save({"format_version": FORMAT_VERSION, "model_config": grouped.config, "state_dict": grouped.model.state_dict(),
                "raw_source": grouped.raw_source, "epoch": epoch, "tokenizer_sha256": tokenizer_sha256}, path)
    path.replace(run / "model.pt")


def write_history(run, history):
    progress = run / "history.json.tmp"
    progress.write_text(json.dumps(history, indent=2) + "\n", encoding="utf-8")
    progress.replace(run / "history.json")


def train(train_cases, validation_cases, run, *, seed, epochs, batch_size, raw_source=False,
          budget_seconds=None, patience=None, min_epochs=1, base_run=None, paired=False):
    torch.manual_seed(seed)
    grouped = initialize(train_cases, raw_source, base_run)
    model = grouped.model
    tokenizer_path = run / "tokenizer.json"
    if base_run is None:
        grouped.tokenizer.save(str(tokenizer_path))
    else:
        tokenizer_path.write_bytes((Path(base_run) / "tokenizer.json").read_bytes())
    tokenizer_sha256 = hashlib.sha256(tokenizer_path.read_bytes()).hexdigest()
    training = [(grouped.encode(case), policy_indices(case["policy"]), ACTIONS.index(case["action"]),
                 action_policies(case["source"])) for case in train_cases]
    validation = [(grouped.encode(case), policy_indices(case["policy"]), ACTIONS.index(case["action"]),
                   action_policies(case["source"]), case.get("pair_id")) for case in validation_cases]
    shuffle = torch.Generator().manual_seed(seed)
    lr = 2e-3 if base_run is None else 7e-4
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr)
    best = (-1, -1, float("-inf"))
    last_accuracy_gain = 0
    history = []
    if base_run is not None:
        metric = validation_metrics(grouped, validation, batch_size)
        best = (metric["validation_correct"], metric["validation_complete_pairs"], -metric["validation_loss"])
        history.append({"epoch": 0, "train_examples": 0, "train_loss": None, **metric,
                        "epoch_seconds": 0.0, "elapsed_seconds": 0.0, "stop_reason": None})
        save_grouping(grouped, run, 0, tokenizer_sha256)
        write_history(run, history)
        print(f"Base checkpoint | validation {best[0]}/{len(validation)} | complete pairs {best[1]}", flush=True)
    started = perf_counter()
    for epoch in range(1, epochs + 1):
        epoch_started = perf_counter()
        model.train()
        train_loss = 0.0
        processed = 0
        order = torch.randperm(len(training), generator=shuffle).tolist()
        for start in range(0, len(order), batch_size):
            ids, labels, actions, candidates = zip(*(training[index] for index in order[start:start + batch_size]))
            if base_run is not None and budget_seconds is not None:
                fraction = min(1.0, (perf_counter() - started) / budget_seconds)
                optimizer.param_groups[0]["lr"] = lr * (0.15 + 0.85 * (1 + math.cos(math.pi * fraction)) / 2)
            optimizer.zero_grad(set_to_none=True)
            scores = grouped.scores(ids)
            loss = F.cross_entropy(scores.reshape(-1, 2), torch.tensor(labels).flatten())
            if paired:
                choices = action_scores(scores, torch.tensor(candidates))
                loss = loss + 0.5 * F.cross_entropy(choices, torch.tensor(actions))
            if not torch.isfinite(loss).item():
                raise RuntimeError(f"Non-finite training loss at epoch {epoch}.")
            loss.backward()
            optimizer.step()
            train_loss += loss.item() * len(ids)
            processed += len(ids)
            if budget_seconds is not None and perf_counter() - started >= budget_seconds:
                break

        metric = validation_metrics(grouped, validation, batch_size)
        correct = metric["validation_correct"]
        elapsed = perf_counter() - started
        if correct > best[0]:
            last_accuracy_gain = epoch
        candidate = (correct, metric["validation_complete_pairs"], -metric["validation_loss"])
        if candidate > best:
            best = candidate
            save_grouping(grouped, run, epoch, tokenizer_sha256)
        stop = None
        if budget_seconds is not None and elapsed >= budget_seconds:
            stop = "time_budget"
        elif patience is not None and epoch >= min_epochs and epoch - last_accuracy_gain >= patience:
            stop = "validation_plateau"
        elif epoch == epochs:
            stop = "epoch_limit"
        history.append({"epoch": epoch, "train_loss": train_loss / processed, "train_examples": processed, **metric,
                        "epoch_seconds": perf_counter() - epoch_started, "elapsed_seconds": elapsed, "stop_reason": stop})
        write_history(run, history)
        print(f"Grouping epoch {epoch:2d} | loss {train_loss / processed:.4f} | validation {correct}/{len(validation)}"
              f" | {elapsed:.0f} s elapsed",
              flush=True)
        if epoch == 1:
            print(f"Pilot: {processed} training cases and validation in {elapsed:.1f} s; "
                  f"{epochs} such epochs would take about {elapsed * epochs / 60:.1f} min.", flush=True)
        if stop:
            print(f"Training stop: {stop}", flush=True)
            break
    return history


def load(run):
    run = Path(run)
    checkpoint = torch.load(run / "model.pt", map_location="cpu", weights_only=True)
    tokenizer_path = run / "tokenizer.json"
    if checkpoint["format_version"] != FORMAT_VERSION:
        raise ValueError("Unsupported grouping checkpoint format.")
    if hashlib.sha256(tokenizer_path.read_bytes()).hexdigest() != checkpoint["tokenizer_sha256"]:
        raise ValueError("Tokenizer does not match the grouping checkpoint.")
    tokenizer = Tokenizer.from_file(str(tokenizer_path))
    model = GPTLanguageModel(**checkpoint["model_config"])
    model.load_state_dict(checkpoint["state_dict"])
    return GroupingModel(model.eval(), tokenizer, checkpoint["model_config"],
                         raw_source=checkpoint.get("raw_source", False)), checkpoint["epoch"]
