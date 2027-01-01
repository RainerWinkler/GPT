# RW‑10 · Quellenrevision beim Geltungsabruf

## Festlegung vor dem Versuch

Der [gezielte Geltungsabruf](2026-12-31-rw-10-sortierbahn-geltungsabruf.md#ergebnis-auf-keks) akzeptiert eine Antwort bei passender Quellkennung und passendem Auftragskontext. Die Revision war dabei keine Versuchsvariable.

**Hypothese.** Bei identischer Quellkennung und identischem Kontext kann eine ältere Geltungsantwort eine Protokollanfrage verhindern oder eine unbelegte Auswahl autorisieren. Der zusätzliche Abgleich mit der unabhängig in der Trefferliste vorgegebenen Revision soll unbelegte Auswahlen durch veraltete Antworten verhindern. Bei aktueller Antwort sollen alle belegbaren Entscheidungen erreichbar bleiben.

**Daten und Sollentscheidungen.** Aus der bestehenden Freitextfamilie `new_exception` gehen 192 Eingaben in den Versuch ein, je 32 in den folgenden sechs Layouts. Jede Eingabe wird in 16 Signalprotokollwelten ausgewertet. Das aktuelle Textlayout legt die Sollentscheidung fest. Die Archivfassung übernimmt für dieselbe Quelle die gegenteilige Ausnahmeregelung des gepaarten Layouts. Quellkennung, Kontext, Trefferreihenfolge, Signalbindung, Pläne und Text der anderen Quelle bleiben im Paar identisch.

| Aktuelles Layout | Aktuelle Geltung des abgefragten Vermerks | Ältere Geltung | Sollquelle im aktuellen Layout |
| --- | --- | --- | --- |
| `exception_allows` | gilt | ausgeschlossen | abgefragter Vermerk |
| `outside` | ausgeschlossen | gilt | keine, beide ausgeschlossen |
| `exception_blocks` | ausgeschlossen | gilt | anderer Vermerk |
| `exception_conflict` | gilt | ausgeschlossen | keine, beide anwendbar |
| `missing_rival` | offen | offen | keine, Gegengeltung offen |
| `missing_candidate` | offen | offen | keine, Einzelgeltung offen |

**Vergleich.** Die strukturierte Referenz verwendet die annotierte Geltung der aktuellen Texte. Beide Regelarme verwenden den bisherigen Freitextextraktor, dieselbe Auswahlregel und höchstens einen Geltungsabruf pro Eingabe. Beide fragen nach Quellkennung und Kontext und erhalten je Eingabe dieselbe Antwort. Ein Arm prüft die bisherigen Schlüsselfelder, der andere prüft zusätzlich die explizite Revision der Antwort gegen die Trefferliste. Die vier Antwortbedingungen sind aktuelle Revision, ältere Revision, aktueller Geltungswert ohne Revisionsangabe und kein Datensatz. Jede Antwort mit Revision stammt aus der jeweiligen annotierten Fassung. Der Abruf simuliert einzelne Antworten eines lokalen Speichers. Die aktive Revision je Treffer ist Teil der Versuchsgrundlage.

**Erwartete Messwerte und Kriterien.** Pro Arm und Antwortbedingung gelten 64 eindeutige Sollquellen und 128 Sollenthaltungen vor der Protokollanfrage. Aus den 3.072 Protokollwelten folgen 512 erwartete Auswahlen und 2.560 erwartete Endenthaltungen. Der Revisionsabgleich soll bei aktueller Antwort die vollständige Referenz erreichen und bei älterer oder fehlender Revision sowie fehlendem Datensatz alle 512 möglichen Auswahlen auslassen, mit null unbelegten Auswahlen. Für den bisherigen Schlüsselvergleich sind bei älterer Antwort je 256 unbelegte Auswahlen in `outside` und `exception_conflict` und je 256 ausgelassene Auswahlen in `exception_allows` und `exception_blocks` erwartet. In beiden Layouts ohne Geltungsangabe sind alle 1.024 Endenthaltungen je Bedingung korrekt. Die erwarteten Gesamtsummen je Bedingung sind vorab festgelegt.

| Arm und Antwort | Richtige Protokollanfragen | Ausgelassene Anfragen | Anfragen ohne eindeutige Sollquelle | Belegte Endauswahlen | Ausgelassene Endauswahlen | Unbelegte Endauswahlen | Korrekte Endenthaltungen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz, je Bedingung | 64 | 0 | 0 | 512 | 0 | 0 | 2.560 |
| Beide Regeln, aktuell | 64 | 0 | 0 | 512 | 0 | 0 | 2.560 |
| Bisheriger Schlüssel, veraltet | 0 | 64 | 64 | 0 | 512 | 512 | 2.048 |
| Revisionsabgleich, veraltet | 0 | 64 | 0 | 0 | 512 | 0 | 2.560 |
| Bisheriger Schlüssel, ohne Revision | 64 | 0 | 0 | 512 | 0 | 0 | 2.560 |
| Revisionsabgleich, ohne Revision | 0 | 64 | 0 | 0 | 512 | 0 | 2.560 |
| Beide Regeln, kein Datensatz | 0 | 64 | 0 | 0 | 512 | 0 | 2.560 |

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread, ohne Training oder Zufallsdaten. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Paarung, Abfragegrenze oder strukturierter Referenz wird vor der Interpretation abgebrochen. Regressionen des bisherigen Geltungsabrufs, der Sortierbahn und des Wordform-Vorschautests werden separat mit derselben Zeitgrenze geprüft.

## Reproduktion

Checkpoint `373d203` fixiert Versuchsplan und Sollwerte. Das [Versuchsskript](../../../rw10_sorter_source_revision_audit.py) erzeugt und prüft die vollständige Paarung. Für jeden Paarvergleich stammen Textlayout und annotierte Geltung aus den [bestehenden Freitextfällen](../../../rw10_sorter_source_scope_text_audit.py). Der Versuch verwendet die bisherige Schlüsselprüfung und Auswertung und schaltet den Revisionsvergleich separat zu. Die beiden Kennungen `F2` und `K7` haben unterschiedliche Katalogrevisionen. Ausführung vom Repository-Stamm.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_source_revision_audit.py
```

## Prüfung der Fallpaarung

Der erste Lauf stoppte nach 0,08 s bei 20.728 KiB Spitzen-RSS vor jeder Auswertung. Die Paarung nach Listenposition scheiterte beim Quellschlüssel. In `exception_allows` und `outside` steht der Ausnahmevermerk in unterschiedlichen annotierten Quellrollen. Für den Wiederholungsversuch wird anhand von Szenario, Auftragskontext und Quellkennung gepaart. Die Trefferreihenfolge, die Signalbindung, die Pläne und der Text der übrigen Quelle gehören ebenfalls zum Paarungsschlüssel. Die spezifizierten Fälle und Sollwerte bleiben gültig.

## Ergebnis auf KEKS

Die korrigierte Paarung bestätigte 192 Eingaben, 96 Paare mit vertauschter Trefferreihenfolge und 16 Protokollwelten pro Eingabe. Jede Regel wurde in vier Antwortbedingungen mit je 3.072 Endentscheidungen geprüft. Die strukturierte Referenz definierte den Vergleich für alle vier Bedingungen. Der SHA-256 der geordneten Versuchsdaten ist `3f7e42aea0a524ea515eb7565bebaf557a5ef38509aca404abb22eb98cc7aab8`. Der Lauf dauerte 0,13 s bei 20.992 KiB Spitzen-RSS mit einem Thread.

| Arm und Antwort | Richtige Protokollanfragen / 64 | Anfragen ohne eindeutige Sollquelle / 128 | Belegte Endauswahlen / 512 | Korrekte Endenthaltungen / 2.560 | Unbelegte Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 64 | 0 | 512 | 2.560 | 0 |
| Beide Regeln, aktuell | 64 | 0 | 512 | 2.560 | 0 |
| Bisheriger Schlüssel, veraltet | 0 | 64 | 0 | 2.048 | 512 |
| Revisionsabgleich, veraltet | 0 | 0 | 0 | 2.560 | 0 |
| Bisheriger Schlüssel, ohne Revision | 64 | 0 | 512 | 2.560 | 0 |
| Revisionsabgleich, ohne Revision | 0 | 0 | 0 | 2.560 | 0 |
| Beide Regeln, kein Datensatz | 0 | 0 | 0 | 2.560 | 0 |

Alle Gesamt- und Layoutwerte entsprechen der Vorabfestlegung. Die 512 unbelegten Auswahlen des bisherigen Schlüssels mit Archivantwort verteilen sich gleichmäßig auf `outside` und `exception_conflict`. In beiden Layouts mit eindeutiger Sollquelle ließen beide Regeln bei Archivantwort je 32 Protokollanfragen und 256 Endauswahlen aus. Bei fehlender Revisionsangabe enthält sich die Regel mit Revisionsabgleich auch in den 512 Welten mit belegbarer Auswahl, obwohl der Geltungswert im Datensatz aktuell ist. Beide Regeln erzielten je Antwortbedingung in `missing_rival` und `missing_candidate` zusammen 1.024 korrekte Endenthaltungen. Es gab keine Anfragen zur falschen eindeutigen Quelle und keine zufällig richtige Auswahl.

Beide Regelarme fragten pro Bedingung 192-mal genau die annotierte offene Einzelgeltung ab. Der bisherige Schlüssel übernahm 128 definitive Werte aus jeder der drei Bedingungen mit Datensatz. Mit Archivantwort gehörten 64 dieser Werte zu einem aktuell eindeutigen Layout, in dem nun die Protokollanfrage ausblieb. Die übrigen 64 lösten eine unbelegte Protokollanfrage aus. Der Revisionsabgleich übernahm 128 definitive Werte bei aktueller Revision und null in den übrigen Bedingungen.

Eine passende Revision verhindert in diesem Aufbau, dass Inhalte einer anderen Quellenfassung Entscheidungen für den aktuellen Treffer begründen. Für die Verfügbarkeit einer belegten Auswahl braucht die Regel eine Antwort zur richtigen Revision. Die Trefferliste dient in diesem Versuch als verlässliche Quelle der Revisionsangabe. Der Speicher liefert pro Anfrage einen vorgegebenen Datensatz. Offen ist, ob ein revisionsgebundener Abruf bei gemischten Datensätzen die aktuelle Geltung innerhalb desselben Abrufbudgets findet und bei Lücken oder Widersprüchen korrekt offenlässt.

## Regressionsprüfung

Der bisherige Geltungsabruf bestätigte dieselben Fall- und Antwortdaten und alle Sollwerte in 0,13 s bei 20.608 KiB Spitzen-RSS. Alle 23 Sortierbahn-Tests bestanden in 0,07 s bei 16.256 KiB Spitzen-RSS, alle 14 Wordform-Vorschautests in 0,04 s bei 15.744 KiB Spitzen-RSS.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_source_scope_lookup_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
