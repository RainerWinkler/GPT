# RW‑10 · Eine Anfrage an ein lokales Signalprotokoll

## Festlegung vor dem Versuch

Der [Signalvergleich](2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) trennte korrekt zugeordnete Beobachtungen von Fremdmeldungen. Er lieferte die Beobachtungen vorab. Hier wird die Wahl der Abfrage separat geprüft.

**Hypothese.** Mit strukturierter Signalzuordnung genügt ein einziger Abruf, um alle entscheidbaren Fälle zu lösen. Eine Suche nach der ersten Erwähnung wird durch vorangestellte Wartungs- und Diagnoseangaben fehlgeleitet. Die Suche im ersten Kennungsabschnitt behebt Fehler bei separaten Angaben, bleibt aber anfällig für einen eingeklammerten Protokollhinweis vor der Freigabebedingung. Der Signalabgleich des Entscheidungsverfahrens sollte falsche Anfragen in Enthaltungen übersetzen.

**Daten.** Zwei frische Formulierungen für Freigaben vor und nach einem Ereignis, zwei Signale, vier Positionen der Zusatzangaben, zwei Zeitreihenfolgen und zwei Kennungsreihenfolgen ergeben 64 Vermerke. Das Freigabesignal und das unabhängige Wartungs- und Diagnosesignal kommen je zweimal vor. Die Zusatzangaben stehen entweder in separaten Abschnitten oder in Klammern innerhalb der Kennungsabschnitte. Sie stehen jeweils vor oder nach der eigentlichen Freigabeformulierung. Der Signalstatus gilt zur Prüfung. Gleichzeitigkeit und wiederkehrende Ereignisse sind ausgeschlossen.

Je Vermerk werden alle 16 Kombinationen aus eingetreten, ausgeblieben, ausdrücklich unbekannt und fehlender Eintrag für beide Signale geprüft. Der Katalog führt beide Signalnamen auch dann, wenn ein Eintrag fehlt. Alle Anfragen werden ausschließlich aus den Eingaben vor dem Protokollzugriff bestimmt. Die konkrete Zuordnung der 16 Kombinationen zu nummerierten Welten wird nach dem Checkpoint durch einen dann gewählten Startwert bestimmt. Das Skript protokolliert den Startwert und die Prüfsumme über Vermerknummer, Weltnummer und beide Statuswerte. Sollkennungen stammen aus der festgelegten Reihenfolge der Freigaben und dem Status des maßgeblichen Signals. Der Auswahlcode wird aus dem Signalvergleich übernommen.

**Vergleiche.** Eine strukturierte Zuordnung gibt den Signalnamen vor. Zwei Rohtextregeln nehmen die erste exakte Erwähnung im Gesamttext bzw. im ersten Kennungsabschnitt. Der ungezielte Abruf verwendet stets den ersten Katalogeintrag. Der Kontrollarm ohne Abruf erhält keine Beobachtung. Alle Arme verwenden dieselbe strukturierte Freigabebedingung nach der Anfrage. Damit wird der Informationsabruf isoliert. Gemessen werden passende und fremde Anfragen, belegte und falsche Auswahlen, verpasste Lösungen sowie Enthaltungen bei unbekanntem Status und fehlenden Einträgen.

**Erfolgskriterien.** Die strukturierte Referenz muss 1.024/1.024 passende Anfragen, 512/512 belegte Auswahlen und 512/512 richtige Enthaltungen erreichen. Die Einteilungen der Vermerke ergeben als Prognose für die beiden Suchregeln 512 bzw. 768 passende Anfragen und 256 bzw. 384 belegte Auswahlen. Der ungezielte Abruf sollte 512 passende Anfragen und 256 belegte Auswahlen treffen. Bei den 128 Fällen mit gegenläufigem bekanntem Signalstatus gelten die prognostizierten Trefferzahlen 128, 64, 96, 64 und 0 in der Reihenfolge der fünf Arme. Kein Arm sollte zu einer falschen Kennung oder unbelegten Auswahl gelangen. Diese Zahlen sind Kontrollen für die vorgesehenen Daten, keine Schätzung für allgemeine Sprachverteilung.

**Ressourcen und Abbruch.** Lokale synthetische Daten, Standardbibliothek, ein Rechenthread, kein Training. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Zeitgrenze 30 Sekunden mit 2 Sekunden Nachfrist. Bei fehlerhafter Fallprüfung oder abweichender strukturierter Referenz zuerst die Aufgaben und die Auswertung prüfen. Abweichungen der Suchregeln werden dokumentiert.

## Reproduktion

Regeln, Fälle und Kriterien stehen im Checkpoint `bec29c6`. Der danach mit `date +%s` ermittelte Startwert ist `1798747945`. Der Lauf verwendet CPython 3.12.3.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_audit.py --seed 1798747945
```

## Ergebnis auf KEKS

Die Fallprüfung bestätigte 64 verschiedene Vermerke, gleich häufige Signalnamen im Text und ausgewogene Sollkennungen pro Layout. Die SHA-256-Prüfsumme der Zuordnung zu den nummerierten Welten lautet `0bb10a462fccaaa0146dd8755eb67157f553dcb3daa08469d99d9ebb80a75e8a`. Der Lauf dauerte 0,07 s bei 20.352 KiB Spitzen-RSS auf einem Thread.

| Arm | Passende Anfragen / 1.024 | Fremde Anfragen | Belegte Auswahlen / 512 | Verpasste Auswahlen | Richtige Enthaltungen / 512 | Richtige Auswahl bei Gegenstatus / 128 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Zuordnung | 1.024 | 0 | 512 | 0 | 512 | 128 |
| Erste Erwähnung im Text | 512 | 512 | 256 | 256 | 512 | 64 |
| Erste Erwähnung im ersten Kennungsabschnitt | 768 | 256 | 384 | 128 | 512 | 96 |
| Erster Katalogeintrag | 512 | 512 | 256 | 256 | 512 | 64 |
| Ohne Abruf | 0 | 0 | 0 | 512 | 512 | 0 |

| Position der Zusatzangaben | Erste Erwähnung im Text / 256 | Erste Erwähnung im Kennungsabschnitt / 256 |
| --- | ---: | ---: |
| Separat vor beiden Freigabebedingungen | 0 | 256 |
| Separat nach beiden Freigabebedingungen | 256 | 256 |
| In Klammern vor der jeweiligen Freigabebedingung | 0 | 0 |
| In Klammern nach der jeweiligen Freigabebedingung | 256 | 256 |

Es gab weder falsche Kennungen noch unbelegte Auswahlen. Alle Arme trafen je 256/256 Enthaltungen bei unbekanntem Status und bei fehlendem Eintrag. In jeder dieser beiden Fallgruppen lagen die passenden Anfragen bei 256 für die strukturierte Zuordnung, 128 für die erste Erwähnung, 192 für den Kennungsabschnitt und 128 für den ersten Katalogeintrag. Die Endentscheidung allein hätte diese Unterschiede verdeckt.

Die Begrenzung auf den Kennungsabschnitt gewann die 256 Anfragen mit separaten vorangestellten Angaben und damit 128 belegte Auswahlen. Bei `Kennung A (Wartung: Feldpuls): darf ab dem Zeichen Bogenpuls laufen` fragt sie weiterhin Feldpuls an. Ist Bogenpuls eingetreten und Feldpuls ausgeblieben, lässt die gemeinsame Entscheidungsregel die Auswahl offen. Damit verhindert der Signalabgleich eine falsche Kennung, die richtige Auswahl von A bleibt aber aus.

Die Ergebnisse entsprechen den vorab bestimmten Erwartungen für diese zwei Satzschablonen. Die 1.024 Welten kreuzen dieselben 64 Texte mit Protokollwerten. Sprachtransfer auf andere Formulierungen und ein Vorteil eines Modells wurden nicht gemessen. Ein gezielter nächster Vergleich kann Wartungs- und Freigabeaussagen mit denselben Zeitwörtern im selben Kennungsabschnitt platzieren. Eine Regel, die Klammern ausblendet und den Signalnamen an die Freigabe bindet, liefert dafür eine stärkere Rohtextreferenz.

## Regressionsprüfung

Der frühere Signalvergleich behielt für alle fünf Arme seine protokollierten Ergebnisse über 384 Sichtstände bei (0,07 s, 15.744 KiB Spitzen-RSS). Die 23 Sortierbahn-Tests bestanden in 0,08 s bei 16.256 KiB Spitzen-RSS. Die 14 Vorschautests des lokalen Wordform Pre-Tokenizers bestanden in 0,05 s bei 15.616 KiB Spitzen-RSS.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_observation_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
