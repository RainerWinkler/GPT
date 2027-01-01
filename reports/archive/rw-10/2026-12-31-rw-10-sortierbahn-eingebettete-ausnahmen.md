# RW‑10 · Geltung bei eingebetteten Ausnahmen

## Festlegung vor dem Versuch

Der [vollständige Revisionsschlüssel](2026-12-31-rw-10-sortierbahn-revisionsschluessel.md#ergebnis-auf-keks) fand die annotierten Geltungswerte der aktuellen Fassung. Hier steht der Text dieser Fassung fest. Gemessen wird, welche Geltungswerte der [unveränderte strikte Extraktor](../../../rw10_sorter_source_scope_text_rules.py) aus ihm gewinnt. Die Übernahme der Übergabe wurde gegen den lokalen Ergebniscommit `440012e` und das dokumentierte Audit geprüft.

**Hypothese.** Der strikte Extraktor enthält sich bei eingebetteten Ausnahmen, weil ein Satz zwei Bereichs- und Betriebsartpaare enthält. Mit vorgegebener Umformung in getrennte Markersätze gewinnt er Entscheidungen zurück. Die Umformung bewahrt den Bezugsgegenstand der Ausnahme. Die Markerregel berücksichtigt ihn voraussichtlich weiterhin nicht und überträgt damit Ausschlüsse auf die falsche Vorschrift.

**Daten und Sollwerte.** Zwei synthetische, handbuchnahe Familien formulieren dieselben Layouts als Klammerzusatz oder mit nachgestelltem Nebensatz. Eine Ausnahme nennt als Bezugsgegenstand die Sortiervorschrift, die separate Prüfvorschrift oder unbestimmt eine der beiden Vorschriften. Für die Auswahl ist die Sortiervorschrift maßgeblich. Eine unbestimmte Ausnahme im Auftragskontext lässt die Einzelgeltung offen. Außerhalb des aktuellen Auftragskontexts bleibt die Einzelgeltung in beiden möglichen Lesarten gleich. Die Annotationen stehen unabhängig vom Extraktor als Tabelle im Versuchscode.

Zwei vorhandene synthetische Auftragskontexte ändern im Gegenpaar jeweils nur den Bereich oder nur die Betriebsart. Je Layout werden Quellenrolle, Signalbelegung, Kennungsrichtung und Trefferreihenfolge gekreuzt. Das ergibt je Familie 288 Eingaben und 144 Trefferreihenfolgepaare. Jede Eingabe wird in 16 Signalprotokollwelten bewertet. Der Klammer- und Nebensatzarm bilden dieselben Fälle paarweise ab. Jeder Arm erhält den Text der bereits ausgewählten Fassung und feste Signalbindungen. Der Protokollweg verwendet dieselbe Entscheidungslogik wie das Revisionsaudit.

| Layout | Variante des Ausnahmevermerks | Geltung des anderen Vermerks | Eindeutige Sollquelle |
| --- | --- | --- | --- |
| Ohne Ausnahme | Auftragskontext ohne Ausnahme | Ausgeschlossen | Erster Vermerk in Rollenreihenfolge |
| Anderer Kontext | Sortiervorschrift, Ausnahme im Gegenkontext | Ausgeschlossen | Ausnahmevermerk |
| Wirksame Ausnahme | Sortiervorschrift, Ausnahme im Auftragskontext | Anwendbar | Anderer Vermerk |
| Anderer Bezug | Prüfvorschrift, Ausnahme im Auftragskontext | Ausgeschlossen | Ausnahmevermerk |
| Unbestimmter Bezug bei anwendbarer Konkurrenz | Eine der beiden Vorschriften, Ausnahme im Auftragskontext | Anwendbar | Keine |
| Unbestimmter Bezug bei ausgeschlossener Konkurrenz | Eine der beiden Vorschriften, Ausnahme im Auftragskontext | Ausgeschlossen | Keine |
| Zwei anwendbare Quellen | Sortiervorschrift, Ausnahme im Gegenkontext | Anwendbar | Keine |
| Zwei ausgeschlossene Quellen | Sortiervorschrift, Ausnahme im Auftragskontext | Ausgeschlossen | Keine |
| Unbestimmter Bezug im Gegenkontext | Eine der beiden Vorschriften, Ausnahme im Gegenkontext | Ausgeschlossen | Ausnahmevermerk |

**Vergleich.** Die strukturierte Referenz erhält die annotierten Geltungswerte. Der strikte Arm erhält die eingebetteten Sätze. Ein Diagnosearm erhält eine von Hand festgelegte Darstellung derselben Angaben in zwei Sätzen mit den bekannten Markern. Er behält das Kontextpaar und die ausdrückliche oder unbestimmte Bezugsangabe bei. Diese Darstellung steht für eine bereitgestellte Umformung. Ihre Gewinnung aus Freitext wird hier nicht gemessen. Alle Arme verwenden dieselbe strikte Quellenwahl. Bei unbekannter Einzelgeltung bleibt sie offen. Je Layout werden zusätzlich Abweichungen der Einzelgeltung, falsche Quellenanfragen und zufällig richtige Kennungen gezählt.

**Vorab erwartete Ergebnisse je Familie.** Die strukturierte Referenz muss in jedem Layout mit Sollquelle 32 richtige Protokollanfragen und 256 belegte Auswahlen erreichen. In den übrigen Layouts soll sie alle 32 Anfragen unterlassen und sich in allen 512 Protokollwelten korrekt enthalten. Der strikte Arm soll bei den vier lösbaren Layouts mit eingebetteter Ausnahme jeweils 32 Anfragen und 256 Auswahlen auslassen. Der Diagnosearm soll beim anderen Bezugsgegenstand 32 Anfragen und 256 Auswahlen auslassen. Beim unbestimmten Bezug neben einer anwendbaren Quelle soll er 32 Anfragen ohne eindeutige Sollquelle und 256 unbelegte Auswahlen erzeugen. Der gepaarte Vergleich beider Familien soll dieselben Zählwerte ergeben.

| Arm | Richtige Anfragen | Ausgelassene Anfragen | Anfragen ohne eindeutige Sollquelle | Belegte Auswahlen | Ausgelassene Auswahlen | Unbelegte Auswahlen | Korrekte Endenthaltungen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturiert | 160 | 0 | 0 | 1.280 | 0 | 0 | 3.328 |
| Strikt | 32 | 128 | 0 | 256 | 1.024 | 0 | 3.328 |
| Vorbereitete Markersätze | 128 | 32 | 32 | 1.024 | 256 | 256 | 3.072 |

**Ressourcen und Abbruch.** Offline mit Standardbibliothek und einem Rechenthread. Kein Training oder Zufallsdaten. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Fallprüfung oder Referenz stoppt das Skript vor dem Armvergleich. Abweichungen bei den Vergleichsarmen bleiben als Ergebnisse sichtbar.

## Reproduktion

Checkpoint `33e3cfe` hält Kriterien, Satzfamilien und Annotationen vor dem ersten Lauf fest. Ausführung vom Repository-Stamm mit dem [Versuchsskript](../../../rw10_sorter_embedded_scope_audit.py).

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_embedded_scope_audit.py
```

## Ergebnis auf KEKS

Alle vorab erwarteten Zählwerte trafen ein. Die Fallprüfung bestätigte 288 unterschiedliche Eingaben und 144 Trefferreihenfolgepaare je Satzfamilie. Bei der Umformung änderte sich in jedem Ausnahmefall genau ein Quellentext. Kontext, Quellenreihenfolge, Signal, Kennungen und Sollwerte blieben gleich. Pro Arm wurden 4.608 Protokollwelten ausgewertet. Die beiden eingebetteten Familien hatten identische Zählwerte in allen Layouts. Strukturierte Referenz und vorbereitete Markersätze wurden für die beiden Familien gemeinsam ausgewertet. Der Lauf dauerte 0,13 s bei 21.120 KiB Spitzen-RSS.

| Arm | Richtige Anfragen / 160 | Ausgelassene Anfragen / 160 | Anfragen ohne eindeutige Sollquelle / 128 | Belegte Auswahlen / 1.280 | Ausgelassene Auswahlen / 1.280 | Unbelegte Auswahlen / 3.328 | Richtige Endenthaltungen / 3.328 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturiert | 160 | 0 | 0 | 1.280 | 0 | 0 | 3.328 |
| Strikt, je eingebetteter Familie | 32 | 128 | 0 | 256 | 1.024 | 0 | 3.328 |
| Vorbereitete Markersätze | 128 | 32 | 32 | 1.024 | 256 | 256 | 3.072 |

Der strikte Arm löste ausschließlich das Layout ohne Ausnahme. Er setzte je eingebetteter Familie 128 anwendbare und 64 ausgeschlossene Einzelvermerke auf unbekannt. Die vorbereiteten Markersätze brachten je 256 belegte Auswahlen in den Layouts mit wirksamer Ausnahme, mit Ausnahme im Gegenkontext und mit unbestimmtem Bezug im Gegenkontext zurück. Der unbestimmte Bezug im Gegenkontext ließ die Entscheidung unverändert, weil die Ausnahme unter beiden möglichen Bezügen für den Auftrag wirkungslos war.

Bei einer Ausnahme für die separate Prüfvorschrift stufte der Diagnosearm die Sortiervorschrift in 32 Eingaben irrtümlich als ausgeschlossen ein. Dadurch entfielen 256 belegte Auswahlen. Bei unbestimmtem Bezug im Auftragskontext behandelte er den Ausnahmevermerk in 64 Eingaben als ausgeschlossen. Neben einer anwendbaren Konkurrenzquelle entstanden so 32 Anfragen ohne eindeutige Sollquelle und 256 unbelegte Auswahlen. Neben einer ausgeschlossenen Konkurrenzquelle blieb der Fehler in der Einzelgeltung auf der Ebene der Endentscheidung unsichtbar. In allen Armen gab es null Anfragen an eine andere Quelle bei eindeutiger Sollquelle und null falsche oder zufällig richtige Kennungen in Welten mit belegbarer Sollauswahl.

Die Fehler nach der vorbereiteten Umformung liegen bei der Zuordnung der Ausnahme zur betroffenen Vorschrift. In diesen Fällen genügen die Kandidaten für den Bezug und die Prüfung, ob alle Lesarten im aktuellen Kontext dieselbe Geltung ergeben, für eine strukturierte Regel. Die vorliegenden Texte stammen aus je einem Rahmen pro Familie. Ein Folgetest mit neuen Bezeichnungen und Bezugsformen kann prüfen, ob eine kleine Textregel diese Kandidaten zuverlässig gewinnt. Der Auditlauf misst kein Sprachmodell und schätzt keine Leistung auf realen Handbüchern.

| Darstellung | SHA-256 der geordneten Falldaten |
| --- | --- |
| Klammerzusatz | `d26377847174b06aa0ba579cf2729050aed1c6bc3d53337bf41dc10044ae2c4f` |
| Nachgestellter Nebensatz | `a922f7503ffdbf29e796e5c7cecde41a2cfcbb7d47d2c4517366f0280bde2178` |
| Vorbereitete Markersätze | `6a63da184d518d7f0703763cafc22a6e6b8412814a1a4d03ce1e6871762d21a2` |

## Regressionsprüfung

Das Revisionsschlüssel-Audit bestätigte alle früheren Zählwerte und denselben Datensatz-Hash `0963e9f1aea497b2899b6e6a20e19b9cb28df3689c33249062abd8baadb83b74` in 0,17 s bei 20.728 KiB Spitzen-RSS. Alle 23 Sortierbahn-Tests bestanden in 0,07 s bei 16.128 KiB und alle 14 Wordform-Vorschautests in 0,04 s bei 15.744 KiB. Die Läufe erfolgten nacheinander vom Repository-Stamm.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_revision_key_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
