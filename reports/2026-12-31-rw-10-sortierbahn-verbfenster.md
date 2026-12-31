# RW‑10 · Finite Verben als Hinweis auf Teilsatzgrenzen

## Festlegung vor dem Versuch

Die [Teilsatzprüfung](2026-12-31-rw-10-sortierbahn-teilsatzgrenzen.md#ergebnis-auf-keks) fand bei Aufzählungsmarkern und vorangestellter Zeitangabe 0/144 passende Anfragen für beide bisherigen Teilsatzregeln. Wir prüfen, wie weit einfache Hinweise auf ein finites Verb auf neue Satzanfänge übertragbar sind. Der Vergleich variiert die Wortstellung bei ansonsten gleichen Zeit-, Freigabe- und Beobachtungsregeln.

**Hypothese.** Ein finites Verb nach dem Subjekt oder der Zeitangabe genügt, um die echte Grenze von einer Aufzählung zu unterscheiden. Beginnt der zweite Teilsatz mit einer anderen Präpositionalgruppe, sollte eine Regel mit festen Anfangstypen diese Grenze auslassen. Ein kurzes, vom Anfangstyp unabhängiges Verbfenster sollte diese Fälle auffangen.

**Fälle.** Zwei neue Vermerkfamilien kombinieren `die neue Förderstrecke bleibt … freigegeben` mit `die alte Messstation soll … geprüft werden` bzw. `der kurze Seitenkanal gilt … als freigegeben` mit `das mobile Lesegerät wird … gewartet`. Der zweite Teilsatz beginnt mit Subjekt, Zeitangabe oder dem sonstigen Vorfeld `im aktuellen Versuch` bzw. `beim heutigen Test`. Gekreuzt werden drei echte Grenzmarker (Komma, `und`, Komma mit `und`), vier bisherige Aufzählungsformen im Inneren, beide Aussagefolgen, beide komplementären Zeitrichtungen sowie beide Kennungsreihenfolgen. Die Signalnamen Rampenlicht und Schleusenlicht bleiben als Kontrollvariable gleich und werden pro Konfiguration vertauscht. So ergeben sich 1.152 Vermerke in 576 Signal-Gegenpaaren. Jeder Vermerk wird mit den 16 Kombinationen aus eingetreten, ausgeblieben, unbekannt und fehlend gekreuzt. Das ergibt 18.432 Protokollwelten bei 1.152 sprachlichen Beobachtungen. Die Sollkennungen und Enthaltungen folgen den bei der Fallkonstruktion festgelegten Zeitbedingungen.

**Vergleich.** Alle Textarme sehen den ersten Kennungsabschnitt und dürfen höchstens ein Signal anfragen. Die strukturierte Referenz erhält den richtigen Signalnamen. Positions-, Satz-, naive Teilsatzregel und feste Subjektregel werden aus dem Vorgänger übernommen. Die neue Regel mit festen Anfangstypen trennt an Komma oder `und`, wenn eine bekannte Zeitangabe oder ein mit `der/die/das` beginnender Ausdruck von höchstens vier Wörtern direkt vor einem Verb aus dem Inventar `ist, muss, wird, soll, bleibt, gilt` steht. Das Verbfenster verwendet dasselbe Inventar und erlaubt vor dem Verb an dieser Stelle beliebige ein bis vier Wörter ohne internen Trenner. Das Inventar ist für beide Arme vorgegeben. Die Regeln zur Auswahl des Signals im Teilsatz mit `freigegeben`, zur Protokollabfrage und zur anschließenden Auswertung sind bei beiden Armen identisch. Die Referenz verwendet dieselbe Entscheidungslogik nach der Anfrage. Damit misst der Versuch die Zuordnung vor der Anfrage, bei gegebenem Freigabewort und gegebenen Zeitbedingungen.

**Erfolgskriterien.** Die strukturierte Referenz muss alle Anfragen, Auswahlen und Enthaltungen treffen. Die Regel mit festen Anfangstypen soll sämtliche Subjekt- und Zeitstarts treffen und sämtliche anderen Starts auslassen. Das Verbfenster soll in allen drei Formgruppen sämtliche Anfragen treffen. Die Tabelle gibt die erwarteten Zahlen an. Alle Arme sollen jeweils 4.608/4.608 Enthaltungen bei unbekanntem Status und fehlendem Eintrag erreichen.

| Arm | Passend / 18.432 | Fremd | Ausgelassen | Vollständige Gegenpaare / 576 | Belegte Auswahl / 9.216 | Belegte Auswahl bei Gegenstatus / 2.304 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 18.432 | 0 | 0 | 576 | 9.216 | 2.304 |
| Erste Zeitangabe | 9.216 | 9.216 | 0 | 288 | 4.608 | 1.152 |
| Satzregel | 0 | 0 | 18.432 | 0 | 0 | 0 |
| Naive Teilsatzregel | 4.608 | 0 | 13.824 | 144 | 2.304 | 576 |
| Festes Subjektmuster des Vorgängers | 0 | 0 | 18.432 | 0 | 0 | 0 |
| Feste Anfangstypen | 12.288 | 0 | 6.144 | 384 | 6.144 | 1.536 |
| Verbfenster | 18.432 | 0 | 0 | 576 | 9.216 | 2.304 |

Die Schwelle aus der Vorgängerprüfung gilt unverändert. Bei Aufzählungsmarkern und abweichendem Teilsatzanfang (Zeit oder anderes Vorfeld) muss die stärkste eingefrorene Regel in jeder Aussagefolge mindestens 72/288 Vermerke verfehlen, um auf diesen Formen einen Modellvergleich zu begründen. Bewertet werden Vermerke, unabhängig von den Wiederholungen durch Protokollzustände. Die Regel mit festen Anfangstypen dürfte diese Schwelle allein überschreiten, das Verbfenster dürfte sie unterschreiten.

**Ressourcen und Abbruch.** Lokaler deterministischer Generator ohne Zufallsstartwert, Standardbibliothek, ein Rechenthread. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Je Aufruf höchstens 30 Sekunden, mit zwei Sekunden Nachfrist. Bei gescheiterter Fallprüfung oder abweichender strukturierter Referenz zuerst die Aufgabe und Auswertung prüfen. Abweichungen der Textregeln werden dokumentiert.

## Reproduktion

Vom Repository-Stamm aus mit CPython 3.12.3.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_finite_audit.py
```

## Ergebnis auf KEKS

Festlegung, Generator und Regeln wurden vor dem Lauf im Checkpoint `1bc1d0e` gesichert. Die Fallprüfung bestätigte 1.152 unterschiedliche Vermerke, 576 Signal-Gegenpaare und je vier Vorkommen jeder Sollkennung pro Formgruppe. Die SHA-256-Prüfsumme der geordneten Vermerke lautet `4ad374473b2437e220e8509f44caf9470be46fa0504d374e89287d892977ab96`. Der Lauf benötigte 0,33 s bei 22.016 KiB Spitzen-RSS.

| Arm | Passend / 18.432 | Fremd | Ausgelassen | Vollständige Gegenpaare / 576 | Belegte Auswahl / 9.216 | Verpasste Auswahl | Belegte Auswahl bei Gegenstatus / 2.304 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 18.432 | 0 | 0 | 576 | 9.216 | 0 | 2.304 |
| Erste Zeitangabe | 9.216 | 9.216 | 0 | 288 | 4.608 | 4.608 | 1.152 |
| Satzregel | 0 | 0 | 18.432 | 0 | 0 | 9.216 | 0 |
| Naive Teilsatzregel | 4.608 | 0 | 13.824 | 144 | 2.304 | 6.912 | 576 |
| Festes Subjektmuster des Vorgängers | 0 | 0 | 18.432 | 0 | 0 | 9.216 | 0 |
| Feste Anfangstypen | 12.288 | 0 | 6.144 | 384 | 6.144 | 3.072 | 1.536 |
| Verbfenster | 18.432 | 0 | 0 | 576 | 9.216 | 0 | 2.304 |

Alle Arme trafen je 4.608/4.608 Enthaltungen bei unbekanntem Status und fehlendem Eintrag. Der gemeinsame Signalabgleich führte bei Fremdanfragen zur Enthaltung. Es gab keine falsche Kennung und keine unbelegte Auswahl.

| Start des zweiten Teilsatzes | Feste Anfangstypen · passende Vermerke / 384 | Verbfenster · passende Vermerke / 384 |
| --- | ---: | ---: |
| Subjekt | 384 | 384 |
| Zeitangabe | 384 | 384 |
| Sonstiges Vorfeld | 0 | 384 |

Bei Aufzählungsmarker und abweichendem Anfang verfehlte die Regel mit festen Anfangstypen 144/288 Vermerke je Aussagefolge. Das Verbfenster beherrschte in beiden Aussagefolgen 288/288, unabhängig von Familien- und Grenzmarkerwahl. Die vorab festgelegte Schwelle lag bei mindestens 72 Fehlern je Aussagefolge. Der Versuch begründet auf diesen Formen keinen Modellvergleich.

Ein typischer Fall beginnt mit `Die alte Messstation soll vor dem Signal Schleusenlicht für Einlauf und Auslauf geprüft werden, und im aktuellen Versuch bleibt die neue Förderstrecke vor dem Signal Rampenlicht für Einlauf und Auslauf freigegeben.` Das Verbfenster erkennt an `im aktuellen Versuch bleibt` die Grenze und fragt Rampenlicht an. Bei `und Auslauf` steht kein Verb des Inventars im Fenster. Die Regel für feste Anfangstypen findet beide Signale in demselben Ausschnitt und lässt die Anfrage aus.

Das Inventar deckte alle vier verwendeten Finitformen ab. Jedes geprüfte Vorfeld war höchstens vier Wörter lang. Die Aufzählungen enthielten keine finiten Verben, und das Freigabewort blieb fest. Der Befund zeigt, dass unter diesen Bedingungen ein kurzer lokaler Hinweis auf ein Verb für die Anfrage genügt. Die Leistungsgrenze ist bei Relativsätzen und anderen eingebetteten Aussagen offen, deren finite Verben als Grenzhinweis ebenso plausibel aussehen.

Ein nächster Transfer kann handgeschriebene Gegenpaare mit eingebetteten Wartungshinweisen und gleichrangigen Hauptsätzen vergleichen. Dafür denselben Wortschatz und dieselbe Abfragebegrenzung verwenden. Vorab die wirksame Freigabe und das Sollsignal festlegen, die Grenze ohne Einbettung als Kontrolle erhalten und eine einfache Regel zum Ausklammern der Einbettung gegen das eingefrorene Verbfenster prüfen.

## Regressionsprüfung

Der Vorgänger reproduzierte auf 6.144 Protokollwelten die Anfrage- und Entscheidungszahlen aller fünf Arme sowie die Vermerk-Prüfsumme `35b5f1fea434d070fe394073057b54f8d7df035c9aa2761e69ebf15ec356cd82` (0,14 s, 20.352 KiB Spitzen-RSS). Alle 23 Sortierbahn-Tests (0,07 s, 16.256 KiB) und 14 Wordform-Vorschautests (0,05 s, 15.616 KiB) bestanden.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_clause_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
