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

Der [Runner](../rw10_sorter_learning_pilot.py) speichert den neuen Checkpoint unter `checkpoints/rw10-method-comparison-1729.pt` und bricht vor dem Training ab, falls die Datei bereits vorhanden ist. Die letzte Zeile der Befehlsfolge wertet das lokale Rohtextmodell erneut aus.

## Technische Vorprüfung

Alle 23 bestehenden Sortierbahn-Tests bestanden in 0,07 s Gesamtzeit bei 16.256 KiB Spitzen-RSS (ein Rechenthread für diese Tests).

Der Modus `check --comparison` bestätigte 144 vollständige Train- und 72 vollständige Dev-Eingaben. Phasengleiche Überschneidungen blieben auf die vier Kontrollen ohne Meldungen beschränkt, auch bei vertauschtem Signal. Beide Signalwerte kamen in beiden Trainingsphasen vor und kollidierten mit keinem Rohtext-Token. Die technischen Prüfungen bestätigten, dass die beiden Signalversionen sich nur an der zusätzlichen Position unterscheiden. Die Parser-Regel bestätigte alle vollständigen Sollantworten. Beide Signalwerte wurden mit zufällig initialisiertem Modell durch sämtliche Auswertungsarme geführt. Kürzeste Reproduktion und Auswertung verwenden PyTorch `2.16.0+cpu`. Längste Eingabe einschließlich Auslese-Token 110 Positionen, Parameterzahl 10.811.909. Der Check dauerte 8,51 s bei 331.624 KiB Spitzen-RSS und zwei Rechenthreads.
