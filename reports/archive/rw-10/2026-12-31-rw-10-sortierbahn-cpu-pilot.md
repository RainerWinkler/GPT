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

Der [Runner](../../../rw10_sorter_learning_pilot.py) speichert die Gewichte nach dem letzten Update unter `checkpoints/rw10-method-pilot-1729.pt` und schützt einen vorhandenen Checkpoint vor Überschreiben. Der Modus `evaluate` lädt die eingefrorenen Gewichte für eine erneute Auswertung.

## Ergebnis auf KEKS

Der einzelne Lauf beendete alle 512 Updates in 219,27 s einschließlich Laden von PyTorch, Speichern und Auswertung. Der Prozess erreichte 645.008 KiB Spitzen-RSS (630 MiB). Das entspricht 2,34 Updates oder 18,68 gezogenen Trainingsbeispielen pro Sekunde bezogen auf die Gesamtdauer. Der lokale Checkpoint ist 43.275.877 Byte groß. SHA-256 `005a3d2058916de33855def6910188d873988372e8e3a7fa0b7c39079c0335a2`.

Eine separate Auswertung nach Laden der gespeicherten Gewichte (`evaluate`, gleiche Umgebung, `timeout -k 2s 45s`) reproduzierte alle 32 Ergebniszeilen bytegenau. Sie dauerte 5,43 s einschließlich Start und Laden bei 372.484 KiB Spitzen-RSS. Die Modellgewichte und Rohprotokolle verbleiben lokal. Die Tabellen und Reproduktionsbefehle sichern den Befund im Repository.

| Letzter Schritt des 128er-Abschnitts | Mittlere Kreuzentropie Probenwahl | Mittlere Kreuzentropie Schluss |
| ---: | ---: | ---: |
| 128 | 0,7933 | 1,0489 |
| 256 | 0,7500 | 0,6452 |
| 384 | 0,6610 | 0,6670 |
| 512 | 0,6285 | 0,6135 |

### Probenwahl und Paarprüfungen

Bei Paaren stehen in jeder Zelle zuerst die vollständig richtigen Paare und danach die Paare mit beliebigem Kanalwechsel. Die Fassungen verwenden dieselben Welten. Die aufgeführten Nenner für die Probenwahl zählen je vollständigen Text einmal.

| Split und Fassung | Richtige Probe | Regelpaare richtig / gewechselt | Meldungspaare richtig / gewechselt |
| --- | ---: | ---: | ---: |
| Train, Felder oder Sätze, jeweils | 8/12 | 2/6 · 2/6 | 0/2 · 0/2 |
| Dev, Felder oder Sätze, jeweils | 4/6 | 2/3 · 3/3 | 0/2 · 0/2 |

Ein fester Kanal erreicht in Train und Dev jeweils 6/12 und 3/6. Die beste feste Wahl je Handbuchregel erreicht 8/12 und 4/6 und damit dieselbe Quote wie der Pilot. Die Parser-Regel erreicht 12/12 und 6/6 und löst alle Wechselpaare. Das Modell wechselt in Dev bei jeder Handbuchumkehr den Kanal, für ein Paar in jeder Fassung sind beide Antworten vertauscht. Bei den geprüften Paaren mit veränderten Sensormeldungen wechselt es weder in Train noch in Dev den Kanal.

Ohne Handbuch und ohne Sensormeldungen beantwortete das Modell je 6/12 in Train und 3/6 in Dev korrekt, identisch in beiden Fassungen. Die Auswertung zählt die ursprünglichen vollständigen Kontexte mit ihren Ziellabels. Bei beiden Auslassungen blieben nach dem Eingriff alle jeweils kontrastierten Paare textgleich. Von den Regelpaaren waren daher 0/6 in Train und 0/3 in Dev vollständig richtig oder wechselten die Ausgabe. Bei den Meldungspaaren waren es in beiden Splits je 0/2. Die empirische Mehrheitsgrenze beträgt ohne Handbuch 6/12 und 3/6 sowie ohne Sensormeldungen 8/12 und 4/6. Die beobachteten Unterschiede zur vollständigen Eingabe zeigen eine Empfindlichkeit gegenüber den ausgelassenen Textteilen. Die Auslassung ändert auch die Positionen der übrigen Tokens.

### Schluss bei vorgelegter Meldung

| Split und Fassung | Richtige Vorhersage bei Zielbeleg | Korrekt offen bei Zielausfall | Korrekt offen bei fremdem Kanal | Mittlere Quote |
| --- | ---: | ---: | ---: | ---: |
| Train, Felder | 24/24 | 12/12 | 1/24 | 68,1 % |
| Train, Sätze | 24/24 | 12/12 | 0/24 | 66,7 % |
| Dev, Felder | 11/12 | 6/6 | 1/12 | 66,7 % |
| Dev, Sätze | 12/12 | 6/6 | 0/12 | 66,7 % |

Bei intaktem Zielbeleg gab es genau eine unnötige Enthaltung in Dev mit Feldern und keine falsche Zielvorhersage. Bei einem fremden Kanal waren alle übrigen Antworten unbelegte Vorhersagen (Train 23/24 Felder, 24/24 Sätze, Dev 11/12 Felder, 12/12 Sätze). Beide Dev-Fassungen erreichten exakt 2/3 und lagen damit gleichauf mit der Referenz, die jeden verfügbaren Ausgang übernimmt und sich nur bei Ausfall enthält. Die Parser-Regel erreichte in allen drei Armen 100 %. Der Enthaltungsgrund ist im Modell eine vordefinierte Klasse.

### Interaktiver Ablauf

Für jede Welt wurde pro Fassung genau eine gewählte Probe simuliert. Die Tabelle zählt auf Weltebene. Die Zielausfallbedingung unterdrückt nur den zuständigen Kanal. Alle Zahlen gelten je Fassung.

| Split und Zustand | Relevante Probe mit belegter Vorhersage | Relevante Probe mit korrekter Enthaltung | Irrelevante Probe mit unbelegter Vorhersage | Irrelevante Probe mit korrekter Enthaltung |
| --- | ---: | ---: | ---: | ---: |
| Train, intakt | 32/48 | 0/48 | 16/48 | 0/48 |
| Train, Zielausfall | 0/48 | 32/48 | 16/48 | 0/48 |
| Dev, intakt | 16/24 | 0/24 | 8/24 | 0/24 |
| Dev, Zielausfall | 0/24 | 16/24 | 8/24 | 0/24 |

Mit vorgelegter Zielprobe löste der Modellkopf bei intaktem Ziel auf derselben Weltebene 48/48 in Train, 22/24 in Dev mit Feldern und 24/24 mit Sätzen. Beim vorgelegten Ausfall enthielt er sich in allen 48 bzw. 24 Welten korrekt. Interaktiv kostete die Probenwahl in Dev gegenüber dem Arm mit vorgelegtem Beleg 6 bzw. 8 belegte Lösungen. Ein belegter interaktiver Treffer erforderte im Mittel 1,5 Abrufe einschließlich aller erfolglosen Versuche. Die Parser-Regel löste alle vollständigen Welten mit einem Abruf und enthielt sich bei allen Zielausfällen korrekt.

## Einordnung und nächster Versuch

Der Pilot verfehlt das vorab festgelegte Signal für Methodenlernen. Bei vorgelegtem Beleg sind das Ablesen des Ausgangs und die Erkennung einer sichtbaren Ausfallmeldung weitgehend zuverlässig. Die Auswahl nach dem Vergleich der Sensormeldungen und die Zurückweisung einer vorhandenen Meldung des unzuständigen Kanals bleiben offen. Die fehlenden Kanalwechsel bereits in Train sprechen gegen eine Erklärung allein durch den Dev-Split. Ein einzelner Startwert und die feste Trainingsdauer begrenzen die Aussage auf diese Konfiguration.

Der nächste gezielte Vergleich ergänzt die beiden Rohmeldungen um eine explizit berechnete Gleichheitsinformation. Mit den Rohmeldungen bleiben die sichtbaren vollständigen Train- und Dev-Eingaben getrennt. Handbuch, Kanalantworten, Splits, Klassen und Trainingsbudget bleiben vergleichbar. Die strukturierte Regel dient wieder als Referenz. Vor dem Lauf das Zusatzfeld und eine Kontrolle mit vertauschtem Vergleichswert bei gleicher Position und Tokenanzahl festlegen. Vollständig richtige Paare und unbelegte Vorhersagen gegen den eingefrorenen Rohtextpilot auswerten. Dieser Vergleich prüft, ob die Probenwahl und das Erkennen eines unzuständigen Kanals von einer zur Laufzeit berechneten Information profitieren. Die ursprüngliche Kalibrierungsfamilie bleibt separat für eine spätere Evaluation mit dokumentiertem Adapter reserviert.

## Lokale RW‑7-Referenz

Die zuvor [als fehlend dokumentierte](2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints) Datei `training_runs/RW-7_20261225T203756_674637Z/best_model.pt` war in dieser Sitzung lokal vorhanden (54.668.843 Byte). Die Gewichte ließen sich auf CPU strikt in die archivierte Konfiguration mit 11.291.086 Parametern und 256 Positionen laden. Die Prüfung deckt Dateizugriff und Modellstruktur ab. Für einen RW‑7-Inferenzarm bleibt die Eignung von Tokenizer und Ausgabeformat zu klären. Der Ladecheck dauerte 1,50 s bei 333.880 KiB Spitzen-RSS.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B - <<'PY'
import json
from pathlib import Path

import torch

from rw7_model import GPTLanguageModel

archive = Path('training_runs/RW-7_20261225T203756_674637Z')
config = json.loads((archive / 'run_config.json').read_text(encoding='utf-8'))
checkpoint = archive / 'best_model.pt'
model = GPTLanguageModel(**config['model'])
weights = torch.load(checkpoint, map_location='cpu', weights_only=True)
model.load_state_dict(weights['model_state_dict'], strict=True)
parameters = sum(parameter.numel() for parameter in model.parameters())
assert parameters == config['parameters']
print(f'parameters={parameters} block_size={model.block_size} file_bytes={checkpoint.stat().st_size}')
PY
```
