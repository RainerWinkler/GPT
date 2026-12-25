# Synthetic Training Data Generation for World v1

**Date:** December 25, 2026

## Objective

Create a small, traceable dataset for a first training of the custom-built GPT model in this repository. The model should learn to answer questions based on the information available through its perception and acknowledge missing knowledge rather than make assumptions.

## Approach

- `world_v1.json` defines a world with three objects, three colors, three spatial relations, and three reference locations, resulting in 81 combinations of facts.
- For each combination, all 16 possible subsets of the four facts are represented by context masks. Before dialogue generation, the combinations are divided into training, validation, and test sets using random seed 42. This division into sets is currently tentative only.
- Initial experiments delegated both context generation and question-answer generation to Mistral. Incomplete contexts in particular led to invented properties, incorrect associations, and incomplete sentences.
- In the hybrid approach (`Generate-Dataset-02-Hybrid.ipynb`), Python generates the contexts as a controlled linguistic representation of the model's sensory system. Mistral Large 4 generates only questions and answers for the predefined contexts. Python merges the results using stable IDs.
- After enabling the Batch API, the full run was started with `mistral-large-4-0`, `reasoning_effort="high"`, `TEST_MODE=False`, and `SUBMIT_BATCH=True`. The notebook creates the JSONL requests, uploads them, persists the job ID, waits for completion, and saves the merged results.

## Test Results

| Approach | Dialogues | Observation |
|---|---:|---|
| Original prompt, all context masks | 144 | At least 24 dialogues with context-generation issues |
| Revised prompt | 144 | 12 systematic context-generation issues |
| Hybrid approach, Medium | 144 | All contexts correct; 8 questionable logical associations in the responses |
| Hybrid approach, High | 144 | All contexts correct; 7 of the 8 previously identified cases improved, 1 remained ambiguous |

Based on measured token usage, the High test cost approximately USD 0.376, compared with USD 0.224 for Medium (a factor of 1.68). Because some of the questions also changed, this comparison evaluates the overall quality of dialogue generation rather than answer accuracy for identical questions alone.

## Production Run and Data Storage

The full batch was processed in approximately 10 minutes at a cost of around USD 10. The full run consists of 1,296 planned API requests and is expected to produce a total of 3,888 dialogues:

| Split | Fact combinations | Dialogues |
|---|---:|---:|
| Training | 64 | 3,072 |
| Validation | 8 | 384 |
| Test | 9 | 432 |

With the intended run configuration (`TEST_MODE=False`, `RUN_TAG="hybrid_v2_high"`), the output directory is `dataset_batches/full_hybrid_v2_high/`:

- `dataset.jsonl`: the complete dataset upon successful processing, including dialogue ID, fact combination ID, context mask, and split.
- `train.jsonl`, `validation.jsonl`, `test.jsonl`: individual dataset splits.
- `manifest.jsonl`, `batch_requests.jsonl`, `batch_output_raw.jsonl`: request mappings, prompts, and unmodified API responses.
- `run_provenance.json`, `run_config.json`, `artifact_manifest.json`, `summary.json`: generation conditions, checksums, and result statistics.
- `issues.jsonl`, `answer_audit.jsonl`, `cross_split_duplicates.jsonl`: validation and audit logs.

## Lessons Learned and Next Steps

- Algorithmic generation of perception contexts is significantly more reliable than prompt-based generation alone. The limited linguistic variability is intentional: it defines the model's sensory system.
- Increased reasoning effort improved logical quality in the test at a manageable additional cost.
- Batch inference enables high throughput. Stable IDs, manifests, and separate run directories make experiments comparable.
- A structurally valid response is not necessarily semantically correct. In particular, presuppositions embedded in questions must not be accepted uncritically as facts.
- Before training and evaluation, the complete datasets must be checked for logical errors and identical dialogues across splits. Only `context`, `question`, and `answer` are used during training, never the metadata describing the complete set of facts.
