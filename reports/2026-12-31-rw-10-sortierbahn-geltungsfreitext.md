# RW‑10 · Geltungsangaben aus Freitext

## Festlegung vor dem Versuch

Das [vorige Audit](2026-12-31-rw-10-sortierbahn-quellengeltung.md) trennte belegte von zufällig richtigen Endentscheidungen bei zwei gleichrangigen Quellen. Seine Geltungsfelder waren vollständig strukturiert. Hier erhalten die Textarme Freitext pro Quelle, den strukturierten Auftragskontext sowie die Signal- und Kennungsbindung. Die Trefferliste ist gegeben. Wenn genau eine Quelle anwendbar und die andere ausgeschlossen ist, erlaubt die Aufgabenregel eine einzige Protokollanfrage. Eine unbekannte Geltung lässt einen möglichen gleichrangigen Widerspruch offen und verlangt Enthaltung.

**Hypothese.** Eine kleine Markerregel für ausdrückliche Beschränkungen und Ausnahmen überträgt sich auf neue Satzrahmen bei denselben Markern. Bei einem neuen Ausnahmemarker kostet die strikte Regel belegte Lösungen. Das Überspringen unerkannter Sätze kann Geltung falsch zuschreiben. Auch die Auswahl der einzigen erkannten gültigen Quelle kann eine Anfrage ohne hinreichenden Geltungsbeleg erzeugen, wenn die andere Quelle ungeklärt bleibt.

**Methodik und Vergleich.** Der [Extraktor](../rw10_sorter_source_scope_text_rules.py) sucht pro Satz je eine Bereichs- und Betriebsartangabe sowie einen Marker. Eine Ausnahme schließt genau die genannte Kombination aus. Eine Beschränkung ist erforderlich. Die strikte Fassung verlangt, dass jeder Satz eines Quellenvermerks erkannt wird. Verglichen werden annotierte Einzelgeltungen, strikte Extraktion mit Enthaltung bei unbekannter Geltung, strikte Extraktion mit Wahl der einzigen als anwendbar erkannten Quelle sowie Extraktion mit Überspringen unbekannter Sätze und Enthaltung bei unbekannter Geltung. Die Fallannotation legt die Einzelgeltung und die erwartete Quelle unabhängig vom Extraktor fest. Alle Arme verwenden denselben Protokollabruf und dieselbe Kennungsentscheidung wie im vorigen Audit.

**Fälle.** Entwicklung und Test haben eigene Textfamilien. Die Entwicklung verwendet direkte Beschränkungs- und Ausnahmesätze, eigene Bereichs-, Betriebsart- und Signalnamen. Eine Testfamilie benutzt dieselben Marker in anderen Satzrahmen und mit umgekehrter Feldreihenfolge. Die zweite Testfamilie variiert allein die Formulierung des Ausnahmesatzes und ist dadurch eine gepaarte Intervention. Fehlende Angaben haben keine Geltungsmarker. Je Familie gibt es zwei Auftragskontexte, einen Kontrast im Bereich und einen in der Betriebsart. Sieben Layouts prüfen die einzelne explizite Freigabe, aktive und inaktive Ausnahmen, Konflikt, fehlende Geltung neben einer anwendbaren bzw. ausgeschlossenen Quelle und zwei ausgeschlossene Quellen. Je Layout werden Quellenrolle, Trefferreihenfolge, Signalbelegung und Kennungsrichtung unabhängig gekreuzt. Das ergibt 224 Eingaben pro Familie mit jeweils 16 Laufzeitwelten. Als statistische Einheit für die Quellenwahl zählt die Eingabe, als Robustheitsprüfung der Endentscheidung dienen die 16 Protokollwelten pro Eingabe. Zwei synthetische Grundkontexte und ihre Gegenpaare erlauben keine Schätzung der Breitenleistung auf realen Handbüchern.

**Erfolgskriterien.** Die strukturierte Referenz muss in jeder Familie 96/96 richtige Anfragen, 128/128 Enthaltungen vor der Anfrage, 768/768 belegte Endauswahlen und 2.816/2.816 Endenthaltungen erreichen. Die strikte Textregel soll mit bekannten Markern die Referenz erreichen. Beim neuen Ausnahmemarker soll sie weder aus der falschen Quelle noch bei unklarer Geltung anfragen, aber mindestens eine richtige Anfrage je betroffenem eindeutigem Layout auslassen. Der Arm ohne Prüfung unbekannter Quellen soll im Layout mit fehlender konkurrierender Angabe Anfragen ohne eindeutige Quelle auslösen. Der Arm mit übersprungenen Sätzen soll beim neuen Ausnahmemarker im Layout mit zwei ausgeschlossenen Quellen solche Anfragen auslösen. Bei Abweichung der Referenz wird zuerst Fallbau und Auswertung geprüft. Die Kriterien und die Regel werden vor dem Test gesichert.

**Ressourcen und Abbruch.** Offline mit Standardbibliothek, ein Thread, kein Training. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS je Aufruf. Harte Zeitgrenze 30 Sekunden je Aufruf mit zwei Sekunden Nachfrist. Eine gescheiterte Fallprüfung bricht den Lauf vor der Auswertung ab.

## Reproduktion

Vom Repository-Stamm mit dem [Versuchsskript](../rw10_sorter_source_scope_text_audit.py). Quellen und Sollwerte sind im Skript enthalten. Beide Aufrufe sind deterministisch und verwenden keinen Zufallsstartwert.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_source_scope_text_audit.py development
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_source_scope_text_audit.py test
```

## Entwicklungslauf auf KEKS

Checkpoint `785f818` sicherte den Extraktor und die Kriterien vor der Implementierung des Fallbaus. Die Entwicklungsfamilie erreichte mit der strikten Regel 448/448 richtige Einzelgeltungen, 96/96 richtige Anfragen, 128/128 Enthaltungen vor der Anfrage, 768/768 belegte Endauswahlen und 2.816/2.816 Endenthaltungen. Der Arm mit übersprungenen Sätzen lieferte dieselben Werte. Der Arm, der unbekannte Quellen bei der Wahl übergeht, stellte 32 Anfragen trotz fehlender Geltung der konkurrierenden Quelle und traf dadurch 256 unbelegte Auswahlen. Die Fallprüfung bestätigte 112 Paare mit vertauschter Trefferreihenfolge und die balancierten Quell-, Signal- und Kennungszuordnungen. Geordnete Eingaben `ca11d8c8568e26fe76ff1cde26ea440f323bb3bf7c899187c5ca007e20bd9109`. Laufzeit 0,10 s bei 21.120 KiB Spitzen-RSS.
