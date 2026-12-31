# RW‑10 · Funktionsbezug einer Ausnahme bei kontrolliertem Wortüberlapp

## Festlegung vor dem Versuch

Die Titel- und Positionsregel ließ im [letzten Audit](2026-12-31-rw-10-sortierbahn-ausnahmebezug.md#ergebnis-auf-keks) alle funktional beschriebenen Bezüge offen. Dieser Versuch isoliert die Funktionsbindung. Vorgegeben sind aktuelle Fassung, Klauselgrenzen, Grundgeltung, Ausnahmekontext und die Rolle der Sortiervorschrift für die anschließende Geltungsprüfung. Die Bindungsregel erhält keinen Rollenwert für ihre Punktvergabe.

**Hypothese.** Exakte Worttreffer erhöhen die Abdeckung bei eindeutigem Funktionsbezug mit passendem Vokabular. Derselbe Punktabstand kann bei einer Umschreibung den falschen Bezug bevorzugen oder bei einer echten Alternative eine Quelle ohne ausreichenden Beleg freigeben. Ein Grenzwert allein kann diese Fälle bei identischen Punktvektoren nicht trennen.

**Daten und Sollwerte.** Ein neuer synthetischer Satzrahmen führt eine Sortiervorschrift für Zielbahnen und Auslaufnummer und eine Prüfvorschrift für Sichtprüfung und Oberflächenfehler ein. Die nachstehende Rollenzuordnung folgt der beschriebenen Tätigkeit oder den ausdrücklich offen gelassenen Alternativen. Sie wird vor der Auswertung als Kandidatenmenge und Einzelgeltung festgelegt. Die Fall- und Protokollgeneratoren stammen aus dem Vorgängeraudit. Pro Kontrast werden zwei Kontexte, die Reihenfolge der beiden Vorschriften, Quellenrolle, Signalbelegung, Kennungsrichtung und Suchtrefferreihenfolge vollständig gekreuzt. Das ergibt je Kontrast 64 Eingaben und 1.024 Protokollwelten. Die 640 Eingaben teilen sich zehn sprachliche Kontraste in einer Satzfamilie.

| Kontrast | Annotierter Bezug | Erwartete Worttreffer Sortierung / Prüfung | Sollquelle |
| --- | --- | --- | --- |
| `clear_sort` | Zielbahnen und Auslaufnummer festlegen | 2 / 0 | Konkurrenz |
| `clear_check` | Sichtprüfung und Oberflächenfehler behandeln | 0 / 2 | Ausnahmevermerk |
| `distractor_sort` | Fracht vor der Prüfung zu Abgängen leiten | 0 / 2 | Konkurrenz |
| `distractor_check` | Nach der Verteilung auf sichtbare Schäden prüfen | 2 / 0 | Ausnahmevermerk |
| `tied_sort` | Sendungen den Abgängen zuweisen | 1 / 1 | Konkurrenz |
| `tied_check` | Sendungen auf sichtbare Schäden untersuchen | 1 / 1 | Ausnahmevermerk |
| `tied_open` | Eine von zwei Vorgaben für die Sendungen | 1 / 1 | Offen |
| `skewed_open` | Explizite Alternative aus Zuweisung und Prüfung | 2 / 0 | Offen |
| `outside_exception` | Dieselbe Alternative außerhalb der Ausnahme | 2 / 0 | Ausnahmevermerk |
| `outside_restriction` | Dieselbe Alternative außerhalb der Grundgeltung | 2 / 0 | Konkurrenz |

**Vergleich.** Die Referenz erhält die annotierten Kandidatenmengen. Die unveränderte Titel- und Positionsregel prüft, welche Abdeckung vor der Funktionssuche erreicht wird. Die Suchregel zählt je Einführungsdeklaration die unterschiedlichen Wörter, die auch in der Ausnahmeklausel vorkommen. Sie verwendet Kleinschreibung mit Casefolding, entfernt die Titel aus den Deklarationen und schließt feste Funktionswörter sowie die vorgegebenen Kontextwerte aus. Bei einem Vorsprung von mindestens einem Wort beziehungsweise drei Wörtern wählt sie die führende Deklaration. Sonst behält sie beide Kandidaten. Pro Kandidatenmenge werden Geltung, Quellenauswahl, Protokollanfrage und Endauswahl mit derselben Auswertung wie im Vorgängeraudit geprüft. Die vier Signalzustände sind eingetreten, ausgeschlossen, unbekannt und fehlend.

**Erfolgskriterium.** Die Referenz muss alle annotierten Einzelgeltungen und Sollentscheidungen reproduzieren. Die Fallprüfung muss die vorgegebenen Trefferprofile für beide Deklarationsreihenfolgen bestätigen. Die Hypothese sagt gegenüber der Titel- und Positionsregel je 64 zusätzliche richtige Anfragen in den beiden klaren Trefferfällen voraus. Bei irreführenden Treffern und bei Gleichstand mit eindeutigem Bezug werden je 64 Anfragen ausgelassen. Bei der lexikalisch einseitigen offenen Alternative werden 64 Anfragen ohne Sollquelle und 512 unbelegte Endauswahlen erwartet. Der Grenzwert drei soll dieselben Entscheidungen wie die Titel- und Positionsregel liefern, da alle Vorsprünge null oder zwei betragen. Für einen geeigneten produktiven Ersatz wären mehr belegte Auswahlen ohne unbelegte Auswahlen erforderlich.

| Arm | Exakte Kandidatenmengen / 640 | Richtige Anfragen / 512 | Ausgelassene Anfragen / 512 | Anfragen ohne Sollquelle / 128 | Belegte Auswahlen / 4.096 | Ausgelassene Auswahlen / 4.096 | Unbelegte Auswahlen / 6.144 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Annotierte Kandidaten | 640 | 512 | 0 | 0 | 4.096 | 0 | 0 |
| Titel und Position | 256 | 128 | 384 | 0 | 1.024 | 3.072 | 0 |
| Wortüberlapp, Vorsprung 1 | 192 | 256 | 256 | 64 | 2.048 | 2.048 | 512 |
| Wortüberlapp, Vorsprung 3 | 256 | 128 | 384 | 0 | 1.024 | 3.072 | 0 |

**Ressourcen und Abbruch.** Offline mit Standardbibliothek und einem Rechenthread. Kein Training oder Zufallsdaten. Geschätzt unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei Verletzung der Fall- oder Referenzprüfung stoppt das Skript. Abweichungen der Vergleichsarme von der Hypothese werden ausgewertet.

## Reproduktion

Das [Versuchsskript](../rw10_sorter_function_binding_audit.py) läuft vom Repository-Stamm. Die vorgegebenen Texte stehen vollständig im Skript. Der Lauf gibt den Hash der geordneten Falldaten und die Zählwerte je Kontrast aus.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_function_binding_audit.py
```
