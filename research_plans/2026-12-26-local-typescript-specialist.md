# Research Direction: A Small, Locally Trainable TypeScript Specialist

**Date:** December 26, 2026  
**Project:** PyTorch GPT  
**Status:** Exploratory research proposal — not an implementation commitment

## Executive Summary

The next objective of the PyTorch GPT project could be to develop a useful technical assistant rather than continue optimizing increasingly elaborate toy worlds. A promising candidate is a small, locally trained TypeScript specialist capable of understanding precise specifications in technical language, analyzing existing code, using development tools, implementing changes, and evaluating their results. Web development and Visual Studio Code extension development would provide practical applications.

The central idea is not to reproduce a frontier language model on a laptop. It is to build a system in which a small GPT learns the linguistic, analytical, and decision-making capabilities that are difficult to implement explicitly, while conventional software supplies observations, deterministic operations, external memory, and verification.

A second central idea is to replace repeated, expensive generation of individual training examples by large language models with a continuously reusable infrastructure for generating, validating, varying, and evaluating learning experiences locally. The generation environment and the operating environment of the assistant should be designed together.

Neither the minimum required model size nor the feasibility of training a useful specialist from scratch on the available hardware is known. These are research questions, not assumptions on which the entire project should depend.

## 1. Starting Point: Lessons from Notebook RW-7

The experiment documented in [Test-GPT-RW-7.ipynb](../Test-GPT-RW-7.ipynb) established a working local pipeline for task-conditioned language-model training. The [RW-7 report](../reports/2026-12-25-world-v1-gpt-training-rw-7.md) contains the detailed results.

World v1 consists of 81 combinations of four attributes, represented using 16 context masks and three dialogues per mask. The 3,888 examples were split at the world-combination level into 3,072 training, 384 validation, and 432 test examples. Contexts were generated deterministically, and questions and answers were generated with the assistance of a larger model.

The GPT was trained from random initialization on context–question–answer sequences. The training objective was applied only to answer and end-of-answer tokens, not to the supplied context or question. The complete run of ten epochs took 84.9 seconds on a ThinkPad T16. The best validation loss was 0.3994 at epoch 6. Training loss continued to decrease to 0.1480 at epoch 10, while validation loss ceased to improve consistently.

Despite these encouraging losses, diagnostic inference exposed a fundamental problem:

- When given a complete observation and asked for the color of a green cube, the model sometimes returned its location.
- When given a simpler observation containing only the object and its color, it answered correctly.
- When the relevant information was absent, it sometimes correctly acknowledged that it did not know.
- Changing the formulation of a semantically equivalent context changed the model's answer substantially.

Inspection of the generator revealed that context style and question target were coupled through the same index. The model could therefore exploit an unintended correlation rather than consistently identify what the question was asking. The observations are consistent with this explanation, although a controlled follow-up experiment is required to establish causality.

The important results are methodological:

1. A working training pipeline and low loss are not sufficient evidence of reliable task performance.
2. Training data may be individually correct and nevertheless encourage an unintended solution strategy.
3. A small context can contain several competing pieces of information; the ability to identify the relevant one is a capability that must be evaluated explicitly.
4. More training on the same examples does not necessarily improve generalization.
5. A task-conditioned GPT can learn aspects of language and behavior in one training process. This experiment does not establish that direct task training is universally more efficient than pretraining followed by fine-tuning.
6. World v1 is a useful experimental baseline, but its actual problem is so simple that a conventional algorithm can solve it. A more demanding task is needed to evaluate the added value of a neural model.

## 2. Research Objective: A Specialist, Not a General-Purpose Chatbot

A general-purpose language model must cover a vast range of language, facts, cultural knowledge, skills, and tasks. A narrowly defined technical assistant need not reproduce that range.

The first specialist could focus on:

- TypeScript and the JavaScript runtime concepts required for its intended tasks.
- Precisely specified software changes and the ability to identify ambiguities.
- Technical language for communication with the user, alongside English identifiers, documentation, and diagnostics.
- Analysis of source code, interfaces, dependencies, and compiler and test output.
- Decomposition of tasks, tool selection, verification, and correction of failed attempts.
- Treating unfamiliar components as black boxes when their observable interfaces and contracts are sufficient.
- Recognizing when information is missing and asking relevant questions rather than inventing facts or requirements.

Initial tasks should be small and objectively verifiable. Browser applications and VS Code extensions represent longer-term application domains, not capabilities to implement simultaneously in the first experiment.

A working hypothesis is that a narrow set of useful competencies may fit into a substantially smaller model than a frontier model when general world knowledge, unrestricted conversational flexibility, and unnecessary technical domains are excluded. Approximately 50 million parameters and a context window of up to 8,192 tokens are exploratory targets. No claim is made that this parameter count is sufficient for a reliable TypeScript developer, or that the full context length can already be trained efficiently on the T16.

### Language and specialization

Rather than requiring a general language pretraining phase, the model could initially learn language in the situations where it will actually use it. It may need less variation in machine-generated observations than in user-authored requests: where the underlying observation is identical, a consistent representation is desirable. Natural-language requirements still need enough variation to generalize to real users.

A longer-term possibility is to train a common technical foundation and subsequently specialize it in TypeScript, PowerShell, Docker, or ABAP. Shared skills could include interpreting specifications, reporting uncertainty, planning, and using tools. Transfer between specializations is a hypothesis to test, not a capability to assume.

## 3. Train the System, Not Just the GPT

A GPT only receives the tokens currently present in its context. It has no direct access to an entire repository, operating system, or previous tool results unless the surrounding software supplies them.

The proposed assistant is therefore a composite system:

```mermaid
flowchart TD
    U[User / VS Code] <--> A[Agent controller]
    A <--> M[Local GPT]
    A <--> S[External task state and memory]
    A <--> T[Restricted development tools]
    T --> V[Compiler and test results]
    V --> A
    A --> L[Interaction and evaluation log]
    L --> D[Validated training examples]
    D --> R[Training and regression evaluation]
    R --> M
```

The controller manages the task, tool invocations, observations, and context. The GPT selects appropriate actions, interprets observations, proposes changes, and communicates with the user. Deterministic software performs operations for which an explicit algorithm is dependable and inexpensive.

Initially, a small Python controller could reuse the existing local PyTorch inference code, Git, the filesystem, the TypeScript compiler, and a test runner. The user could continue working in VS Code. There is no need to build another IDE or an unrestricted general-purpose shell agent.

Existing Open Source coding environments such as Cline, Aider, and mini-SWE-agent are useful reference implementations and possible baselines. Configurable local model backends or context limits do not establish that these environments are usable with a self-trained model of this size. A small dedicated controller may be preferable for experimentation because the exact interaction format, context selection, available tools, and training logs can be controlled. It should not be assumed that an entire agent platform must be rebuilt from scratch.

### A minimal tool protocol

An illustrative initial set of actions is:

| Action | Purpose |
| --- | --- |
| `LIST_FILES` | Inspect the project structure. |
| `READ_FILE` | Read a file or explicitly bounded excerpt. |
| `SEARCH_SYMBOL` | Locate declarations and references. |
| `APPLY_PATCH` | Propose and apply a validated source change. |
| `RUN_TYPECHECK` | Execute a predefined TypeScript compiler command. |
| `RUN_TESTS` | Execute predefined project tests. |
| `ASK_USER` | Request missing information or clarification. |
| `FINISH` | Report the result and any remaining limitations. |

The protocol should be machine-readable, compact, and identical during training and operation. The controller validates actions and parameters, reports failures explicitly, and limits tool execution to an isolated workspace with restricted access. The model should initially have no unrestricted shell, network access, or ability to modify its own evaluation tests. Human confirmation and review can be required for consequential actions.

### Reasoning and context management

Reasoning in this project should be understood operationally: the assistant observes a problem, identifies missing information, formulates or revises a plan, performs an action, interprets its outcome, and decides what to do next.

An external plan and task state can preserve decisions, findings, outstanding questions, and references to source files. After an action, the controller builds a new context containing the relevant part of this state, the necessary source code, and new observations. Plans do not need to be rewritten in full at every step. Explicit plans are useful training targets where appropriate, but the existence of a plan alone is not evidence of reasoning ability.

An illustrative budget for an 8,192-token context is:

| Content | Tokens |
| --- | ---: |
| System rules and tool interface | 500 |
| Current task and plan | 700 |
| Relevant source code | 3,500 |
| Tool observations | 1,200 |
| Retained findings / task state | 700 |
| Reserved generation space | 1,592 |
| **Total** | **8,192** |

Actual token counts must use the model's own tokenizer. A longer context is not free: RW-7 used only 256 tokens, and increasing context length requires a separate study of attention memory, speed, batch size, and effective utilization. The controller must not silently truncate relevant inputs. Large results can be stored externally and retrieved in bounded sections.

## 4. Data Generation as a Core Research Activity

One interpretation of large-scale pretraining is that a sufficiently large and diverse corpus forces a model to learn reusable statistical structure rather than memorize every individual text. However, massive corpora do not eliminate memorization or harmful correlations automatically. Simply adding arbitrary filler to occupy model capacity is therefore not a dependable solution, and it consumes training compute.

For this project, the alternative is to design learning experiences deliberately:

- Generate configurations, source code, tasks, expected behaviors, and observations from a structured semantic representation.
- Reuse existing verified examples as seeds for new variants.
- Change identifiers, values, file organization, equivalent formulations, and irrelevant details without changing the intended behavior.
- Vary task-relevant properties independently and check that the expected action changes appropriately.
- Include cases where the required information is absent or contradictory and the correct action is to ask a question or perform an investigation.
- Generate new examples on demand instead of repeatedly training on exactly the same small static dataset.

In principle, a reusable generator can produce a large stream of distinct examples at modest marginal cost. But the diversity must be semantic as well as textual: replacing variable names in the same algorithm over and over does not necessarily teach new problem-solving capabilities. A procedural generator can itself introduce shortcuts through its templates, distributions, naming schemes, or test construction.

The role of more capable LLMs could be selective and limited: help design generators, supply seed problems, suggest new variants, or occasionally investigate failures for which an automated evaluator is inadequate. The goal is to avoid paying a frontier model to generate and evaluate every routine learning experience. Generator development, test design, and local computation remain real costs.

### Why a generator does not necessarily replace the specialist

The generator need not solve arbitrary TypeScript requirements. It can start from a known implementation or a small formal specification, generate an associated task, produce a deliberately broken or incomplete program, and provide tests of the intended behavior.

This is different from receiving a previously unknown human requirement and determining which changes to an unfamiliar repository would satisfy it. Generating a problem from a known solution is often easier than solving a previously unseen problem.

Nevertheless, this distinction must be tested. If the desired behavior can already be implemented more reliably and economically by the generator or another conventional algorithm, the algorithm should be used directly. The specialist should demonstrate added value on independently constructed tasks, not merely reproduce its generator's rules.

## 5. Evaluate Data Quality and Model Behavior Together

A useful training-data quality metric should measure more than linguistic correctness, volume, or balance of individual categories. It should help reveal whether the available examples permit a model to solve the task using irrelevant features.

Possible diagnostics include:

| Diagnostic | Question answered |
| --- | --- |
| Specification and test consistency | Are the expected results compatible with the task and its reference behavior? |
| Conditional feature balance | Within the same task and information state, are irrelevant style and ordering features independent of the target? |
| Shortcut baseline | Can a simple classifier predict the answer or action using only features that should be irrelevant? |
| Counterfactual pairs | Does the correct target stay unchanged when irrelevant details change, and change appropriately when relevant facts change? |
| Structural diversity | How many genuinely different task families and solution structures are represented? |
| Split integrity | Can near-duplicates, equivalent problems, or held-out structural families leak into training? |
| Verifier adequacy | Do tests reject representative incorrect implementations and accidental shortcuts? |
| Learning efficiency | How much independent task performance improves per training token, unit of compute, or generation cost? |

These diagnostics are complementary. For example, an estimated statistical dependence between incidental features and the expected action can flag suspicious correlations, but no single statistic can certify the absence of all shortcuts. Counterfactual inference tests, simple baselines, and independently designed tasks are essential.

Validation and test examples should be fixed and versioned. The generator should exclude them by more than literal string matching: use semantic keys, canonicalized source structures, problem-family identifiers, and provenance where applicable. Keep some new problem families, language formulations, and real manually specified tasks outside the training generator. Validation supports model selection and development; the final test set must not become a source of iterative corrections. A separate regression suite can grow from known failures without compromising the independent test set.

The primary measure of success should be **verified task completion**, not token-level loss alone. Additional measurements should include compiler success, hidden-test success, correct tool usage, unnecessary tool calls, warranted clarification, unsupported claims, unwanted changes, and the number of steps or tokens required. Successful compilation is not by itself evidence that a program meets its specification.

## 6. Continuous Improvement and Training Control

The agent controller can record the exact input shown to the model, its output, action parameters, observable tool results, task-state transitions, and environmental verification. A failure can be flagged automatically by a verifier or manually by a user or reviewing model.

A proposed improvement loop is:

1. Record and classify a failure with its reproducible environment and task context.
2. Determine whether the cause was missing knowledge, poor context construction, a bad tool decision, incorrect analysis, an invalid specification, or a software defect.
3. Correct the responsible component. Not every failure requires a weight update.
4. If training is appropriate, create and validate corrected examples, including counterexamples and variants of the same underlying problem.
5. Add the examples to a versioned training collection and run a controlled training or fine-tuning experiment, mixing relevant older examples where needed.
6. Evaluate against established regression tasks and independent validation data, compare with the previous checkpoint, and accept the update only if it meets defined criteria.

A growing corpus should preserve provenance, the generator version, configuration, semantic family, evaluator version, and applicable software/API versions. Obsolete knowledge can be excluded from future training and replaced with updated examples. However, removing examples from a fine-tuning corpus does not guarantee that their influence disappears from weights already trained on them. Retraining a small model from scratch remains an option when stronger removal guarantees or a clean comparison are required.

A longer-term research question is whether model capacity should grow with learned competence. Artificially masking parts of a network, gradually enabling additional capacity, or comparing smaller models with larger ones may help investigate memorization, generalization, and learning efficiency. Low training loss is not a valid measure of a network being "full"; decisions about capacity must be based on independent performance curves and compute costs. These experiments should follow, rather than precede, a stable task and evaluation environment.

## 7. A Manageable First Experiment

The project should begin with a small but practical capability rather than a complete coding agent. A proposed initial target is to implement or repair **small TypeScript functions and modules according to precise specifications**, using a compiler and executable tests locally.

### Phase A — Establish the environment and benchmark

- Select a narrow subset of TypeScript and a reproducible local project configuration.
- Construct a small independently authored benchmark of implementation and repair tasks, with explicit behavioral requirements and hidden tests.
- Establish simple non-neural baselines, such as template-based edits where applicable, and optionally a reference score from an existing capable coding model on non-confidential examples.
- Build only the tools needed for these tasks: read source, make a restricted edit, run the type checker, run visible tests, and report a result. Use immutable evaluation fixtures and sandbox execution.

### Phase B — Build the training experience generator

- Use known implementations and formalized task descriptions to generate incomplete functions, controlled bugs, input variations, and corresponding test cases.
- Produce both direct specification-to-code examples and short, verified repair trajectories that include tool feedback.
- Generate cases in which an identifier, an error message, or an irrelevant convention cannot serve as a shortcut for the required action.
- Save a reproducible sample of generated data and audit its quality before starting large generation runs.

#### RW-9 pilot

Start with one family of single-file repairs for an inclusive range filter. For each reference implementation, generate two faulty versions that each omit one boundary value. Use the same specification and visible test cases for the reference and both faulty versions. The TypeScript compiler must accept all three versions. The reference must pass all tests, and each faulty version must fail the test for its intended boundary.

Export verified examples with the specification, faulty source, and observed test failure as the prompt and the corrected source as the target. Record the seed and mutation in metadata. Keep independently authored task families and hidden tests for the later benchmark outside the generated training set. This pilot establishes a data-generation and verification workflow. Model training and evaluation on unseen tasks follow in separate experiments.

### Phase C — Measure learning and generalization

- Start with a manageable context size and model sizes compatible with the current T16 hardware, rather than immediately committing to 50 million parameters and 8,192 tokens.
- Use the existing RW-7 training workflow as a starting point, with loss on model-generated responses and tool actions, not on supplied observations. Compare tokenizer choices where useful; code requires lossless preservation of punctuation, whitespace, and identifiers.
- Compare fixed repeated datasets against dynamically varied training data under matched token or compute budgets. Measure both model loss and autonomous task completion.
- Test everything the model is supposed to learn: correctly interpreting a specification, selecting a tool, reading a diagnostic, revising a patch, requesting missing information, and stopping when appropriate.

### Phase D — Expand only on demonstrated progress

The next expansion could be multi-file tasks with interfaces, imports, and dependency analysis. After that, browser APIs or VS Code extension APIs could be introduced separately through versioned documentation and tool-based retrieval. The model should eventually learn when to use a documented contract without understanding the internals of the component behind it.

A compelling later milestone would be for the specialist to contribute verified changes to the agent infrastructure or its own data-generation tooling. That would give it a continuously evolving real-world task. Such changes must remain subject to independent review; the model must not be permitted to redefine its own success criteria.

## 8. Open Questions and Decision Criteria

- Can a model trained from scratch on targeted technical experiences generalize beyond its generator's templates and solve independently specified tasks?
- What is the smallest model and context window that achieve useful performance, and what training time is required on the available hardware?
- Does an answer/action-focused objective provide an advantage over some amount of general or domain-language pretraining under matched budgets?
- How much linguistic variability and independently varied task structure are necessary to prevent shortcut learning?
- Can a compact action protocol and external state compensate for the limitations of a small context window without making the controller itself excessively complex?
- Does continuous replay and targeted correction improve reliability without unacceptable regression or forgetting?
- Which capabilities transfer to other technical specializations, and which require distinct training?
- Is the practical benefit sufficient to justify maintaining generators, evaluators, and training infrastructure?

A positive next decision should be based on evidence from a small experiment showing that the model can make useful decisions on unseen tasks, not on a low loss alone. If a conventional algorithm performs equally well, or if the effort to construct realistic learning experiences and verify them exceeds the expected benefit, that should be treated as an informative result and a reason to revise the direction.

## Conclusion

Notebook RW-7 demonstrated a functioning local training workflow and exposed a particularly valuable failure mode: unintended correlations in apparently valid training data. The proposed next stage is to move from learning facts about a simple world to learning technical methods in a constrained, real development environment.

The research challenge is not simply to put more knowledge into a larger network. It is to identify which capabilities should be learned, which should be implemented algorithmically, and how to provide a small model with sufficiently diverse, relevant, and verifiable learning experiences.

A local TypeScript specialist is a promising direction because its language, tools, observations, and a significant subset of its outputs can be formalized and evaluated using existing software. Its eventual usefulness, minimum model size, and economic feasibility remain to be established experimentally.

The immediate priority is therefore a compact, reproducible environment that supports both inference and training, together with a small benchmark whose success would be genuinely useful and meaningful. The goal is not to build a miniature general-purpose frontier LLM. It is to find out how much useful technical competence can be obtained from a small, locally owned and continuously improvable system.
