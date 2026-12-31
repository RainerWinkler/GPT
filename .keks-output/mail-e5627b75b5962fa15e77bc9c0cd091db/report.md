# RW‑9 · Was bei 8.192 und 8.193 Tokens passiert

29. Dezember 2026 · Nachprüfung des gespeicherten Langkontextmodells

**Ja, die Ablehnung bei 8.193 Tokens ist für diesen Reparaturbefehl beabsichtigt.** 8.192 ist die größte Eingabe, die der Checkpoint verarbeiten kann. Bei 8.193 Tokens meldet der Befehl eine kontrollierte Enthaltung auf der Standardausgabe, beendet sich mit Exitcode `2` und schreibt keine reparierte TypeScript-Datei. Der ursprüngliche Quelltext blieb unverändert.

## Was zum Kontext zählt

Die Grenze gilt für die gesamte Eingabe an das Modell. Dazu gehören die optionalen Hintergrundnotizen, die Darstellung des TypeScript-Codes, die natürlichsprachliche Anweisung und die internen Trenn- und Steuertokens. Der Tokenizer zählt Tokens nach der Kodierung. Zeichen und Wörter haben daher keine feste Entsprechung in Tokens.

Bei dieser Variante liest das Modell aus zwei Positionen der Eingabe ab, ob die untere und die obere Grenze jeweils eingeschlossen werden sollen. Die Ausgabe sind zwei Entscheidungen über die Grenzwerte. Es muss dafür keine anschließende Textfortsetzung in das Kontextfenster schreiben.

Der Controller zählt die Tokens, bevor er die Vorhersage aufruft. Er kürzt die Eingabe nicht automatisch. Das ist bei einer Codeänderung wichtig, weil beim Abschneiden etwa die Anweisung für die Obergrenze oder ein Teil des Quelltexts verloren gehen könnte. Ein Controller könnte später bewusst relevante Auszüge aus größeren Dateien auswählen und neu zählen. Für diesen Befehl gilt die Grenze für das Material, das ihm tatsächlich übergeben wird.

## Messung direkt an der Grenze

Für die Nachprüfung habe ich denselben Checkpoint, dieselbe TypeScript-Datei, dieselbe deutsche Anweisung und dieselbe Sollvorgabe verwendet. Geändert wurde nur die Länge der Hintergrunddatei. Ohne Hintergrund ergaben Quelltext, Anweisung und Steuertokens zusammen 116 Tokens. Für den Lauf mit voller Länge kamen 8.076 Hintergrundtokens hinzu.

| Hintergrund | Gesamteingabe | Exitcode | Beobachtung |
| ---: | ---: | ---: | --- |
| 8.075 Tokens | 8.191 Tokens | `0` | Vier Verhaltenstests bestanden, reparierte Datei geschrieben. |
| 8.076 Tokens | 8.192 Tokens | `0` | Vier Verhaltenstests bestanden, dieselbe reparierte Datei bytegenau geschrieben. |
| 8.077 Tokens | 8.193 Tokens | `2` | Kontrollierte Enthaltung vor der Vorhersage, ohne reparierte Datei. |

Die tatsächliche Statusmeldung im letzten Fall war:

```json
{
  "status": "abstained",
  "reason": "Input uses 8193 tokens. The limit is 8192."
}
```

„Ohne Dateiausgabe“ meint hier die TypeScript-Datei. Die JSON-Statusmeldung wurde regulär im Terminal ausgegeben. Ein aufrufendes Programm kann den Exitcode und den Status auswerten.

## Textbeispiel auf Deutsch

> Beim Filtern die Untergrenze einschließen. Die Obergrenze bitte ausschließen.

Ausgangsdatei

```typescript
export function selectInRange(values: number[]): number[] {
    return values.filter(value => value > 20 && value <= 26);
}
```

Das Modell entschied sich für `left-closed`, also den Bereich `[20, 26)`. Der Controller änderte die beiden Vergleichsoperatoren.

```typescript
export function selectInRange(values: number[]): number[] {
    return values.filter(value => value >= 20 && value < 26);
}
```

Im zusätzlichen Test mit `[19, 20, 21, 25, 26, 27, 20]` ergab der ursprüngliche Code `[21, 25, 26]`. Der reparierte Code lieferte wie gefordert `[20, 21, 25, 20]`. Damit sind in diesem Fall auch die Eingabereihenfolge und die beiden Vorkommen von `20` erhalten.

## Textbeispiel auf Englisch

> For the lower limit please exclude the endpoint. For the upper limit please exclude it.

Für dieselbe Ausgangsdatei sagte das Modell `open` voraus, also den Bereich `(20, 26)`. Der Lauf umfasste 154 Tokens und bestand alle vier Verhaltenstests. Der Controller ließ die Untergrenze bereits passend und änderte die Obergrenze zu `< 26`.

```typescript
return values.filter(value => value > 20 && value < 26);
```

Ich habe auch einen Widerspruch geprüft. Zur deutschen Anweisung oben wurde absichtlich `--expect closed` übergeben, was beide Grenzen einschließt. Das Modell sagte weiterhin `left-closed` voraus. Der Controller meldete den Widerspruch mit Exitcode `2` und erzeugte keine Datei. `--expect` geht ausschließlich in die unabhängige Prüfung ein. Das Modell bekommt Quelltext, Hintergrund und Anweisung als Eingabe.

## Was das Modell und die Werkzeuge jeweils tun

Der trainierte Teil wählt das gewünschte Verhalten für die beiden Grenzen. Ein Python-Controller wendet diese Entscheidung als gezielte Änderung an den Vergleichsoperatoren an. Die Zahlenwerte im Code bleiben erhalten. Anschließend prüft der TypeScript-Compiler die entstandene Funktion und Node.js prüft deren Verhalten. Erst bei Erfolg veröffentlicht der Controller die neue Datei.

Der Checkpoint hat 492.442 Parameter und wurde aus dem kleineren RW‑9-Modell weitertrainiert. Das CPU-Experiment lief über 36 kurze Epochen und drei Runden mit je acht Eingaben von 8.192 Tokens. In der gespeicherten Evaluation bestanden acht kurze Fälle und acht Fälle mit exakt 8.192 Tokens. Beide Gruppen enthalten deutsche und englische Beispiele für die vier möglichen Kombinationen aus inklusiven und exklusiven Grenzen.

**Aussagegrenze.** Geprüft wurde die bekannte Funktion `selectInRange` mit Anweisungen zu ihren beiden Grenzen. Im Langkontexttest stand die Anweisung hinter den Hintergrundnotizen. Das Ergebnis belegt die Verarbeitung der vollen Eingabelänge für diese Reparaturaufgabe. Es sagt wenig darüber aus, ob das Modell für andere TypeScript-Aufgaben relevante Informationen über das ganze Fenster hinweg zuverlässig findet und kombiniert.

## Wiederholen

Die Nachprüfung nutzte den lokalen Checkpoint `typescript_repair/dataset_batches/rw9-language-8192-verified` und den Reparaturbefehl aus Commit `40fb9ba`. Mit der obigen Ausgangsdatei als `input.ts` lässt sich das deutsche Beispiel auch ohne Hintergrunddatei ausführen.

```bash
.venv/bin/python -m typescript_repair.language_pipeline repair \
  --run typescript_repair/dataset_batches/rw9-language-8192-verified \
  --source input.ts --output repaired.ts \
  --instruction 'Beim Filtern die Untergrenze einschließen. Die Obergrenze bitte ausschließen.' \
  --expect left-closed
```

Mit `--context hintergrund.txt` kann dieselbe Prüfung um eine UTF‑8-Hintergrunddatei ergänzt werden. Der Befehl meldet die tatsächlich kodierte Eingabelänge bei Erfolg und die Überschreitung bei zu langer Eingabe.
