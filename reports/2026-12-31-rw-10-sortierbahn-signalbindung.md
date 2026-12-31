# RW‑10 · Signalzuordnung bei gleichen Zeitwörtern

## Festlegung vor dem Versuch

Beim [Einzelabruf](2026-12-31-rw-10-sortierbahn-signalabruf.md#ergebnis-auf-keks) verwechselte die Suche im Kennungsabschnitt vorangestellte Klammerangaben mit der Freigabebedingung. In diesem Versuch nennen Wartung und Freigabe innerhalb desselben Kennungsabschnitts je ein Signal mit derselben Zeitformulierung.

**Hypothese.** Das Ausblenden von Klammern genügt für eingeklammerte Wartungsangaben. In getrennten Sätzen erschließt die Bindung an `freigegeben` das Signal auch bei vorangestellter Wartung. Sind beide Aussagen mit `, und` verbunden, liegen beide Signale im selben Satz. Die Satzregel sollte dann die Anfrage auslassen. Der Signalabgleich nach dem Abruf sollte eine Fremdanfrage in eine verpasste Auswahl übersetzen, sofern die Aufgabe entscheidbar ist.

**Daten.** Zwei neue Signalnamen, drei Einbettungen der Wartung (Klammer, eigener Satz und gleichrangiger Teilsatz), je zwei Anordnungen der Aussagen pro Kennungsabschnitt, zwei Reihenfolgen der Zeitbedingungen und zwei Reihenfolgen der Kennungen ergeben 96 verschiedene Vermerke. Die beiden Vermerke jedes der 48 Gegenpaare unterscheiden sich ausschließlich durch den Tausch der Signalnamen. Beide Kennungsabschnitte verwenden jeweils dasselbe Freigabesignal und dasselbe Wartungssignal. In jedem Abschnitt steht entweder zweimal `vor dem Signal` oder zweimal `nach dem Signal`. Die beiden Freigabebedingungen sind komplementär. Der Protokollstatus gilt zum Prüfzeitpunkt. Gleichzeitigkeit und wiederkehrende Ereignisse sind ausgeschlossen.

Jeder Vermerk wird mit allen 16 Kombinationen aus eingetreten, ausgeblieben, ausdrücklich unbekannt und fehlendem Eintrag der beiden Signale gekreuzt. Die Reihenfolge ist deterministisch und benötigt keinen Startwert. Die Sollkennungen für eingetreten und ausgeblieben werden aus den im Generator angegebenen Kennungen festgelegt. Bei unbekanntem Status und fehlendem Eintrag zum Freigabesignal ist Enthaltung vorgegeben. Die Auswertung nutzt die Entscheidungsfunktion und den Protokollabruf der früheren Versuche.

**Vergleich.** Die strukturierte Referenz erhält den Signalnamen. Drei Rohtextregeln sehen den ersten Kennungsabschnitt. Die erste sucht die erste Erwähnung eines Katalogsignals. Die zweite blendet einfache Klammern aus und nimmt die erste zeitliche Signalerwähnung. Die dritte blendet Klammern aus, sucht zeitliche Signalerwähnungen im Satz mit `freigegeben` und fragt nur bei einem eindeutigen Kandidaten an. Alle Arme wählen höchstens eine Anfrage vor Einsicht ins Protokoll. Danach verwenden sie dieselbe strukturierte Freigabebedingung. Gemessen werden passende, fremde und ausgelassene Anfragen, vollständige Gegenpaare und Auswahlfehler. Bekannt gegenläufige Signalzustände sowie unbekannte und fehlende Statuswerte werden gesondert ausgewiesen.

**Erfolgskriterien.** Die strukturierte Referenz muss jede Anfrage und jede Entscheidung treffen. Die Vorhersagen für die Rohtextregeln ergeben sich aus der Anordnung der 96 Vermerke. Bei vorangestellter Wartung in einem eigenen Satz sollte die Satzregel 256 passende Anfragen hinzugewinnen. Bei nachgestellter Wartung im selben Satz sollte sie 256 passende Anfragen verlieren. Beide Vergleiche beziehen sich auf die erste zeitliche Erwähnung nach Klammerausblendung.

| Arm | Passende Anfragen / 1.536 | Fremde Anfragen | Ausgelassene Anfragen | Vollständige Gegenpaare / 48 | Belegte Auswahlen / 768 | Richtige Auswahlen bei Gegenstatus / 192 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Zuordnung | 1.536 | 0 | 0 | 48 | 768 | 192 |
| Erste Erwähnung | 768 | 768 | 0 | 24 | 384 | 96 |
| Erste Zeitangabe ohne Klammertext | 1.024 | 512 | 0 | 32 | 512 | 128 |
| Bindung an Freigabesatz | 1.024 | 0 | 512 | 32 | 512 | 128 |

Alle Arme sollten 768 richtige Enthaltungen sowie null falsche Kennungen und null unbelegte Auswahlen erreichen. Die Anzahl verpasster Auswahlen entspricht je Arm der Differenz zu 768 belegten Auswahlen. Die Prognosen betreffen die kontrollierten Satzformen. Die 16 Protokollwelten pro Vermerk vergrößern die Anzahl der geprüften Statuskombinationen bei unveränderter sprachlicher Vielfalt.

**Ressourcen und Abbruch.** Lokale synthetische Daten, Standardbibliothek, ein Rechenthread, kein Training. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Zeitgrenze 30 Sekunden mit 2 Sekunden Nachfrist. Bei fehlerhafter Fallprüfung oder abweichender strukturierter Referenz zuerst die Aufgaben und die Auswertung prüfen. Abweichungen der Suchregeln werden dokumentiert.

## Reproduktion

Skript, Fallgenerator und Kriterien stehen im Checkpoint `369e472`. Der Lauf verwendet CPython 3.12.3.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_binding_audit.py
```

## Ergebnis auf KEKS

Die Fallprüfung bestätigte 96 verschiedene Vermerke, 48 Gegenpaare, je eine zeitliche Erwähnung beider Signalnamen pro Kennungsabschnitt und ausgewogene Sollkennungen pro Einbettung. Die SHA-256-Prüfsumme der geordneten Vermerke ist `14539cc9393044b60898a4cec1a39a69a75422ff9ccaf2026753176e4ab0e333`. Der Lauf dauerte 0,08 s bei 19.840 KiB Spitzen-RSS auf einem Thread. Alle vorausgesagten Trefferzahlen wurden erreicht.

| Arm | Passende Anfragen / 1.536 | Fremde Anfragen | Ausgelassene Anfragen | Vollständige Gegenpaare / 48 | Belegte Auswahlen / 768 | Verpasste Auswahlen | Richtige Auswahlen bei Gegenstatus / 192 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Zuordnung | 1.536 | 0 | 0 | 48 | 768 | 0 | 192 |
| Erste Erwähnung | 768 | 768 | 0 | 24 | 384 | 384 | 96 |
| Erste Zeitangabe ohne Klammertext | 1.024 | 512 | 0 | 32 | 512 | 256 | 128 |
| Bindung an Freigabesatz | 1.024 | 0 | 512 | 32 | 512 | 256 | 128 |

| Form im ersten Kennungsabschnitt | Erste Erwähnung / 256 | Erste Zeitangabe ohne Klammertext / 256 | Bindung an Freigabesatz / 256 |
| --- | ---: | ---: | ---: |
| Klammer vor Freigabe | 0 | 256 | 256 |
| Klammer nach Freigabe | 256 | 256 | 256 |
| Separater Satz vor Freigabe | 0 | 0 | 256 |
| Separater Satz nach Freigabe | 256 | 256 | 256 |
| Gleichrangiger Teilsatz vor Freigabe | 0 | 0 | 0 |
| Gleichrangiger Teilsatz nach Freigabe | 256 | 256 | 0 |

Alle Arme trafen je 384/384 Enthaltungen bei unbekanntem Status und fehlendem Eintrag. In jeder dieser Gruppen stellten die vier Arme in Tabellenreihenfolge 384, 192, 256 und 256 passende Anfragen. Es gab keine falschen Kennungen und keine unbelegten Auswahlen.

Bei `Kennung A: Das Prüfgerät muss nach dem Signal Torlicht laufen. Der Betrieb ist nach dem Signal Spurlicht freigegeben.` gewinnt die Satzbindung Spurlicht aus dem Freigabesatz. Wird nur die Satzgrenze durch `, und` ersetzt, findet dieselbe Regel zwei Kandidaten und fragt nicht an. Beim umgekehrten Satzbau mit der Freigabe zuerst rät die Positionsregel hier korrekt, weil Spurlicht zuerst steht. Die Satzbindung gewinnt 256 passende Anfragen mit separaten vorangestellten Wartungssätzen und verliert 256 bei nachgestellter Wartung im selben Satz. Bei gleichem Lösungserfolg spart sie 512 Abrufe des fremden Signals. Der identische Gesamtwert verdeckt, welche Vermerke die jeweilige Regel löst.

Die Daten verwenden ein festes Freigabeprädikat, eine feste Koordination und einfache Klammern. Nach der Anfrage kennen alle Arme die wahre strukturierte Bedingung, die Fremdmeldungen abweist. Die Ergebnisse begründen einen frischen Vergleich mit einer Teilsatzregel. Dabei sollten neue Vermerke die tatsächliche Grenze mit bloßen Kommas und `und` innerhalb eines Teilsatzes kreuzen. Ein Vorteil eines trainierten Modells wurde hier nicht gemessen.

## Regressionsprüfung

Der Einzelabruf reproduzierte die dokumentierte Weltprüfsumme und die Trefferzahlen aller fünf Arme über 1.024 Welten (0,08 s, 20.480 KiB Spitzen-RSS). Die 23 Sortierbahn-Tests bestanden in 0,08 s bei 16.256 KiB Spitzen-RSS. Die 14 Vorschautests des lokalen Wordform Pre-Tokenizers bestanden in 0,06 s bei 15.744 KiB Spitzen-RSS.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_audit.py --seed 1798747945
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
