State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

Der erste RW‑10-Sortierbahn-Pilot ist abgeschlossen. Die strukturierte Regelreferenz erfüllt die vorab festgelegten Kriterien in allen acht Verläufen derselben Fallfamilie. Vier Verläufe lösen Regel und Zielausgang auf, vier bleiben korrekt offen. Beide gleichwertigen Normalproben wurden erkannt, die Umkehrung in Stellung B wurde geprüft. [Versuchsprotokoll und Befund](reports/2026-12-31-rw-10-sortierbahn.md) · [Referenz](rw10_sorter.py) · [Prüfer](test_rw10_sorter.py)

## Bisherige Erkenntnisse

| Bereich | Befund und Bedeutung für RW‑10 |
| --- | --- |
| RW‑7 und World v1 | Das archivierte Modell hatte 11,29 Mio. Parameter und 256 Positionen. Es beantwortete einfache Fragen zu einer beobachteten Welt. Die Kopplung von Kontextstil und Fragetyp bot einen möglichen sprachlichen Kurzschluss. RW‑10 muss Formulierung, Fallzustand und erwartete Antwort möglichst unabhängig variieren. [RW‑7-Bericht](reports/2026-12-25-world-v1-gpt-training-rw-7.md) |
| RW‑9 und TypeScript | Beim Bereichsfilter bestanden Modell und Comparator-Regel dieselben 42 Fälle. Die 8.192-Token-Erweiterung bestand 8 von 8 langen Fällen in dieser engen Aufgabe. In der Gruppierungs-Transfersuite löste der fortgesetzte Checkpoint 8 von 12 Reparaturen und beließ 1 von 4 korrekten Kontrollen unverändert. Die Schlüsselwortregel erreichte 7 von 12 und 3 von 4. In RW‑10 zählen deshalb unabhängige Kontrollen, Übertragbarkeit und der Zugewinn gegenüber einfachen Regeln. [RW‑9-Abschlussbericht](reports/2026-12-30-rw-9-typescript-repair.md) |
| RW‑10 und Erfahrungswelt | `rw10_experiences.py` und Notebook 10 erzeugen aus einem gemeinsamen simulierten Weltzustand visuelle und sprachliche Beobachtungen. Die Handlung ist im bisherigen Schachtelversuch vorgegeben. Gezielte Auswahl einer informativen Handlung und anschließende Revision sind der nächste Prüfgegenstand. [Erfahrungswelt](research_plans/2026-12-30-rw-10-erfahrungswelt.md) · [Plan zur lokalen Kognition](research_plans/2026-12-30-rw-10-lokale-kognition.md) |
| KEKS-CPU | Bei rund 11 Mio. Parametern, zwei CPU-Threads und Batchgröße 1 dauerte ein synthetischer Trainingsschritt mit 1.024 Tokens rund 0,60 s. Bei 8.192 Tokens lag der Median aus drei Schritten bei 12,12 s, mit 1.482 MiB Spitzen-RSS. Die Messung gilt für den getesteten CPU-Kernel und die dokumentierte Konfiguration. Für den Sortierbahn-Pilot genügen zunächst kurze Eingaben und eine lokale Regelreferenz. [KEKS-Servermessung](reports/2026-12-30-rw-10-methodenlernen.md#servermessung-am-31-dezember) |

## Letzter Lauf und nächstes Arbeitspaket

Der Pilot lief mit `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 30s .venv/bin/python -B -m unittest -v test_rw10_sorter`. Beide Läufe bestanden die zwei Testmethoden einschließlich acht Untertests. Der Prüfer verwendet handberechnete Sollwerte, und die Referenz entscheidet anhand sichtbarer Eingaben. Im Pilot wurden weder ein Modell trainiert noch Durchsatz oder Speicherbedarf gemessen.

Der CPU-Vergleich bestand alle 14.007 Suiten. Der Einzelaufruf dauerte im Median 42,14 ms. Im laufenden Prozess waren es 0,1250 ms je Suite (8.002 Suiten/s), bei bis zu 14,0 MiB Spitzen-RSS. Die Suiten wiederholen dieselben acht Pilotverläufe. [Befehl, Messwerte und Auswertung](reports/2026-12-31-rw-10-sortierbahn-folge.md#messergebnis-auf-keks)

Die [zurückgehaltene Fallgruppe mit zwei Kalibrierungen](reports/2026-12-31-rw-10-sortierbahn-folge.md#zurückgehaltene-fallgruppe-mit-zwei-kalibrierungen) ist auf Papier ausgearbeitet. Bei zwei Aktionen löst `N → R` oder `N → L` je nach Beobachtung 8 von 8 vollständigen Welten. Jedes feste Zweierpaar löst 4 von 8 bei null falschen Vorhersagen. Vier zusätzliche Verläufe prüfen Enthaltung nach fehlender Übermittlung. Diese Werte sind Sollwerte für die nächste Implementierung.

**Nächster konkreter Schritt.** Die neue Regelvariante lokal als kleinen strukturierten Simulator mit unabhängiger Solltabelle umsetzen. Vorab Laufgrenze und Erfolgskriterien dokumentieren. Alle acht vollständigen Welten, sechs festen Zweierfolgen, vier Ausfallverläufe und die Kontrolle ohne Probe prüfen. Referenz und Prüfer des ursprünglichen Piloten als Vergleich heranziehen. Die neue Familie samt Varianten vom Training fernhalten. Erst nach bestandener strukturierter Prüfung einen Modellversuch mit eigener Hypothese und Ressourcengrenze planen.

## Offene Fragen

- Reproduzieren Simulator und unabhängiger Prüfer die handberechnete Lücke zwischen bedingter und fester Probenwahl, einschließlich Enthaltung bei fehlender Übermittlung?
- Kann ein kleines Modell die passende Informationsquelle selbst wählen, den gefundenen Beleg korrekt deuten und bei fehlender Auflösung begründet offenlassen? Ein Vergleich mit bereits vorgelegtem Beleg hilft, Fehler beim Abruf von Fehlern bei der Auswertung zu unterscheiden. Der spätere Dokumentenversuch bietet dafür einen zweiten Anwendungsfall. [RW‑10-Bericht zum Methodenlernen](reports/2026-12-30-rw-10-methodenlernen.md)
- Wie viel bringen lokales Gedächtnis, eigene Interaktion und Gewichtsänderungen jeweils? Diese Frage folgt nach der validierten Basisprüfung. Offline-Inferenz und spätere Anpassung auf dem konkreten T16 brauchen eigene Messungen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Für geplante Weiterläufe sind der KEKS-Zeittrigger, die Wiederaufnahme des Status und die Durchsetzung der Budgets noch zu klären. Ein konkretes Wochenbudget und ein verifizierter Zugriff auf Nutzungsdaten stehen noch aus. [KEKS-Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)

## Entscheidungen des Menschen

Für die strukturierte Prüfung der Fallgruppe ist keine Entscheidung erforderlich.
