"""Train the existing PyTorch GPT to select one TypeScript repair action."""

import hashlib
from pathlib import Path

import torch
from tokenizers import Tokenizer
from tokenizers.models import BPE
from tokenizers.pre_tokenizers import ByteLevel
from tokenizers.trainers import BpeTrainer

from rw7_model import GPTLanguageModel

from .repair_cases import ACTIONS, model_input


FORMAT_VERSION = 1
PAD = "[PAD]"
ACTION_TOKENS = [f"[{action.upper()}]" for action in ACTIONS]


class RepairModel:
    def __init__(self, model, tokenizer):
        self.model = model
        self.tokenizer = tokenizer
        self.action_ids = torch.tensor([tokenizer.token_to_id(token) for token in ACTION_TOKENS])

    def encode(self, source):
        ids = self.tokenizer.encode(model_input(source)).ids
        if not 1 <= len(ids) <= self.model.block_size:
            raise ValueError(f"Source must fit within {self.model.block_size} model tokens.")
        return ids

    def tensors(self, sequences):
        lengths = torch.tensor([len(ids) for ids in sequences])
        x = torch.full((len(sequences), max(lengths).item()), self.tokenizer.token_to_id(PAD), dtype=torch.long)
        for row, ids in enumerate(sequences):
            x[row, :len(ids)] = torch.tensor(ids)
        return x, lengths - 1

    def score(self, logits, last_token):
        return logits[torch.arange(len(last_token)), last_token][:, self.action_ids]

    @torch.inference_mode()
    def predict(self, sources):
        self.model.eval()
        x, last_token = self.tensors([self.encode(source) for source in sources])
        logits, _ = self.model(x)
        return [ACTIONS[index] for index in self.score(logits, last_token).argmax(dim=-1).tolist()]


def train(train_rows, validation_rows, output, *, seed, epochs, batch_size):
    if epochs < 1 or batch_size < 1:
        raise ValueError("Training needs at least one epoch and a positive batch size.")
    torch.manual_seed(seed)
    tokenizer = Tokenizer(BPE(unk_token="[UNK]"))
    tokenizer.pre_tokenizer = ByteLevel(add_prefix_space=False)
    trainer = BpeTrainer(vocab_size=420, initial_alphabet=ByteLevel.alphabet(),
                         special_tokens=[PAD, "[UNK]", *ACTION_TOKENS], show_progress=False)
    tokenizer.train_from_iterator((model_input(row["source"]) for row in train_rows),
                                  trainer=trainer, length=len(train_rows))
    config = dict(vocab_size=tokenizer.get_vocab_size(), block_size=96, n_embd=48, n_head=4,
                  n_layer=2, dropout=0.0)
    model = GPTLanguageModel(**config)
    repair = RepairModel(model, tokenizer)
    tokenizer_path = output / "tokenizer.json"
    tokenizer.save(str(tokenizer_path))
    tokenizer_hash = hashlib.sha256(tokenizer_path.read_bytes()).hexdigest()

    data = [(repair.encode(row["source"]), ACTIONS.index(row["action"])) for row in train_rows]
    val_sources = [row["source"] for row in validation_rows]
    optimizer = torch.optim.AdamW(model.parameters(), lr=3e-3)
    shuffle = torch.Generator().manual_seed(seed)
    best_accuracy = -1.0
    history = []
    for epoch in range(1, epochs + 1):
        model.train()
        total_loss = 0.0
        order = torch.randperm(len(data), generator=shuffle).tolist()
        for start in range(0, len(order), batch_size):
            examples = [data[index] for index in order[start:start + batch_size]]
            x, last_token = repair.tensors([ids for ids, _ in examples])
            targets = torch.full_like(x, model.ignore_index)
            labels = torch.tensor([label for _, label in examples])
            targets[torch.arange(len(labels)), last_token] = repair.action_ids[labels]
            optimizer.zero_grad(set_to_none=True)
            _, loss = model(x, targets)
            if not torch.isfinite(loss).item():
                raise RuntimeError(f"Non-finite training loss at epoch {epoch}.")
            loss.backward()
            optimizer.step()
            total_loss += loss.item() * len(examples)

        predicted = repair.predict(val_sources)
        accuracy = sum(action == row["action"] for action, row in zip(predicted, validation_rows)) / len(predicted)
        metrics = {"epoch": epoch, "train_loss": total_loss / len(data), "validation_accuracy": accuracy}
        history.append(metrics)
        print(f"Epoch {epoch:2d} | loss {metrics['train_loss']:.4f} | validation {accuracy:.1%}", flush=True)
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            torch.save({"format_version": FORMAT_VERSION, "model_config": config, "state_dict": model.state_dict(),
                        "epoch": epoch, "tokenizer_sha256": tokenizer_hash}, output / "model.pt")
    return history


def read_checkpoint(run):
    run = Path(run)
    checkpoint = torch.load(run / "model.pt", map_location="cpu", weights_only=True)
    tokenizer_path = run / "tokenizer.json"
    if checkpoint["format_version"] != FORMAT_VERSION:
        raise ValueError("Unsupported repair checkpoint format.")
    if hashlib.sha256(tokenizer_path.read_bytes()).hexdigest() != checkpoint["tokenizer_sha256"]:
        raise ValueError("Tokenizer does not match the repair checkpoint.")
    return checkpoint, Tokenizer.from_file(str(tokenizer_path))


def load(run):
    checkpoint, tokenizer = read_checkpoint(run)
    model = GPTLanguageModel(**checkpoint["model_config"])
    model.load_state_dict(checkpoint["state_dict"])
    return RepairModel(model.eval(), tokenizer), checkpoint["epoch"]
