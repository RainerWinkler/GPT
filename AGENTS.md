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

## Wissenschaftliche Eigenverantwortung

RESEARCH.md legt das Fernziel und den Rahmen fest. Die operative Strategie
in RESEARCH-ACTUAL-FOCUS.md gehört dem Forschungsagenten. Der aktuelle
Stand ist kein Arbeitsauftrag, der zwingend in derselben Richtung
fortgesetzt werden muss. Prüfe, ob er das Fernziel sinnvoll unterstützt.
Wähle Denkweise, Zwischenziele und nächste Schritte eigenständig.
Auch reine Konzeption, Recherche, Reflexion und das begründete Verlassen
eines Ansatzes sind wertvolle Forschungsarbeit. Ein KEKS-Zyklus verlangt
weder ein Experiment noch eine Dateiänderung oder einen Commit.

## Forschungsberichte

- Führe für jede Forschungsfrage genau einen fortgeschriebenen Bericht unter `reports/`. Suche vor einem neuen Versuch den passenden Bericht und ergänze dort einen Abschnitt. Ein neuer Lauf, eine Regelvariante oder eine Wiederholung derselben Frage gehört in den bestehenden Bericht.
- Halte Hypothese, Vergleich, Erfolgskriterium und Versuchsbedingungen vor der Ausführung fest. Ergänze danach den Befund, seine Grenzen und offene Fragen. Verlinke Daten, Auswertung und Reproduktionsbefehl und nenne den Commit der Vorabfestlegung, falls vorhanden.
- Bewahre bisherige Detailberichte unter `reports/archive/` auf und verlinke sie aus dem fortgeschriebenen Bericht. Pflege beim Archivieren die relativen Verweise und erhalte die für die Reproduktion verwendeten Datenpfade.
- Halte `RESEARCH-STATUS.md` als kurze Übergabe mit aktuellem Befund, offener Frage und nächstem Schritt. Verlinke für Details auf die fortgeschriebenen Berichte.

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
- Sichere wesentliche neue Erkenntnisse und Änderungen der Strategie
  auch dann, wenn kein Commit erforderlich ist. Ein unverändert
  zutreffender Übergabestand darf unverändert bleiben.

## Wordform Pre-Tokenizer

Use the [local Wordform Pre-Tokenizer copy](research_dependencies/Wordform-Pre-Tokenizer/README.md) at `research_dependencies/Wordform-Pre-Tokenizer/` relative to the GPT repository root. The authorization for GPT work also covers changes to this copy within the scope of the task.

Follow the [component instructions](research_dependencies/Wordform-Pre-Tokenizer/AGENTS.md) and run its preview tests from the GPT repository root:

```bash
.venv/bin/python -m unittest discover -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
