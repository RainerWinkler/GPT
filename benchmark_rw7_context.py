"""Measure RW-7 long-context forward, backward and generation with synthetic tokens."""

import argparse
import sys
from time import perf_counter

import torch

from rw7_model import GPTLanguageModel


def select_device(requested):
    accelerators = [name for name in ("cuda", "xpu")
                    if hasattr(torch, name) and getattr(torch, name).is_available()]
    if requested == "auto":
        return (accelerators + ["cpu"])[0]
    if requested != "cpu" and requested not in accelerators:
        raise ValueError(f"PyTorch cannot access the requested {requested} device.")
    return requested


def peak_memory(accelerator):
    if accelerator is not None:
        return f"peak allocated {accelerator.memory.max_memory_allocated() / 1024**2:.1f} MiB"
    if sys.platform in ("linux", "darwin"):
        import resource

        peak_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        divisor = 1024**2 if sys.platform == "darwin" else 1024
        return f"process peak RSS so far {peak_rss / divisor:.1f} MiB"
    return "peak memory unavailable"


def benchmark(model, lengths, device, vocab_size, generated_tokens):
    accelerator = getattr(torch, device) if device != "cpu" else None
    model.train()
    for length in lengths:
        tokens = torch.randint(vocab_size, (1, length), device=device)
        targets = torch.full_like(tokens, model.ignore_index)
        targets[:, -8:] = torch.randint(vocab_size, (1, 8), device=device)
        if accelerator is not None:
            accelerator.synchronize()
            accelerator.memory.reset_peak_memory_stats()

        start = perf_counter()
        logits, loss = model(tokens, targets)
        if accelerator is not None:
            accelerator.synchronize()
        forward = perf_counter() - start

        start = perf_counter()
        loss.backward()
        if accelerator is not None:
            accelerator.synchronize()
        backward = perf_counter() - start
        memory = peak_memory(accelerator)
        if not torch.isfinite(loss).item():
            raise RuntimeError(f"Non-finite training loss at {length} tokens.")
        print(f"{length:>5} tokens | forward {forward:.3f} s | backward {backward:.3f} s"
              f" | {memory} | loss {loss.item():.4f}", flush=True)
        model.zero_grad(set_to_none=True)
        del logits, loss, tokens, targets

    prefix_length = model.block_size - generated_tokens + 1
    prefix = torch.randint(vocab_size, (1, prefix_length), device=device)
    if accelerator is not None:
        accelerator.synchronize()
        accelerator.memory.reset_peak_memory_stats()
    start = perf_counter()
    generated, _ = model.generate_tokens(prefix, max_new_tokens=generated_tokens)
    if accelerator is not None:
        accelerator.synchronize()
    if len(generated) != generated_tokens:
        raise RuntimeError(f"Expected {generated_tokens} generated tokens, got {len(generated)}.")
    print(f"{prefix_length:>5} prompt tokens | generated {len(generated)} tokens"
          f" in {perf_counter() - start:.3f} s | {peak_memory(accelerator)}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", choices=("auto", "cpu", "cuda", "xpu"), default="auto")
    parser.add_argument("--dtype", choices=("float32", "bfloat16", "float16"), default="float32")
    parser.add_argument("--lengths", nargs="+", type=int, default=[1024, 2048, 4096, 8192])
    parser.add_argument("--vocab-size", type=int, default=718, help="RW-7 baseline vocabulary size")
    parser.add_argument("--generate", type=int, default=4, help="near-limit greedy generation steps")
    args = parser.parse_args()
    if any(length < 8 for length in args.lengths) or args.vocab_size < 2:
        parser.error("Require lengths of at least 8 and a vocabulary size of at least 2.")
    if not 1 <= args.generate <= max(args.lengths):
        parser.error("Generation steps must fit inside the maximum context length.")
    try:
        device = select_device(args.device)
    except ValueError as exc:
        parser.error(str(exc))

    torch.manual_seed(42)
    model = GPTLanguageModel(vocab_size=args.vocab_size, block_size=max(args.lengths))
    model.to(device=device, dtype=getattr(torch, args.dtype))
    print(f"PyTorch {torch.__version__} | {device} | {args.dtype} | batch size 1"
          f" | vocabulary {args.vocab_size}", flush=True)
    benchmark(model, args.lengths, device, args.vocab_size, args.generate)


if __name__ == "__main__":
    main()
