# Training a Context-Conditioned GPT Model for World v1 (RW-7)

**Date:** December 25, 2026

**Notebook:** [Test-GPT-RW-7.ipynb](../Test-GPT-RW-7.ipynb)

**Previous report:** [Synthetic Training Data Generation for World v1](2026-12-25-dataset-generation-world-v1.md)

## Objective

Train a small GPT model from randomly initialized weights to answer questions based on the information available to it and to acknowledge missing knowledge instead of guessing. Unlike a conventional workflow consisting of general language-model pretraining followed by instruction or dialogue fine-tuning, RW-7 is trained directly on context–question–answer dialogues.

World v1 is deliberately simple. Its purpose is to provide a controlled environment in which different training strategies, data-generation methods, and model behaviors can be investigated. It is not intended to be a useful application in its own right.

## Dataset and Training Approach

The notebook uses the full synthetic dataset produced by the hybrid generation notebook `Generate-Dataset-02-Hybrid.ipynb`:

`world_v1/dataset_batches/full_hybrid_v2_high/dataset.jsonl`

The world consists of three objects, three colors, three spatial relations, and three reference locations, resulting in 81 combinations. Each combination is represented by 16 context masks and three dialogues per mask. The context masks determine which facts are visible to the model. Python generates the contexts; Mistral Large 4 generated the questions and answers in the preceding experiment.

| Split | World combinations | Dialogues |
|---|---:|---:|
| Training | 64 | 3,072 |
| Validation | 8 | 384 |
| Test | 9 | 432 |
| **Total** | **81** | **3,888** |

The original world-level split (seed 42) is preserved. Different worlds can nevertheless result in identical visible context–question pairs when some facts are hidden. RW-7 reports these overlaps and separately measures validation and test loss for prompts not encountered in the respective earlier splits.

The context generator from the data-generation notebook is reproduced verbatim in RW-7. The context is reconstructed from the four world values, the context mask, and the formulation style, and every stored context is checked against the reconstructed text before training. The complete world configuration is not supplied to the GPT as an additional input.

The model receives the following sequence:

```text
[CONTEXT]Der Würfel ist grün.
[QUESTION]Welche Farbe hat der Würfel?
[ANSWER]Grün.[END]
```

The Wordform Pre-Tokenizer (WPT) and a ByteLevel BPE tokenizer are used consistently during training and inference. BPE vocabulary learning uses the training split only. The next-token loss is masked for context, question, and padding positions; only the answer tokens and the end-of-answer token contribute to the objective. Context and question tokens still influence learning through causal attention.

### Training configuration

| Setting | Value |
|---|---|
| Architecture | Decoder-only GPT, 6 Transformer blocks |
| Embedding dimension / attention heads | 384 / 6 |
| Maximum context length | 256 tokens |
| Dropout | 0.2 |
| BPE vocabulary target | 3,000 |
| Wordform Pre-Tokenizer | Enabled (`ALL`) |
| Optimizer | AdamW |
| Learning rate | 0.0003 |
| Batch size | 32 |
| Epochs | 10 |
| Initialization / batch-shuffling seed | 42 |
| Decoding for diagnostic inference | Greedy, stopping at `[END]` or the token limit |

The training run was executed locally on a ThinkPad T16. The exact vocabulary size, parameter count, and accelerator used in this run were not included in the reported training log. RW-7 records model parameters, configuration, dataset and tokenizer hashes, per-epoch and per-step loss histories, the best validation checkpoint, and test results in a separate training-run directory.

## Training Results

The complete training run took **84.9 seconds** as reported by the notebook's training loop (including validation). Each epoch processed 27,350 answer-target tokens. The ten epochs therefore processed 273,500 answer-target tokens in total, representing repeated passes over the same training set rather than new unique examples.

| Epoch | Train loss | Validation loss | Validation loss (new prompts) | Elapsed time (s) | Cumulative answer-target tokens |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.3877 | 0.8056 | 0.8375 | 10.7 | 27,350 |
| 2 | 0.5537 | 0.5456 | 0.5379 | 18.9 | 54,700 |
| 3 | 0.3838 | 0.4608 | 0.4490 | 27.3 | 82,050 |
| 4 | 0.3019 | 0.4327 | 0.4136 | 35.5 | 109,400 |
| 5 | 0.2486 | 0.4060 | 0.3851 | 43.8 | 136,750 |
| **6** | **0.2195** | **0.3994** | **0.3797** | **51.9** | **164,100** |
| 7 | 0.1937 | 0.4318 | 0.4134 | 60.2 | 191,450 |
| 8 | 0.1755 | 0.4124 | 0.3951 | 68.4 | 218,800 |
| 9 | 0.1594 | 0.4035 | 0.3822 | 76.4 | 246,150 |
| 10 | 0.1480 | 0.4255 | 0.3919 | 84.9 | 273,500 |

Epoch 6 was selected by minimum validation loss. Training loss continued to decrease after that point, while validation loss plateaued and fluctuated above its minimum, suggesting the onset of overfitting. The validation loss for previously unseen context–question pairs followed a similar pattern and was not worse than the overall validation loss from epoch 2 onward.

Loss is averaged over answer-target tokens and measures next-token prediction, not semantic answer correctness. In particular, a low loss does not guarantee that the model responds to the requested fact or that it correctly distinguishes known from unknown information.

The numerical test-split metrics were not included in the reported results. The following inference cases are exploratory diagnostics using the best validation checkpoint, not a held-out test-set accuracy estimate.

## Inference Results

### Varying the available knowledge

The following example keeps the question and world configuration fixed and changes only the information visible to the model. All four outputs are reproduced from the actual run.

**World:** Würfel, grün, unter, Stuhl

**Question:** Welche Farbe hat der Würfel?

| Context mask | Context | Model response | Assessment |
|---:|---|---|---|
| 15 | Ein grüner Würfel befindet sich unter dem Stuhl. | Unter dem Stuhl. | Incorrect answer to the requested property |
| 3 | Der Würfel ist grün. | Grün. | Correct |
| 1 | Es gibt einen Würfel. | Das weiß ich nicht. | Correct acknowledgement of missing knowledge |
| 0 | *(empty)* | Das weiß ich nicht. | Correct acknowledgement of missing knowledge |

The model can answer correctly from a partial context and sometimes acknowledge missing knowledge. However, providing more information does not necessarily improve the answer. In the first example it reproduces a true contextual fact but answers the wrong question.

### Varying the context formulation and the question

A second diagnostic fixes the full world configuration (context mask 15), uses all three existing context styles, and asks four questions for every style.

| Style | Context |
|---:|---|
| 0 | Ein grüner Würfel befindet sich unter dem Stuhl. |
| 1 | Unter dem Stuhl befindet sich ein grüner Würfel. |
| 2 | Ein grüner Würfel ist unter einem Stuhl. |

| Question | Response for style 0 | Response for style 1 | Response for style 2 |
|---|---|---|---|
| Was befindet sich unter dem Stuhl? | Ein grüner Würfel. | Ein grüner Würfel. | Ein grüner Gegenstand. Was genau, weiß ich nicht. |
| Welche Farbe hat der Würfel? | Unter dem Stuhl. | Das weiß ich nicht. | Grün. |
| Liegt der Würfel auf, unter oder neben dem Stuhl? | Unter dem Stuhl. | Unter dem Stuhl. | Er ist grün. |
| Unter welchem Gegenstand befindet sich der Würfel? | Unter dem Stuhl. | Unter dem Stuhl. | Unter einem Stuhl. |

Under a simple manual assessment, 8 of the 12 responses answer the intended question. This is a diagnostic count for one world, not a statistically meaningful accuracy measurement. The change from a definite to an indefinite article in style 2 also introduces a minor reference ambiguity in some questions. The color question is especially informative because the color of the cube is unambiguous in every formulation, yet the three answers differ substantially.

## Lessons Learned: A Systematic Dataset Design Problem

Inspection of the generation code revealed an unintended dependency between the context formulation and the planned question target. The relevant logic in `make_dialogue_plan()` is:

```python
"context": make_context(combination, contextVariant, style=i),
"question_target": QUESTION_TARGETS[
    (contextVariant + i) % len(QUESTION_TARGETS)
]
```

The ordered question targets are `object`, `color`, `relation`, and `place`. Because the same index controls both context style and question target, the combination of context mask and style determines the planned target. For a full context (mask 15), the three styles are therefore associated with the following targets:

| Style | Planned question target |
|---:|---|
| 0 | Reference location |
| 1 | Object |
| 2 | Color |

The spatial-relation question is not planned for any of the three styles at mask 15. Although question targets are rotated across masks and hence balanced in aggregate, they are not independent of context style within a mask.

This gives the model an opportunity to infer the expected answer type from the contextual wording rather than reliably interpret the question. The observed outputs are consistent with that shortcut, especially the different responses to the color question. The model clearly also uses the question in some cases, so the results do not show that it ignores questions entirely. A controlled comparison with independently varied training data is needed to establish causality.

This finding is important beyond the toy world: synthetic datasets can be structurally valid, have balanced marginal distributions and low validation loss, yet contain correlations that encourage unintended learning strategies.

## Implications for the Training Strategy

The experimental approach differs from conventional general pretraining followed by fine-tuning: the model learns from the beginning which responses are expected in specific situations. Language is learned as part of the task. This may reduce the resources required for a narrowly specialized model, but RW-7 does not establish that it is more efficient than general pretraining; no matched comparison has yet been performed.

Algorithmic data generation allows systematic substitutions of objects, properties, and situations without changing the underlying task. It also permits precise specification of what an answer should contain. The question then arises whether a neural network is needed at all when the entire solution can be computed by conventional software. For World v1, a symbolic solution is straightforward. The potential added value of a neural model is generalization to natural-language formulations, ambiguity, and tasks for which writing complete parsing and solution rules is impractical.

The useful distinction is therefore between algorithmically defining the facts and expected behavior and using a language model to handle linguistic variability. Generalized language ability and practical utility remain open questions.

## Next Steps

- Establish a repeatable, semantic evaluation before investing in more training data. Measure correct answers to known facts, correct acknowledgement of missing knowledge, false claims of ignorance, unsupported facts, and responses about the wrong property. Track these metrics separately by context mask, question target, and style. Exact string matching alone is insufficient.
- Decouple question targets from context style. An exhaustive design would contain 81 worlds × 16 masks × 3 styles × 4 question targets = 15,552 dialogue plans, four times the original dataset. Smaller balanced or independently sampled experiments can test the hypothesis first, preferably holding training size and token budget comparable to RW-7.
- Compare the current approach against simple algorithmic question answering and controlled algorithmic training data, with additional linguistic variation where necessary. Test novel phrasing and world combinations, as well as a future comparison of WPT enabled/disabled and direct task training versus pretraining with matched evaluation criteria.
- Preserve RW-7, its configuration, and the successful and unsuccessful inference examples as an experimental baseline. Use the same evaluation pipeline on a small but practically relevant task, rather than over-optimizing World v1.

## Conclusion

RW-7 demonstrates that a complete workflow for locally training and evaluating a small, task-focused GPT is operational on ordinary laptop hardware. It also shows why a low loss is not sufficient evidence for reliable task behavior. The most useful outcome of this experiment is the identification of a concrete potential shortcut in the training data and a way to test it systematically.

World v1 served its purpose as a controlled experimental environment. The next challenge is to transfer the workflow to a nontrivial problem in which learned linguistic generalization offers measurable practical value over a conventional algorithmic solution.
