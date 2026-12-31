# RW‑10 · Erster CPU-Lernpilot für die Sortierbahn

## Festlegung vor dem Lauf

**Hypothese.** Ein kleiner Textencoder kann aus Handbuch, Sensormeldungen und höchstens einer Probenantwort lernen, den zuständigen Kanal und einen belegten Ausgang zu bestimmen. Die zurückgehaltenen Sensorpaare prüfen neue Kombinationen bekannter Stufen. Die [Kalibrierungsfamilie](2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für einen späteren Versuch reserviert.

**Daten und Vergleich.** Die 144 unterschiedlichen vollständigen Train-Eingaben und 72 Dev-Eingaben aus dem [Daten- und Tokenizer-Audit](2026-12-31-rw-10-sortierbahn-lernpilot.md) bilden die Grundlage. Auslassungen werden nur ausgewertet. Das Modell sieht Text und die vorgegebene Phase. Der Simulator bekommt ausschließlich den gewählten Kanal und liefert genau eine Antwort. Die validierte Parser-Regel ist die Vollständigkeitsreferenz. Die einfachen Vergleiche sind je ein fester Kanal, die beste feste Wahl nach Handbuchregel und die Übernahme eines beliebigen vorgelegten Ausgangs bei Enthaltung nur im Ausfallfall. Die Schlussraten der drei Belegarten werden für die Entscheidung gleich gewichtet.

**Erfolgskriterium.** Gemäß [vorab festgelegten Metriken](2026-12-31-rw-10-sortierbahn-lernpilot.md#vorab-festgelegte-metriken-für-den-lernpilot) braucht ein erstes Signal auf Dev in jeder Fassung mindestens 5 von 6 korrekte Probenwahlen, bei beiden Paartypen mindestens ein vollständig richtiges Paar je Fassung und bei vorgelegter Meldung je Fassung eine mittlere Schlussquote über 2/3. Berichtet werden auch alle Einzelraten, der interaktive Ablauf bei intaktem und bei ausgefallenem Zielkanal sowie die Auslassungskontrollen. Die interaktiven Schlussquoten werden nach relevanter und irrelevanter Wahl aufgeschlüsselt. Eine Enthaltung bei irrelevanter Wahl trennt die korrekte Bewertung der verfügbaren Evidenz von der ungelösten Welt.

**Konfiguration.** Ein kausaler gemeinsamer Encoder aus sechs RW‑7-Blöcken, Breite 384, sechs Köpfe, 128 Positionen, keine Dropout-Schichten mit aktiver Rate. Der Lexem-Tokenizer wird ausschließlich auf Train angepasst. Ein angehängtes Auslese-Token liefert je Phase die getrennte Klassifikation. Es gibt 10.811.909 Parameter inklusive reservierter Token- und Positionsplätze. Ein Startwert (1729), 512 AdamW-Schritte, Lernrate `0.0003`, Weight Decay `0.01`. Je Schritt werden mit Zurücklegen vier Probenwahl- und vier Schlussbeispiele gleichverteilt aus ihrer Phase gezogen. Die beiden mittleren Kreuzentropien werden gleich gewichtet. Verlustwerte werden in festen 128er-Abschnitten gemittelt. Der letzte Schritt ist der eingefrorene Checkpoint, unabhängig von Dev. Beim Training und bei der Auswertung werden zwei CPU-Threads angefordert. Erwartet sind wenige Minuten Laufzeit und unter 1,5 GiB Spitzen-RSS.

**Abbruch.** Ein einzelner Pilot mit `timeout -k 5s 600s`. Abbruch bei nichtendlichem Verlust oder wenn Vorprüfung, Datenanzahlen oder Kontextgrenze scheitern. Eine Zeitüberschreitung wird als Ergebnis des Versuchs dokumentiert. Es ist kein weiterer Startwert und keine nachträgliche Modellwahl vorgesehen.

## Technische Vorprüfung

Alle 23 vorhandenen Sortierbahn-Tests bestanden in 0,09 s Gesamtzeit bei 16.256 KiB Spitzen-RSS. Der Modus `check` verglich anschließend alle vollständigen Sollantworten mit der Parser-Regel und führte die Modellinferenz und sämtliche Auswertungsarme mit zufällig initialisierten Gewichten aus. Er bestätigte 10.811.909 Parameter, 109 Positionen einschließlich Auslese-Token und zwei Threads mit PyTorch `2.16.0+cpu`. Er brauchte 5,38 s bei 334.708 KiB Spitzen-RSS. In diesem Schritt wurden keine Gewichte verändert.

## Reproduktion

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text

OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 45s .venv/bin/python -B rw10_sorter_learning_pilot.py check

OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 5s 600s .venv/bin/python -B rw10_sorter_learning_pilot.py train
```

Der [Runner](../rw10_sorter_learning_pilot.py) speichert die Gewichte nach dem letzten Update unter `checkpoints/rw10-method-pilot-1729.pt` und schützt einen vorhandenen Checkpoint vor Überschreiben. Der Modus `evaluate` lädt die eingefrorenen Gewichte für eine erneute Auswertung.
