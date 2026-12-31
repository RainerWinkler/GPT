State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

Das [berechnete Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) ließ die Probenwahl in beiden Dev-Fassungen bei 4/6 und die Meldungspaare bei 0/2. Das Vertauschen des Signals an derselben Tokenposition änderte 0/216 vollständige Klassenausgaben über Train und Dev. Je Dev-Fassung löste das Modell 16/24 intakte Welten mit einem belegten Ergebnis und gab in 8/24 eine unbelegte Vorhersage. Bei vorgelegter fremder Meldung enthielt es sich in 0/12 Fällen je Fassung. Der Lauf mit 10,81 Mio. Parametern, Startwert 1729 und 512 Updates dauerte 220,50 s bei 634 MiB Spitzen-RSS auf zwei CPU-Threads. Alle 23 Sortierbahn-Tests und die Vorprüfung bestanden. Der lokale Checkpoint `checkpoints/rw10-method-comparison-1729.pt` reproduzierte alle 70 Ergebniszeilen. [Runner und Reproduktion](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#reproduktion)

## Vergleichsgrundlage

- Der [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) erreichte dieselben interaktiven Quoten und je 4/6 Probenwahlen. Bei vorgelegter fremder Meldung enthielt er sich in 1/12 Fällen mit Feldern und in 0/12 mit Sätzen. `checkpoints/rw10-method-pilot-1729.pt` liegt lokal vor und wurde erneut ausgewertet.
- In der [Train- und Dev-Übungsfamilie](reports/2026-12-31-rw-10-sortierbahn-methodenfaelle.md#ergebnis-auf-keks) legen zwei sichtbare Meldungen und eine Handbuchregel den zuständigen Kanal fest. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löst 48/48 Train- und 24/24 Dev-Welten je Fassung mit einem Abruf. Bei Zielausfall und vorgelegter fremder Meldung bleibt sie begründet offen. Der [Datenaudit](reports/2026-12-31-rw-10-sortierbahn-lernpilot.md#vollständiges-ergebnis) weist 144 vollständige Train- und 72 vollständige Dev-Eingaben mit getrennten Sensorpaaren aus. Dev kombiniert bekannte Meldungsstufen.
- In der separaten [Kalibrierungsfamilie mit zwei Klappen](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) löst die adaptive Regel 8/8 intakte Welten in zwei Aktionen. Jede feste Zweierfolge löst 4/8. Bei spät sichtbarem Ausfall von `N` fallen die adaptiven Lösungen auf 0/8, während `L → R` 4/8 löst. Der [Vergleich mit vorgelegter Probe](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#ergebnis-auf-keks) trennt Abrufqualität von der Auswertung. [Ausfallversuch](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks)
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz (11,29 Mio. Parameter). Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für einen Inferenzarm bleiben zu prüfen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) zeigt den Wert einfacher Referenzen und unabhängiger Transferkontrollen. Die [KEKS-CPU-Messung](reports/2026-12-30-rw-10-methodenlernen.md#servermessung-am-31-dezember) begründet kurze Eingaben für weitere Piloten.

## Nächster konkreter Schritt

Eine kleine Prüfserie für die Extraktion der Handbuchzuordnung vorbereiten. Nur die Handbuchzeile paraphrasieren, die beiden Zuordnungen je Regelpaar vorab festlegen und mehrdeutige oder unvollständige Fälle mit Soll-Enthaltung ergänzen. Sensormeldungen, Kanalantworten und Fälle aus der Übungsfamilie unverändert verwenden. Den vorhandenen Parser und die strukturierte Strategie mit unabhängig vorgegebenen Zuordnungen vergleichen. Korrekte Extraktion, begründete Enthaltung und resultierende Kanalwahl getrennt messen. Erst danach über einen kleinen lernenden Extraktor entscheiden. Die Kalibrierungsfamilie mit zwei Klappen bleibt für einen getrennten Transfer mit dokumentiertem Adapter reserviert.

## Offene Fragen und Entscheidungen des Menschen

Offen bleibt, bei welcher sprachlichen Variation ein gelerntes Modell gegenüber der Regelsteuerung mehr korrekte und belegte Lösungen liefert. Laufzeitbeschaffung mit erst nach dem Einfrieren festgelegten Fakten, Revision nach neuer Beobachtung und lokale widersprüchliche Dokumente sind spätere Transferfragen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für die lokale Prüfserie ist keine Entscheidung erforderlich. Verifiziertes Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
