# Übergabeprompt für `wordform-pre-tokenizer`

Entwickle im bereitgestellten Repository die erste lauffähige Version von **Wordform-Pre-Tokenizer**. Das Projekt ist ein Open-Source-Werkzeug für die Aufbereitung von Trainingskorpora sehr kleiner Sprachmodelle. Verwende Python 3.12 und die Standardbibliothek. Du kannst auch erstmal nur Python 3.11 nutzen. Nutze nur die Standardbibliothek. Ich denke im Moment brauchen wir keine weiteren Abhängigkeiten, oder? Verwende Englisch für Code und Projektdokumentation. Liefere eine Python-API, eine Kommandozeile, ein durchgängiges Beispiel und ein README. Nutze den englischen README-Entwurf am Ende dieses Auftrags als Grundlage.

## Ziel und Architektur

Das Experiment soll zeigen, welche Teile einer Textaufgabe ein deterministisches Programm günstiger und zuverlässig übernehmen kann. Der Pre-Tokenizer verändert die Darstellung, die das kleine GPT im Training sieht und vorhersagt. Er kann Wortformen auf eine gemeinsame Grundform zurückführen und grammatische oder orthografische Merkmale mit Markern ausdrücken. Was sich eindeutig rekonstruieren lässt, kann im Trainingsziel entfallen. Was für die Bedeutung oder die exakte Schreibweise nötig ist, bleibt als Marker oder als wörtlicher Text erhalten.

Der Ablauf besteht aus zwei eigenständigen Schritten.

1. **Wordform-Pre-Tokenizer** arbeitet auf der CPU und wandelt UTF-8-Text in vorbereiteten Text mit Markern um. Sein Gegenstück stellt aus vorbereiteten oder vom GPT erzeugten Zeichenfolgen lesbaren Text her.
2. **Der vorhandene ByteLevel-BPE-Tokenizer** im separaten PyTorch-GPT-Projekt wird auf dem vorbereiteten Korpus trainiert und wandelt die Darstellung in Token-IDs um. Bei der Ausgabe dekodiert BPE zuerst die IDs. Danach läuft die Rückkonvertierung durch den Pre-Tokenizer.

Die Schnittstelle zwischen beiden Projekten besteht aus Text und einer dokumentierten Liste reservierter Marker. Das neue Repository implementiert den ersten Schritt. Korpusaufbereitung, Rückkonvertierung und der Beispielablauf laufen lokal. Ein großes LLM kann bei der Entwicklung Regeln, Worttabellen und Gegenbeispiele entwerfen. Die Anwendung selbst verarbeitet die geprüfte, lokal vorliegende Wissensbasis deterministisch.

## Arbeitsablauf

1. **`analyze`** untersucht den vorgesehenen Trainingskorpus und eine größere, separat geladene Wissensbasis, etwa als JSON. Diese kann Zuordnungen von Oberflächenformen zu Grundformen, Wortteilgrenzen, grammatische Merkmale, orthografische Regeln und Flexionstabellen enthalten. Ermittle konkrete Regelkandidaten aus den Treffern im Korpus und berichte Häufigkeiten, Beispielsätze, Mehrdeutigkeiten und Konflikte. Der Evaluationskorpus bleibt von der Regelableitung getrennt.
2. **`prepare`** erzeugt aus Analyse und Wissensbasis eine versionierte, menschenlesbare Steuerdatei `rules.json`. Sie enthält die ausgewählten Vorwärts- und Rückregeln, ihre Bedingungen, Prioritäten und Marker. Mach die Regelauswahl nachvollziehbar und veränderbar, damit sich mehrere Regelsätze für denselben Korpus vergleichen lassen. Eindeutige Kandidaten dürfen anhand dokumentierter Kriterien automatisch übernommen werden. Bei ungelösten Konflikten bleibt die Originalform verfügbar. Identische Eingaben ergeben byteidentische Steuerdateien.
3. **`normalize`** lädt die Steuerdatei und konvertiert Originaltext in die Trainingsdarstellung. Dieselbe API dient für den Korpus vor dem BPE-Training und für Benutzereingaben im Betrieb. Eine String-API ermöglicht dem vorhandenen GPT-Projekt, einzelne Textfelder aus JSONL zu verarbeiten.
4. **`restore`** verarbeitet vorbereiteten oder vom GPT erzeugten Text anhand desselben Regelsatzes. Definiere die Behandlung unvollständiger oder widersprüchlicher Marker. Gewöhnlicher Text einschließlich Unicode, unbekannter Wörter und wörtlich vorkommender Marker wie `[CAP]` muss eindeutig darstellbar sein.

Die Analyse ist wiederholbar. Über mehrere Trainingsläufe kann der Nutzer Regeln ergänzen, entfernen oder anders priorisieren. Die Kombination aus **Regelsatz, BPE-Vokabular und Modell-Checkpoint** muss für jeden Versuch identifizierbar sein. Dokumentiere, wie das GPT-Projekt die Regelversion mit seinem Checkpoint verbinden kann und wie es die reservierten Marker als eigene Token-IDs bis zur Rückkonvertierung erhält. Berücksichtige dabei vorhandene Sondertokens für Padding und Sequenzende.

## Beispiele und Abnahme

Implementiere zunächst wenige datengetriebene Regeln, die den kompletten Ablauf zeigen. Der Regelkern ist sprachunabhängig. Verwende Deutsch für die erste Wissensbasis und die Beispiele.

- `[CAP]garten[DUM]haus` wird wieder zu `Gartenhaus`. `[DUM]` ist eine Wortteilgrenze ohne sichtbares Trennzeichen. Beschreibe, wie der nachgeschaltete BPE-Tokenizer so konfiguriert wird, dass `haus` als Wort und als markierter Wortteil gleich tokenisiert werden kann.
- `[SSLIG][CAP]fuss[DUM]pass` ergibt `Fußpass`. Die Ligaturregel wirkt auf den abgegrenzten Abschnitt `fuss`. Die Vorwärtskonvertierung schreibt zusammengehörige Marker in kanonischer Reihenfolge. Der Decoder darf unterschiedliche Reihenfolgen akzeptieren, wenn die Marker auf denselben Abschnitt wirken und das Ergebnis eindeutig ist. Ist die `ss`-Stelle mehrdeutig, bleibt das ursprüngliche `ß` im Text oder die Regel wird genauer eingegrenzt.
- `[NOBLANK][CAP]hallo Welt.` ist ein Beispiel für ein mögliches Ausgabeformat. Ein Marker kann das standardmäßige Leerzeichen an einer Grenze unterdrücken. `Welt` kann bereits in seiner lexikalischen Standardschreibung vorliegen. Verwende im ersten Regelsatz so wenige Marker, wie für seine Semantik nötig sind.
- Zeige anhand einer bewusst eng definierten Kontextregel, wie aus `mit drei haus` wieder `mit drei Häusern` wird. Der Decoder kann in diesem Muster Zahl und Kasus aus dem Kontext ableiten. Die Flexionstabelle liefert die Wortform. Die Regel und ihr Geltungsbereich stehen in der Wissensbasis.

Unterscheide **exakte Rückkonvertierung** und **kanonische Ausgabe**. Im exakten Modus gilt `restore(normalize(text)) == text`. Der kanonische Modus darf eine dokumentierte Standardform ausgeben. Wenn für eine eindeutige Rückkonvertierung Information fehlt, erhält der exakte Modus sie als Marker oder lässt die Textstelle unverändert.

Liefere ein kleines UTF-8-Beispielkorpus, eine separate Beispiel-Wissensbasis und kopierbare Befehle für `analyze`, `prepare`, `normalize` und `restore`. Prüfe insbesondere Reproduzierbarkeit, exakte Rückkonvertierung, Markergrenzen, mehrdeutige Regeln und wörtliche Markernamen. Der Beispielbericht soll aktive Regeln, ihre Trefferzahlen, übersprungene Mehrdeutigkeiten, Markerhäufigkeiten und die Größe der Steuerdatei zeigen. Eine tatsächliche BPE-Tokenzahl kann das bestehende GPT-Projekt für den A/B-Vergleich ermitteln.

## Englischer README-Entwurf

### Wordform-Pre-Tokenizer

Wordform-Pre-Tokenizer prepares training text for very small language models. It represents word forms as base text with explicit markers for grammatical distinctions and spelling details where needed. A deterministic converter reconstructs predictable forms from the representation and its context. A separate ByteLevel BPE tokenizer learns from this prepared corpus and produces token IDs.

### Why

A small language model has a limited training budget and a limited number of parameters. This project tests whether moving predictable spelling and inflection into conventional code reduces the training compute needed to reach a given level of quality. A second goal is to devote more of the model's capacity to learning content and making context-dependent decisions.

Rules and tables have a cost of their own. The converter runs on the CPU during preparation and inference. Evaluate it as part of the complete system, including preprocessing, model training, generated token count, inference latency, and memory used by both the converter and the model. Compare against plain ByteLevel BPE on the same underlying corpus using held-out tasks. Lower compute or memory use at equivalent answer quality is a result to measure.

### Workflow

Analyze the training corpus together with a knowledge base, prepare a versioned rule file, and normalize the corpus before training BPE and the language model. At inference, normalize inputs with the matching rules and restore readable output after BPE decoding. The rules can evolve across training runs. Record the rule version, BPE vocabulary, and model checkpoint together for each run.

### Related work

- Huck, Riess, and Fraser (2017) describe reversible markers for German compound boundaries and casing, combined with BPE. [Target-side Word Segmentation Strategies for Neural Machine Translation](https://aclanthology.org/W17-4706/)
- Tamchyna, Weller-Di Marco, and Fraser (2017) predict lemmas and morphological features and reconstruct inflected forms with a deterministic generator. [Modeling Target-Side Inflection in Neural Machine Translation](https://aclanthology.org/W17-4704/)
- Di Marco and Fraser (2024) investigate how consistent subword segmentation relates to the recognition of base forms in GPT-4o. [Subword Segmentation in LLMs: Looking at Inflection and Consistency](https://aclanthology.org/2024.emnlp-main.672/)
- Asgari et al. (2026) study BPE merges constrained by morpheme boundaries during tokenizer training. [MorphBPE: Morphology-Aware Tokenization for Efficient LLM Training](https://aclanthology.org/2026.findings-acl.2068/)
