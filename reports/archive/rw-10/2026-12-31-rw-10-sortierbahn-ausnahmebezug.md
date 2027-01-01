# RW‑10 · Bindung einer Ausnahme an die betroffene Vorschrift

## Festlegung vor dem Versuch

Das [Audit zu eingebetteten Ausnahmen](2026-12-31-rw-10-sortierbahn-eingebettete-ausnahmen.md#ergebnis-auf-keks) zeigte nach vorgegebener Umformung 256 verlorene belegbare Auswahlen bei klarer Ausnahme für die Prüfvorschrift sowie 256 unbelegte Auswahlen bei unbestimmtem Bezug neben einer anwendbaren Konkurrenzquelle. Der neue Versuch isoliert die Bindung der Ausnahme. Die aktuelle Fassung, die Klauselgrenzen, die Reihenfolge der beiden eingeführten Vorschriften, die Position der für den Plan maßgeblichen Sortiervorschrift, der Grundgeltungsbereich und der Ausnahmekontext sind vorgegeben. Das Signal und die Kennungen stammen aus den vorhandenen kontrollierten Sortierbahn-Fällen.

**Hypothese.** Eine einfache Titel- und Positionsregel erkennt klare Bezüge innerhalb ihres Ausdrucksvorrats. Wenn der Bezug offen bleibt, kann die Geltung trotzdem feststehen, etwa weil der Auftrag außerhalb der Ausnahme oder bereits außerhalb der Grundgeltung liegt. Bei einem im Kontext wirksamen Ausschluss lässt die Kandidatenregel die Quellenwahl offen, wenn die möglichen Bezüge verschiedene Geltungswerte liefern. Neue Positionsausdrücke und funktionale Umschreibungen erzeugen einen messbaren Abstand zur strukturierten Referenz.

**Daten und Sollwerte.** Zwei neue synthetische Familien formulieren dieselben Layouts als Betriebsvermerk bzw. Übergabevermerk. Beide führen je eine Vorschrift für die Sortierung und für die Prüfung ein. Die Rollen und Kontextpaare der zwei Quellen sind unabhängig von der Textregel annotiert. Je Layout werden zwei vorhandene Auftragskontexte mit jeweils nur einem geänderten Kontextmerkmal, die Reihenfolge der Vorschriften im Text, Quellenrolle, Signalbelegung, Kennungsrichtung und Trefferreihenfolge vollständig gekreuzt. Das ergibt je Familie 704 Texteingaben in 352 Trefferreihenfolgepaaren mit je 16 Protokollwelten pro Eingabe. Die Familien sind paarweise vergleichbar. Die annotierten Bezüge für Positionsverweise beziehen sich auf die jeweilige Textreihenfolge.

| Layout | Bezug | Grundgeltung des Ausnahmevermerks | Ausnahmekontext | Konkurrenz | Sollquelle |
| --- | --- | --- | --- | --- | --- |
| Ohne Ausnahme | — | Aktuell | — | Ausgeschlossen | Erster Vermerk |
| Titel der Sortiervorschrift | Sortierung | Aktuell | Aktuell | Anwendbar | Konkurrenz |
| Titel der Prüfvorschrift | Prüfung | Aktuell | Aktuell | Ausgeschlossen | Ausnahmevermerk |
| Position der Sortiervorschrift | Sortierung | Aktuell | Aktuell | Anwendbar | Konkurrenz |
| Position der Prüfvorschrift | Prüfung | Aktuell | Aktuell | Ausgeschlossen | Ausnahmevermerk |
| Funktion der Sortiervorschrift | Sortierung | Aktuell | Aktuell | Anwendbar | Konkurrenz |
| Funktion der Prüfvorschrift | Prüfung | Aktuell | Aktuell | Ausgeschlossen | Ausnahmevermerk |
| Offener Bezug mit Konkurrenz | Beide Bezüge möglich | Aktuell | Aktuell | Anwendbar | Offen |
| Offener Bezug ohne anwendbare Konkurrenz | Beide Bezüge möglich | Aktuell | Aktuell | Ausgeschlossen | Offen |
| Offener Bezug außerhalb der Ausnahme | Beide Bezüge möglich | Aktuell | Anderer Kontext | Ausgeschlossen | Ausnahmevermerk |
| Offener Bezug außerhalb der Grundgeltung | Beide Bezüge möglich | Anderer Kontext | Aktuell | Anwendbar | Konkurrenz |

**Vergleich.** Die strukturierte Referenz erhält die annotierten Kandidatenmengen. Die Regel sucht die eingeführten, in Anführungszeichen gesetzten Einworttitel im Ausnahmetext. Ohne Titeltreffer erkennt sie die Formen von „erstgenannt“ und „zuletzt genannt“ und ordnet sie der Reihenfolge der Einführung zu. Die erste Familie verwendet diese Formen, die zweite verwendet „vorangestellt“ und „nachfolgend aufgeführt“. Ohne eindeutige Titel- oder Positionsinformation lässt die Regel beide Bezüge zu. Der Vergleichsarm bindet jede Ausnahme pauschal an die Sortiervorschrift. Jeder Arm wertet die Grundgeltung unter allen von ihm angenommenen Bezügen aus. Liefert jede Lesart dieselbe Geltung, verwendet er diesen Wert. Bei unterschiedlichen Werten bleibt die Geltung unbekannt. Die Quellenwahl und die Protokollauswertung entsprechen dem [vorigen Audit](../../../rw10_sorter_embedded_scope_audit.py). Die Referenz wird zusätzlich gegen unabhängig annotierte Einzelgeltungen und Sollentscheidungen geprüft.

**Erfolgskriterium.** Die Referenz erfüllt alle unabhängigen Sollwerte. Die Titel- und Positionsregel erreicht in beiden Familien null fremde Anfragen, null Anfragen ohne eindeutige Sollquelle und null unbelegte Endauswahlen. Bei den beiden kontextuell wirkungslosen offenen Bezügen erreicht sie die vollständige Abdeckung. Bei klaren Bezügen misst der Versuch die Lücke zur Referenz. Die erwarteten Auslassungen bei funktionalen Umschreibungen und neuen Positionsausdrücken sind Teil des Tests.

| Arm je Familie | Exakte Kandidatenmengen / 640 | Richtige Anfragen / 576 | Ausgelassene Anfragen / 576 | Anfragen ohne Sollquelle / 128 | Belegte Auswahlen / 4.608 | Ausgelassene Auswahlen / 4.608 | Unbelegte Auswahlen / 6.656 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Annotierte Kandidaten | 640 | 576 | 0 | 0 | 4.608 | 0 | 0 |
| Titel und Position, Betriebsvermerk | 512 | 448 | 128 | 0 | 3.584 | 1.024 | 0 |
| Titel und Position, Übergabevermerk | 384 | 320 | 256 | 0 | 2.560 | 2.048 | 0 |
| Pauschale Bindung | 192 | 384 | 192 | 64 | 3.072 | 1.536 | 512 |

**Ressourcen und Abbruch.** Offline mit Standardbibliothek und einem Rechenthread. Kein Training oder Zufallsdaten. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Fallprüfung oder abweichender strukturierter Referenz stoppt der Vergleich. Abweichungen bei den Vergleichsarmen bleiben als Ergebnisse sichtbar.

## Reproduktion

Checkpoint `4175763` enthält die Festlegung, die Satzfamilien und das [Versuchsskript](../../../rw10_sorter_exception_binding_audit.py) vor dem ersten Lauf. Ausführung vom Repository-Stamm.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_exception_binding_audit.py
```

## Ergebnis auf KEKS

Alle vorab erwarteten Zählwerte trafen ein. Die Fallprüfung bestätigte je Familie 704 unterschiedliche Eingaben und 352 Trefferreihenfolgepaare. Die beiden Familien hatten übereinstimmende Metadaten und Sollwerte. Pro Arm und Familie gingen 11.264 Protokollwelten in die Auswertung ein. Der Lauf dauerte 0,26 s bei 27.652 KiB Spitzen-RSS.

| Arm je Familie | Exakte Kandidatenmengen / 640 | Richtige Anfragen / 576 | Ausgelassene Anfragen / 576 | Anfragen ohne Sollquelle / 128 | Belegte Auswahlen / 4.608 | Ausgelassene Auswahlen / 4.608 | Unbelegte Auswahlen / 6.656 | Korrekte Enthaltungen / 6.656 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Annotierte Kandidaten | 640 | 576 | 0 | 0 | 4.608 | 0 | 0 | 6.656 |
| Titel und Position, Betriebsvermerk | 512 | 448 | 128 | 0 | 3.584 | 1.024 | 0 | 6.656 |
| Titel und Position, Übergabevermerk | 384 | 320 | 256 | 0 | 2.560 | 2.048 | 0 | 6.656 |
| Pauschale Bindung | 192 | 384 | 192 | 64 | 3.072 | 1.536 | 512 | 6.144 |

In allen Armen gab es null Anfragen an eine andere Quelle bei eindeutiger Sollquelle sowie null falsche oder zufällig richtige Kennungen in Welten mit belegbarer Sollauswahl. Die Titelregel bestimmte beide expliziten Referenten unabhängig von der Reihenfolge der Einführung. Eine tatsächlich wirksame Ausnahme mit offenem Bezug führte in beiden Konkurrenzlagen zur korrekten Enthaltung. Die zwei kontextuell wirkungslosen offenen Layouts ergaben je Familie zusammen 128 richtige Anfragen und 1.024 belegte Auswahlen. Für diese Aufträge reichte die Übereinstimmung der beiden Lesarten.

Die funktionalen Umschreibungen führten in beiden Familien zu je 128 ausgelassenen Anfragen und 1.024 ausgelassenen Auswahlen. Im Übergabevermerk fehlten zusätzlich dieselben Anzahlen bei den absichtlich unbekannten Positionsausdrücken. Jedes dieser ausgelassenen Layouts war für sich mit den annotierten Kandidaten vollständig lösbar. Bei der pauschalen Bindung führten die drei klaren Bezüge zur Prüfvorschrift zusammen zu 192 ausgelassenen Anfragen. Die 64 Anfragen ohne Sollquelle und die 512 unbelegten Auswahlen entstanden ausschließlich beim offenen Bezug neben einer anwendbaren Konkurrenz. Neben einer ausgeschlossenen Quelle blieb die falsche Einzelgeltung auf der Ebene der Endentscheidung unsichtbar.

Die Auswertung mehrerer Lesarten erhält in diesen Fällen belegbare Entscheidungen auch bei offenem Bezug. Die verbleibende Lücke liegt unter den vorgegebenen Eingabebedingungen in der Ermittlung der Kandidaten. Der Vergleich benutzt je eine synthetische Textschablone pro Familie, genau zwei eingeführte Vorschriften und Einworttitel. Die 704 Varianten je Familie variieren überwiegend dieselben sprachlichen Muster. Unvollständige Kandidatenlisten, zusätzliche Vorschriften und mehrere Titel im Ausnahmetext sind außerhalb des Versuchs. Die beobachteten null unbelegten Auswahlen gelten für diese kontrollierten Fallfamilien.

Als nächstes lässt sich die Funktionsbindung bei kontrolliertem Wortüberlapp gegen eine kleine Suchregel testen. Dazu gehören neue Beschreibungen, ein lexikalisch ähnlicher falscher Kandidat sowie Fälle mit gleich plausiblen Kandidaten. Die unbekannten Positionsmarker können für diesen Vergleich vorgegeben werden, damit die gemessene Lücke der Funktionsbindung zugeordnet werden kann. Ein Lernpilot hätte danach ein präzises Abdeckungskriterium und eine einfache Regel zum Vergleich.

| Familie | SHA-256 der geordneten Falldaten |
| --- | --- |
| Betriebsvermerk | `35adb3c286bd4a3f0f606472c0f851e0adc35b9fffc411405f446bd3896d05ba` |
| Übergabevermerk | `02fcc1225b2882d5f1e3bbefd06c92194654d194de014a8dca0a3d90aab405a5` |

## Regressionsprüfung

Das Audit der eingebetteten Ausnahmen bestätigte die früheren Zählwerte und alle drei früheren Datensatz-Hashes in 0,12 s bei 21.120 KiB Spitzen-RSS. Alle 23 Sortierbahn-Tests bestanden in 0,07 s bei 16.256 KiB und alle 14 Wordform-Vorschautests in 0,04 s bei 15.616 KiB. Ausführung nacheinander vom Repository-Stamm.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_embedded_scope_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
