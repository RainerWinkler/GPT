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

Im [Ausfallversuch zu `N`](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks) löste die adaptive Regel 8/8 Fälle bei intaktem `N`, 4/8 bei vorab sichtbarem Ausfall und 0/8 bei erst durch den Aufruf sichtbarem Ausfall. Der feste Plan `L → R` löste auch bei spät erkennbarem Ausfall 4/8. Die übrigen Fälle blieben begründet offen.

Im [gepaarten Prüfversuch mit vorgelegtem `N`](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#ergebnis-auf-keks) löste die Parser-Regel 8/8 vollständige Fälle bei eigener Probenwahl sowie 8/8 bei vorgelegtem Beleg. Die feste Folgeprobe `L` löste interaktiv 4/8 und bei vorgelegtem relevantem Beleg 8/8. Ausfälle und Kontrollen ohne Probenzugriff blieben begründet offen. Eine Formulierung außerhalb der Grammatik ergab einen Eingabefehler.

Die [RW‑7-Gewichte](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz) sind jetzt lokal vorhanden und laden strikt mit der archivierten Konfiguration. Für einen Inferenzarm mit diesem Modell ist die Eignung von Tokenizer und Ausgabeformat weiterhin offen. Die fünf RW‑9-Checkpoints wurden auf feste TypeScript-Labels trainiert. [Frühere Bestandsprüfung](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints)

In der [Train- und Dev-Übungsfamilie](reports/2026-12-31-rw-10-sortierbahn-methodenfaelle.md#ergebnis-auf-keks) bestimmen zwei sichtbare Meldungen und eine sichtbare Handbuchregel die Probe. Die strukturierte Strategie löste 48/48 Train- und 24/24 Dev-Fälle. Feste Proben lösten je 24/48 und 12/24, die beste pro Regel feste Wahl 32/48 und 16/24. Die Splits trennen ganze ungeordnete Sensorpaare samt Regeln und Ausfällen.

In den [kontrollierten Methodentexten](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löste die Parser-Regel je Fassung 48/48 vollständige Train- und 24/24 Dev-Fälle. Bei ausgefallenem Zielkanal oder vorgelegter Meldung des unzuständigen Kanals blieb das Ziel stets begründet offen. Alle 24/12 Regelpaare und je 8 Meldungspaare wechselten wie erwartet die Sollprobe. Ohne Handbuch begrenzt identischer Text die Probenwahl auf 24/48 und 12/24, ohne Meldungen auf 32/48 und 16/24. Auf den balancierten Paaren beträgt die Grenze in beiden Kontrollen 50 Prozent. Alle 23 Sortierbahn-Tests bestanden in 0,07 s bei 15,88 MiB Spitzen-RSS. [Textprotokoll](rw10_sorter_method_text.py) · [Prüfer](test_rw10_sorter_method_text.py)

Der [Daten- und Tokenizer-Audit](reports/2026-12-31-rw-10-sortierbahn-lernpilot.md#vollständiges-ergebnis) fand 144 unterschiedliche vollständige Train- und 72 Dev-Eingaben. Phasengleiche Überschneidungen gab es nur unter vier Auslassungskontrollen ohne Sensormeldungen. Dev kombiniert bekannte Stufen. Beide Tokenizer decken sämtliche Dev-Eingaben mit in Train beobachteten IDs ab. Lexeme benötigen höchstens 108 Positionen, Zeichen bis zu 323. Alle 23 Sortierbahn-Tests und der wiederholte [Audit](rw10_sorter_learning_audit.py) bestanden. Es wurde noch kein Modell trainiert.

Der [CPU-Lernpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) verfehlte das vorab festgelegte Kriterium für Methodenlernen. Mit 10,81 Mio. Parametern, Startwert 1729 und 512 Schritten brauchte er 219,27 s bei 630 MiB Spitzen-RSS auf zwei Threads. In Dev gelangen je Fassung 4/6 Probenwahlen wie bei fester Wahl je Regel und 0/2 Meldungswechselpaare. Je 16/24 vollständige Welten wurden im interaktiven Arm belegt gelöst, in den übrigen 8/24 entstanden unbelegte Vorhersagen. Bei vorgelegtem Beleg erkannte das Modell Zielausfälle in je 6/6, enthielt sich bei intakter fremder Meldung aber nur in 1/12 bzw. 0/12. Gewichte liegen lokal in `checkpoints/rw10-method-pilot-1729.pt`. Nach erneutem Laden stimmten alle Metriken überein. Alle 23 vorhandenen Sortierbahn-Tests und die technische Vorprüfung bestanden. [Runner](rw10_sorter_learning_pilot.py)

**Laufender Arbeitsschritt.** Der [Vergleich mit berechnetem Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) ist vorab festgelegt. Alle 23 Tests und die technische Vorprüfung bestanden. Vollständige Train- und Dev-Eingaben bleiben in beiden Signalarmen getrennt. Das Signal ergänzt höchstens eine Position. Es folgt ein einzelner CPU-Lauf mit 512 Updates, Startwert 1729 und 600 s Zeitgrenze. Danach den gespeicherten Checkpoint erneut auswerten, die zwei Signalwerte direkt vergleichen und das Ergebnis gegen den Rohtextpiloten einordnen. Die ursprüngliche Kalibrierungsfamilie mit Spiegelungen, Paraphrasen und Ausfallvarianten bleibt einer separaten Evaluation vorbehalten.

## Offene Fragen

- Kann ein kleines Modell die passende Informationsquelle selbst wählen, den gefundenen Beleg korrekt deuten und bei fehlender Auflösung begründet offenlassen? Ein Vergleich mit bereits vorgelegtem Beleg hilft, Fehler beim Abruf von Fehlern bei der Auswertung zu unterscheiden. Der spätere Dokumentenversuch bietet dafür einen zweiten Anwendungsfall. [RW‑10-Bericht zum Methodenlernen](reports/2026-12-30-rw-10-methodenlernen.md)
- Wie viel bringen lokales Gedächtnis, eigene Interaktion und Gewichtsänderungen jeweils? Ein späterer Test mit erst nach dem Einfrieren festgelegten Fakten kann die Verwendung von Laufzeitbelegen gezielt prüfen. Offline-Inferenz und spätere Anpassung auf dem konkreten T16 brauchen eigene Messungen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Für geplante Weiterläufe sind der KEKS-Zeittrigger, die Wiederaufnahme des Status und die Durchsetzung der Budgets noch zu klären. Ein konkretes Wochenbudget und ein verifizierter Zugriff auf Nutzungsdaten stehen noch aus. [KEKS-Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)

## Entscheidungen des Menschen

Für den nächsten lokalen Arbeitsschritt ist keine Entscheidung erforderlich.
