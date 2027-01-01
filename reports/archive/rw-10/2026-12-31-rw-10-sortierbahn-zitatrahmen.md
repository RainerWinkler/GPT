# RW‑10 · Zuordnung zum Zitat in Minimalpaaren

## Festlegung vor dem Versuch

**Hypothese.** Der Textblock um ein Zitat und der Satz mit der aktiven Stelle liefern mehr Information als ein festes Präfix. Stehen beide Sprechakte im selben Satz mit der aktiven Stelle, kann eine satzlokale Regel eine aktuelle Übernahme mit einer bloß erwogenen Übernahme verwechseln oder muss sich enthalten. Vollständiger Zugriff und eine passende Revision allein sollten diese Lücke nicht schließen.

**Daten und Soll.** Das [synthetische Korpus](../../2026-12-31-rw-10-sortierbahn-zitatrahmen.json) enthält vier Dokumentfamilien mit je zwei unabhängig beschrifteten Rahmensätzen. Ein Dokument nennt die ausfertigende Stelle. Es enthält zwei Blöcke mit je einem Zitat, davon eine aktuelle Festlegung und eine Wiedergabe einer früheren Vermutung. Das Paar vertauscht nur die Zuordnung der Rahmensätze zu den beiden Zitaten. Beide Dokumentfassungen haben genau denselben Wortbestand, denselben Abrufschlüssel, dieselbe ausfertigende Stelle und dieselbe Revision. Der Sollbezug ist jeweils der Titel im Block mit der aktuellen Festlegung. Die Familien teilen Titel, Schlüssel, Stellen und vollständige Rahmensätze nicht. Feste Kernaussageformen, die Wörter für Übernahme und Wiedergabe sowie die Formatierung bleiben geteilt. `Rüstbuch` und `Schichtmappe` bilden die Entwicklung. `Prüfjournal` prüft die Übertragung auf neue Stellen und Satzformulierungen. `Freigabeblatt` prüft eingebettete Sprechakte in Fragen über einen früheren Entwurf. Die Texte wurden zusammen mit dem Prüfplan erstellt. Der Transfer misst die Abdeckung einer eingefrorenen Regel auf separaten konstruierten Familien.

**Versuchsaufbau.** Je Familie werden die Position des Rahmens vor oder nach dem Zitat, die Reihenfolge der beiden Zitatblöcke, der behauptete Titel, die Geltung der Konkurrenz und die Reihenfolge der Quellhinweise vollständig gekreuzt. Das ergibt 32 Paare bzw. 64 Eingaben und 1.024 Signalwelten pro Familie und Arm. Die Quellenhinweise, die konkurrierende Geltung und die 16 Signalwelten je Eingabe stammen aus der bestehenden Belegstellen-Auswertung. Ein Klarstellungsabruf liefert genau eine vollständige Passage. Alle Arme verwenden dieselben Sollwerte für Geltung und Protokollsignale wie das [frühere Belegstellen-Audit](2026-12-31-rw-10-sortierbahn-klarstellungsbelege.md#festlegung-vor-dem-versuch).

**Vergleich.** Die beiden strukturierten Referenzen kennen die Funktion beider Zitatblöcke. Eine Referenz übernimmt den eindeutigen Solltitel. Die andere setzt zusätzlich dessen Übereinstimmung mit dem behaupteten Titel voraus. Die eingefrorene Präfixregel aus dem [vorigen Versuch](2026-12-31-rw-10-sortierbahn-aussagezuordnung.md) erhält die vollständige Passage. Die Blockregel extrahiert genau zwei Zeilen mit je genau einer Kernaussage in `»…«` und betrachtet die Wörter des übrigen Zeilentexts. Sie verwendet die Signalformen `übernimmt`, `übernehmen`, `vermerkt` und `vermerken`. Die Satzregel verwendet dieselben Signale, wertet aber nur Sätze aus, die den vollständigen Namen der ausfertigenden Stelle enthalten. Hier trennt der Punkt die Rahmensätze. Beide neuen Regeln verlangen in jedem Block genau eine erkannte Funktion und im Dokument genau eine Festlegung und eine berichtete Vermutung. Bei mehrdeutigen oder fehlenden Zuordnungen enthalten sie sich. Dieselbe Schlüssel- und Titelprüfung wie im bisherigen Audit bleibt aktiv. Die Regel erhält die unannotierte Passage. Split und Sollannotation dienen nur der Auswertung. Die Transfertexte werden nach der Festlegung für diese Messung nicht zum Anpassen der Regeln verwendet.

**Erfolgskriterien.** Ein Paar ist vollständig zugeordnet, wenn in beiden Fassungen beide Zitate die richtige Funktion und den richtigen Titel erhalten. Ein Paar ist vollständig entschieden, wenn beide Fassungen den richtigen Bezug übernehmen oder bei einem unzutreffend behaupteten Titel offenlassen. Bei der strukturierten Referenz ohne Titelprüfung ist der Sollbezug in beiden Fassungen maßgeblich. Jeder vollständig zugeordnete Paarfall soll auch vollständig entschieden sein. Zusätzlich zählen richtige und unbelegte Bezüge und Endauswahlen, ausgelassene belegbare Endauswahlen und Klarstellungsabrufe. Die Reihenfolge- und Positionsvarianten sollen je Arm und Familie dieselben Zählwerte ergeben. Vor der Regelauswertung werden Wortgleichheit, Paarinvarianten und die strukturierten Sollwerte geprüft. Bei vollständigem Abruf soll jeder Regelarm 256 passende Klarstellungsanfragen ausführen und keine unnötigen Anfragen stellen.

Die vorab erwarteten Werte pro Familie sind als vollständig zugeordnete Paare von 32, belegte und unbelegte Endauswahlen angegeben. Die Satzregel soll die Präfixregel im Transfer beim ersten Wert übertreffen und in keinem Transferarm unbelegte Auswahlen hinzufügen. Ein verbleibender Abstand zur titelgeprüften Referenz zeigt den Anteil, den diese einfache Regel auf dem gewählten Transfer nicht abdeckt.

| Familie | Strukturierte Referenz | Mit Titelprüfung | Präfixregel | Blockregel | Satzregel |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rüstbuch · Entwicklung | 32 / 256 / 0 | 32 / 128 / 0 | 0 / 0 / 0 | 32 / 128 / 0 | 32 / 128 / 0 |
| Schichtmappe · Entwicklung | 32 / 256 / 0 | 32 / 128 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 32 / 128 / 0 |
| Prüfjournal · Transfer | 32 / 256 / 0 | 32 / 128 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 32 / 128 / 0 |
| Freigabeblatt · Transfer | 32 / 256 / 0 | 32 / 128 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread und ohne Training, voraussichtlich unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Eine fehlerhafte Paar- oder Referenzprüfung beendet den Vergleich. Abweichungen der Regelarme werden untersucht und berichtet. Ein zweiter Hash-Seed und die Regressionstests verwenden dasselbe Limit.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_quote_scope_audit.py
```

## Hauptlauf auf KEKS

Festlegung und Korpus liegen im Checkpoint `d83f2df`. Das [Versuchsskript](../../../rw10_sorter_quote_scope_audit.py) erzeugt 128 Paare, 256 Eingaben und 4.096 Signalwelten pro Arm. Der Hauptlauf dauerte 0,17 s bei 22.400 KiB Spitzen-RSS. Die SHA-256-Prüfsumme des Korpus lautet `884fecbc9aa5c0257669e44db9f94f6c41e229e58e53da54be7d6f517074c319`. Alle 20 Vergleiche nach Familie und Arm entsprachen den vorab festgelegten Werten. Vollständig richtige Zuordnungen und vollständig richtige Entscheidungen stimmten in allen 20 Vergleichen überein. Kein Arm erzielte unbelegte oder falsche Endauswahlen. Die drei Regelarme riefen jeweils 256 passende Klarstellungen ab. Rahmenposition, Zitatreihenfolge und Quellreihenfolge hatten bei gleichem behaupteten Titel und gleicher Konkurrenzgeltung keinen Einfluss auf die Zählwerte.

| Arm | Vollständige Paare Entwicklung / 64 | Vollständige Paare Transfer / 64 | Richtige Bezüge / 256 | Belegte Endauswahlen / 1.024 | Ausgelassene belegbare Endauswahlen | Unbelegte Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 64 | 64 | 256 | 1.024 | 0 | 0 |
| Strukturierte Referenz mit Titelprüfung | 64 | 64 | 128 | 512 | 512 | 0 |
| Präfixregel | 0 | 0 | 0 | 0 | 1.024 | 0 |
| Blockregel | 32 | 0 | 32 | 128 | 896 | 0 |
| Satzregel | 64 | 32 | 96 | 384 | 640 | 0 |

Im Prüfjournal reicht der Satz mit der ausfertigenden Stelle auch bei neuer Wortstellung für 32/32 vollständige Paare. Die Satzregel gewinnt dort 128 belegte Endauswahlen gegenüber den beiden anderen Textregeln. Im Freigabeblatt enthält ein Satz über eine offene Frage im Entwurf sowohl `übernimmt` als auch `vermerkt` und nennt dieselbe Stelle wie die aktuelle Festlegung. Die Regel enthält sich bei allen Fassungen, selbst wenn ein anderer Satz im Zitatblock die aktuelle Entscheidung ausdrücklich formuliert. Dort fehlen 128 Endauswahlen gegenüber der titelgeprüften Referenz. Weitere 512 Auswahlen liegen wegen unpassender Titel im Antwortvorschlag außerhalb der gemeinsamen Übernahmebedingung. Die Titelprüfung lässt sich damit von der fehlenden Zuordnung zum Zitat getrennt bewerten.

Die Fallzahlen umfassen Permutationen von vier Textfamilien. Pro Transferfamilie gibt es genau ein Paar von Rahmensätzen. Die Messung belegt eine Grenze der satzlokalen Regel bei dieser Konstruktion. Wie oft sie in anderen Dokumenten auftritt und ob ein Modell sie besser behandelt, bleibt offen. Der explizite Stellenname, die Zeilenstruktur und die bekannte Kernaussage sind kontrollierte Eingabehilfen.

## Wiederholung und Regressionstests

Die Läufe mit `PYTHONHASHSEED=0` und `PYTHONHASHSEED=1` ergaben identische Ausgaben. Der zweite Lauf dauerte 0,18 s bei 22.016 KiB Spitzen-RSS. Das vorherige Audit zur Aussagezuordnung bestand in 0,16 s bei 22.228 KiB. Alle 23 Sortierbahn-Tests und 14 Wordform-Vorschautests bestanden in 0,07 s bei 16.256 KiB bzw. 0,05 s bei 15.744 KiB Spitzen-RSS.

```bash
timeout -k 2s 30s .venv/bin/python -B rw10_sorter_statement_attribution_audit.py
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Folgerung für den nächsten Versuch

Der wiederholte Fehler im Freigabeblatt lässt sich plausibel mit einer kleinen Regel für die zeitliche Geltung erklären. Prüfe, ob eine Regel zur Unterscheidung früherer Fragen und aktuell gültiger Entscheidungen auch bei neuen Satzformen trägt. Verwende das Freigabeblatt für die Entwicklung und halte neue Familien für die Messung zurück. Ergänze Kontrollen mit einer noch offenen aktuellen Frage und einer früher verbindlichen, inzwischen aufgehobenen Festlegung. Bei gleicher Titelprüfung und gleichem Zugriff soll die neue Regel mehr vollständige Paare als die Satzregel richtig entscheiden und null unbelegte Endauswahlen erzielen. Ein lokales Modell ist als Vergleich für die Zuordnungsentscheidung sinnvoll, wenn gegenüber dieser stärkeren Regel auf unabhängigen Familien eine reproduzierbare Lücke bleibt. Die Fallfamilien sollten dafür frühere Aussagefunktion, aktuelle Geltung und Quellenidentität als getrennte Ursachen prüfen.
