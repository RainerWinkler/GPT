"""RW-7 Transformer with causal scaled dot-product attention."""

import torch
from torch import nn
from torch.nn import functional as F


class MultiHeadAttention(nn.Module):
    def __init__(self, n_embd, n_head, dropout):
        super().__init__()
        if n_head < 1 or n_embd % n_head:
            raise ValueError("The embedding dimension must be divisible by the number of heads.")
        self.n_head = n_head
        self.head_size = n_embd // n_head
        self.qkv = nn.Linear(n_embd, 3 * n_embd, bias=False)
        self.proj = nn.Linear(n_embd, n_embd)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        batch, length, channels = x.shape
        qkv = self.qkv(x).reshape(batch, length, 3, self.n_head, self.head_size)
        q, k, v = qkv.permute(2, 0, 3, 1, 4).unbind(0)
        out = F.scaled_dot_product_attention(
            q, k, v, is_causal=True,
            dropout_p=self.dropout.p if self.training else 0.0,
        )
        return self.dropout(self.proj(out.transpose(1, 2).reshape(batch, length, channels)))

    def _load_from_state_dict(self, state_dict, prefix, local_metadata, strict,
                              missing_keys, unexpected_keys, error_msgs):
        # RW-7 checkpoints stored one projection and a mask for each head.
        qkv_key = prefix + "qkv.weight"
        head_keys = [
            f"{prefix}heads.{head}.{projection}.weight"
            for projection in ("query", "key", "value")
            for head in range(self.n_head)
        ]
        if qkv_key not in state_dict and all(key in state_dict for key in head_keys):
            state_dict[qkv_key] = torch.cat([state_dict.pop(key) for key in head_keys])
            for head in range(self.n_head):
                state_dict.pop(f"{prefix}heads.{head}.tril", None)
        super()._load_from_state_dict(state_dict, prefix, local_metadata, strict,
                                      missing_keys, unexpected_keys, error_msgs)


class FeedForward(nn.Module):
    def __init__(self, n_embd, dropout):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_embd, 4 * n_embd),
            nn.ReLU(),
            nn.Linear(4 * n_embd, n_embd),
            nn.Dropout(dropout),
        )

    def forward(self, x):
        return self.net(x)


class Block(nn.Module):
    def __init__(self, n_embd, n_head, dropout):
        super().__init__()
        self.sa = MultiHeadAttention(n_embd, n_head, dropout)
        self.ffwd = FeedForward(n_embd, dropout)
        self.ln1 = nn.LayerNorm(n_embd)
        self.ln2 = nn.LayerNorm(n_embd)

    def forward(self, x):
        x = x + self.sa(self.ln1(x))
        return x + self.ffwd(self.ln2(x))


class GPTLanguageModel(nn.Module):
    def __init__(self, *, vocab_size, block_size=8192, n_embd=384, n_head=6,
                 n_layer=6, dropout=0.2, ignore_index=-100):
        super().__init__()
        self.block_size = block_size
        self.ignore_index = ignore_index
        self.token_embedding_table = nn.Embedding(vocab_size, n_embd)
        self.position_embedding_table = nn.Embedding(block_size, n_embd)
        self.blocks = nn.Sequential(*(Block(n_embd, n_head, dropout) for _ in range(n_layer)))
        self.ln_f = nn.LayerNorm(n_embd)
        self.lm_head = nn.Linear(n_embd, vocab_size)

    def hidden_states(self, idx):
        _, length = idx.shape
        if not 1 <= length <= self.block_size:
            raise ValueError(f"Invalid context length: {length}. Expected 1 to {self.block_size} tokens.")

        positions = torch.arange(length, device=idx.device)
        x = self.token_embedding_table(idx) + self.position_embedding_table(positions)
        return self.ln_f(self.blocks(x))

    def forward(self, idx, targets=None):
        logits = self.lm_head(self.hidden_states(idx))

        loss = None
        if targets is not None:
            loss = F.cross_entropy(logits.reshape(-1, logits.size(-1)), targets.reshape(-1),
                                   ignore_index=self.ignore_index)
        return logits, loss

    @torch.inference_mode()
    def generate_tokens(self, prefix, *, max_new_tokens, end_id=None):
        """Greedily generate from a single prefix, stopping at EOS or a context boundary."""
        if prefix.ndim != 2 or prefix.size(0) != 1:
            raise ValueError("Expected a single token sequence of shape (1, length).")
        length = prefix.size(1)
        if not 1 <= length <= self.block_size:
            raise ValueError(f"Invalid prefix length: {length}. Expected 1 to {self.block_size} tokens.")
        if type(max_new_tokens) is not int or max_new_tokens < 1:
            raise ValueError("max_new_tokens must be a positive integer.")

        self.eval()
        idx = prefix
        generated = []
        # The last prediction can come from an input that already fills the context.
        steps = min(max_new_tokens, self.block_size - length + 1)
        for _ in range(steps):
            logits, _ = self(idx)
            next_token = logits[:, -1].argmax(dim=-1, keepdim=True)
            token_id = next_token.item()
            if token_id == end_id:
                return generated, True
            generated.append(token_id)
            idx = torch.cat((idx, next_token), dim=1)
        return generated, False
