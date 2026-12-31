## Python environment on KEKS

Use `.venv/bin/python` for all Python commands, tests,
benchmarks and training runs.

PyTorch is installed with CPU support.

Do not commit the `.venv` directory.
Limit training runs to small experiments unless
explicitly instructed otherwise.

## Selbstständiges Arbeiten

Lies zu Beginn jedes Auftrags:

1. AGENTS.md
2. RESEARCH.md
3. RESEARCH-ACTUAL-FOCUS.md
4. RESEARCH-STATUS.md

## Git-Commits

- Erstelle Commits für fachlich zusammenhängende, nachvollziehbare
  Arbeitsschritte.
- Bündele kleinere Änderungen, Dokumentationskorrekturen und
  Aktualisierungen des Forschungsstands.
- Ein autonomer KEKS-Auftrag erfordert nicht zwingend einen eigenen
  Commit.
- Zwischencommits sind sinnvoll, wenn sie wissenschaftlich relevante
  Ausgangszustände sichern oder umfangreiche Arbeiten absichern.
- Bevorzuge eine aussagekräftige Git-Historie gegenüber einer
  lückenlosen Protokollierung sämtlicher Arbeitsschritte.
- Sichere den Forschungsstand weiterhin nach jedem Auftrag,
  auch wenn kein Commit erforderlich ist.

## Wordform Pre-Tokenizer

Use the [local Wordform Pre-Tokenizer copy](research_dependencies/Wordform-Pre-Tokenizer/README.md) at `research_dependencies/Wordform-Pre-Tokenizer/` relative to the GPT repository root. The authorization for GPT work also covers changes to this copy within the scope of the task.

Follow the [component instructions](research_dependencies/Wordform-Pre-Tokenizer/AGENTS.md) and run its preview tests from the GPT repository root:

```bash
.venv/bin/python -m unittest discover -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
