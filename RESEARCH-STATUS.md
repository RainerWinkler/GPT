State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

Die [Prüfung zu Wortabstand und Satzgrenzen](reports/2026-12-31-rw-10-sortierbahn-abstand-und-satzgrenzen.md#transferergebnis-auf-keks) untersuchte 24 frische Vermerke aus drei Familien. Die in `34e8879` eingefrorene Satzgrenzenregel erreichte 12/12 richtige eindeutige Auswahlen, 6/6 vollständige Gegenpaare und 10/12 richtige Enthaltungen. Der Wortabstand erreichte 8/12, 2/6 und 8/12. Auf den zwei Familien mit getrennten Statusaussagen erfüllte die Satzgrenzenregel das Erfolgskriterium (4/4 Gegenpaare und 8/8 Enthaltungen). Im dritten Muster wählte sie bei verneintem Registereintrag zweimal fälschlich eine Kennung, obwohl beide Zuordnungen freigegeben waren. Der offene Fall teilt den vollständigen Wortbestand der eindeutigen Gegenpaare. Die strukturierte Referenz traf alle 24 Entscheidungen. Die [Vorlagen](rw10_sorter_release_scope_transfer_cases.py) wurden in `297cb69` vor dem Lauf gesichert. Kein Training, 0,06 s und 15.488 KiB Spitzen-RSS auf einem Thread.

## Vergleichsgrundlage

- Die [frühere Negationsprüfung](reports/2026-12-31-rw-10-sortierbahn-negationsbezug.md#ergebnis-auf-keks) zeigte an 40 Vermerken, dass Wortzählung kein vollständiges Gegenpaar lösen kann. Die Markerregel traf in der [Freigabeprüfung](reports/2026-12-31-rw-10-sortierbahn-freigabe.md#ergebnis-der-frischen-prüfung) 2/8 eindeutige Vermerke mit rekombinierten Einzelstatus und 0/6 zu Ablösung, zitierten Feldern oder Negation.
- Die [Handbuchregel](reports/2026-12-31-rw-10-sortierbahn-handbuchregeln.md#ergebnis-der-frischen-prüfung) löste 3/5 frische gültige Zeilenpaare (216/360 Weltwiederholungen), der Altparser 0/360 und die strukturierte Referenz 360/360.
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) kamen je Dev-Fassung auf 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Ein Vertauschen des Signals änderte 0/216 Klassenausgaben. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löst je Fassung 48/48 Train- und 24/24 Dev-Welten.
- In der separaten [Kalibrierungsfamilie mit zwei Klappen](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) löst die adaptive Regel 8/8 intakte Welten, jede feste Zweierfolge 4/8. Beim späten [Ausfall von N](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks) sinkt der adaptive Erfolg auf 0/8, während L → R 4/8 löst. Diese Familie bleibt für getrennten Transfer reserviert.
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz. Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für einen Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) zeigt den Wert einfacher Referenzen und unabhängiger Transferkontrollen. Für Wortform-Vorverarbeitung steht die [lokale Pre-Tokenizer-Kopie](research_dependencies/Wordform-Pre-Tokenizer/README.md) zur Verfügung.

## Nächster konkreter Schritt

Freigabe- und Registerprädikat in einer strukturierten Referenz getrennt annotieren. Eine einfache Regel mit Bindung der Negation an den Statusausdruck anhand der vorhandenen Registervorlage und der zwei Entwicklungsfamilien festlegen. Danach frische Status- und Registervarianten mit gleichem Wortbestand und gleichen Satzgrenzen sichern. Sie sollen prüfen, wann dieselbe Art von Verneinung eine Freigabe kippt oder den Registereintrag betrifft und wann die Position zum Statuswort als Signal versagt. Paarerfolg und Enthaltung vor Abruf gemeinsam bewerten. [Versuchsableitung](reports/2026-12-31-rw-10-sortierbahn-abstand-und-satzgrenzen.md#nächster-vergleich)

## Offene Fragen und Entscheidungen des Menschen

Offen bleibt, bei welcher sprachlichen Variation ein gelerntes Modell mehr korrekte und belegte Lösungen liefert. Erst nachträglich festgelegte Fakten, Revision nach neuer Beobachtung und lokale widersprüchliche Dokumente sind spätere Transferfragen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Vergleich ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
