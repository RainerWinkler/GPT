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

Vom Repository-Stamm aus:

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_finite_audit.py
```
