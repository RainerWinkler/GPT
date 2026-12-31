# Backlog

Open topics for the wordform pre-tokenizer preview, in priority order.

## 1. Verb rule for `ist` / `sein` (idea)

In the demo corpus, pairs 2-3 only get the question pre-tokenized because the
answers (`Mein Name ist GPT.`, `Dein Name ist Peter.`) contain `ist`, which
has no rule. A `[V3SG]`-style rule for `ist` (analogous to `[V1SG]`/`[V2SG]`
for `heißen`) would cover them.

## 2. Sentence-boundary rule (idea)

`[CAP]` only fires at the start of a line. A capitalized `Wie`/`Was` after a
sentence boundary mid-line (`. `, `? `) is not marked yet — a deliberately
narrow scope for now, could become a context rule later.

## Resolved

- Clean conversion of malformed model output: decided that malformed model
  output may be converted back malformed (malformed in, malformed out). A
  dangling `[NOBLANK]` is dropped but may leave a stray blank (e.g. `Du? .`);
  that is accepted as a visible sign of malformed model output, not a bug. The
  permuted-marker handling (`[NOBLANK][V1SG] heißen` == `[V1SG][NOBLANK]
  heißen`) stays as implemented.
