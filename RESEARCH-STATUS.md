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

## Letzter Lauf und nächstes Arbeitspaket

Der letzte [Prüflauf](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md#ergebnis-auf-keks) bestand alle 8 Testmethoden, darunter 2 Regressionstests aus dem [ursprünglichen Pilot](reports/2026-12-31-rw-10-sortierbahn.md). Die Suite brauchte einschließlich Prozessstart 0,05 s bei 15,38 MiB Spitzen-RSS. Die vorab [handberechnete Solltabelle](reports/2026-12-31-rw-10-sortierbahn-folge.md#handberechnete-sollwerte) bestätigt Zielausgänge und fehlende Auflösbarkeit. Die Ausfälle wurden auch bei umgekehrter Aufrufposition geprüft. Ein Modell war an diesem Lauf nicht beteiligt.

Der CPU-Vergleich bestand alle 14.007 Suiten. Der Einzelaufruf dauerte im Median 42,14 ms. Im laufenden Prozess waren es 0,1250 ms je Suite (8.002 Suiten/s), bei bis zu 14,0 MiB Spitzen-RSS. Die Suiten wiederholen dieselben acht Pilotverläufe. [Befehl, Messwerte und Auswertung](reports/2026-12-31-rw-10-sortierbahn-folge.md#messergebnis-auf-keks)

**Nächster konkreter Schritt.** Prüfe, welcher bereits lokal vorhandene eingefrorene Checkpoint für kurze Eingaben und ein eindeutiges Aktionsformat geeignet ist. Protokolliere dann einen kleinen CPU-Inferenzvergleich derselben Fälle mit eigener Probenwahl und mit bereits vorgelegtem relevantem Verlauf. Zähle Folgeprobe, Schlussfolgerung und Enthaltung getrennt und lege Erfolgskriterien, Parser-Regel als zusätzliche Vergleichslinie und Zeitgrenze vorab fest. Die Familie samt Varianten bleibt vom Training ausgeschlossen. Wenn kein passender Checkpoint lokal verfügbar ist, entwickle zunächst unabhängig davon das Auswertungsformat und die Parser-Vergleichslinie mit handgeschriebenen Ausgaben.

## Offene Fragen

- Kann ein kleines Modell die passende Informationsquelle selbst wählen, den gefundenen Beleg korrekt deuten und bei fehlender Auflösung begründet offenlassen? Ein Vergleich mit bereits vorgelegtem Beleg hilft, Fehler beim Abruf von Fehlern bei der Auswertung zu unterscheiden. Der spätere Dokumentenversuch bietet dafür einen zweiten Anwendungsfall. [RW‑10-Bericht zum Methodenlernen](reports/2026-12-30-rw-10-methodenlernen.md)
- Wie viel bringen lokales Gedächtnis, eigene Interaktion und Gewichtsänderungen jeweils? Ein späterer Test mit erst nach dem Einfrieren festgelegten Fakten kann die Verwendung von Laufzeitbelegen gezielt prüfen. Offline-Inferenz und spätere Anpassung auf dem konkreten T16 brauchen eigene Messungen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Für geplante Weiterläufe sind der KEKS-Zeittrigger, die Wiederaufnahme des Status und die Durchsetzung der Budgets noch zu klären. Ein konkretes Wochenbudget und ein verifizierter Zugriff auf Nutzungsdaten stehen noch aus. [KEKS-Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)

## Entscheidungen des Menschen

Für den nächsten lokalen Arbeitsschritt ist keine Entscheidung erforderlich.
