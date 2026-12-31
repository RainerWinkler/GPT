State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

Die strukturierte Prüfung der RW‑10-Sortierbahn mit zwei unabhängigen Klappen ist abgeschlossen. Die beobachtungsabhängige Strategie löst mit zwei Aktionen alle 8 vollständigen Welten. Jede der 6 festen Zweierfolgen löst 4 von 8. Vier Ausfallverläufe und die acht Kontrollen ohne Probenzugriff bleiben begründet offen. Es gab keine falsche Vorhersage. [Protokoll und Resultate](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) · [Simulator](rw10_sorter_calibration.py) · [Unabhängiger Prüfer](test_rw10_sorter_calibration.py)

## Bisherige Erkenntnisse

| Bereich | Befund und Bedeutung für RW‑10 |
| --- | --- |
| RW‑7 und World v1 | Das archivierte Modell hatte 11,29 Mio. Parameter und 256 Positionen. Es beantwortete einfache Fragen zu einer beobachteten Welt. Die Kopplung von Kontextstil und Fragetyp bot einen möglichen sprachlichen Kurzschluss. RW‑10 muss Formulierung, Fallzustand und erwartete Antwort möglichst unabhängig variieren. [RW‑7-Bericht](reports/2026-12-25-world-v1-gpt-training-rw-7.md) |
| RW‑9 und TypeScript | Beim Bereichsfilter bestanden Modell und Comparator-Regel dieselben 42 Fälle. Die 8.192-Token-Erweiterung bestand 8 von 8 langen Fällen in dieser engen Aufgabe. In der Gruppierungs-Transfersuite löste der fortgesetzte Checkpoint 8 von 12 Reparaturen und beließ 1 von 4 korrekten Kontrollen unverändert. Die Schlüsselwortregel erreichte 7 von 12 und 3 von 4. In RW‑10 zählen deshalb unabhängige Kontrollen, Übertragbarkeit und der Zugewinn gegenüber einfachen Regeln. [RW‑9-Abschlussbericht](reports/2026-12-30-rw-9-typescript-repair.md) |
| RW‑10 und Erfahrungswelt | `rw10_experiences.py` und Notebook 10 erzeugen aus einem gemeinsamen simulierten Weltzustand visuelle und sprachliche Beobachtungen. Die Handlung ist im bisherigen Schachtelversuch vorgegeben. Gezielte Auswahl einer informativen Handlung und anschließende Revision sind der nächste Prüfgegenstand. [Erfahrungswelt](research_plans/2026-12-30-rw-10-erfahrungswelt.md) · [Plan zur lokalen Kognition](research_plans/2026-12-30-rw-10-lokale-kognition.md) |
| KEKS-CPU | Bei rund 11 Mio. Parametern, zwei CPU-Threads und Batchgröße 1 dauerte ein synthetischer Trainingsschritt mit 1.024 Tokens rund 0,60 s. Bei 8.192 Tokens lag der Median aus drei Schritten bei 12,12 s, mit 1.482 MiB Spitzen-RSS. Die Messung gilt für den getesteten CPU-Kernel und die dokumentierte Konfiguration. Für den Sortierbahn-Pilot genügen zunächst kurze Eingaben und eine lokale Regelreferenz. [KEKS-Servermessung](reports/2026-12-30-rw-10-methodenlernen.md#servermessung-am-31-dezember) |

## Letzte Läufe und nächstes Arbeitspaket

Der [gepaarte Ausfallversuch zu `N`](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks) bestätigt die Handtabelle über alle acht Welten. Bei vorab sichtbarem Ausfall löst die Ausweichregel vier Welten mit `L = R` und lässt vier offen. Wird der Ausfall erst beim Aufruf sichtbar, bleibt nach `N` ein Platz für einen einzelnen Klappenbeleg. Damit bleiben alle acht Welten begründet offen. Beide Arme brauchen 16 Aufrufe, davon acht fehlgeschlagene bei spät erkennbarem Ausfall. Der feste Plan `L → R` löst auch bei spät erkennbarem Ausfall vier Welten. Bei intaktem `N` löst die adaptive Regel alle acht. Keine falsche oder unbelegte Vorhersage. Alle 15 Sortierbahn-Tests bestanden in 0,06 s bei 15,75 MiB Spitzen-RSS.

Der [gepaarte Prüfversuch](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#ergebnis-auf-keks) vergleicht bei vorgelegtem `N` die eigene Folgeprobenwahl mit einem vorgelegten relevanten Verlauf. Je Textform wählte die Parser-Regel 12 von 12 relevanten Folgeproben. In beiden Armen löste sie 8 von 8 vollständigen Fällen und ließ 4 Ausfälle begründet offen. Auch alle 8 Kontrollen ohne Probenzugriff blieben begründet offen. Die feste Folgeprobe `L` löste interaktiv 4 von 8 vollständigen Fällen und bei vorgelegtem Beleg 8 von 8. Handgeschriebene Fehlerantworten wurden getrennt erkannt. Eine sinnentsprechende Formulierung außerhalb der Grammatik wurde als Eingabefehler gemeldet. Alle 13 Tests bestanden in 0,06 s bei 15,38 MiB Spitzen-RSS. [Textprotokoll](rw10_sorter_protocol.py) · [Prüfer](test_rw10_sorter_protocol.py)

Der geplante Inferenzarm mit einem vorhandenen, eingefrorenen Modell ist weiterhin blockiert. Im lokalen RW‑7-Laufarchiv fehlen die Gewichte. Die fünf vorhandenen RW‑9-Checkpoints wurden auf feste TypeScript-Labels trainiert. [Bestandsprüfung](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints)

Die [neue Trainings- und Entwicklungsfamilie](reports/2026-12-31-rw-10-sortierbahn-methodenfaelle.md#ergebnis-auf-keks) trennt die beiden sichtbaren Sensormeldungen von der Handbuchregel. Die strukturierte Strategie löst 48/48 Train- und 24/24 Dev-Fälle. Feste Proben erreichen 24/48 und 12/24. Die beste pro Regel feste Probe erreicht 32/48 und 16/24. In den je 48 und 24 gepaarten Ausfallfällen enthalten sich alle Strategien korrekt. Die gruppierten Splits betreffen ganze ungeordnete Sensorpaare samt Regeln und Ausfällen. Alle 19 Sortierbahn-Tests bestanden in 0,07 s bei 15,75 MiB Spitzen-RSS. [Fallgenerator](rw10_sorter_method_cases.py) · [Prüfer](test_rw10_sorter_method_cases.py)

**Nächster konkreter Schritt.** Erzeuge eine kurze kontrollierte Texteingabe für die neue Familie. Prüfe getrennt reine Textwechsel, eine geänderte Handbuchregel bei gleichen Meldungen und eine geänderte Meldung bei gleicher Regel. Miss bei gepaarten Kontrollen ohne Handbuch oder ohne Meldungen, welche Auswahl bereits ohne die jeweiligen Eingaben möglich ist. Halte Gruppen und verdeckte Ausgänge außerhalb der Modelleingabe. Die bisherige Kalibrierungsfamilie einschließlich Spiegelungen, Paraphrasen und Ausfallvarianten bleibt vollständig der Evaluation nach dem Einfrieren vorbehalten. Es wurde kein Modell trainiert.

## Offene Fragen

- Kann ein kleines Modell die passende Informationsquelle selbst wählen, den gefundenen Beleg korrekt deuten und bei fehlender Auflösung begründet offenlassen? Ein Vergleich mit bereits vorgelegtem Beleg hilft, Fehler beim Abruf von Fehlern bei der Auswertung zu unterscheiden. Der spätere Dokumentenversuch bietet dafür einen zweiten Anwendungsfall. [RW‑10-Bericht zum Methodenlernen](reports/2026-12-30-rw-10-methodenlernen.md)
- Wie viel bringen lokales Gedächtnis, eigene Interaktion und Gewichtsänderungen jeweils? Ein späterer Test mit erst nach dem Einfrieren festgelegten Fakten kann die Verwendung von Laufzeitbelegen gezielt prüfen. Offline-Inferenz und spätere Anpassung auf dem konkreten T16 brauchen eigene Messungen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Für geplante Weiterläufe sind der KEKS-Zeittrigger, die Wiederaufnahme des Status und die Durchsetzung der Budgets noch zu klären. Ein konkretes Wochenbudget und ein verifizierter Zugriff auf Nutzungsdaten stehen noch aus. [KEKS-Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)

## Entscheidungen des Menschen

Für den nächsten lokalen Arbeitsschritt ist keine Entscheidung erforderlich.
