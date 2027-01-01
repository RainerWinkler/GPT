# RW‑10 · Berechnetes Gleichheitssignal für die Sortierbahn

## Festlegung vor dem Versuch

**Fragestellung.** Wenn ein Werkzeug den Vergleich der beiden sichtbaren Sensormeldungen übernimmt, kann ein gleich großer Textencoder das Ergebnis mit der sichtbaren Handbuchregel verknüpfen? Die Vorhersagen für vorgelegte Proben prüfen separat, ob die Hilfe auch die Zurückweisung einer Meldung des fremden Kanals verbessert.

**Methode.** In beiden Phasen wird aus den sichtbaren Meldungen genau ein Bit berechnet. Es wird als ein reserviertes Token unmittelbar vor dem Auslese-Token eingefügt. Die Rohmeldungen, die Handbuchregel, die Probenantwort und alle Klassen bleiben erhalten. Die Hilfe enthält weder eine Kanalempfehlung noch Informationen über den Zielausgang. Wo die Meldungen fehlen, fehlt auch das Signal. Das Rohtextmodell bleibt eingefroren. Für den Signalarm gelten dieselben Train-/Dev-Fälle, dieselbe Lexemabbildung, dieselbe Modellgröße, dieselbe Initialisierung und dieselbe Stichprobenfolge wie beim [ersten CPU-Piloten](2026-12-31-rw-10-sortierbahn-cpu-pilot.md). Die Rohtext-Positionen bleiben gleich. Das Auslese-Token rückt mit dem Signal um eine Position nach hinten.

**Vergleich.** Neben dem Rohtextmodell und der Parser-Regel wird der Signal-Checkpoint mit vertauschtem Bit in jeder vollständigen Eingabe geprüft. Dabei bleiben Rohtext, Position, Tokenzahl und Sollantwort gleich. Die Probenwahl und die Bewertung der vorgelegten Probe werden getrennt ausgewertet. Für die Schlussphase werden Änderungen der Enthaltung zusätzlich nach Belegart gezählt. Der interaktive Arm simuliert weiterhin höchstens einen Abruf pro Welt.

**Kriterien.** Eine Verbesserung der Probenwahl erfordert in beiden Dev-Fassungen mindestens 5/6 richtige Wahlen und mindestens ein vollständig richtiges Paar je Paartyp (Regel und Meldung). Für eine Verbesserung der Belegbewertung müssen in beiden Fassungen mehr fremde Meldungen als beim Rohtextpiloten korrekt offenbleiben (Felder 1/12, Sätze 0/12) und die gleich gewichtete Quote aus den drei Belegarten muss je Fassung über 2/3 liegen. Beide Kriterien werden getrennt beurteilt. Ein Rückgang der Probenwahlquote bei vertauschtem Signal in beiden Fassungen stützt die Interpretation, dass das Modell den Signalwert verwendet. Die beiden Fassungen teilen dieselben Welten. Die Aussage gilt für die Übungsfamilie und einen Startwert.

**Konfiguration und Abbruch.** Ein einzelner CPU-Lauf, Startwert 1729, 512 AdamW-Schritte, je 4 Beispiele beider Phasen pro Schritt, 10.811.909 Parameter, Kontext 128, maximal zwei Rechenthreads. Erwartet sind wenige Minuten und unter 1,5 GiB Spitzen-RSS. Training mit `timeout -k 5s 600s`, technische Vorprüfung und erneutes Laden mit je `timeout -k 2s 45s`. Fehler in der Vorprüfung, ein nichtendlicher Verlust oder die Zeitgrenze beenden den Lauf. Die getrennte Kalibrierungsfamilie bleibt unberührt.

## Reproduktion

```bash
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 PYTHONHASHSEED=0

# Testverfahren wie beim ersten CPU-Lernpilot.
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text

/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 45s .venv/bin/python -B rw10_sorter_learning_pilot.py check --comparison

/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 5s 600s .venv/bin/python -B rw10_sorter_learning_pilot.py train --comparison

/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 45s .venv/bin/python -B rw10_sorter_learning_pilot.py evaluate --comparison

/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 45s .venv/bin/python -B rw10_sorter_learning_pilot.py evaluate
```

Der [Runner](../../../rw10_sorter_learning_pilot.py) speichert den neuen Checkpoint unter `checkpoints/rw10-method-comparison-1729.pt` und bricht vor dem Training ab, falls die Datei bereits vorhanden ist. Die letzte Zeile der Befehlsfolge wertet das lokale Rohtextmodell erneut aus.

## Technische Vorprüfung

Alle 23 bestehenden Sortierbahn-Tests bestanden in 0,07 s Gesamtzeit bei 16.256 KiB Spitzen-RSS (ein Rechenthread für diese Tests).

Der Modus `check --comparison` bestätigte 144 vollständige Train- und 72 vollständige Dev-Eingaben. Phasengleiche Überschneidungen blieben auf die vier Kontrollen ohne Meldungen beschränkt, auch bei vertauschtem Signal. Beide Signalwerte kamen in beiden Trainingsphasen vor und kollidierten mit keinem Rohtext-Token. Die technischen Prüfungen bestätigten, dass die beiden Signalversionen sich nur an der zusätzlichen Position unterscheiden. Die Parser-Regel bestätigte alle vollständigen Sollantworten. Beide Signalwerte wurden mit zufällig initialisiertem Modell durch sämtliche Auswertungsarme geführt. PyTorch `2.16.0+cpu`, längste Eingabe einschließlich Auslese-Token 110 Positionen, Parameterzahl 10.811.909. Der Check dauerte 8,51 s bei 331.624 KiB Spitzen-RSS und zwei Rechenthreads.

## Ergebnis auf KEKS

Der Lauf beendete 512 Updates in 220,50 s bei 648.992 KiB Spitzen-RSS (634 MiB), einschließlich Start, Speichern und Auswertung beider Signalwerte. Die Gesamtdauer entspricht 2,32 Updates und 18,58 gezogenen Beispielen pro Sekunde. Beide vorab festgelegten Leistungskriterien wurden verfehlt.

Der lokale Checkpoint `checkpoints/rw10-method-comparison-1729.pt` hat 43.276.277 Byte und SHA-256 `8a35d24dc8b2c973826b90d5bc14156075ebb4b8b477063d8de58b6fa07c6cc4`. Erneutes Laden und Auswerten ergaben in 8,26 s bei 374.260 KiB Spitzen-RSS dieselben 70 JSONL-Zeilen ab `{"comparison": "observed"}`, einschließlich aller Paarvergleiche. Der Rohtext-Checkpoint behielt die im [ersten CPU-Piloten](2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) dokumentierte Prüfsumme. Die erneute Auswertung dauerte 5,09 s bei 372.960 KiB Spitzen-RSS und bestätigte die Vergleichswerte. Gewichte und Rohprotokolle verbleiben lokal.

| Letztes Update des Abschnitts | Mittlere Kreuzentropie Probenwahl | Mittlere Kreuzentropie Schluss |
| ---: | ---: | ---: |
| 128 | 0,7942 | 1,0516 |
| 256 | 0,7572 | 0,6515 |
| 384 | 0,7066 | 0,6466 |
| 512 | 0,6734 | 0,6099 |

### Probenwahl

Die Zahlen gelten jeweils für Felder und Sätze. Paare zählen je nach Spalte vollständig richtige Antworten oder beliebige Kanalwechsel. Die Parser-Regel löst alle Fälle und beide Typen von Wechselpaaren. Die Modellquoten entsprechen der besten festen Wahl je Handbuchregel.

| Split und Eingabe | Richtige Probe | Regelpaare richtig / gewechselt | Meldungspaare richtig / gewechselt |
| --- | ---: | ---: | ---: |
| Train, Rohtext | 8/12 | 2/6 · 2/6 | 0/2 · 0/2 |
| Train, Signal richtig oder vertauscht | 8/12 | 4/6 · 6/6 | 0/2 · 0/2 |
| Dev, Rohtext | 4/6 | 2/3 · 3/3 | 0/2 · 0/2 |
| Dev, Signal richtig oder vertauscht | 4/6 | 2/3 · 3/3 | 0/2 · 0/2 |

Das zusätzliche Token ging mit mehr korrekten Reaktionen auf die Handbuchumkehr in Train einher. Bei denselben Gewichten änderte die Bitumkehr 0/36 Probenklassifikationen und 0/180 Schlussklassifikationen auf vollständigen Eingaben. Unter den Auslassungen beantwortete das Signalmodell ohne Handbuch 6/12 (Train) und 3/6 (Dev) sowie ohne Sensormeldungen 8/12 und 4/6 korrekt, jeweils je Fassung. Beide Auslassungen ergaben 0 vollständig richtige Paare und 0 Wechsel für ihren jeweiligen Paartyp.

### Vorgelegte Meldung und interaktiver Abruf

| Dev-Eingabe | Richtige Vorhersage bei Zielbeleg | Korrekt offen bei Zielausfall | Korrekt offen bei fremdem Kanal | Mittlere Quote |
| --- | ---: | ---: | ---: | ---: |
| Rohtext, Felder | 11/12 | 6/6 | 1/12 | 66,7 % |
| Rohtext, Sätze | 12/12 | 6/6 | 0/12 | 66,7 % |
| Signal richtig oder vertauscht, je Fassung | 12/12 | 6/6 | 0/12 | 66,7 % |
| Parser-Regel, je Fassung | 12/12 | 6/6 | 12/12 | 100 % |

In Train bewertete das Signalmodell je Fassung 24/24 intakte Zielbelege und 12/12 Zielausfälle korrekt. Bei fremdem Kanal entstanden 24/24 unbelegte Vorhersagen in Train und 12/12 in Dev. Die Quote von 2/3 in der gleich gewichteten Schlusswertung entspricht der Regel, jede verfügbare Meldung zu übernehmen und sich bei einem Ausfall zu enthalten.

| Split und Zustand mit Signal, je Fassung | Relevante Probe mit belegter Vorhersage | Relevante Probe mit korrekter Enthaltung | Irrelevante Probe mit unbelegter Vorhersage |
| --- | ---: | ---: | ---: |
| Train, intakt | 32/48 | 0/48 | 16/48 |
| Train, Zielausfall | 0/48 | 32/48 | 16/48 |
| Dev, intakt | 16/24 | 0/24 | 8/24 |
| Dev, Zielausfall | 0/24 | 16/24 | 8/24 |

Die interaktiven Zähler stimmen für beide Signalwerte und für den Rohtextpiloten überein. Intakte Aufgaben erforderten 1,5 Abrufe je belegter Lösung, einschließlich der Abrufe vom falschen Kanal. Die Parser-Regel löste alle intakten Welten mit einem Abruf und enthielt sich bei Zielausfall in jeder Welt korrekt.

## Einordnung und nächster Versuch

Das passende Vergleichsbit reichte bei diesem Trainingsbudget und dieser Eingabedarstellung weder für die Kanalwahl noch für die Belegbewertung. Die Umkehrkontrolle zeigt direkt, dass die Klassenausgaben in diesen Fällen vom Bitwert unabhängig waren. Ob sich darunter Ausgabewahrscheinlichkeiten verschoben, wurde nicht gemessen. Der Vergleich mit Rohtext betrifft gleichzeitig das Zusatz-Token und die verschobene Ausleseposition. Die Umkehrkontrolle hält beide konstant. Ein Startwert und die Übungsfamilie begrenzen die Aussage.

Die Regelsteuerung kann Vergleich, Kanalwahl und Belegprüfung für die kontrollierte Sprache vollständig übernehmen. Als nächste Lernaufgabe kommt die sprachliche Extraktion der beiden Handbuchzuordnungen infrage. Dafür zuerst eine kleine zurückgehaltene Prüfserie mit paraphrasierter Handbuchzeile, gepaarten Regelumkehrungen und mehrdeutigen oder unvollständigen Kontrollen festlegen. Dieselben Sensormeldungen, Kanalantworten und Fälle halten den sprachlichen Eingriff einzeln prüfbar. Die strukturierte Regel mit vorgegebenen Zuordnungen und der vorhandene Parser liefern Referenzen für Handlungsqualität und Eingabeabdeckung. Ein späterer lernender Extraktor müsste gegenüber dem Parser mehr gültige Texte korrekt erfassen und bei unzureichenden Zuordnungen offenbleiben. Die Kalibrierungsfamilie mit zwei Klappen bleibt eine getrennte Evaluation.
