# Wordform Pre-Tokenizer

Wordform Pre-Tokenizer prepares training text for very small language models. It represents selected spellings and inflected forms as shared text plus explicit markers. A deterministic converter uses those markers to recover the original wording.

The experiment asks whether handling predictable spelling and inflection in Python lets a small model learn from the same corpus with less compute at comparable quality. That benefit needs to be measured against training directly on the original text.

## Development in the GPT repository

This directory is the copy maintained for GPT experiments. Make changes to the preview and its tests here. [UPSTREAM-COMMIT.txt](UPSTREAM-COMMIT.txt) records the source revision of the initial copy. Subsequent local changes are recorded in the GPT repository's history. The [original handoff](wordform-pre-tokenizer-handoff.md) provides historical design context.

## Example

| Original text | Prepared text |
| --- | --- |
| `Wie heißt Du?` | `[CAP][NOBLANK] wie [V2SG] heißen Du?` |
| `Ich heiße GPT.` | `[NOBLANK] Ich [V1SG] heißen GPT.` |

Both verb forms share the German infinitive `heißen`. `[V2SG]` and `[V1SG]` tell the converter which inflected form to restore, and `[CAP]` restores the capital `W` in `Wie`. Every word is preceded by a blank so the BPE tokenizer sees the same word-start token at the beginning and in the middle of a sentence; `[NOBLANK]` marks a blank that was not in the original text so `wordform_pre_detokenize` can remove it.

## Try the notebook preview

The preview uses Python 3.11 or newer and the standard library.

1. Copy [01_normalize.py](preview/01_normalize.py) into the first Python cell and run it.
2. Copy [02_restore_and_try.py](preview/02_restore_and_try.py) into the second cell and run it. It prints five prepared JSONL examples and checks that every question and answer round-trips exactly.

Use `wordform_pre_tokenize(text)` and `wordform_pre_detokenize(text)` on individual text fields. Multi-line text works directly: `wordform_pre_tokenize` splits on newlines and processes each line independently, so `Wie` and `Was` are handled at the start of every line and no rule crosses a line boundary. Within a line, the preview also handles the verb forms in `Ich heiße` and `heißt Du`; those verb rules only fire in exactly those contexts, so `heißt das` or a capital `Heißt Du?` stay unchanged. Every word in the prepared text is preceded by a blank, so BPE tokenizes a word identically at the start and in the middle of a sentence; `[NOBLANK]` suppresses that blank where the original text had none. The preview preserves original whitespace and escapes literal markers with `[ESC]` so they survive a round trip — the last two JSONL examples contain literal markers to show this.

On KEKS, run the unit tests from the GPT repository root:

```bash
.venv/bin/python -m unittest discover -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Reserved markers for the BPE tokenizer

The first preview cell provides `wordform_pre_tokenizer_markers()`, the canonical list of reserved markers: `[CAP]`, `[V1SG]`, `[V2SG]`, `[NOBLANK]`, `[ESC]`. Add them to the tokenizer's special-token list so every marker keeps its own token ID and is never split by BPE merges:

```python
special_tokens = ["[PAD]", "[END]", "[CLS]", "[SEP]", "[UNK]", "[MASK]"] + wordform_pre_tokenizer_markers()
```

At inference the decoded text still contains the markers as whole tokens; `wordform_pre_detokenize` then converts them back to readable text. Because the markers are special tokens, every reserved marker string in decoded text is a genuine marker — literal marker text from the corpus is protected by `[ESC]`, and anything not in the reserved list (like `[FOO]`) is ordinary text and stays. The decoder accepts markers in any order around a word when the result is unambiguous (`[NOBLANK][V1SG] heißen` and `[V1SG][NOBLANK] heißen` are equivalent) and drops a dangling `[NOBLANK]`. If the model output itself is malformed, `wordform_pre_detokenize` may return malformed text (malformed in, malformed out) — e.g. a dropped dangling `[NOBLANK]` can leave a stray blank, which is accepted as a visible sign of malformed output.

## How it fits into training

Pre-tokenize the corpus first with `wordform_pre_tokenize`, then train a separate ByteLevel BPE tokenizer on the prepared text. At inference, pre-tokenize inputs the same way and call `wordform_pre_detokenize` after BPE decoding. The decoded text must still contain the markers so `wordform_pre_detokenize` can read them.

For the experiment, compare against plain ByteLevel BPE on the same corpus. The comparison should account for token counts, model quality, and the cost of running the converter.
