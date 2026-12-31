State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

Bei der [Prüfserie zur Handbuchzuordnung](reports/2026-12-31-rw-10-sortierbahn-handbuchparaphrasen.md#ergebnis-auf-keks) registrierte der Parser in den bekannten Formaten 144/144 belegte Lösungen und lehnte alle acht gültigen Paraphrasen ab (0/288). Die strukturierte Referenz mit vorab annotierter Zuordnung löste 432/432 gültige Weltwiederholungen. Bei den sechs ungültigen Zeilen unterblieb in beiden Armen der Abruf (432/432). Die Referenz enthielt sich anhand der Annotation begründet, der Parser warf eine Ausnahme. Nur die erste Zeile wurde verändert. Audit auf einem Thread in 0,08 s bei 15.360 KiB Spitzen-RSS, alle 23 Regressionstests bestanden. [Runner und Fälle](rw10_sorter_handbook_audit.py)

## Vergleichsgrundlage

- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Ein Vertauschen des Signals änderte 0/216 Klassenausgaben. Die lokalen Checkpoints `checkpoints/rw10-method-pilot-1729.pt` und `checkpoints/rw10-method-comparison-1729.pt` wurden erneut ausgewertet.
- In der [Train- und Dev-Übungsfamilie](reports/2026-12-31-rw-10-sortierbahn-methodenfaelle.md#ergebnis-auf-keks) legen zwei sichtbare Meldungen und eine Handbuchregel den zuständigen Kanal fest. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löst 48/48 Train- und 24/24 Dev-Welten je Fassung mit einem Abruf. Bei Zielausfall und vorgelegter fremder Meldung bleibt sie begründet offen. Der [Datenaudit](reports/2026-12-31-rw-10-sortierbahn-lernpilot.md#vollständiges-ergebnis) weist 144 vollständige Train- und 72 vollständige Dev-Eingaben mit getrennten Sensorpaaren aus. Dev kombiniert bekannte Meldungsstufen.
- In der separaten [Kalibrierungsfamilie mit zwei Klappen](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) löst die adaptive Regel 8/8 intakte Welten in zwei Aktionen. Jede feste Zweierfolge löst 4/8. Bei spät sichtbarem Ausfall von `N` fallen die adaptiven Lösungen auf 0/8, während `L → R` 4/8 löst. Der [Vergleich mit vorgelegter Probe](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#ergebnis-auf-keks) trennt Abrufqualität von der Auswertung. [Ausfallversuch](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks)
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz (11,29 Mio. Parameter). Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für einen Inferenzarm bleiben zu prüfen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) zeigt den Wert einfacher Referenzen und unabhängiger Transferkontrollen. Die [KEKS-CPU-Messung](reports/2026-12-30-rw-10-methodenlernen.md#servermessung-am-31-dezember) begründet kurze Eingaben für weitere Piloten.

## Nächster konkreter Schritt

Eine kleine Regelreferenz für die Extraktion entwickeln, die Zuordnungen anhand von Bedingung, Kanal und Geltung erfasst. Die 18 bereits ausgewerteten Zeilen als Entwicklungsfälle verwenden. Die Regelreferenz vor der Auswertung frischer, unabhängig annotierter Formulierungsfamilien einfrieren. Weiterhin nur die Handbuchzeile variieren. Exakte Zuordnung, korrekte Enthaltung und belegte Lösung messen. Erst bei belegten Restfehlern einen konkreten Lernvergleich ableiten. Die Kalibrierungsfamilie mit zwei Klappen bleibt für einen getrennten Transfer mit dokumentiertem Adapter reserviert. [Folgerung aus der Prüfserie](reports/2026-12-31-rw-10-sortierbahn-handbuchparaphrasen.md#folgerung-für-den-nächsten-versuch)

## Offene Fragen und Entscheidungen des Menschen

Offen bleibt, bei welcher sprachlichen Variation ein gelerntes Modell gegenüber der Regelsteuerung mehr korrekte und belegte Lösungen liefert. Laufzeitbeschaffung mit erst nach dem Einfrieren festgelegten Fakten, Revision nach neuer Beobachtung und lokale widersprüchliche Dokumente sind spätere Transferfragen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für die nächste lokale Prüfung ist keine Entscheidung erforderlich. Verifiziertes Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
