"""A small PyTorch model that selects a bounded TypeScript grouping edit."""

import hashlib
import json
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
    def __init__(self, model, tokenizer, *, raw_source=False):
        self.model = model
        self.tokenizer = tokenizer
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


def train(train_cases, validation_cases, run, *, seed, epochs, batch_size, raw_source=False,
          budget_seconds=None, patience=None, min_epochs=1):
    torch.manual_seed(seed)
    tokenizer = Tokenizer(BPE(unk_token="[UNK]"))
    tokenizer.pre_tokenizer = ByteLevel(add_prefix_space=False)
    trainer = BpeTrainer(vocab_size=640, initial_alphabet=ByteLevel.alphabet(),
                         special_tokens=[PAD, "[UNK]", "[POLICY_0]", "[POLICY_1]", *TOKENS], show_progress=False)
    tokenizer.train_from_iterator((model_prompt(case, raw_source=raw_source) for case in train_cases),
                                  trainer=trainer, length=len(train_cases))
    config = dict(vocab_size=tokenizer.get_vocab_size(), block_size=640 if raw_source else 512, n_embd=64, n_head=4,
                  n_layer=2, dropout=0.0)
    model = GPTLanguageModel(**config)
    grouped = GroupingModel(model, tokenizer, raw_source=raw_source)
    tokenizer_path = run / "tokenizer.json"
    tokenizer.save(str(tokenizer_path))
    tokenizer_sha256 = hashlib.sha256(tokenizer_path.read_bytes()).hexdigest()
    training = [(grouped.encode(case), policy_indices(case["policy"])) for case in train_cases]
    validation = [(grouped.encode(case), policy_indices(case["policy"]), ACTIONS.index(case["action"]),
                   action_policies(case["source"])) for case in validation_cases]
    shuffle = torch.Generator().manual_seed(seed)
    optimizer = torch.optim.AdamW(model.parameters(), lr=2e-3)
    best = (-1, float("-inf"))
    last_accuracy_gain = 0
    history = []
    started = perf_counter()
    for epoch in range(1, epochs + 1):
        epoch_started = perf_counter()
        model.train()
        train_loss = 0.0
        processed = 0
        order = torch.randperm(len(training), generator=shuffle).tolist()
        for start in range(0, len(order), batch_size):
            ids, labels = zip(*(training[index] for index in order[start:start + batch_size]))
            optimizer.zero_grad(set_to_none=True)
            loss = F.cross_entropy(grouped.scores(ids).reshape(-1, 2), torch.tensor(labels).flatten())
            if not torch.isfinite(loss).item():
                raise RuntimeError(f"Non-finite training loss at epoch {epoch}.")
            loss.backward()
            optimizer.step()
            train_loss += loss.item() * len(ids)
            processed += len(ids)
            if budget_seconds is not None and perf_counter() - started >= budget_seconds:
                break

        model.eval()
        correct = 0
        validation_loss = 0.0
        with torch.inference_mode():
            for start in range(0, len(validation), batch_size):
                ids, labels, actions, candidates = zip(*validation[start:start + batch_size])
                scores = grouped.scores(ids)
                correct += (action_scores(scores, torch.tensor(candidates)).argmax(dim=-1) == torch.tensor(actions)).sum().item()
                validation_loss += F.cross_entropy(scores.reshape(-1, 2), torch.tensor(labels).flatten(), reduction="sum").item()
        validation_loss /= len(validation) * len(OPTIONS)
        elapsed = perf_counter() - started
        if correct > best[0]:
            last_accuracy_gain = epoch
        if (correct, -validation_loss) > best:
            best = (correct, -validation_loss)
            path = run / "model.pt.tmp"
            torch.save({"format_version": FORMAT_VERSION, "model_config": config, "state_dict": model.state_dict(),
                        "raw_source": raw_source, "epoch": epoch, "tokenizer_sha256": tokenizer_sha256}, path)
            path.replace(run / "model.pt")
        stop = None
        if budget_seconds is not None and elapsed >= budget_seconds:
            stop = "time_budget"
        elif patience is not None and epoch >= min_epochs and epoch - last_accuracy_gain >= patience:
            stop = "validation_plateau"
        elif epoch == epochs:
            stop = "epoch_limit"
        history.append({"epoch": epoch, "train_loss": train_loss / processed, "train_examples": processed,
                        "validation_correct": correct, "validation_cases": len(validation), "validation_loss": validation_loss,
                        "epoch_seconds": perf_counter() - epoch_started, "elapsed_seconds": elapsed, "stop_reason": stop})
        progress = run / "history.json.tmp"
        progress.write_text(json.dumps(history, indent=2) + "\n", encoding="utf-8")
        progress.replace(run / "history.json")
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
    return GroupingModel(model.eval(), tokenizer, raw_source=checkpoint.get("raw_source", False)), checkpoint["epoch"]
