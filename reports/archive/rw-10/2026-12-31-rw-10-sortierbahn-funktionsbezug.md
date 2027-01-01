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

Das [Versuchsskript](../../../rw10_sorter_function_binding_audit.py) läuft vom Repository-Stamm. Die vorgegebenen Texte stehen vollständig im Skript. Der Lauf gibt den Hash der geordneten Falldaten und die Zählwerte je Kontrast aus.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_function_binding_audit.py
```

### Erster Lauf und Korrektur

Der Lauf von Kriterien-Checkpoint `41ca14c` endete vor der Auswertung nach 0,10 s bei 20.352 KiB Spitzen-RSS in der Fallprüfung. Das gemeinsame Rahmenwort „Bereich“ verursachte beim ersten klaren Sortierbezug einen dritten Treffer. Die Einführungsdeklaration verwendet für den vorgegebenen Kontext jetzt „in Zone … unter …“. Der korrigierte Lauf folgt der vorab festgelegten Auswertung.

## Ergebnis auf KEKS

Die korrigierte Fallprüfung bestätigte 640 unterschiedliche Eingaben und 320 Trefferreihenfolgepaare. Für jeden Arm wurden 10.240 Protokollwelten ausgewertet. Das Skript lief 0,19 s bei 25.108 KiB Spitzen-RSS. Der SHA-256-Wert der geordneten Falldaten lautet `db333ae4c4521c586a16303bfde80cc904abda7de13b80d245f297d7b6ecab2e`.

| Arm | Exakte Kandidatenmengen / 640 | Richtige Anfragen / 512 | Ausgelassene Anfragen / 512 | Anfragen ohne Sollquelle / 128 | Belegte Auswahlen / 4.096 | Ausgelassene Auswahlen / 4.096 | Unbelegte Auswahlen / 6.144 | Korrekte Enthaltungen / 6.144 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Annotierte Kandidaten | 640 | 512 | 0 | 0 | 4.096 | 0 | 0 | 6.144 |
| Titel und Position | 256 | 128 | 384 | 0 | 1.024 | 3.072 | 0 | 6.144 |
| Wortüberlapp, Vorsprung 1 | 192 | 256 | 256 | 64 | 2.048 | 2.048 | 512 | 5.632 |
| Wortüberlapp, Vorsprung 3 | 256 | 128 | 384 | 0 | 1.024 | 3.072 | 0 | 6.144 |

Die Referenz erfüllte sämtliche Sollwerte. Die Suchregel mit Vorsprung eins gewann gegenüber der Titel- und Positionsregel in den zwei klaren Fällen je 64 Anfragen und 512 belegte Auswahlen. Bei beiden irreführenden Treffern setzte sie je 64 falsche Einzelgeltungen. Daraus folgten jeweils 64 ausgelassene Anfragen, weil anschließend entweder beide oder keine Quelle als anwendbar galt. Bei den zwei Gleichständen mit eindeutigem Bezug blieb die Einzelgeltung unbekannt, ebenfalls mit je 64 ausgelassenen Anfragen. Es gab in allen Armen null Anfragen an die falsche Quelle bei eindeutiger Sollquelle und null falsche oder zufällig richtige Kennungen in Welten mit belegbarer Sollauswahl.

Bei der ausgewogenen offenen Alternative enthielt sich die Suchregel mit Vorsprung eins in allen 1.024 Welten. Die einseitige offene Alternative hatte denselben Überlappungsvektor `(2, 0)` wie der richtige Sortierbezug und der irreführende Prüfbezug. Dort schloss die Regel den Ausnahmevermerk aus und fragte 64-mal die Konkurrenz ohne eindeutige Sollquelle ab. Daraus entstanden alle 512 unbelegten Auswahlen. Außerhalb der Ausnahme beziehungsweise Grundgeltung ließen beide Lesarten dieselbe Geltung zu. Die beiden Kontrollfälle ergaben zusammen bei allen Armen 1.024 belegte Auswahlen, obwohl die Suchregel mit Vorsprung eins je den zweiten zulässigen Kandidaten ausließ.

Der strenge Vorsprung von drei bestätigte den vorhergesagten Abdeckungsverlust und reproduzierte die Titel- und Positionsregel je Kontrast. Jeder Grenzwert, der den beobachteten Vorsprung von zwei für die klaren Fälle akzeptiert, akzeptiert ihn auch für die gleich bewertete offene Alternative. Die Regel verfehlt damit das Kriterium für zusätzliche belegte Auswahlen ohne unbelegte Auswahlen. Die vielen Weltvarianten überprüfen die Wirkung entlang der Protokollkette. Die Aussage über Sprache beruht auf einer synthetischen Satzfamilie mit zwei eingeführten Vorschriften und vorgegebenen Klauseln. Die Übertragbarkeit auf reale Handbücher bleibt offen.

Als nächstes lässt sich der sprachliche Geltungsbereich einer Alternative isolieren. Ein kleiner Vergleich kann vorgegebene Alternativebenen gegen eine Regel für sichtbare Koordinationsmarker prüfen. Neue Satzpaare sollen zwei mögliche Vorschriften und zwei Alternativen innerhalb derselben Funktionsbeschreibung bei ähnlichem Wortüberlapp gegenüberstellen. Damit lässt sich messen, ob die Erkennung echter Alternativen die beobachteten unbelegten Auswahlen verhindert und wie viele klare Bezüge sie offen lässt.

## Regressionsprüfung

Das Vorgängeraudit zum Ausnahmebezug reproduzierte die Zählwerte und beide Datensatz-Hashes in 0,25 s bei 27.636 KiB Spitzen-RSS. Alle 23 Sortierbahn-Tests bestanden in 0,07 s bei 16.256 KiB Spitzen-RSS. Alle 14 Wordform-Vorschautests bestanden in 0,05 s bei 15.616 KiB Spitzen-RSS. Die Reproduktion verwendet dieselben Umgebungsvariablen wie der Hauptlauf.

```bash
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_exception_binding_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
