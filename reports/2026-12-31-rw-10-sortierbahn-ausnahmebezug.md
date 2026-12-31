# RW‑10 · Bindung einer Ausnahme an die betroffene Vorschrift

## Festlegung vor dem Versuch

Das [Audit zu eingebetteten Ausnahmen](2026-12-31-rw-10-sortierbahn-eingebettete-ausnahmen.md#ergebnis-auf-keks) zeigte nach vorgegebener Umformung 256 verlorene belegbare Auswahlen bei klarer Ausnahme für die Prüfvorschrift sowie 256 unbelegte Auswahlen bei unbestimmtem Bezug neben einer anwendbaren Konkurrenzquelle. Der neue Versuch isoliert die Bindung der Ausnahme. Die aktuelle Fassung, die Klauselgrenzen, die Reihenfolge der beiden eingeführten Vorschriften, die für den Plan maßgebliche Sorte von Vorschrift, der Grundgeltungsbereich und der Ausnahmekontext sind vorgegeben. Das Signal und die Kennungen stammen aus den vorhandenen kontrollierten Sortierbahn-Fällen.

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

**Vergleich.** Die strukturierte Referenz erhält die annotierten Kandidatenmengen. Die Regel sucht die eingeführten, in Anführungszeichen gesetzten Einworttitel im Ausnahmetext. Ohne Titeltreffer erkennt sie die Formen von „erstgenannt“ und „zuletzt genannt“ und ordnet sie der Reihenfolge der Einführung zu. Die erste Familie verwendet diese Formen, die zweite verwendet „vorangestellt“ und „nachfolgend aufgeführt“. Ohne eindeutige Titel- oder Positionsinformation lässt die Regel beide Bezüge zu. Der Vergleichsarm bindet jede Ausnahme pauschal an die Sortiervorschrift. Jeder Arm wertet die Grundgeltung unter allen von ihm angenommenen Bezügen aus. Liefert jede Lesart dieselbe Geltung, verwendet er diesen Wert. Bei unterschiedlichen Werten bleibt die Geltung unbekannt. Die Quellenwahl und die Protokollauswertung entsprechen dem [vorigen Audit](../rw10_sorter_embedded_scope_audit.py). Die Referenz wird zusätzlich gegen unabhängig annotierte Einzelgeltungen und Sollentscheidungen geprüft.

**Erfolgskriterium.** Die Referenz erfüllt alle unabhängigen Sollwerte. Die Titel- und Positionsregel erreicht in beiden Familien null fremde Anfragen, null Anfragen ohne eindeutige Sollquelle und null unbelegte Endauswahlen. Bei den beiden kontextuell wirkungslosen offenen Bezügen erreicht sie die vollständige Abdeckung. Bei klaren Bezügen misst der Versuch die Lücke zur Referenz. Die erwarteten Auslassungen bei funktionalen Umschreibungen und neuen Positionsausdrücken sind Teil des Tests.

| Arm je Familie | Exakte Kandidatenmengen / 640 | Richtige Anfragen / 576 | Ausgelassene Anfragen / 576 | Anfragen ohne Sollquelle / 128 | Belegte Auswahlen / 4.608 | Ausgelassene Auswahlen / 4.608 | Unbelegte Auswahlen / 6.656 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Annotierte Kandidaten | 640 | 576 | 0 | 0 | 4.608 | 0 | 0 |
| Titel und Position, Betriebsvermerk | 512 | 448 | 128 | 0 | 3.584 | 1.024 | 0 |
| Titel und Position, Übergabevermerk | 384 | 320 | 256 | 0 | 2.560 | 2.048 | 0 |
| Pauschale Bindung | 192 | 384 | 192 | 64 | 3.072 | 1.536 | 512 |

**Ressourcen und Abbruch.** Offline mit Standardbibliothek und einem Rechenthread. Kein Training oder Zufallsdaten. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Fallprüfung oder abweichender strukturierter Referenz stoppt der Vergleich. Abweichungen bei den Vergleichsarmen bleiben als Ergebnisse sichtbar.

## Reproduktion

Ausführung vom Repository-Stamm mit dem [Versuchsskript](../rw10_sorter_exception_binding_audit.py).

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_exception_binding_audit.py
```
