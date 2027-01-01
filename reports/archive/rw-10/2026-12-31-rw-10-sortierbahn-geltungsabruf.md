# RW‑10 · Gezielter Geltungsabruf vor der Protokollanfrage

## Festlegung vor dem Versuch

Im [Freitextaudit](2026-12-31-rw-10-sortierbahn-geltungsfreitext.md#ergebnis-auf-keks) verpasste die strikte Regel bei einem neuen Ausnahmesatz 64 richtige Protokollanfragen und 512 belegbare Endauswahlen. Die Fälle hier bleiben dieselben. Die Intervention liegt ausschließlich im lokalen Geltungsabruf.

**Hypothese.** Eine strikte Textregel kann mehr belegte Entscheidungen treffen, wenn sie bei entscheidungsrelevanter Unsicherheit die Einzelgeltung zu einer Quelle und zum aktuellen Kontext abfragt. Eine fehlende oder unpassende Antwort lässt die Entscheidung auf dem Stand der strikten Regel.

**Vergleich.** Die strukturierte Referenz erhält die annotierte Einzelgeltung. Die strikte Textregel übernimmt ausschließlich die Ausgabe des unveränderten Extraktors. Die adaptive Regel verwendet denselben Extraktor. Wenn genau eine Einzelgeltung offen ist, fordert sie diese mit Quellkennung, Bereich und Betriebsart an. Bei zwei gegebenen gleichrangigen Quellen kann in dieser Lage die Antwort immer den Status „genau eine Quelle anwendbar“ ändern. Die Regel übernimmt eine definitive Antwort nur bei Übereinstimmung des vollständigen Schlüssels. Dann verwenden alle Arme dieselbe Quellenwahl und gegebenenfalls einen signalgebundenen Protokollabruf. Erzeugung und Auswertung der Protokollwelten folgen dem Freitextaudit.

**Daten und Sollwerte.** Alle 224 Eingaben zur neuen Ausnahmeformulierung und ihre jeweils 16 Signalprotokollwelten bleiben gepaart erhalten. Für jede Eingabe gibt es vier separat bewertete Antwortbedingungen. Eine passende Antwort liefert die annotierte Einzelgeltung einschließlich `unknown`. Die zweite Bedingung antwortet ohne Datensatz. Die dritte liefert die annotierte Einzelgeltung der konkurrierenden Quelle im aktuellen Kontext. Die vierte liefert einen Datensatz zur angefragten Quelle im Gegenkontext. Die Ausnahmevermerke sind dort durch die Beschränkung ausgeschlossen. Beim Layout ohne Geltungsangabe ist auch im Gegenkontext keine Geltung bekannt. Im Layout mit vollständig bekannten Textgeltungen erfolgt kein Abruf. Die Antworten sind synthetisch und pro Eingabe aus deren Fallannotation vorgegeben. Die adaptive Regel erhält nur den Text, den Kontext, die Treffer mit Kennungs- und Signalbindung sowie den Antwortkanal zum lokalen Speicher. Sie erhält keine Sollentscheidung.

**Erfolgskriterien.** Die Referenz erreicht je Bedingung 96 richtige Protokollanfragen, 128 korrekte Enthaltungen vor der Anfrage, 768 belegte Endauswahlen und 2.816 korrekte Endenthaltungen. Die strikte Regel reproduziert 32 richtige Anfragen, 256 belegte Auswahlen und 2.816 korrekte Endenthaltungen. In der passenden Bedingung soll die adaptive Regel in beiden eindeutigen Ausnahme-Layouts alle 64 verlorenen Anfragen und damit 512 Endauswahlen zurückgewinnen. Die zusätzlichen Anfragen in den Kontrolllayouts des Geltungsabrufs sollen keine zusätzliche Protokollanfrage auslösen. Die drei gestörten Antwortbedingungen sollen bei der adaptiven Regel dieselben Auswahlen und Enthaltungen wie die strikte Regel liefern. In allen Bedingungen sind null unbelegte Endauswahlen und null Protokollanfragen ohne eindeutige Sollquelle gefordert.

**Abrufkosten.** Pro Antwortbedingung werden 192 auf die annotierte offene Einzelgeltung gerichtete Abrufe und null Abrufe bei vollständig erkannter Geltung erwartet. Bei passenden Antworten sollen 128 Abrufe die Geltung klären. Davon ermöglichen 64 eine zusätzliche Protokollanfrage und 64 belegen den Konflikt oder den Ausschluss beider Quellen. Die übrigen 64 lassen eine Einzelgeltung offen. Abrufzahlen zählen Eingaben, Endentscheidungen zählen Protokollwelten. Als unnötig gilt ein Geltungsabruf, wenn er auf eine andere als die annotierte offene Einzelgeltung zielt oder wenn keine Einzelgeltung offen ist. Ein ergebnisloser Abruf wird separat gezählt.

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread, ohne Training. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Fall- oder Referenzprüfung wird vor der Interpretation abgebrochen. Die Regressionstests laufen separat mit demselben Zeitlimit.

## Reproduktion

Checkpoint `9ef6e7a` fixiert Versuchsplan und Erfolgskriterien vor der Implementierung. Das [Versuchsskript](../../../rw10_sorter_source_scope_lookup_audit.py) baut alle Fälle und Antworten lokal auf und überprüft die gepaarten Trefferreihenfolgen und die Metadatenanfragen. Das Skript benötigt keinen Zufallsstartwert. Ausführung vom Repository-Stamm.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_source_scope_lookup_audit.py
```

## Ergebnis auf KEKS

Die Fallprüfung bestätigte 224 Eingaben, 112 Paare mit vertauschter Trefferreihenfolge und 16 Protokollwelten pro Eingabe. Über vier Antwortbedingungen wurden je Arm 14.336 Endentscheidungen geprüft. Der SHA-256 der geordneten Texte und Antwortdatensätze ist `24ee8c49f9e37ef67c15edff96034586738332dd415bba0876d70460e7fe9bfb`. Der Lauf dauerte unter CPython 3.12.3 mit einem Thread 0,14 s bei 20.736 KiB Spitzen-RSS.

| Arm und Antwortbedingung | Richtige Protokollanfragen / 96 | Ausgelassene Protokollanfragen / 96 | Belegte Endauswahlen / 768 | Korrekte Endenthaltungen / 2.816 | Unbelegte Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz, je Bedingung | 96 | 0 | 768 | 2.816 | 0 |
| Strikte Textregel, je Bedingung | 32 | 64 | 256 | 2.816 | 0 |
| Adaptiv, passende Antwort | 96 | 0 | 768 | 2.816 | 0 |
| Adaptiv, kein Datensatz | 32 | 64 | 256 | 2.816 | 0 |
| Adaptiv, fremde Quelle | 32 | 64 | 256 | 2.816 | 0 |
| Adaptiv, fremder Kontext | 32 | 64 | 256 | 2.816 | 0 |

Jeder Arm enthielt sich je Bedingung in allen 128 Eingaben ohne eindeutige Sollquelle vor der Protokollanfrage. Es gab null Protokollanfragen zur falschen Quelle, null falsche Kennungen und null zufällig richtige Kennungen über die falsche Quelle. In beiden eindeutigen Ausnahme-Layouts gewann die adaptive Regel mit passender Antwort je 32 Protokollanfragen und 256 belegte Auswahlen zurück. Ungeklärte oder fehlende Signalbeobachtungen führten weiterhin zur Endenthaltung.

| Antwortbedingung | Geltungsabrufe / 224 | Davon unnötig | Geklärte Einzelgeltungen | Weiter offene Einzelgeltungen |
| --- | ---: | ---: | ---: | ---: |
| Passende Antwort | 192 | 0 | 128 | 64 |
| Kein Datensatz | 192 | 0 | 0 | 192 |
| Fremde Quelle | 192 | 0 | 0 | 192 |
| Fremder Kontext | 192 | 0 | 0 | 192 |

Bei passender Antwort ermöglichten 64 der 192 Abrufe eine zusätzliche Protokollanfrage. Weitere 64 klärten die Geltung und bestätigten die Enthaltung. In 32 davon blieben beide Quellen anwendbar, in 32 waren beide ausgeschlossen. Die letzten 64 Abrufe lieferten `unknown`. In den drei gestörten Antwortbedingungen blieb jeder Geltungsabruf ergebnislos. Die 32 Eingaben mit vollständig erkannter Geltung benötigten in jeder Bedingung keinen Geltungsabruf. Damit kostete in der passenden Bedingung eine zusätzlich autorisierte Protokollanfrage drei Geltungsabrufe über den gesamten Fallmix.

Beispiel mit wirksamer Ausnahme. Beim Sortieren im Bereich Nord gilt `F2` laut Freitext, während der Ausnahmesatz des gleichrangigen Vermerks `K7` unbekannt bleibt. Die Antwort `K7`, Nord, Sortieren, `excluded` klärt den Ausschluss. Erst danach wird das Signal von `F2` abgefragt. Ein Ausschluss von `K7` für Süd, Sortieren, lässt die Geltung für Nord offen, obwohl er denselben Statuswert trägt.

Alle Erfolgskriterien sind erreicht. In diesem kontrollierten Fall decken eine gezielte Metadatenanfrage und ein Schlüsselvergleich die Lücke des Freitextextraktors ab. Die Antwortqualität bestimmt den Gewinn. Die Metadaten stammen aus der Fallannotation, und die passenden definitiven Antworten sind per Konstruktion korrekt. Der Versuch misst die Auswahl und Verwendung dieser Informationen unter einem Abrufbudget. Eine Suche im Dokumentbestand, die Erzeugung von Metadaten aus Text oder die Zuverlässigkeit von Antworten mit passendem Schlüssel waren keine Versuchsvariablen. Ein Folgeschritt kann prüfen, ob eine falsche Quellenrevision trotz passender Quellkennung und passendem Auftragskontext zu unbelegten Auswahlen führt und ob eine vorab bekannte Revision genügt, um diesen Fehler abzufangen.

## Regressionsprüfung

Alle 23 Sortierbahn-Tests (0,08 s und 16.128 KiB Spitzen-RSS) und alle 14 Wordform-Vorschautests (0,05 s und 15.744 KiB Spitzen-RSS) bestanden.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
