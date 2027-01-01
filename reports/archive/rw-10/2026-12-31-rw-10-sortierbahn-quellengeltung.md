# RW‑10 · Geltungsbereich widersprüchlicher Handbuchquellen

## Festlegung vor dem Versuch

Die [Freigabeprüfung](2026-12-31-rw-10-sortierbahn-freigabe.md) wählte zwischen zwei Verdrahtungen anhand eines gemeinsamen Freigabevermerks. Der [Einzelabruf](2026-12-31-rw-10-sortierbahn-signalabruf.md) prüfte die Signalwahl in einem Text. Hier trägt jede Quelle eine eigene Geltungsangabe und eine vollständige Freigaberegel. Die Wahl der Quelle bestimmt die eine erlaubte Protokollanfrage und die Auslegung ihrer Antwort.

**Hypothese.** Bei zwei gleichrangigen Quellen mit ausdrücklich angegebenem Geltungsbereich reicht eine Regel aus, die genau eine Übereinstimmung mit dem Auftragskontext verlangt. Eine Auswahl nach Trefferreihenfolge kann selbst dann die richtige Kennung liefern, wenn die ausgewählte Quelle im Kontext nicht gilt. Eine Bewertung allein anhand der Endkennung würde solche Fälle zählen.

**Fälle.** Zwei handgeschriebene Ausgangssituationen prüfen die Geltung je Standortbereich bei gleicher Betriebsart und je Betriebsart bei gleichem Standortbereich. Pro Situation erhalten zwei Quellen mit stabilen Kennungen je eine unabhängige passende oder unpassende Geltungsangabe. Die vier Kombinationen decken einzeln gültige Quellen, zwei anwendbare widersprüchliche Quellen und zwei außerhalb des Geltungsbereichs liegende Quellen ab. Ein Kontextvergleich verlangt die Übereinstimmung beider Felder. Beide Quellen sind gleichrangig. Bei zwei anwendbaren Regeln bleibt der Widerspruch unabhängig von der Protokollantwort offen. Jede Quelle verweist auf ein anderes Signal und ordnet eingetretenen und ausgebliebenen Status komplementär den Kennungen A und B zu. Beide Zuordnungen sind gegenläufig. Trefferreihenfolge, Signalbelegung und Kennungsrichtung werden je Situation und Geltung gekreuzt. Das ergibt 64 Eingaben, davon 32 mit einer gültigen Quelle. Pro Eingabe kommen alle 16 Kombinationen aus eingetreten, ausgeblieben, unbekannt und fehlend vor. Die Fallannotation gibt gültige Quellkennung oder Enthaltung sowie die erwartete Kennung je Protokollstatus vor. Einzelne Änderungen von Geltungsfeldern und Umkehrungen der Trefferreihenfolge lassen sich am Fallbau nachvollziehen.

**Vergleich.** Die erste Fundstelle ignoriert die Geltungsfelder. Die Geltungsregel vergleicht Standortbereich und Betriebsart mit dem Auftrag und wählt nur einen eindeutigen Treffer. Die strukturierte Referenz erhält die annotierte Quellkennung. Alle Arme erhalten die Signal- und Kennungsbindung der ausgewählten Quelle und verwenden denselben [Protokollabruf](../../../rw10_sorter_release_lookup_audit.py) und [Signalabgleich](../../../rw10_sorter_release_observation_audit.py). Erst die Auswertung hat Zugriff auf Geltungsannotation und Sollkennungen. Eine Auswahl zählt als belegt, wenn sie die richtige Kennung über die gültige Quelle und deren Protokollsignal erreicht. Auswahlen trotz Soll-Enthaltung, falsche Kennungen und zufällig richtige Kennungen mit ungültiger Quelle werden getrennt gezählt. Die Quellenauswahl wird vor der Protokollantwort je Eingabe gewertet. Die 16 Wiederholungen prüfen das Verhalten bei Laufzeitfakten.

**Erfolgskriterien.** Die Referenz muss 32 gültige Quellen und 32 Enthaltungen vor der Anfrage sowie 256 belegte Auswahlen und 768 Enthaltungen am Ende erreichen. Die Geltungsregel soll dieselben Ergebnisse liefern. Die erste Fundstelle soll in 16 von 32 Fällen die einzige gültige Quelle finden, bei 32 Fällen ohne eindeutige Quelle dennoch anfragen und bei 16 Fällen aus der falschen Quelle anfragen. Erwartet sind 128 belegte und 32 zufällig richtige Auswahlen. Die fehlenden oder unbekannten Einträge führen bei den beiden geltungsbewussten Armen in sämtlichen eindeutig gültigen Fällen zu Enthaltungen. Wenn die Referenz abweicht, werden zuerst Fallbau und Auswertung geprüft. Die synthetische Stichprobe untersucht Quellenpriorisierung bei expliziten Feldern und einer festgelegten Konfliktregel.

**Ressourcen und Abbruch.** Offline mit Standardbibliothek, einem Rechenthread, ohne Training. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Je Aufruf höchstens 30 Sekunden mit zwei Sekunden Nachfrist. Eine gescheiterte Fallprüfung bricht den Lauf vor der Auswertung ab.

## Reproduktion

Vom Repository-Stamm mit `.venv/bin/python` und dem [Versuchsskript](../../../rw10_sorter_source_scope_audit.py).

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_source_scope_audit.py
```

## Ergebnis auf KEKS

Der KEKS-Checkpoint `1633573` sicherte Fallbau, Kriterien und Auswertung vor dem Lauf. Die Fallprüfung bestätigte 64 verschiedene Eingaben, 32 Gegenpaare mit umgekehrter Trefferreihenfolge und eine ausgeglichene Verteilung der Signale und Kennungen auf die beiden eindeutigen Geltungsfälle. Die SHA-256-Prüfsumme der geordneten Eingaben lautet `daded351c3b716628f7b81d492612dd30f9f0980490783e960092e16275f457b`. Der Lauf mit CPython 3.12.3 und einem Thread dauerte 0,07 s bei 19.968 KiB Spitzen-RSS.

| Arm | Gültige Anfrage / 32 | Fremdanfrage / 32 | Anfrage ohne eindeutige Quelle / 32 | Enthaltung vor Anfrage / 32 |
| --- | ---: | ---: | ---: | ---: |
| Annotierte Referenz | 32 | 0 | 0 | 32 |
| Erste Fundstelle | 16 | 16 | 32 | 0 |
| Eindeutige Geltung | 32 | 0 | 0 | 32 |

| Arm | Belegte Auswahl / 256 | Zufällig richtige Kennung | Falsche Kennung | Verpasste Auswahl | Auswahl trotz Soll-Enthaltung | Richtige Enthaltung / 768 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Annotierte Referenz | 256 | 0 | 0 | 0 | 0 | 768 |
| Erste Fundstelle | 128 | 32 | 32 | 64 | 320 | 448 |
| Eindeutige Geltung | 256 | 0 | 0 | 0 | 0 | 768 |

Bei der ersten Fundstelle entfielen je 128 Auswahlen trotz Soll-Enthaltung auf die Fälle mit zwei bzw. ohne gültige Quellen. Die übrigen 64 entstanden bei einer eindeutig gültigen Quelle mit unbekanntem oder fehlendem Zielstatus und bekanntem Status des Fremdsignals. Bei eindeutig gültiger Quelle enthielten sich Referenz und Geltungsregel für unbekannten und fehlenden Zielstatus jeweils in 128/128 Fällen. Die erste Fundstelle traf je 96/128.

Beispiel für einen zufälligen Treffer. Im Bereich Nord beim Sortieren gilt F2 mit Kennung A nach Bogenpuls. Der Treffer K7 steht zuerst, gilt in Süd und nennt A vor Feldpuls. Wenn Bogenpuls eingetreten und Feldpuls ausgeblieben ist, liefern beide Pfade A. Nur der Abruf von Bogenpuls über F2 belegt A für diesen Auftrag. Ein Endkennungsmaß würde der ersten Fundstelle 160/256 Treffer zuschreiben, die Quellenprüfung 128/256. Bei gleichbleibenden Quellen und Laufzeitfakten reicht in den eindeutigen Fällen die Umkehrung der Trefferreihenfolge aus, um die erste Fundstelle von der gültigen zur ungültigen Quelle zu bewegen.

Alle Erfolgskriterien sind erreicht. Für beide kontrollierten Situationen reicht der Vergleich der expliziten Geltungsfelder. Die 1.024 Protokollwelten pro Arm testen den Folgeeffekt dieser Entscheidung. Die Aufgaben setzen die Trefferliste, die strukturierten Geltungsfelder, die Signalbindung und gleiche Autorität der Quellen voraus. Offen bleibt die Bestimmung der Geltung bei Freitext, Ausnahmen oder fehlender Geltungsangabe. Als nächster Schritt eignet sich ein getrennter Transfer zur Extraktion aus Geltungssätzen mit eingefrorener Regel und frischen Formulierungsfamilien. Der belegbezogene Endentscheid bleibt dabei die Messgröße.

## Regressionsprüfung

Alle 23 Sortierbahn-Tests (0,09 s und 16.128 KiB Spitzen-RSS) und alle 14 Wordform-Vorschautests (0,05 s und 15.744 KiB Spitzen-RSS) bestanden.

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
