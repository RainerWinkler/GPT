# RW‑10 · Strukturierte Prüfung der verzweigten Kalibrierung

## Protokoll vor der Ausführung

**Fragestellung und Hypothese.** Prüft der Simulator den Nutzen einer vom ersten Ergebnis abhängigen zweiten Probe? Mit zwei Aktionen soll `N` und anschließend `R` bei `links` beziehungsweise `L` bei `rechts` alle acht vollständigen Welten auflösen. Jede der sechs festen Zweierfolgen soll höchstens vier Welten auflösen. Der Versuch verwendet die [handberechnete Falltabelle und die Ausfallspezifikation](2026-12-31-rw-10-sortierbahn-folge.md#handberechnete-sollwerte).

**Methode und Vergleich.** Der Simulator berechnet die beobachteten Ausgänge aus Normalregel und Klappeneinstellungen. Controller erhalten den sichtbaren Verlauf und das verbleibende Angebot. Alle Controller verwenden für die abschließende Entscheidung dieselbe Auswertung der gelieferten Beobachtungen. Die Sollprüfung übernimmt die acht Zeilen aus der Fallanalyse als explizite Tabelle und bestimmt mögliche Zielausgänge durch Tabellensuche. Sie prüft auch den simulierten Zielausgang, die gemeinsamen Anfangsbeobachtungen und die drei regulären Probeergebnisse je Welt. Der [ursprüngliche Pilot](2026-12-31-rw-10-sortierbahn.md) läuft zur Regressionskontrolle in derselben Testsuite mit.

**Erfolgskriterien.** Acht korrekte Lösungen für die bedingte Strategie, je vier für jede feste Reihenfolge und acht begründete Enthaltungen ohne Probenzugriff. Alle Strategien müssen in den vollständigen Fällen ohne falsche Vorhersage und ohne unbegründete Enthaltung abschließen. Für die bedingte Strategie müssen vier Zusatzläufe nach `N` und ausgefallener zielrelevanter Probe offen bleiben. Der Ausfall muss beim Aufruf desselben Kanals auch in anderer Aufrufposition sichtbar bleiben. Die Tests prüfen die beobachtungsabhängige Folgeprobe, den Verbrauch eines Aktionsplatzes auch bei Ausfall, das Limit von zwei Aufrufen, die Sperre bereits verwendeter Proben und die Ablehnung unbekannter Probeaktionen. In den vollständigen Welten bleibt der Zielausgang nach der ersten Probe in beiden Zweigen offen.

**Konfiguration und Abbruch.** Acht deterministische vollständige Welten, vier Ausfallverläufe, Python-Standardbibliothek und ein angeforderter Rechenthread. Kein Startwert für Zufallszahlen erforderlich. Die ganze Fallfamilie einschließlich Varianten bleibt für die Evaluation zurückgehalten. Für den Prüflauf werden unter einer Sekunde und 32 MiB erwartet. Der Befehl bricht beim ersten fehlgeschlagenen Test ab. Die harte Grenze liegt bei 32 Sekunden einschließlich Kill-Frist. Ein Lauf; bei einem reproduzierbaren Widerspruch zuerst Fallregeln, Simulator und Solltabelle abgleichen.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration
```

## Umsetzung

Der [Simulator](../../../rw10_sorter_calibration.py) nutzt die Normalregel aus dem [ursprünglichen Piloten](../../../rw10_sorter.py) und berechnet die Ausgänge in B aus zwei unabhängigen Klappen. Die Auswertung durchsucht die acht möglichen Welten. Eine Meldung `fehlt` verbraucht eine Probe und liefert keine Information über den Weltzustand. Die zwei Anfangsbeobachtungen sind in allen acht Welten gleich und schränken diese Menge nicht weiter ein. Der [Prüfer](../../../test_rw10_sorter_calibration.py) übernimmt die expliziten Eingaben, Probeergebnisse und Zielausgänge aus der Handtabelle. Bei den Ausfallpaaren prüft er zusätzlich dieselben Aktionen in umgekehrter Reihenfolge.

## Ergebnis auf KEKS

Python 3.12.3 unter Linux x86‑64. Der oben angegebene Befehl bestand alle acht Testmethoden, davon zwei aus dem ursprünglichen Pilot und sechs zur Kalibrierung. `unittest` meldete `0,002 s`, GNU `time` einschließlich Prozessstart `0,05 s` und `15.744 KiB` Spitzen-RSS (15,38 MiB). Das ist eine Laufzeitkontrolle für die ganze Suite aus einem Lauf.

| Strategie | Verläufe | Richtige Vorhersagen | Falsche Vorhersagen | Begründet offen |
| --- | ---: | ---: | ---: | ---: |
| Bedingt `N → R` oder `N → L`, vollständig | 8 | 8 | 0 | 0 |
| Fest `N → L` | 8 | 4 | 0 | 4 |
| Fest `L → N` | 8 | 4 | 0 | 4 |
| Fest `N → R` | 8 | 4 | 0 | 4 |
| Fest `R → N` | 8 | 4 | 0 | 4 |
| Fest `L → R` | 8 | 4 | 0 | 4 |
| Fest `R → L` | 8 | 4 | 0 | 4 |
| Ohne Probenzugriff | 8 | 0 | 0 | 8 |
| Bedingt bei Ausfall der zielrelevanten Probe | 4 | 0 | 0 | 4 |
| Dieselben Ausfälle bei umgekehrter Aufrufposition | 4 | 0 | 0 | 4 |

Es gab keine unbegründete Enthaltung. In den vollständigen Fällen wählte die Strategie viermal `R` und viermal `L` als Folgeprobe. `N` bestimmte die Normalregel, während beide Zielausgänge möglich blieben. Die jeweils gewählte zweite Probe legte den Zielausgang fest. In den vier Ausfallverläufen wurde die zweite Probe ausgeführt und der zweite Aktionsplatz verbraucht. Die Solltabelle bestätigte in jedem Fall beide möglichen Zielausgänge. Der Simulator stoppte nach zwei Aktionen und wies sowohl die Wiederholung einer ausgefallenen Probe als auch eine unbekannte Aktion zurück.

## Schlussfolgerung und nächster Schritt

Unter demselben Budget und mit derselben Auswertung gelieferter Beobachtungen stieg der Anteil aufgelöster vollständiger Fälle durch beobachtungsabhängige Probenwahl von 50 auf 100 Prozent. Die acht vollständigen Welten decken die Kombinationen dieser einen Regelvariante ab. Der Befund liefert eine strukturierte Vergleichsbasis für einen Modellversuch. Die vier Ausfallverläufe betreffen Ausfälle der zielrelevanten Folgeprobe. Ausfälle von `N` und optimale Wiederherstellung nach Ausfällen wurden in diesem Versuch nicht systematisch verglichen.

Für die nächste Sitzung ist ein kleines, vorab festgelegtes Inferenzprotokoll mit eingefrorenem lokalem Modell die nächste Aufgabe. Dabei sollen dieselben Fälle einmal mit eigener Wahl der Folgeprobe und einmal mit bereits vorgelegtem relevanten Verlauf bewertet werden. Folgeprobe, Schlussfolgerung und Enthaltung sind einzeln zu zählen. Eine einfache Parser-Regel und die hier geprüfte strukturierte Strategie dienen als Vergleich. Getrennte sprachliche Varianten und neue, erst nach dem Einfrieren festgelegte Fakten sollen unterscheiden, ob das Modell das Handbuch und die Laufzeitbelege nutzt. Dafür sind zunächst lokale Checkpoint-Eignung, Eingabelänge, Aktionsformat und CPU-Grenze zu klären. Die Kalibrierungsfamilie samt Varianten bleibt für die Evaluation reserviert. Es wurde kein Modell ausgeführt.
