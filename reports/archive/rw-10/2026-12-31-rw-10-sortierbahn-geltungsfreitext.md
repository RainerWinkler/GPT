# RW‑10 · Geltungsangaben aus Freitext

## Festlegung vor dem Versuch

Das [vorige Audit](2026-12-31-rw-10-sortierbahn-quellengeltung.md) trennte belegte von zufällig richtigen Endentscheidungen bei zwei gleichrangigen Quellen. Seine Geltungsfelder waren vollständig strukturiert. Hier erhalten die Textarme Freitext pro Quelle, den strukturierten Auftragskontext sowie die Signal- und Kennungsbindung. Die Trefferliste ist gegeben. Wenn genau eine Quelle anwendbar und die andere ausgeschlossen ist, erlaubt die Aufgabenregel eine einzige Protokollanfrage. Eine unbekannte Geltung lässt einen möglichen gleichrangigen Widerspruch offen und verlangt Enthaltung.

**Hypothese.** Eine kleine Markerregel für ausdrückliche Beschränkungen und Ausnahmen überträgt sich auf neue Satzrahmen bei denselben Markern. Bei einem neuen Ausnahmemarker kostet die strikte Regel belegte Lösungen. Das Überspringen unerkannter Sätze kann Geltung falsch zuschreiben. Auch die Auswahl der einzigen erkannten gültigen Quelle kann eine Anfrage ohne hinreichenden Geltungsbeleg erzeugen, wenn die andere Quelle ungeklärt bleibt.

**Methodik und Vergleich.** Der [Extraktor](../../../rw10_sorter_source_scope_text_rules.py) sucht pro Satz je eine Bereichs- und Betriebsartangabe sowie einen Marker. Eine Ausnahme schließt genau die genannte Kombination aus. Eine Beschränkung ist erforderlich. Die strikte Fassung verlangt, dass jeder Satz eines Quellenvermerks erkannt wird. Verglichen werden annotierte Einzelgeltungen, strikte Extraktion mit Enthaltung bei unbekannter Geltung, strikte Extraktion mit Wahl der einzigen als anwendbar erkannten Quelle sowie Extraktion mit Überspringen unbekannter Sätze und Enthaltung bei unbekannter Geltung. Die Fallannotation legt die Einzelgeltung und die erwartete Quelle unabhängig vom Extraktor fest. Alle Arme verwenden denselben Protokollabruf und dieselbe Kennungsentscheidung wie im vorigen Audit.

**Fälle.** Entwicklung und Test haben eigene Textfamilien. Die Entwicklung verwendet direkte Beschränkungs- und Ausnahmesätze, eigene Bereichs-, Betriebsart- und Signalnamen. Eine Testfamilie benutzt dieselben Marker in anderen Satzrahmen und mit umgekehrter Feldreihenfolge. Die zweite Testfamilie variiert allein die Formulierung des Ausnahmesatzes und ist dadurch eine gepaarte Intervention. Fehlende Angaben haben keine Geltungsmarker. Je Familie gibt es zwei Auftragskontexte, einen Kontrast im Bereich und einen in der Betriebsart. Sieben Layouts prüfen die einzelne explizite Freigabe, aktive und inaktive Ausnahmen, Konflikt, fehlende Geltung neben einer anwendbaren bzw. ausgeschlossenen Quelle und zwei ausgeschlossene Quellen. Je Layout werden Quellenrolle, Trefferreihenfolge, Signalbelegung und Kennungsrichtung unabhängig gekreuzt. Das ergibt 224 Eingaben pro Familie mit jeweils 16 Laufzeitwelten. Als statistische Einheit für die Quellenwahl zählt die Eingabe, als Robustheitsprüfung der Endentscheidung dienen die 16 Protokollwelten pro Eingabe. Zwei synthetische Grundkontexte und ihre Gegenpaare erlauben keine Schätzung der Breitenleistung auf realen Handbüchern.

**Erfolgskriterien.** Die strukturierte Referenz muss in jeder Familie 96/96 richtige Anfragen, 128/128 Enthaltungen vor der Anfrage, 768/768 belegte Endauswahlen und 2.816/2.816 Endenthaltungen erreichen. Die strikte Textregel soll mit bekannten Markern die Referenz erreichen. Beim neuen Ausnahmemarker soll sie weder aus der falschen Quelle noch bei unklarer Geltung anfragen, aber mindestens eine richtige Anfrage je betroffenem eindeutigem Layout auslassen. Der Arm ohne Prüfung unbekannter Quellen soll im Layout mit fehlender konkurrierender Angabe Anfragen ohne eindeutige Quelle auslösen. Der Arm mit übersprungenen Sätzen soll beim neuen Ausnahmemarker im Layout mit zwei ausgeschlossenen Quellen solche Anfragen auslösen. Bei Abweichung der Referenz wird zuerst Fallbau und Auswertung geprüft. Die Kriterien und die Regel werden vor dem Test gesichert.

**Ressourcen und Abbruch.** Offline mit Standardbibliothek, ein Thread, kein Training. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS je Aufruf. Harte Zeitgrenze 30 Sekunden je Aufruf mit zwei Sekunden Nachfrist. Eine gescheiterte Fallprüfung bricht den Lauf vor der Auswertung ab.

## Reproduktion

Vom Repository-Stamm mit dem [Versuchsskript](../../../rw10_sorter_source_scope_text_audit.py). Quellen und Sollwerte sind im Skript enthalten. Beide Aufrufe sind deterministisch und verwenden keinen Zufallsstartwert.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_source_scope_text_audit.py development
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_source_scope_text_audit.py test
```

## Entwicklungslauf auf KEKS

Checkpoint `785f818` sicherte den Extraktor und die Kriterien vor der Implementierung des Fallbaus. Die Entwicklungsfamilie erreichte mit der strikten Regel 448/448 richtige Einzelgeltungen, 96/96 richtige Anfragen, 128/128 Enthaltungen vor der Anfrage, 768/768 belegte Endauswahlen und 2.816/2.816 Endenthaltungen. Der Arm mit übersprungenen Sätzen lieferte dieselben Werte. Der Arm, der unbekannte Quellen bei der Wahl übergeht, stellte 32 Anfragen trotz fehlender Geltung der konkurrierenden Quelle und traf dadurch 256 unbelegte Auswahlen. Die Fallprüfung bestätigte 112 Paare mit vertauschter Trefferreihenfolge und die balancierten Quell-, Signal- und Kennungszuordnungen. Geordnete Eingaben `ca11d8c8568e26fe76ff1cde26ea440f323bb3bf7c899187c5ca007e20bd9109`. Laufzeit 0,10 s bei 21.120 KiB Spitzen-RSS.

## Ergebnis auf KEKS

Checkpoint `a3ada3c` enthält den Versuchscode und die Entwicklungswerte vor dem Testlauf. Die Fallprüfung bestätigte je Testfamilie 224 unterschiedliche Eingaben und 112 Gegenpaare mit vertauschter Trefferreihenfolge. Die zweite Familie ändert bei 128 der 224 gepaarten Eingaben genau den Ausnahmesatz einer Quelle. Sollwerte, Signale, Kennungen und Reihenfolge sind paarweise identisch. Zusammen prüft der Lauf 7.168 Protokollwelten pro Arm. Er dauerte unter CPython 3.12.3 mit einem Thread 0,12 s bei 21.248 KiB Spitzen-RSS.

| Testfamilie | SHA-256 der geordneten Eingaben |
| --- | --- |
| Bekannte Marker | `24004b1a4b9b12c643b02ccde2c1ea95d79539818e9e314570f37f3a83040820` |
| Neuer Ausnahmesatz | `f748c848298c88b2dc95b7127495caa6bbc6551a3c8d586c7c1a115e9ffa6933` |

Bei bekannten Markern in neuen Satzrahmen trafen beide Extraktoren 448/448 Einzelgeltungen. Die Referenz, die strikte Regel und der Arm, der unerkannte Sätze überspringt, trafen je 96/96 richtige Anfragen, 128/128 Enthaltungen vor der Anfrage, 768/768 belegte Auswahlen und 2.816/2.816 Endenthaltungen. Der Arm, der ungeklärte Quellen bei der Wahl übergeht, erreichte dieselben 96 richtigen Anfragen und 768 belegten Auswahlen. Im Layout mit fehlender Geltung der konkurrierenden Quelle stellte er zusätzlich 32 Anfragen und traf 256 unbelegte Auswahlen. Seine Endenthaltungen sanken auf 2.560/2.816.

| Arm beim neuen Ausnahmesatz | Richtige Anfragen / 96 | Ausgelassene Anfragen / 96 | Anfragen ohne eindeutige Quelle / 128 | Enthaltungen vor Anfrage / 128 |
| --- | ---: | ---: | ---: | ---: |
| Annotierte Referenz | 96 | 0 | 0 | 128 |
| Strikte Regel | 32 | 64 | 0 | 128 |
| Ungeklärte Quellen bei der Wahl übergehen | 64 | 32 | 64 | 64 |
| Unerkannte Sätze überspringen | 64 | 32 | 32 | 96 |

| Arm beim neuen Ausnahmesatz | Belegte Auswahlen / 768 | Verpasste Auswahlen / 768 | Unbelegte Auswahlen / 2.816 | Richtige Endenthaltungen / 2.816 |
| --- | ---: | ---: | ---: | ---: |
| Annotierte Referenz | 768 | 0 | 0 | 2.816 |
| Strikte Regel | 256 | 512 | 0 | 2.816 |
| Ungeklärte Quellen bei der Wahl übergehen | 512 | 256 | 512 | 2.304 |
| Unerkannte Sätze überspringen | 512 | 256 | 256 | 2.560 |

In beiden Familien traten keine Fremdanfragen bei eindeutiger Sollquelle, falschen Kennungen oder zufällig richtigen Kennungen über die falsche Quelle auf. Beim neuen Ausnahmesatz stufte der strikte Extraktor zusätzlich 128 Quellen als unbekannt ein, davon 64 tatsächlich anwendbare und 64 tatsächlich ausgeschlossene. Dadurch verpasste er in beiden eindeutigen Ausnahme-Layouts jeweils alle 32 Anfragen. Das Übergehen unbekannter Quellen gewann alle 32 Anfragen im Layout mit wirksamem Ausschluss zurück und erzeugte je 32 unbelegte Anfragen im Konfliktlayout und bei fehlender Angabe. Das Überspringen unerkannter Sätze gewann alle 32 richtigen Anfragen im Layout mit inaktiver Ausnahme zurück. Es stufte 64 ausgeschlossene Einzelquellen als anwendbar ein. In 32 Eingaben mit zwei ausgeschlossenen Sollquellen löste es dadurch eine Anfrage aus.

Beispiel aus dem letzten Layout. Im Bereich Nord beim Sortieren ist der erste Vermerk auf Süd beschränkt. Der zweite benennt Nord beim Sortieren und ergänzt „Beim Betrieb im Bereich Nord in der Betriebsart Sortieren entfällt diese Vorschrift.“ Wenn der Extraktor den zweiten Satz überspringt, fragt er das Signal des zweiten Vermerks ab. Jede bekannte Protokollantwort liefert dann eine unbelegte Auswahl. Beim fehlenden konkurrierenden Vermerk entsteht derselbe Endfehler durch die Auswahllogik, obwohl der Extraktor die Geltung korrekt als unbekannt einordnet.

Alle festgelegten Kriterien sind erreicht. Der Versuch lokalisiert zwei Ursachen für unbelegte Entscheidungen, die fehlerhafte Auslegung eines Quellensatzes und die Wahl trotz ungeklärter Konkurrenz. Bekannte Marker genügen für die kontrollierten Satzrahmen. Die strikte Wahl schützt bei der neuen Formulierung in dieser Stichprobe vor unbelegten Auswahlen und kostet zwei Drittel der belegbaren Lösungen. Der Vergleich der deterministischen Arme setzt gleichrangige Quellen, übergebene Signal- und Kennungsbindungen, getrennte Sätze mit je einem Geltungspaar und einen strukturierten Auftragskontext voraus. Ob ein gezielter Geltungsabruf verlorene Lösungen ohne zusätzliche unbelegte Auswahlen wiedergewinnt, lässt sich mit einer separaten lokalen Metadatenantwort prüfen.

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
