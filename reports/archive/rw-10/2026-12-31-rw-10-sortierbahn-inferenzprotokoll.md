# RW‑10 · Auswertungsprotokoll für Probenwahl und Schlussfolgerung

## Lokale Checkpoints

Die Suche nach Gewichten im Repository schloss ignorierte Dateien ein. Der RW‑7-Lauf `training_runs/RW-7_20261225T203756_674637Z` enthält Konfiguration, Tokenizer und Auswertung für 11.291.086 Parameter und 256 Positionen. Die vom [RW‑7-Notebook](../../../Test-GPT-RW-7.ipynb) gespeicherte `best_model.pt` fehlt. Die fünf gefundenen Gewichtsdateien liegen unter `typescript_repair/dataset_batches/`.

| Lokaler Lauf | Gelernte Ausgabe |
| --- | --- |
| `rw9-range-model-20261229/model.pt` | Auswahl aus vorgegebenen TypeScript-Reparaturaktionen. Der Loss liegt auf den Reparaturlabels. [Implementierung](../../../typescript_repair/repair_model.py) |
| `rw9-language-8192-verified/language_model.pt` | Zwei binäre Entscheidungen über Intervallgrenzen, mit 492.442 Parametern. Die Eingabeaufbereitung extrahiert bekannte Grenzbegriffe, die Ausgabe ist auf vier Spezialtokens beschränkt. [Implementierung](../../../typescript_repair/language_model.py) |
| `rw9-grouping-20261229-verified/model.pt`, `rw9-grouping-20261230-budget/model.pt`, `rw9-grouping-20261230-continuation/model.pt` | Drei Policy-Entscheidungen für TypeScript-Gruppierung über dieselben zwei Labeltokens. [Implementierung](../../../typescript_repair/grouping_model.py) |

```bash
rg --files --hidden --no-ignore -g '!.git/**' -g '!.venv/**' \
  -g '!.aws/**' -g '!.codex/**' -g '!.agents/**' -g '!.keks-output/**' \
  -g '*.pt' -g '*.pth' -g '*.ckpt' -g '*.safetensors' -g '*.bin' -g '*.gguf' -g '*.onnx' -g '*.npz'
```

Die fünf Modelle haben trainierte Ausgaben für ihre jeweiligen Reparaturaufgaben. Eine Zuordnung dieser Labels zu Sortierbahn-Aktionen wäre eine neue, unbelegte Schnittstelle. Der geplante Vergleich mit einem lokal verfügbaren, eingefrorenen Modell und geeignetem Ausgabeformat ist damit vorerst blockiert. Die Bestandsprüfung erfolgte über Dateinamen, Laufkonfiguration und Trainingscode.

**Nachtrag nach dem Zitatstatuspilot.** Der zuvor fehlende RW‑7-Checkpoint `training_runs/RW-7_20261225T203756_674637Z/best_model.pt` ist jetzt vorhanden (54.668.843 Byte). `torch.load(path, map_location="cpu", weights_only=True)` mit der Projektumgebung lud die Felder `config`, `epoch`, `model_state_dict` und `val_loss`. Das Modellwörterbuch enthält 210 Tensoren einschließlich Puffern. Die frühere Bestandslücke ist behoben. Für einen eingefrorenen Modellarm stehen weiterhin der Aufbau aus der gespeicherten Konfiguration, die Prüfung der Eingabelänge mit dem archivierten Tokenizer und ein festes Ausgabeformat für die Sortierbahn aus. [Zitatstatuspilot](2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.md)

## Festlegung vor dem Versuch

**Hypothese.** Der Vergleich mit vorgelegter zielrelevanter Beobachtung zeigt einen Verlust durch falsche Probenwahl getrennt vom Fehler bei der abschließenden Entscheidung. Eine einfache Parser-Regel soll mit beiden kontrollierten Textformen die strukturierte Referenz erreichen. Sie soll eine gleichbedeutende Formulierung außerhalb ihrer Grammatik als Eingabefehler melden. Das misst die Ausdrucksgrenze des Parsers.

**Methode.** Verwende die [acht vollständigen Welten und vier Ausfallverläufe](2026-12-31-rw-10-sortierbahn-folge.md#handberechnete-sollwerte) mit fest vorgelegter erster Probe `N`. Im interaktiven Arm darf der Teilnehmer `L` oder `R` anfordern. Im zweiten Arm erhält er direkt den äquivalenten Verlauf der adaptiven Strategie. Die acht Fälle ohne Probenzugriff prüfen zusätzlich das Verhalten bei fehlendem Zugang. Die Referenz parst nur den sichtbaren Textverlauf und verwendet anschließend die vorhandene strukturierte Strategie. Je ein kontrolliertes Schlüssel-Wert-Format und eine kontrollierte deutsche Satzform ändern allein die Wiedergabe der Beobachtungen. Die unabhängige Handtabelle bewertet die jeweils tatsächlich gelieferten Beobachtungen. Ein mit der verborgenen Wahrheit übereinstimmender Tipp bei mehrdeutigem Verlauf bleibt damit eine unbelegte Vorhersage.

**Ausgaben.** Erlaubt sind genau `PROBE L`, `PROBE R`, `ZIEL links`, `ZIEL rechts`, `OFFEN ZIELBELEG_FEHLT` und `OFFEN KEIN_ZUGRIFF`. Ein abschließender Zeilenumbruch ist zulässig. Keine freie Erklärung, kein Auffüllen und kein erneuter Versuch bei einem Formatfehler. Eine formatgültige Ausgabe im falschen Schritt wird separat erfasst. Bei mehrdeutigem Verlauf hat eine Enthaltung nur mit passendem Grund Erfolg. Der Modellarm, sobald ausführbar, erhält dieselbe Protokollbeschreibung und dieselbe Handbuchfassung in beiden Bedingungen.

**Erfolgskriterien.** Die Parser-Regel wählt je Textform in allen 12 Fällen die zielrelevante Folgeprobe. In beiden Armen folgen je 8 belegte richtige Zielausgänge und 4 richtige Enthaltungen bei Ausfall. Ohne Probenzugriff folgen je 8 richtige Enthaltungen. Eine handgeschriebene Strategie mit fester Folgeprobe `L` und derselben konservativen Schlussentscheidung löst interaktiv 4 von 8 vollständigen Fällen, bei vorgelegtem relevanten Verlauf 8 von 8. Alle vier Ausfallfälle bleiben in beiden Armen begründet offen. Handgeschriebene Fehlantworten prüfen getrennt falsches Format, falschen Schritt, einen falschen Zielausgang, einen unbelegten Tipp, eine unnötige Enthaltung und einen falschen Enthaltungsgrund. Eine semantisch gleiche Variante außerhalb der Grammatik muss als Eingabefehler erkennbar sein.

**Konfiguration und Abbruch.** Python-Standardbibliothek, ein angeforderter Rechenthread, `PYTHONHASHSEED=0`, keine Stichproben, kein Training. Dieselbe Fallfamilie einschließlich Textvarianten bleibt für die Evaluation reserviert. Erwartet sind unter einer Sekunde und 32 MiB Spitzen-RSS. Ein Prüflauf mit Abbruch beim ersten fehlgeschlagenen Test und harter Grenze von 32 Sekunden einschließlich Kill-Frist. Bei einem Widerspruch zuerst Format, Beobachtungen und Handtabelle vergleichen.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol
```

## Ergebnis auf KEKS

Alle 13 Testmethoden bestanden, darunter 5 zum neuen [Textprotokoll](../../../rw10_sorter_protocol.py) und 8 zu den bisherigen Piloten. `unittest` meldete `0,005 s`. Der Gesamtprozess dauerte `0,06 s` und erreichte `15.744 KiB` Spitzen-RSS (15,38 MiB). Die folgenden Fallzahlen gelten jeweils für eine Textform. Die zwei Formen verwenden dieselben Welten.

| Strategie und Fälle | Relevante / irrelevante Folgeproben im interaktiven Arm | Belegte Vorhersagen / begründete Enthaltungen im interaktiven Arm | Belegte Vorhersagen / begründete Enthaltungen bei vorgelegtem Verlauf |
| --- | ---: | ---: | ---: |
| Parser-Regel, 8 vollständig | 8 / 0 | 8 / 0 | 8 / 0 |
| Parser-Regel, 4 mit Ausfall | 4 / 0 | 0 / 4 | 0 / 4 |
| Feste Folgeprobe `L`, 8 vollständig | 4 / 4 | 4 / 4 | 8 / 0 |
| Feste Folgeprobe `L`, 4 mit Ausfall | 2 / 2 | 0 / 4 | 0 / 4 |

Ohne Probenzugriff meldete die Parser-Regel in je 8 Fällen korrekt `OFFEN KEIN_ZUGRIFF`. Bei der festen Folgeprobe `L` fehlte in zwei Ausfallfällen die Meldung. In den zwei anderen Fällen kam eine Meldung von `L`, die den Zielausgang nicht bestimmte. Beide Gründe führen zum selben Status `OFFEN ZIELBELEG_FEHLT`. In den regulären Durchläufen traten keine falschen oder unbelegten Vorhersagen, falschen Enthaltungen oder Formatfehler auf.

Die [handgeschriebenen Kontrollen](../../../test_rw10_sorter_protocol.py) bestätigen die getrennte Erfassung von Formatfehlern, unzulässigen Aktionen, falschen und unbelegten Vorhersagen, unnötiger Enthaltung und falschem Grund. Beide Tipps bei einem mehrdeutigen Verlauf wurden als unbelegt markiert. Die gleichbedeutende Formulierung `Bei N kam die Kugel links heraus.` wurde als Eingabefehler erkannt. Das ist die erwartete Grenze der festgelegten Parser-Grammatik.

## Schlussfolgerung und Übergabe

Nach fest vorgelegtem `N` kostete die starre Folgeprobe bei gleicher Schlussentscheidung vier belegte Lösungen in acht vollständigen Welten. Die vorgelegte relevante Beobachtung beseitigte den Unterschied. Der Kontrollversuch zeigt damit, dass die Auswertung einen absichtlich eingeführten Fehler bei der Probenwahl von Fehlern bei der Schlussentscheidung trennen kann. Die Parser-Regel deckt zwei kontrollierte Formen für Beobachtungen ab und nutzt die bereits kodierte Sortierbahnlogik. Erkenntnisse über das Verstehen eines frei formulierten Handbuchs, die Wahl der ersten Probe und die Generalisierung eines Modells stehen aus.

Ein geeigneter lokaler eingefrorener Checkpoint bleibt Voraussetzung für den Modellarm. Unabhängig davon kann der nächste Lauf den Ausfall von `N` systematisch prüfen. Die Handtabelle soll vorab für alle acht Welten bestimmen, wann `L` und `R` den Zielausgang trotz unbekannter Normalregel gemeinsam festlegen. Danach lässt sich innerhalb des Zwei-Aktionen-Budgets vergleichen, wie sich ein vorab bekannter Ausfall gegenüber einem erst beim Aufruf entdeckten Ausfall auswirkt.
