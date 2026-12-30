# RW-9 · Abschlussbericht zur TypeScript-Reparatur

30. Dezember 2026 · `Test-GPT-RW-9.ipynb`

RW-9 hat gezeigt, dass ein kleines GPT-Modell in eng definierten TypeScript-Aufgaben passende Änderungen auswählen kann. Beim Bereichsfilter erreichte das Modell dieselben Ergebnisse wie eine einfache Vergleichsregel. Bei der Gruppierung gelangen nach dem Training mit kontrastierenden Anweisungen auf zwei Testsuiten mehr Reparaturen. Das Modell schlug dabei auch häufiger Änderungen an bereits korrekten Funktionen vor. Der Versuch endet als Forschungsprototyp für die Auswahl und Prüfung vorgegebener Codeänderungen.

## Was RW-9 bearbeitet

Das Notebook erzeugt synthetische Fehlerfälle für Bereichsfilter und prüft sie mit dem TypeScript-Compiler und Node.js. Die späteren Versuche trainieren das Modell auf Reparaturentscheidungen. Die Pipeline setzt diese Entscheidungen als vorgegebene Änderungen um und speichert erfolgreiche Kandidaten in einer separaten Datei. Bei der Gruppierung stehen vier Aktionen zur Wahl. Das Modell kann die Sortierung, die Duplikatbehandlung oder die leere Rückgabe ändern oder den Code beibehalten. Die Pipeline erkennt dafür sechs definierte Quellcodeformen und ändert pro Aufruf höchstens einen dieser drei Aspekte.

## Bereichsfilter und lange Eingaben

- **Inklusive Grenzen.** Der Checkpoint reparierte 24 von 24 Fällen mit zurückgehaltenen Intervallen und 4 von 4 separat formulierten Fehlerfällen. Alle 14 korrekten Kontrollen blieben unverändert. Die Vergleichsregel bestand dieselben 42 Fälle.
- **Transfer.** Bei der unterstützten Quellcodeform gelangen alle sieben Reparaturen und die korrekte Kontrolle blieb unverändert. Vier andere Quellcodeformen und ein Fall mit zwei falschen Grenzen führten zum Abbruch. Zwei Fälle mit einem abweichenden Vertrag erzeugten Ausgaben, die an der unabhängigen Prüfung scheiterten.
- **Anweisungen mit langem Kontext.** Die Erweiterung auf 8.192 Eingabetokens bestand 8 von 8 kurzen und 8 von 8 Fällen mit exakt 8.192 Tokens. Die Fälle prüften die vier möglichen Kombinationen inklusiver und exklusiver Grenzen in Deutsch und Englisch innerhalb derselben Funktionsform.

## Gruppierung und Transfer

Im ersten Gruppierungsbenchmark reparierte das Modell 8 von 12 Fehlerfällen und beließ 3 von 4 korrekten Kontrollen unverändert. Die Schlüsselwortregel erreichte 12 von 12 Reparaturen und 4 von 4 unveränderten Kontrollen.

Der zeitbudgetierte Lauf vom 30. Dezember trainierte auf 8.000 Beispielen aus drei Quellcodeformen. Ausgewählt wurde Epoche 3 mit 286 von 512 richtigen Validierungsentscheidungen. Der Lauf endete nach 18 Epochen auf einem Validierungsplateau. Die Fortsetzung trainierte mit Gruppen von Beispielen, bei denen Quellcode und Testeingabe gleich blieben und die Anweisung variierte. Auf ihrem eigenen Validierungssatz stieg die Zahl richtiger Entscheidungen vom Basischeckpoint mit 169 von 512 auf 216 von 512 in der ausgewählten Epoche 8.

### Transfersuite mit der zurückgehaltenen `scan`-Implementierung

| Methode | Verifizierte Reparaturen | Korrekte Kontrollen unverändert |
| --- | ---: | ---: |
| Erster Gruppierungscheckpoint | 5/12 | 1/4 |
| Zeitbudgetierter Checkpoint | 5/12 | 3/4 |
| Fortgesetzter Checkpoint | 8/12 | 1/4 |
| Regel anhand des sichtbaren Tests | 6/12 | 4/4 |
| Schlüsselwortregel | 7/12 | 3/4 |

### Kontrastsuite mit der zurückgehaltenen `for_each`-Implementierung

Innerhalb jeder Gruppe waren Quellcode und sichtbarer Test identisch. Nur die Anweisung änderte sich. Bei allen zwölf fehlerhaften Eingaben bestand der sichtbare Test schon vor der Reparatur.

| Methode | Verifizierte Reparaturen | Korrekte Kontrollen unverändert | Vollständig gelöste Gruppen |
| --- | ---: | ---: | ---: |
| Zeitbudgetierter Checkpoint | 3/12 | 4/4 | 0/4 |
| Fortgesetzter Checkpoint | 5/12 | 2/4 | 1/4 |
| Regel anhand des sichtbaren Tests | 0/12 | 4/4 | 0/4 |
| Schlüsselwortregel | 2/12 | 4/4 | 0/4 |

Die Fortsetzung erhöhte die Zahl erfolgreicher Reparaturen auf beiden Suiten. Zugleich änderte sie häufiger korrekten Code. Insgesamt bestand sie auf der Transfersuite 9 von 16 Fällen, gegenüber 8 von 16 beim Basischeckpoint und 10 von 16 bei jeder der beiden Regeln. Die kleinen Suiten zeigen Unterschiede für diese Aufgaben und Quellcodeformen.

## Praxisprobe mit zwei identischen `team/read`-Zeilen

Die deutsche Anweisung verlangte alphabetisch sortierte Gruppen, eindeutige Werte pro Gruppe und bei leerer Eingabe `[{ key: "unassigned", values: [] }]`. Die Eingabefunktion sortierte bereits korrekt und gab die Platzhaltergruppe zurück. Beide Checkpoints vom 30. Dezember wählten trotzdem die Aktion `empty`.

```diff
-if (rows.length === 0) return [{ key: "unassigned", values: [] }];
+if (rows.length === 0) return [];
```

Der Vorschlag bestand die Typprüfung und nur 1 von 5 Verhaltenstests. Er gab `read` weiterhin doppelt aus und entfernte zusätzlich die korrekte leere Gruppe. Die Pipeline verwarf ihn. Die Gegenprobe mit `if (!group.values.includes(value)) group.values.push(value);` bestand alle fünf Verhaltenstests.

Der Generator enthält inzwischen den deutschen Wortlaut und die Testeingabe für die drei Trainingsimplementierungen (`ffd744d`). `scan` bleibt der Transfersuite vorbehalten. Ein kurzer CPU-Lauf bestätigte, dass die neuen Beispiele im Training verarbeitet werden. Die Wirkung auf die Reparatur der Originalfunktion bleibt offen.

## Datengrundlage

Die Kennzahlen stammen aus den gespeicherten Läufen in `typescript_repair/dataset_batches/`. Für die Bereichsversuche sind dies `rw9-range-model-20261229/evaluation.json`, dessen `transfer_benchmark.json` und `rw9-language-8192-verified/evaluation.json`. Für die Gruppierung sind es die `benchmark*.json`- und `history.json`-Dateien der drei Gruppierungsläufe, `rw9-grouping-20261230-previous-transfer.json`, `rw9-grouping-20261230-continuation-base-contrast.json` und `rw9-grouping-20261230-continuation/transfer-regression.json`. Die lokalen Laufartefakte sind von Git ausgeschlossen. Die Repository-README dokumentiert die Befehle zur Reproduktion.
