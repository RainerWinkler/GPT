# RW‑9 · Wie weit reichen die TypeScript-Reparaturen?

29. Dezember 2026 · Nachprüfung des gespeicherten CPU-Modells

Der vorhandene Checkpoint behob **alle sieben neuen Grenzwertfehler in der bekannten Funktionsform** und ließ die korrekte Kontrollfunktion unverändert. In fünf weiteren Fällen gab die Pipeline keine Datei aus. Zwei Eingaben mit einem abweichenden Sollverhalten führten zu einer Ausgabe, die an den unabhängigen Tests scheiterte. Das Modell wurde für diese Prüfung unverändert aus Epoche 4 geladen.

## Die sieben überprüften Reparaturen

Die Grafiken zeigen den tatsächlich ausgegebenen Code und die gemessenen Testergebnisse. Erfolgreich waren auch mehrzeiliger Code, ein Bereich mit nur einem erlaubten Wert und Werte nahe der Grenze sicher darstellbarer JavaScript-Ganzzahlen. Reihenfolge und Duplikate blieben in den geprüften Ausgaben erhalten.

![Vier geprüfte Reparaturen mit Code und Testausgabe vor und nach der Änderung](images/repairs-1.png)

![Drei geprüfte Reparaturen mit benachbarten oder identischen Grenzwerten](images/repairs-2.png)

## Wo die Reparatur aufhört

![Vier Gruppen mit sieben geprüften Reparaturen, einer korrekten unveränderten Ausgabe, fünf Enthaltungen und zwei Ausgaben, die das Soll verfehlen](images/transfer-results.png)

| Gruppe | Fälle | Beobachtung |
| --- | ---: | --- |
| Bekannte Funktionsform | 8 | Sieben Fehler behoben, eine korrekte Datei unverändert. |
| Zwei Fehler in derselben Funktion | 1 | Das Modell korrigierte die obere Grenze. Der Test erkannte die weiterhin fehlende untere Grenze. Es wurde keine Datei veröffentlicht. |
| Andere Codeform | 4 | Umgestellte Bedingungen, vertauschte Operanden, ein anderer Callback-Parameter und ein Callback mit Block wurden vor der Modellentscheidung abgewiesen. |
| Abweichendes Sollverhalten | 2 | Beide Ausgaben bestanden die internen Prüfungen und scheiterten an den unabhängigen Solltests. |

Die letzten beiden Fälle zeigen die fachliche Grenze des aktuellen Befehls. Ein Startwert `735` blieb erhalten, obwohl die unabhängige Spezifikation `734` verlangte. In einem zweiten Fall machte der Befehl eine absichtlich ausgeschlossene Untergrenze inklusive und verschlechterte damit eine für ihre Spezifikation bereits korrekte Funktion. Der Befehl liest seine Zahlen aus dem Quellcode und geht von zwei inklusiven Grenzen aus. Eine andere fachliche Anforderung müsste als zusätzliche Eingabe in die Prüfung eingehen.

## Training und frühere Ergebnisse

![Trainingsloss auf logarithmischer Skala und Validierungsgenauigkeit über 20 Epochen mit Markierung bei Epoche 4](images/training.png)

| Merkmal | Wert |
| --- | --- |
| Modell | 101.700 Parameter, zwei Transformer-Schichten, Kontext von 96 Modell-Tokens |
| Datensätze | 192 Trainingsfälle, 36 Validierungsfälle und 36 generierte Testfälle mit getrennten Zahlenbereichen |
| Training | PyTorch 2.16.0+cpu, ein Rechenthread, Seed 42, AdamW, Batchgröße 16, 20 Epochen |
| Trainingsloss | 3,8253 in Epoche 1, 0,7705 beim gespeicherten Checkpoint in Epoche 4 und 0,0029 in Epoche 20 |
| Auswahl des Checkpoints | In Epoche 4 zum ersten Mal 36 von 36 Validierungsaktionen korrekt |
| Frühere Evaluation | 28 von 28 Fehlern repariert, 14 korrekte Fälle unverändert. Die einfache Vergleichsregel bestand dieselben 42 Fälle. |

## Prüfablauf und Reproduzierbarkeit

Für die Nachprüfung wurden 15 neue Fälle von Hand formuliert. Ihre normalisierten Eingaben waren in keinem früheren Trainings-, Validierungs- oder Testfall enthalten. Der neue Benchmark ruft denselben Reparaturpfad wie der normale Befehl auf. TypeScript 5.9.3 kompiliert die Ausgangsdateien und die veröffentlichten Kandidaten. Node.js 24.24.0 prüft sie gegen die unabhängig hinterlegten Eingaben und Soll-Ausgaben. So ist erkennbar, wann der interne Prüfmechanismus ein anderes Verhalten akzeptiert als die eigentliche Anforderung verlangt.

Der Nachprüflauf dauerte auf KEKS rund 14,6 Sekunden. Ein zweiter Lauf erzeugte ein bytegleiches Ergebnis. Alle sieben Unit-Tests waren erfolgreich. Prüfcode und Fallkatalog stehen im lokalen Commit `019772e`.

```bash
.venv/bin/python -m typescript_repair.transfer_benchmark \
  --run typescript_repair/dataset_batches/rw9-range-model-20261229 \
  --output typescript_repair/dataset_batches/rw9-range-model-20261229/transfer_repeat.json
```

**Aussagegrenze.** Die Ergebnisse gelten für die geprüfte Familie von Bereichsfiltern und diese 15 Fälle. Die Prüfung deckt keine anderen TypeScript-Aufgabenfamilien oder Projektstrukturen ab.
