# RW‑10 · Revisionsschlüssel im lokalen Geltungsspeicher

## Festlegung vor dem Versuch

Im [vorigen Versuch](2026-12-31-rw-10-sortierbahn-geltungsrevision.md#ergebnis-auf-keks) verhinderte der Revisionsabgleich unbelegte Auswahlen durch eine Archivantwort. Er ließ dabei 512 belegbare Auswahlen aus. Die Antworten wurden pro Bedingung fest vorgegeben. Dieser Folgeversuch prüft die Auswahl der Antwort aus einem Speicher mit mehreren Datensätzen.

**Hypothese.** Der vollständige Anfrageschlüssel aus Quellkennung, Auftragskontext und Trefferrevision findet bei gemeinsam vorliegenden Fassungen die aktuelle Geltung mit einem einzigen logischen Abruf unabhängig von der Eintragsreihenfolge. Liefert der Schlüssel keinen oder widersprüchliche Werte, bleibt die Geltung offen.

**Daten und Sollentscheidungen.** Die 192 annotierten Eingaben in sechs Textlayouts, 96 Trefferreihenfolgepaare und je 16 Protokollwelten kommen aus dem [Revisionsversuch](../../../rw10_sorter_source_revision_audit.py). Jede Fallvariante erhält einen isolierten Speicherzustand, da verschiedene Versuchswelten denselben Schlüssel mit unterschiedlichen Sollwerten verwenden. Der Speicher enthält die Datensätze der abgefragten Quelle und des Auftragskontexts. Die Sollentscheidungen stammen aus den aktuellen Textannotationen und der strukturierten Referenz. Die Trefferliste liefert die aktuelle Revision. Der Speicher erhält bereits annotierte Geltungswerte.

**Vergleich.** Beide Arme verwenden denselben Freitextextraktor, dieselbe Protokollauswertung und genau einen Geltungsabruf pro Eingabe. Der bisherige Schlüssel liefert den ersten Treffer für Quelle und Kontext in Eintragsreihenfolge. Danach wird dessen Revision mit der Trefferrevision verglichen. Der vollständige Schlüssel liest alle Werte zum Tripel Quelle, Kontext und Revision in einem Abruf. Er verwendet den Geltungswert, wenn mindestens ein Eintrag vorliegt und die Werte übereinstimmen. Bei mehreren unterschiedlichen Werten bleibt die Geltung offen. Der Wert `unknown` lässt sie ebenfalls offen.

| Speicherzustand | Eingefügte Datensätze und Eintragsreihenfolgen |
| --- | --- |
| Beide Fassungen | Archiv A und aktuelle Fassung C in beiden Reihenfolgen |
| Aktuelle Fassung fehlt | Nur Archiv A |
| Mehrfache aktuelle Einträge | Archiv A, aktuelle Fassung C und zweiter Eintrag D mit demselben vollständigen Schlüssel in allen sechs Reihenfolgen. In 128 Fällen mit definitiver Geltung enthält D den gegenteiligen Wert aus A. In 64 Fällen mit ohnehin offener Geltung enthält D wie C den Wert `unknown`. |

**Erwartete Messwerte und Kriterien.** Je Arm, Zustand und Eintragsreihenfolge gibt es 192 Geltungsabrufe, 64 eindeutige Sollquellen und 128 Sollenthaltungen vor der Protokollanfrage. Aus den 3.072 Protokollwelten folgen 512 belegbare Endauswahlen und 2.560 Sollenthaltungen. Der vollständige Schlüssel soll in beiden gemischten Reihenfolgen die Referenz erreichen. Bei fehlender aktueller Revision oder Konflikt soll er sich in sämtlichen Fällen enthalten und keine unbelegte Auswahl erzeugen. Von den vier Layouts mit definitiven Werten tragen `exception_allows` und `exception_blocks` je 256 belegbare Endauswahlen bei. Eine akzeptierte gegenteilige Fassung führt in `outside` und `exception_conflict` zu je 256 unbelegten Endauswahlen. Die beiden Layouts mit offener Geltung erwarten je 512 korrekte Endenthaltungen in allen Bedingungen.

| Arm und Eintragsreihenfolge | Richtige Protokollanfragen | Ausgelassene Anfragen | Anfragen ohne eindeutige Sollquelle | Belegte Endauswahlen | Ausgelassene Endauswahlen | Unbelegte Endauswahlen | Korrekte Endenthaltungen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 64 | 0 | 0 | 512 | 0 | 0 | 2.560 |
| Vollständiger Schlüssel, AC oder CA | 64 | 0 | 0 | 512 | 0 | 0 | 2.560 |
| Vollständiger Schlüssel, aktuelle Fassung fehlt oder mehrfache aktuelle Einträge | 0 | 64 | 0 | 0 | 512 | 0 | 2.560 |
| Bisheriger Schlüssel, C zuerst | 64 | 0 | 0 | 512 | 0 | 0 | 2.560 |
| Bisheriger Schlüssel, A zuerst | 0 | 64 | 0 | 0 | 512 | 0 | 2.560 |
| Bisheriger Schlüssel, D zuerst | 0 | 64 | 64 | 0 | 512 | 512 | 2.048 |

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread, ohne Training oder Zufallsdaten. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei Abweichungen werden zuerst Paarung, Abrufbudget und Referenz geprüft und die Abweichung vor einer Wiederholung dokumentiert.

## Reproduktion

Checkpoint `94b341c` fixiert Versuchsplan, Sollwerte und Programm. Das [Versuchsskript](../../../rw10_sorter_revision_key_audit.py) erzeugt die annotierten Fälle, alle neun Speicherbedingungen und beide Abrufarme. Ausführung vom Repository-Stamm.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_revision_key_audit.py
```

## Ergebnis auf KEKS

Alle vorab festgelegten Gesamt- und Layoutwerte stimmten. Der Lauf prüfte 192 Freitextfälle mit 96 Trefferreihenfolgepaaren und je 16 Protokollwelten. In neun Speicherreihenfolgen und zwei Armen waren es 3.456 Geltungsabrufe und 55.296 Endentscheidungen. Die Prüfung bestätigte je Eingabe den erwarteten Schlüssel und genau einen Geltungsabruf. Der Lauf dauerte 0,23 s bei 20.596 KiB Spitzen-RSS mit einem Thread. Der SHA-256 der geordneten Versuchsdaten ist `0963e9f1aea497b2899b6e6a20e19b9cb28df3689c33249062abd8baadb83b74`.

Die Werte gelten jeweils pro Eintragsreihenfolge. Eine protokollierte Auswahl stimmt mit der strukturierten Referenz überein, wenn sie über deren Sollquelle und Signal zustande kommt. Bei widersprüchlichen aktuellen Einträgen kann die erste Antwort mit dieser Referenz übereinstimmen, obwohl dem Abruf keine eindeutige Geltung zugrunde liegt.

| Speicherreihenfolge | Passende Protokollanfragen bisher / vollständig | Endauswahlen über Sollquelle bisher / vollständig | Unbelegte Endauswahlen bisher / vollständig | Korrekte Endenthaltungen bisher / vollständig |
| --- | ---: | ---: | ---: | ---: |
| AC | 0 / 64 | 0 / 512 | 0 / 0 | 2.560 / 2.560 |
| CA | 64 / 64 | 512 / 512 | 0 / 0 | 2.560 / 2.560 |
| A | 0 / 0 | 0 / 0 | 0 / 0 | 2.560 / 2.560 |
| ACD, ADC | 0 / 0 | 0 / 0 | 0 / 0 | 2.560 / 2.560 |
| CAD, CDA | 64 / 0 | 512 / 0 | 0 / 0 | 2.560 / 2.560 |
| DAC, DCA | 0 / 0 | 0 / 0 | 512 / 0 | 2.048 / 2.560 |

Der vollständige Schlüssel gewann bei vorangestelltem Archiv alle 64 Protokollanfragen und 512 belegbaren Endauswahlen zurück. Bei fehlender aktueller Fassung oder widersprüchlichen Werten ließ der Arm nach Konfliktprüfung bei jeder Reihenfolge alle 512 möglichen Auswahlen offen und vermied unbelegte Auswahlen. Der bisherige Schlüssel mit anschließender Revisionsprüfung löste bei D zuerst 64 Protokollanfragen ohne eindeutige Sollquelle und 512 unbelegte Endauswahlen aus. Beide falschen aktuellen Werte trugen dieselbe Revisionskennung wie der Treffer. Die unbelegten Auswahlen verteilten sich gleichmäßig auf `outside` und `exception_conflict`. In beiden Layouts mit ohnehin offener Geltung erreichten beide Arme je Reihenfolge zusammen 1.024 korrekte Endenthaltungen.

In diesem Aufbau übernehmen der Anfrageschlüssel und die Prüfung auf einheitliche Werte die Auswahl der verwendbaren Antwort vollständig. Die Trefferrevision ist vorgegeben, die Werte sind annotiert und der Testspeicher prüft lediglich bis zu drei Einträge je Fall. Der Versuch misst die Zahl logischer Abrufe. Aussagen über Abfragekosten großer Speicher, das Ermitteln der aktiven Revision und das Extrahieren der Geltung aus Handbuchtext bleiben offen.

## Regressionsprüfung

Das vorherige Revisionsaudit lieferte denselben Datensatz-Hash `3f7e42aea0a524ea515eb7565bebaf557a5ef38509aca404abb22eb98cc7aab8` und dieselben Ergebnisse in 0,15 s bei 20.992 KiB Spitzen-RSS. Alle 23 Sortierbahn-Tests bestanden in 0,09 s bei 16.256 KiB Spitzen-RSS. Alle 14 Wordform-Vorschautests bestanden in 0,06 s bei 15.612 KiB Spitzen-RSS. Die Läufe erfolgten nacheinander vom Repository-Stamm.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_source_revision_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
