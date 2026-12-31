|State: ready|

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

Der nächste Forschungsschritt ist vorbereitet. Der aktuelle Auftrag endet mit dieser Übergabe. Die Sortierbahn wurde bisher auf dem Papier beschrieben. Für diese Übergabe wurden keine weiteren Experimente gestartet.

## Bisherige Erkenntnisse

| Bereich | Befund und Bedeutung für RW‑10 |
| --- | --- |
| RW‑7 und World v1 | Das archivierte Modell hatte 11,29 Mio. Parameter und 256 Positionen. Es beantwortete einfache Fragen zu einer beobachteten Welt. Die Kopplung von Kontextstil und Fragetyp bot einen möglichen sprachlichen Kurzschluss. RW‑10 muss Formulierung, Fallzustand und erwartete Antwort möglichst unabhängig variieren. [RW‑7-Bericht](reports/2026-12-25-world-v1-gpt-training-rw-7.md) |
| RW‑9 und TypeScript | Beim Bereichsfilter bestanden Modell und Comparator-Regel dieselben 42 Fälle. Die 8.192-Token-Erweiterung bestand 8 von 8 langen Fällen in dieser engen Aufgabe. In der Gruppierungs-Transfersuite löste der fortgesetzte Checkpoint 8 von 12 Reparaturen und beließ 1 von 4 korrekten Kontrollen unverändert. Die Schlüsselwortregel erreichte 7 von 12 und 3 von 4. In RW‑10 zählen deshalb unabhängige Kontrollen, Übertragbarkeit und der Zugewinn gegenüber einfachen Regeln. [RW‑9-Abschlussbericht](reports/2026-12-30-rw-9-typescript-repair.md) |
| RW‑10 und Erfahrungswelt | `rw10_experiences.py` und Notebook 10 erzeugen aus einem gemeinsamen simulierten Weltzustand visuelle und sprachliche Beobachtungen. Die Handlung ist im bisherigen Schachtelversuch vorgegeben. Gezielte Auswahl einer informativen Handlung und anschließende Revision sind der nächste Prüfgegenstand. [Erfahrungswelt](research_plans/2026-12-30-rw-10-erfahrungswelt.md) · [Plan zur lokalen Kognition](research_plans/2026-12-30-rw-10-lokale-kognition.md) |
| KEKS-CPU | Bei rund 11 Mio. Parametern, zwei CPU-Threads und Batchgröße 1 dauerte ein synthetischer Trainingsschritt mit 1.024 Tokens rund 0,60 s. Bei 8.192 Tokens lag der Median aus drei Schritten bei 12,12 s, mit 1.482 MiB Spitzen-RSS. Die Messung gilt für den getesteten CPU-Kernel und die dokumentierte Konfiguration. Für den Sortierbahn-Pilot genügen zunächst kurze Eingaben und eine lokale Regelreferenz. [KEKS-Servermessung](reports/2026-12-30-rw-10-methodenlernen.md#servermessung-am-31-dezember) |

## Nächstes Arbeitspaket

**RW‑10 · Sortierbahn als reproduzierbare Diagnose vorbereiten.** Beim nächsten für Forschung gestarteten KEKS-Auftrag die Fälle und die strukturierte Regelreferenz aus dem [Sortierbahn-Entwurf](research_plans/2026-12-30-rw-10-lokale-kognition.md#ein-möglicher-erster-versuch-auf-dem-papier) in eine kleine ausführbare Prüfung überführen.

1. Halte für die Regeln Farbe und Größe erwartete Ausgänge unabhängig von der Referenzimplementierung fest. Verwende gepaarte Fälle mit demselben Anfang und unterschiedlichen entscheidenden Beobachtungen. Decke die Umkehrung in Stellung B, zwei gleich informative Proben, eine uninformative Probe und eine fehlende Beobachtung ab.
2. Implementiere eine deterministische Referenz, die aus den sichtbaren Fakten die noch plausiblen Regeln und die informativen Proben bestimmt. Prüfe sie lokal mit `.venv/bin/python` gegen die vorher festgelegten Erwartungen. Der verborgene Zustand des Simulators gehört in die unabhängige Auswertung.
3. Halte Prüfkommando, Fallzahlen, Ergebnisse und den nächsten Schritt hier fest. Das Paket ist abgeschlossen, wenn beide Regelvarianten korrekt aufgelöst werden, beide gleichwertigen Proben anerkannt werden und die offenen Fälle korrekt offenbleiben. Bei Abweichungen werden zuerst Fallannahmen, Referenz und Prüfer abgeglichen. Der Umfang dieses Pakets ist auf Fälle, Referenz und deren Prüfung begrenzt.

Danach folgt die Wiederholung bei identischer Konfiguration und ein kurzer Durchsatz- und Speichervergleich für einen repräsentativen lokalen Lauf. Anschließend wird entschieden, welcher Fall einem kleinen Modell einen überprüfbaren Vorteil gegenüber einer einfachen Regelsteuerung erlauben könnte. Ein Modelltraining ist ein nachgelagertes Arbeitspaket mit eigener Hypothese und Ressourcengrenze.

## Offene Fragen

- Welche zurückgehaltenen Fälle brauchen eine abweichende Handlung oder eine zweite Probe? Solche Fälle prüfen, ob eine gelernte Strategie über eine feste Abfolge hinausreicht.
- Kann ein kleines Modell die passende Informationsquelle selbst wählen, den gefundenen Beleg korrekt deuten und bei fehlender Auflösung begründet offenlassen? Ein Vergleich mit bereits vorgelegtem Beleg hilft, Fehler beim Abruf von Fehlern bei der Auswertung zu unterscheiden. Der spätere Dokumentenversuch bietet dafür einen zweiten Anwendungsfall. [RW‑10-Bericht zum Methodenlernen](reports/2026-12-30-rw-10-methodenlernen.md)
- Wie viel bringen lokales Gedächtnis, eigene Interaktion und Gewichtsänderungen jeweils? Diese Frage folgt nach der validierten Basisprüfung. Offline-Inferenz und spätere Anpassung auf dem konkreten T16 brauchen eigene Messungen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Für geplante Weiterläufe sind der KEKS-Zeittrigger, die Wiederaufnahme des Status und die Durchsetzung der Budgets noch zu klären. Ein konkretes Wochenbudget und ein verifizierter Zugriff auf Nutzungsdaten stehen noch aus. Das erste lokale Arbeitspaket kann in einem für Forschung gestarteten KEKS-Auftrag bearbeitet werden. [KEKS-Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
