# RW‑10 · Geltung bei eingebetteten Ausnahmen

## Festlegung vor dem Versuch

Der [vollständige Revisionsschlüssel](2026-12-31-rw-10-sortierbahn-revisionsschluessel.md#ergebnis-auf-keks) fand die annotierten Geltungswerte der aktuellen Fassung. Hier steht der Text dieser Fassung fest. Gemessen wird, welche Geltungswerte der [unveränderte strikte Extraktor](../rw10_sorter_source_scope_text_rules.py) aus ihm gewinnt. Die Übernahme der Übergabe wurde gegen den lokalen Ergebniscommit `440012e` und das dokumentierte Audit geprüft.

**Hypothese.** Der strikte Extraktor enthält sich bei eingebetteten Ausnahmen, weil ein Satz zwei Bereichs- und Betriebsartpaare enthält. Mit vorgegebener Umformung in getrennte Markersätze gewinnt er Entscheidungen zurück. Die Umformung bewahrt den Bezugsgegenstand der Ausnahme. Die Markerregel berücksichtigt ihn voraussichtlich weiterhin nicht und überträgt damit Ausschlüsse auf die falsche Vorschrift.

**Daten und Sollwerte.** Zwei synthetische, handbuchnahe Familien formulieren dieselben Layouts als Klammerzusatz oder mit nachgestelltem Nebensatz. Eine Ausnahme nennt als Bezugsgegenstand die Sortiervorschrift, die separate Prüfvorschrift oder unbestimmt eine der beiden Vorschriften. Für die Auswahl ist die Sortiervorschrift maßgeblich. Eine unbestimmte Ausnahme im Auftragskontext lässt die Einzelgeltung offen. Außerhalb des aktuellen Auftragskontexts bleibt die Einzelgeltung in beiden möglichen Lesarten gleich. Die Annotationen stehen unabhängig vom Extraktor als Tabelle im Versuchscode.

Zwei vorhandene synthetische Auftragskontexte ändern im Gegenpaar jeweils nur den Bereich oder nur die Betriebsart. Je Layout werden Quellenrolle, Signalbelegung, Kennungsrichtung und Trefferreihenfolge gekreuzt. Das ergibt je Familie 288 Eingaben und 144 Trefferreihenfolgepaare. Jede Eingabe wird in 16 Signalprotokollwelten bewertet. Der Klammer- und Nebensatzarm bilden dieselben Fälle paarweise ab. Geltungsabruf, Ermittlung der aktiven Revision und Signalbindung werden in diesem Versuch nicht variiert. Der Protokollweg verwendet dieselbe Entscheidungslogik wie das Revisionsaudit.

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

**Vorab erwartete Ergebnisse je Familie.** Die strukturierte Referenz muss in jedem Layout mit Sollquelle 32 richtige Protokollanfragen und 256 belegte Auswahlen erreichen. In den übrigen Layouts muss sie alle 32 Anfragen unterlassen und in allen 512 Protokollwelten korrekt enthalten. Der strikte Arm soll bei den vier lösbaren Layouts mit eingebetteter Ausnahme jeweils 32 Anfragen und 256 Auswahlen auslassen. Der Diagnosearm soll beim anderen Bezugsgegenstand 32 Anfragen und 256 Auswahlen auslassen. Beim unbestimmten Bezug neben einer anwendbaren Quelle soll er 32 Anfragen ohne eindeutige Sollquelle und 256 unbelegte Auswahlen erzeugen. Der gepaarte Vergleich beider Familien soll dieselben Zählwerte ergeben.

| Arm | Richtige Anfragen | Ausgelassene Anfragen | Anfragen ohne eindeutige Sollquelle | Belegte Auswahlen | Ausgelassene Auswahlen | Unbelegte Auswahlen | Korrekte Endenthaltungen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturiert | 160 | 0 | 0 | 1.280 | 0 | 0 | 3.328 |
| Strikt | 32 | 128 | 0 | 256 | 1.024 | 0 | 3.328 |
| Vorbereitete Markersätze | 128 | 32 | 32 | 1.024 | 256 | 256 | 3.072 |

**Ressourcen und Abbruch.** Offline mit Standardbibliothek und einem Rechenthread. Kein Training oder Zufallsdaten. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Fallprüfung oder Referenz stoppt das Skript vor dem Armvergleich. Abweichungen bei den Vergleichsarmen bleiben als Ergebnisse sichtbar.

## Reproduktion

Vom Repository-Stamm. Satzfamilien, Kontexte, Sollwerte und Prüfausgabe liegen im [Versuchsskript](../rw10_sorter_embedded_scope_audit.py).

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_embedded_scope_audit.py
```
