# RW‑9 · Entwurf für geprüfte TypeScript-Trainingsdaten

28. Dezember 2026 · PyTorch GPT

RW‑9 erzeugte aus vier Zahlenbereichen **acht geprüfte Reparaturbeispiele**. Der Prototyp verbindet generierte TypeScript-Dateien mit echter Typprüfung, ausführbaren Verhaltenstests und einem reproduzierbaren JSONL-Export. Das Notebook heißt `Test-GPT-RW-9.ipynb`.

## Ablauf

Für jeden Zahlenbereich erzeugt die Pipeline eine korrekte Filterfunktion und zwei fehlerhafte Fassungen. Die eine schließt die untere Grenze aus, die andere die obere. Alle drei Fassungen müssen sich kompilieren lassen. Die Referenz muss jede Verhaltensprüfung bestehen. Für die fehlerhaften Fassungen muss jeweils genau der Test an der ausgelassenen Grenze fehlschlagen. Erst danach schreibt der Generator die Trainingsdatei.

![Ablauf von vier Zahlenbereichen über zwölf Programme und 48 Verhaltenstests zu acht Trainingsbeispielen](images/pipeline.png)

Eine Trainingszeile enthält als Eingabe die Aufgabenbeschreibung, den fehlerhaften Quelltext und die beobachtete Testmeldung. Die vollständige korrigierte TypeScript-Datei dient als Ziel. Seed, Fehlertyp und Aufgabengruppe stehen in den Metadaten. Das Manifest enthält Werkzeugversionen, Prüfzähler und die SHA‑256-Prüfsumme der Trainingsdatei.

## Ergebnis des Probelaufs

| Messgröße | Ergebnis |
| --- | ---: |
| Zahlenbereiche, Seed 42 | 4 |
| Erfolgreich typgeprüfte Programme | 12 |
| Bestandene Verhaltenstests | 40 |
| Beabsichtigte Fehlermeldungen | 8 |
| Exportierte Trainingszeilen | 8 |
| Dauer und gemeldeter Spitzenbedarf des CLI-Laufs | 1,37 s und rund 263 MiB RAM |

![Gemessene Testmatrix mit Fehlschlägen ausschließlich an den gezielt ausgelassenen Grenzen](images/testmatrix.png)

Im ersten Beispiel soll der Bereich von 20 bis 26 beide Grenzen einschließen. Für die Eingabe `[19, 20, 21]` liefert `value > 20` nur `[21]`. Die geprüfte Reparatur `value >= 20` liefert `[20, 21]`.

Der Notebook-Lauf und der erneute CLI-Lauf mit Seed 42 erzeugten dieselben Daten. Seed 43 erzeugte andere Daten. Ein absichtlich wirkungsloser Fehler wurde abgewiesen, und ein erneuter Aufruf auf ein vorhandenes Ausgabeziel ließ dessen Daten unverändert. Die vier vorhandenen GPT-Modelltests bestanden ebenfalls.

## Wiederholen und einordnen

Getestet mit Node.js 24.24.0 und TypeScript 5.9.3. Nach einem DNS-Fehler im eingeschränkten Lauf ließ sich der Compiler über den freigegebenen Zugriff auf das öffentliche npm-Register installieren. Der Prüflauf selbst läuft lokal auf der CPU.

```bash
npm ci --prefix typescript_repair --ignore-scripts
.venv/bin/python -m typescript_repair.generate_dataset \
  --output typescript_repair/dataset_batches/rw9-demo --seed 42 --variants 4
```

Der Plan wurde in `504f630` festgehalten. Der Prototyp samt Notebook steht in `5c53c66`.

**Aussagegrenze.** Die acht Beispiele stammen aus einer einzigen Aufgabenfamilie mit zwei Fehlertypen. Der Versuch misst die Datenpipeline. Modelltraining und ein unabhängiger Benchmark stehen noch aus. Der nächste Schritt ist ein von Hand erstellter Satz anders aufgebauter TypeScript-Reparaturen mit verdeckten Tests. Er soll später zeigen, ob das Modell gelernte Reparaturstrategien auf neue Aufgaben überträgt.
