State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

Für neue Versuche zur Wortform-Vorverarbeitung steht die [lokal gepflegte Kopie des Wordform Pre-Tokenizers](research_dependencies/Wordform-Pre-Tokenizer/README.md) zur Verfügung. Sie kann im Rahmen freigegebener GPT-Arbeiten direkt weiterentwickelt werden.

## Letzter abgeschlossener Versuch

Die [Prüfung zum Negationsbezug](reports/2026-12-31-rw-10-sortierbahn-negationsbezug.md#ergebnis-auf-keks) ergab 40 ausgeglichene Vermerke in zwei Entwicklungs- und drei zurückgehaltenen Familien. Auf den 24 Prüfeingaben wählte die strukturierte Referenz 12/12 eindeutige Freigaben und enthielt sich bei 12/12 offenen Fällen. Sie löste beide Seiten in 6/6 Gegenpaaren. Markerregel und Wortzählungs-Referenz enthielten sich in allen Fällen. Feste Kennungspositionen trafen je 6/12 eindeutige Fälle und keine Enthaltung. Weil beide Seiten jedes Gegenpaars denselben Wortbestand haben, sind damit höchstens 6/12 eindeutige Prüffälle und kein vollständiges Gegenpaar lösbar. Kein Training. 0,05 s bei 15.612 KiB Spitzen-RSS auf einem Thread. Die Vorlagen und Annotationen wurden in `24fd7f89` vor Implementierung und Auswertung gesichert.

## Vergleichsgrundlage

- In der [vorherigen Freigabeprüfung](reports/2026-12-31-rw-10-sortierbahn-freigabe.md#ergebnis-der-frischen-prüfung) löste die Markerregel 2/8 eindeutige Vermerke mit rekombinierten Einzelstatus (288/1.152 belegte Lösungen) und enthielt sich bei 4/4 offenen. Bei Ablösung, zitiertem Feld und Negation löste sie 0/6. Die strukturierte Referenz löste 1.152/1.152 gültige Wiederholungen und enthielt sich bei allen offenen. Regel eingefroren in `57f9214f`.
- Die [Handbuchregel](reports/2026-12-31-rw-10-sortierbahn-handbuchregeln.md#ergebnis-der-frischen-prüfung) löste 3/5 frische gültige Zeilenpaare (216/360 Weltwiederholungen) bei 8/8 Enthaltungen in ungültigen Zeilen. Zwei gültige Paare mit neuen Bedingungswörtern oder verbindlichem Nachtrag blieben offen. Altparser 0/360, strukturierte Referenz 360/360.
- In der [ursprünglichen Handbuchprüfung](reports/2026-12-31-rw-10-sortierbahn-handbuchparaphrasen.md#ergebnis-auf-keks) löste der Altparser 144/144 Wiederholungen bekannter Formate und 0/288 der vier gültigen Paraphrasenfamilien. Die strukturierte Referenz löste 432/432 gültige Wiederholungen. Die 18 Zeilen dienten später ausschließlich zur Entwicklung der neuen Regel.
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Ein Vertauschen des Signals änderte 0/216 Klassenausgaben. Die lokalen Checkpoints `checkpoints/rw10-method-pilot-1729.pt` und `checkpoints/rw10-method-comparison-1729.pt` wurden erneut ausgewertet.
- In der [Train- und Dev-Übungsfamilie](reports/2026-12-31-rw-10-sortierbahn-methodenfaelle.md#ergebnis-auf-keks) legen zwei sichtbare Meldungen und eine Handbuchregel den zuständigen Kanal fest. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löst 48/48 Train- und 24/24 Dev-Welten je Fassung mit einem Abruf. Bei Zielausfall und vorgelegter fremder Meldung bleibt sie begründet offen. Der [Datenaudit](reports/2026-12-31-rw-10-sortierbahn-lernpilot.md#vollständiges-ergebnis) weist 144 vollständige Train- und 72 vollständige Dev-Eingaben mit getrennten Sensorpaaren aus. Dev kombiniert bekannte Meldungsstufen.
- In der separaten [Kalibrierungsfamilie mit zwei Klappen](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) löst die adaptive Regel 8/8 intakte Welten in zwei Aktionen. Jede feste Zweierfolge löst 4/8. Bei spät sichtbarem Ausfall von `N` fallen die adaptiven Lösungen auf 0/8, während `L → R` 4/8 löst. Der [Vergleich mit vorgelegter Probe](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#ergebnis-auf-keks) trennt Abrufqualität von der Auswertung. [Ausfallversuch](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks)
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz (11,29 Mio. Parameter). Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für einen Inferenzarm bleiben zu prüfen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) zeigt den Wert einfacher Referenzen und unabhängiger Transferkontrollen. Die [KEKS-CPU-Messung](reports/2026-12-30-rw-10-methodenlernen.md#servermessung-am-31-dezember) begründet kurze Eingaben für weitere Piloten.

## Nächster konkreter Schritt

Die [Regeln zu Wortabstand und Satzgrenzen](rw10_sorter_release_scope_rules.py) treffen alle 16 Entwicklungsentscheidungen und enthalten sich bei allen 24 Vermerken der früheren Prüffamilien. Sie sind in `34e8879` gesichert. Die danach festgelegten [Transfer-Vorlagen](rw10_sorter_release_scope_transfer_cases.py) entkoppeln Wortabstand und Negationsbezug und enthalten offene Fälle mit denselben Statuswörtern. Die Vorlagen vor dem ersten Transferlauf gesondert sichern. Dann Balance, Trennung, Distanzprofile und Wortbestände prüfen und die Regeln vergleichen. [Versuchsprotokoll](reports/2026-12-31-rw-10-sortierbahn-abstand-und-satzgrenzen.md#frischer-prüfsatz-vor-der-auswertung) Die Kalibrierungsfamilie mit zwei Klappen bleibt für einen getrennten Transfer reserviert.

## Offene Fragen und Entscheidungen des Menschen

Offen bleibt, bei welcher sprachlichen Variation ein gelerntes Modell gegenüber der Regelsteuerung mehr korrekte und belegte Lösungen liefert. Laufzeitbeschaffung mit erst nach dem Einfrieren festgelegten Fakten, Revision nach neuer Beobachtung und lokale widersprüchliche Dokumente sind spätere Transferfragen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für die nächste lokale Prüfung ist keine Entscheidung erforderlich. Verifiziertes Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
