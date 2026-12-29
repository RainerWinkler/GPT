"""Extend the RW-9 checkpoint and learn range policies from text instructions."""

from contextlib import nullcontext
import hashlib
from pathlib import Path
import re

import torch
from tokenizers import AddedToken, Tokenizer
from torch.nn import functional as F
from torch.nn.attention import SDPBackend, sdpa_kernel

from rw7_model import GPTLanguageModel

from .repair_cases import model_input, parse_source, source_code
from .repair_model import PAD, read_checkpoint


CONTEXT_SIZE = 8192
FORMAT_VERSION = 1
POLICIES = {"closed": (True, True), "open": (False, False),
            "left-closed": (True, False), "right-closed": (False, True)}
LABELS = tuple(POLICIES)
POLICY_TOKENS = ["[LOWER_EXCLUDED]", "[LOWER_INCLUDED]", "[UPPER_EXCLUDED]", "[UPPER_INCLUDED]"]

TRAIN_TEMPLATES = (
    ("Die Untergrenze soll {} sein. Die Obergrenze soll {} sein.", "inklusiv", "exklusiv"),
    ("Bitte die untere Grenze {} und die obere Grenze {}.", "einschließen", "ausschließen"),
    ("Für den Filter gilt: Untergrenze {}, Obergrenze {}.", "enthalten", "auslassen"),
    ("Die Untergrenze ist {}. Die Obergrenze ist {}.", "einschließlich", "ausschließlich"),
    ("Use an {} lower bound and an {} upper bound.", "inclusive", "exclusive"),
    ("For the lower endpoint, {} it; for the upper endpoint, {} it.", "include", "exclude"),
    ("The filter must {} the lower endpoint and {} the upper endpoint.", "keep", "omit"),
    ("Treat the lower boundary as {} and the upper boundary as {}.", "inclusive", "exclusive"),
)
VALIDATION_TEMPLATES = (
    ("Für diese Funktion ist die Untergrenze {} und die Obergrenze {}.", "inklusiv", "exklusiv"),
    ("Set the lower boundary to {} and the upper boundary to {}.", "inclusive", "exclusive"),
)
TEST_TEMPLATES = (
    ("Beim Filtern die Untergrenze {}. Die Obergrenze bitte {}.", "einschließen", "ausschließen"),
    ("For the lower limit please {} the endpoint. For the upper limit please {} it.", "include", "exclude"),
)
LANGUAGE_WORDS = sorted({word for _, include, exclude in TRAIN_TEMPLATES for word in (include, exclude)})
LANGUAGE_CUES = re.compile(r"\b(?:" + "|".join(map(re.escape, LANGUAGE_WORDS)) + r")\b", re.IGNORECASE)


def apply_policy(source, match, policy):
    lower_inclusive, upper_inclusive = POLICIES[policy]
    for group, operator in (("upper_op", "<=" if upper_inclusive else "<"),
                            ("lower_op", ">=" if lower_inclusive else ">")):
        start, end = match.span(group)
        source = source[:start] + operator + source[end:]
    return source


def cases_for(templates, low_start, *, cross=False):
    cases = []
    for template_index, (template, include, exclude) in enumerate(templates):
        for policy, boundaries in POLICIES.items():
            instruction = template.format(*(include if keep else exclude for keep in boundaries))
            source_policies = LABELS if cross else (LABELS[template_index % len(LABELS)],)
            for initial in source_policies:
                lower = low_start + 9 * (template_index * len(LABELS) + LABELS.index(initial))
                reference = source_code(lower, lower + 5)
                source = apply_policy(reference, parse_source(reference)[0], initial)
                cases.append({"instruction": instruction, "source": source, "policy": policy,
                              "template": template_index})
    return cases


class LanguageModel:
    def __init__(self, model, tokenizer, config):
        self.model = model
        self.tokenizer = tokenizer
        self.config = config
        self.label_ids = torch.tensor([tokenizer.token_to_id(token) for token in POLICY_TOKENS])

    def encode(self, source, instruction, context=""):
        cues = LANGUAGE_CUES.findall(instruction)
        if len(cues) != 2:
            raise ValueError("Give one recognized inclusion/exclusion term per boundary, lower boundary first.")
        suffix = (f"\nTypeScript\n{model_input(source)}\nAnweisung / Instruction\n{instruction}\n"
                  "Boundary terms\n")
        ids = self.tokenizer.encode(context).ids + self.tokenizer.encode(suffix).ids
        ids.extend(self.tokenizer.token_to_id(cue.lower()) for cue in cues)
        if len(ids) > self.model.block_size:
            raise ValueError(f"Input uses {len(ids)} tokens. The limit is {self.model.block_size}.")
        return ids

    def scores(self, sequences):
        last = torch.tensor([len(ids) - 1 for ids in sequences])
        x = torch.full((len(last), last.max().item() + 1), self.tokenizer.token_to_id(PAD), dtype=torch.long)
        for index, ids in enumerate(sequences):
            x[index, :len(ids)] = torch.tensor(ids)
        kernel = sdpa_kernel(SDPBackend.FLASH_ATTENTION) if x.size(1) > 1024 else nullcontext()
        with kernel:
            logits, _ = self.model(x)
        rows = torch.arange(len(last))
        lower = logits[rows, last - 1][:, self.label_ids[:2]]
        upper = logits[rows, last][:, self.label_ids[2:]]
        return torch.stack((lower, upper), dim=1)

    @torch.inference_mode()
    def predict(self, ids):
        self.model.eval()
        lower, upper = self.scores([ids]).argmax(dim=-1)[0].tolist()
        return next(policy for policy, boundaries in POLICIES.items() if boundaries == (bool(lower), bool(upper)))


def expand(base):
    checkpoint, tokenizer = read_checkpoint(base)
    config = dict(checkpoint["model_config"])
    tokenizer.add_special_tokens(POLICY_TOKENS)
    words = LANGUAGE_WORDS + ["Untergrenze", "Obergrenze", "Lower", "Upper"]
    tokenizer.add_tokens([AddedToken(word, single_word=True) for word in words])
    config.update(block_size=CONTEXT_SIZE, vocab_size=tokenizer.get_vocab_size())
    model = GPTLanguageModel(**config)
    state = model.state_dict()
    for name, old in checkpoint["state_dict"].items():
        if name == "position_embedding_table.weight":
            state[name].zero_()
        state[name][:old.size(0)].copy_(old)
    model.load_state_dict(state)
    return LanguageModel(model, tokenizer, config)


def exact_context(model, case, note):
    budget = model.model.block_size - len(model.encode(case["source"], case["instruction"]))
    note_size = len(model.tokenizer.encode(note).ids)
    context = note * max(0, budget // note_size - 1)
    remaining = budget - len(model.tokenizer.encode(context).ids)
    context += "\n" * remaining
    ids = model.encode(case["source"], case["instruction"], context)
    if len(ids) != model.model.block_size:
        raise RuntimeError(f"Expected a full context, encoded {len(ids)} tokens.")
    return context


def train_language(base, seed, epochs, long_rounds):
    torch.manual_seed(seed)
    model = expand(base)
    train_cases = cases_for(TRAIN_TEMPLATES, -850, cross=True)
    val_cases = cases_for(VALIDATION_TEMPLATES, 1090)
    shuffle = torch.Generator().manual_seed(seed)
    optimizer = torch.optim.AdamW(model.model.parameters(), lr=2e-3)
    short_rows = [(model.encode(case["source"], case["instruction"]), POLICIES[case["policy"]])
                  for case in train_cases]
    val_ids = [model.encode(case["source"], case["instruction"]) for case in val_cases]
    val_targets = torch.tensor([POLICIES[case["policy"]] for case in val_cases], dtype=torch.long)
    history = []
    best = (-1, float("-inf"))
    for epoch in range(1, epochs + 1):
        model.model.train()
        order = torch.randperm(len(short_rows), generator=shuffle).tolist()
        total_loss = 0.0
        for start in range(0, len(order), 16):
            ids, labels = zip(*(short_rows[index] for index in order[start:start + 16]))
            optimizer.zero_grad(set_to_none=True)
            loss = F.cross_entropy(model.scores(ids).reshape(-1, 2), torch.tensor(labels, dtype=torch.long).flatten())
            if not torch.isfinite(loss).item():
                raise RuntimeError("Non-finite language training loss.")
            loss.backward()
            optimizer.step()
            total_loss += loss.item() * len(ids)
        model.model.eval()
        with torch.inference_mode():
            logits = model.scores(val_ids)
            correct = (logits.argmax(dim=-1) == val_targets).all(dim=-1).sum().item()
            validation_loss = F.cross_entropy(logits.reshape(-1, 2), val_targets.flatten()).item()
        if (correct, -validation_loss) > best:
            best = (correct, -validation_loss)
            best_state = {key: value.clone() for key, value in model.model.state_dict().items()}
        history.append({"epoch": epoch, "loss": total_loss / len(short_rows), "validation_correct": correct,
                        "validation_cases": len(val_cases), "validation_loss": validation_loss})
        print(f"Language epoch {epoch}: validation {correct}/{len(val_cases)}", flush=True)

    model.model.load_state_dict(best_state)
    long_cases = cases_for((TRAIN_TEMPLATES[1], TRAIN_TEMPLATES[4]), 2510)
    note = "Project note: filters preserve order and duplicate list entries. Details about formatting.\n"
    long_rows = []
    for case in long_cases:
        context = exact_context(model, case, note)
        long_rows.append((model.encode(case["source"], case["instruction"], context), POLICIES[case["policy"]]))
    optimizer = torch.optim.AdamW(model.model.parameters(), lr=1e-3)
    model.model.train()
    for epoch in range(1, long_rounds + 1):
        optimizer.zero_grad(set_to_none=True)
        total_loss = 0.0
        for ids, label in long_rows:
            loss = F.cross_entropy(model.scores([ids])[0], torch.tensor(label, dtype=torch.long))
            if not torch.isfinite(loss).item():
                raise RuntimeError("Non-finite full-context training loss.")
            (loss / len(long_rows)).backward()
            total_loss += loss.item()
        replay = torch.randperm(len(short_rows), generator=shuffle).tolist()[:16]
        replay_ids, replay_labels = zip(*(short_rows[index] for index in replay))
        replay_loss = F.cross_entropy(model.scores(replay_ids).reshape(-1, 2),
                                      torch.tensor(replay_labels, dtype=torch.long).flatten())
        (0.25 * replay_loss).backward()
        optimizer.step()
        history.append({"long_round": epoch, "loss": total_loss / len(long_rows), "input_tokens": CONTEXT_SIZE,
                        "examples": len(long_rows)})
        print(f"Full-context round {epoch}: {len(long_rows)} × {CONTEXT_SIZE} tokens, loss {total_loss / len(long_rows):.4f}",
              flush=True)
    return model, history, train_cases, val_cases, long_cases


def save_language(model, output):
    path = output / "tokenizer.json"
    model.tokenizer.save(str(path))
    torch.save({"format_version": FORMAT_VERSION, "model_config": model.config,
                "state_dict": model.model.state_dict(), "tokenizer_sha256": hashlib.sha256(path.read_bytes()).hexdigest()},
               output / "language_model.pt")


def load_language(run):
    run = Path(run)
    checkpoint = torch.load(run / "language_model.pt", map_location="cpu", weights_only=True)
    path = run / "tokenizer.json"
    if checkpoint["format_version"] != FORMAT_VERSION:
        raise ValueError("Unsupported language checkpoint format.")
    if hashlib.sha256(path.read_bytes()).hexdigest() != checkpoint["tokenizer_sha256"]:
        raise ValueError("Tokenizer does not match the language checkpoint.")
    config = checkpoint["model_config"]
    model = GPTLanguageModel(**config)
    model.load_state_dict(checkpoint["state_dict"])
    return LanguageModel(model.eval(), Tokenizer.from_file(str(path)), config)
