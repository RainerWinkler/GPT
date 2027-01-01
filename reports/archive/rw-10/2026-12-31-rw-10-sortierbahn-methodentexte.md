# RW‑10 · Kontrollierte Texte für die Sortierbahn

## Festlegung vor dem Versuch

**Hypothese.** Zwei kurze Textfassungen der Übungsfamilie enthalten dieselben entscheidungsrelevanten Informationen. Ein Parser mit der vorhandenen strukturierten Strategie erreicht in beiden Fassungen deren Sollwerte. Beim Austausch der Handbuchregel oder einer einzelnen Startmeldung kann die Sollprobe wechseln. Ohne Handbuch oder ohne Startmeldungen passen zu jeder verbleibenden Texteingabe beide Proben. Häufigkeiten erlauben trotzdem Vorhersagen besser als Raten, wenn nur das Handbuch sichtbar ist.

**Methode und Vergleich.** Die [Übungsfamilie](2026-12-31-rw-10-sortierbahn-methodenfaelle.md) stellt dieselben 48 vollständigen Train- und 24 vollständigen Dev-Fälle samt gepaarten Zielkanalausfällen. Jeder Fall erscheint als Felder und als Sätze. Die erste Eingabe bietet eine einzige Wahl zwischen L und R. Die zweite Eingabe enthält zusätzlich nur die Meldung der gewählten Probe. Die vorhandene handberechnete Tabelle liefert Sollkanal und mögliche Zielausgänge. Die Gruppen bleiben unverändert. Die Kalibrierungsfamilie einschließlich aller Varianten bleibt bis zur Evaluation nach dem Einfrieren zurückgehalten.

**Paarungen.** Der reine Textwechsel erhält Kontext und Sollantwort. Der Regelwechsel hält Meldungen und verdeckte Kanalausgänge fest. Der Meldungswechsel hält Regel, erste Meldung und verdeckte Kanalausgänge fest. Er verwendet `hell, hell` und `hell, mittel` in Train sowie `dunkel, dunkel` und `dunkel, mittel` in Dev. Die Kontrollen entfernen jeweils nur das Handbuch oder nur beide Startmeldungen aus der ersten Eingabe. Wir gruppieren pro Split und Textfassung nach exakt identischem verbleibendem Text. Für jede Gruppe zählen wir die erwarteten Proben. Deren Mehrheitswert ergibt summiert die optimale Trefferzahl einer Wahl, die nur den verbleibenden Text sieht. Der Nenner umfasst jeweils die vollständigen Fälle. Jeder Ausfall wiederholt vor dem Aufruf dieselbe Eingabe.

**Erfolgskriterien.** Je Fassung wählt der Parser 48/48 und 24/24 relevante Proben, löst alle vollständigen Fälle und lässt alle Zielkanalausfälle begründet offen. Es gibt keine falsche oder unbelegte Vorhersage. Alle 24 Train- und 12 Dev-Regelpaare sowie je 8 Meldungspaare wechseln die Probe. Innerhalb desselben Startkontexts bleiben die Eingaben vor dem Abruf für alle Ausgänge und Ausfallzustände identisch. Bei Weglassen von Handbuch oder Startmeldungen enthält jede Textgruppe beide Sollproben. Die unabhängige Handtabelle ergibt als Mehrheitsgrenze ohne Handbuch 24/48 und 12/24, ohne Meldungen 32/48 und 16/24. Auf den balancierten Paaren, die sich nach dem Weglassen nur in der Sollprobe unterscheiden, sind höchstens 50 Prozent möglich.

**Konfiguration und Abbruch.** Deterministische vollständige Enumeration mit Standardbibliothek und `PYTHONHASHSEED=0`. Ein angeforderter Rechenthread. Kein Training. Erwartet sind unter einer Sekunde und 32 MiB Spitzen-RSS. Die Regression bricht beim ersten Fehler ab. Das Zeitlimit beträgt 30 Sekunden mit 2 Sekunden Kill-Frist. Bei einem Fehler wird zuerst mit der Handtabelle und den sichtbaren Eingaben abgeglichen.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
```

## Umsetzung vor dem Prüflauf

Das [Textprotokoll](../../../rw10_sorter_method_text.py) baut beide Entscheidungsstufen aus dem sichtbaren Startkontext. Die Schlussfrage bekommt genau eine Werkzeugmeldung, die im bestehenden Format auch einen Ausfall abbildet. Der Parser übersetzt die vollständige Eingabe für die vorhandene strukturierte Wahl und Schlussentscheidung. Der [Prüfer](../../../test_rw10_sorter_method_text.py) übernimmt die expliziten Solltabellen aus der Prüfung der Übungsfamilie. Er prüft zusätzlich einen gültigen Abruf des unzuständigen Kanals. Dessen sichtbare Meldung muss die Schlussfrage offenlassen, selbst wenn sie zufällig dem verdeckten Zielausgang entspricht. Die Eingaben mit fehlendem Handbuch oder fehlenden Meldungen dienen der Bestimmung der Auswahlschranke aus identischen Texten.

## Ergebnis auf KEKS

Der angegebene Regressionslauf bestand alle 23 Tests. `unittest` meldete 0,013 s. Der Gesamtprozess dauerte 0,07 s bei 16.256 KiB Spitzen-RSS (15,88 MiB). Die folgende Tabelle gilt jeweils für Felder und Sätze. Beide Textfassungen stellen dieselben Welten dar.

| Kontrolle | Train | Dev |
| --- | ---: | ---: |
| Relevante Probe mit vollständigem Startkontext | 48/48 | 24/24 |
| Belegtes Ziel bei intaktem Zielkanal | 48/48 | 24/24 |
| Begründet offen bei Ausfall des Zielkanals | 48/48 | 24/24 |
| Begründet offen bei vorgelegter Meldung des unzuständigen Kanals | 48/48 | 24/24 |
| Sollprobe wechselt im Regelpaar | 24/24 | 12/12 |
| Sollprobe wechselt im Meldungspaar | 8/8 | 8/8 |

Es gab keine falsche oder unbelegte Vorhersage. Vor dem Abruf enthielten die Texte pro Startkontext dieselben Angaben für alle vier Paare verdeckter Ausgänge. Nach dem Abruf wechselte die sichtbare Eingabe bei einem relevanten Kanal mit dessen Meldung. Bei dessen Ausfall gab es für alle vier Ausgangspaare dieselbe sichtbare Eingabe.

| Auslassung vor dem Abruf | Verschiedene sichtbare Texte Train / Dev | Maximale Treffer Train | Maximale Treffer Dev |
| --- | ---: | ---: | ---: |
| Handbuch | 6 / 3 | 24/48 | 12/24 |
| Beide Startmeldungen | 2 / 2 | 32/48 | 16/24 |

Jede Gruppe enthielt beide Sollproben. Ohne Handbuch waren beide gleich häufig. Ohne Sensormeldungen überwogen in beiden Splits ungleiche Meldungspaare im Verhältnis zwei zu eins. Die Mehrheitswahl entspricht damit der bereits bestimmten besten festen Wahl je Regel. Jede der gezielt gepaarten Eingaben kollabierte nach der zugehörigen Auslassung auf denselben Text bei weiterhin entgegengesetztem Sollkanal. Eine reine Textwahl kann pro solchem Paar höchstens einen der beiden Fälle richtig lösen. Die Grenzwerte gelten für die beobachtete Fallverteilung und für den Text, den die Wahl tatsächlich erhält. Sie erlauben keine Aussage über die Leistung eines trainierten Modells.

## Schlussfolgerung und Übergabe

Die beiden kontrollierten Grammatiken tragen die nötigen Informationen für eine unabhängige Prüfung der Probenwahl und der Schlussentscheidung. Die gepaarten Werte ergänzen die Gesamtrate, weil die Regel allein auf der natürlichen Fallverteilung bereits zwei Drittel erreicht. Die Parserwerte gelten für die erzeugten Textfassungen.

Als Nächstes sollen die sichtbaren Eingaben für einen kleinen CPU-Lernvergleich vorbereitet werden. Vor dem Training sind Tokenlängen und identische Beispiele über Splitgrenzen hinweg zu prüfen. Für den Vergleich sind die gepaarten Wechsel sowie die beiden Stufen des Ablaufs als getrennte Metriken vorab festzulegen. Die Methode zur Probenwahl lässt sich dann separat vom Deuten einer vorgelegten Probe messen. Die Kalibrierungsfamilie bleibt der Auswertung nach dem Einfrieren vorbehalten.
