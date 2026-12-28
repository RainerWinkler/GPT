import unittest

import torch
from torch.nn import functional as F

from rw7_model import GPTLanguageModel, MultiHeadAttention


class RW7ModelTest(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(42)

    def test_attention_matches_legacy_outputs_and_input_gradients(self):
        attention = MultiHeadAttention(n_embd=12, n_head=3, dropout=0.2).double().eval()
        x = torch.randn(2, 7, 12, dtype=torch.float64, requires_grad=True)
        causal_mask = torch.ones(7, 7, dtype=torch.bool).tril()
        legacy_state = {
            "proj.weight": attention.proj.weight.detach().clone(),
            "proj.bias": attention.proj.bias.detach().clone(),
        }
        heads = []
        for head in range(3):
            query, key, value = torch.randn(3, 4, 12, dtype=x.dtype).unbind()
            legacy_state[f"heads.{head}.query.weight"] = query
            legacy_state[f"heads.{head}.key.weight"] = key
            legacy_state[f"heads.{head}.value.weight"] = value
            legacy_state[f"heads.{head}.tril"] = causal_mask.float()

            q, k, v = (F.linear(x, weight) for weight in (query, key, value))
            scores = (q @ k.transpose(-2, -1)) * k.size(-1) ** -0.5
            weights = scores.masked_fill(~causal_mask, float("-inf")).softmax(dim=-1)
            heads.append(weights @ v)

        attention.load_state_dict(legacy_state)
        expected = F.linear(torch.cat(heads, dim=-1), legacy_state["proj.weight"],
                            legacy_state["proj.bias"])
        actual = attention(x)
        torch.testing.assert_close(actual, expected)
        output_gradient = torch.randn_like(actual)
        actual_gradient, = torch.autograd.grad(actual, x, output_gradient)
        expected_gradient, = torch.autograd.grad(expected, x, output_gradient)
        torch.testing.assert_close(actual_gradient, expected_gradient)

    def test_future_tokens_do_not_change_prefix_logits(self):
        model = GPTLanguageModel(vocab_size=16, block_size=8, n_embd=12,
                                 n_head=3, n_layer=1, dropout=0.5).eval()
        prefix = torch.tensor([[1, 2, 3, 4]])
        full = torch.tensor([[1, 2, 3, 4, 8, 9, 10, 11]])
        with torch.inference_mode():
            prefix_logits, _ = model(prefix)
            full_logits, _ = model(full)
        torch.testing.assert_close(full_logits[:, :prefix.size(1)], prefix_logits)

    def test_forward_and_backward_at_context_limit(self):
        model = GPTLanguageModel(vocab_size=16, block_size=16, n_embd=12,
                                 n_head=3, n_layer=1)
        tokens = torch.arange(16).unsqueeze(0)
        targets = torch.full_like(tokens, model.ignore_index)
        targets[:, -1] = 3

        logits, loss = model(tokens, targets)
        self.assertEqual(logits.shape, (1, 16, 16))
        torch.testing.assert_close(loss, F.cross_entropy(logits[:, -1], targets[:, -1]))
        loss.backward()
        for parameter in model.parameters():
            self.assertTrue(torch.isfinite(parameter.grad).all())
        with self.assertRaisesRegex(ValueError, "Invalid context length: 17"):
            model(torch.zeros((1, 17), dtype=torch.long))

    def test_generation_respects_end_token_and_context_limit(self):
        model = GPTLanguageModel(vocab_size=16, block_size=8, n_embd=12,
                                 n_head=3, n_layer=1)
        with torch.no_grad():
            model.lm_head.weight.zero_()
            model.lm_head.bias.zero_()
            model.lm_head.bias[3] = 1
        prefix = torch.ones((1, 7), dtype=torch.long)
        self.assertEqual(model.generate_tokens(prefix, max_new_tokens=5, end_id=3),
                         ([], True))
        self.assertEqual(model.generate_tokens(prefix, max_new_tokens=5, end_id=2),
                         ([3, 3], False))


if __name__ == "__main__":
    unittest.main()
