State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

Für neue Versuche zur Wortform-Vorverarbeitung steht die [lokal gepflegte Kopie des Wordform Pre-Tokenizers](research_dependencies/Wordform-Pre-Tokenizer/README.md) zur Verfügung. Sie kann im Rahmen freigegebener GPT-Arbeiten direkt weiterentwickelt werden.

## Letzter abgeschlossener Versuch

Die [isolierte Freigabeprüfung](reports/2026-12-31-rw-10-sortierbahn-freigabe.md#ergebnis-der-frischen-prüfung) kreuzte Reihenfolge und Kanalbelegung zweier strukturierter, entgegengesetzter Zuordnungen. Die Markerregel löste 2/8 eindeutige Freigabevermerke (288/1.152 belegte Lösungen) und kombinierte damit bekannte Statusbausteine in neuer Reihenfolge. Zeitliche Ablösung, zitiertes Freigabefeld und verneinte Freigabe blieben bei 0/6 eindeutigen Vermerken. Die Regel enthielt sich bei 4/4 offenen Vermerken vor dem Abruf. Feste erste und letzte Auswahl lösten je 576/1.152 und lösten je 1.152 unberechtigte Abrufe bei offenen Vermerken aus. Die strukturierte Referenz löste 1.152/1.152 und enthielt sich bei allen offenen Fällen. Transferlauf 0,07 s bei 15.096 KiB Spitzen-RSS und einem Thread. Regel eingefroren in `57f9214f`, Annotationen vor dem Lauf in `daba26e1`.

## Vergleichsgrundlage

- Die [Handbuchregel](reports/2026-12-31-rw-10-sortierbahn-handbuchregeln.md#ergebnis-der-frischen-prüfung) löste 3/5 frische gültige Zeilenpaare (216/360 Weltwiederholungen) bei 8/8 Enthaltungen in ungültigen Zeilen. Zwei gültige Paare mit neuen Bedingungswörtern oder verbindlichem Nachtrag blieben offen. Altparser 0/360, strukturierte Referenz 360/360.
- In der [ursprünglichen Handbuchprüfung](reports/2026-12-31-rw-10-sortierbahn-handbuchparaphrasen.md#ergebnis-auf-keks) löste der Altparser 144/144 Wiederholungen bekannter Formate und 0/288 der vier gültigen Paraphrasenfamilien. Die strukturierte Referenz löste 432/432 gültige Wiederholungen. Die 18 Zeilen dienten später ausschließlich zur Entwicklung der neuen Regel.
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Ein Vertauschen des Signals änderte 0/216 Klassenausgaben. Die lokalen Checkpoints `checkpoints/rw10-method-pilot-1729.pt` und `checkpoints/rw10-method-comparison-1729.pt` wurden erneut ausgewertet.
- In der [Train- und Dev-Übungsfamilie](reports/2026-12-31-rw-10-sortierbahn-methodenfaelle.md#ergebnis-auf-keks) legen zwei sichtbare Meldungen und eine Handbuchregel den zuständigen Kanal fest. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löst 48/48 Train- und 24/24 Dev-Welten je Fassung mit einem Abruf. Bei Zielausfall und vorgelegter fremder Meldung bleibt sie begründet offen. Der [Datenaudit](reports/2026-12-31-rw-10-sortierbahn-lernpilot.md#vollständiges-ergebnis) weist 144 vollständige Train- und 72 vollständige Dev-Eingaben mit getrennten Sensorpaaren aus. Dev kombiniert bekannte Meldungsstufen.
- In der separaten [Kalibrierungsfamilie mit zwei Klappen](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) löst die adaptive Regel 8/8 intakte Welten in zwei Aktionen. Jede feste Zweierfolge löst 4/8. Bei spät sichtbarem Ausfall von `N` fallen die adaptiven Lösungen auf 0/8, während `L → R` 4/8 löst. Der [Vergleich mit vorgelegter Probe](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#ergebnis-auf-keks) trennt Abrufqualität von der Auswertung. [Ausfallversuch](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks)
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz (11,29 Mio. Parameter). Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für einen Inferenzarm bleiben zu prüfen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) zeigt den Wert einfacher Referenzen und unabhängiger Transferkontrollen. Die [KEKS-CPU-Messung](reports/2026-12-30-rw-10-methodenlernen.md#servermessung-am-31-dezember) begründet kurze Eingaben für weitere Piloten.

## Nächster konkreter Schritt

Für verneinte Freigaben frische Gegenpaare mit identischen Worthäufigkeiten und verschiedenem Bezug der Negation konstruieren. Reihenfolge der Kennungen im Vermerk ausgleichen und offene Kontrollen ergänzen. Ganze Formulierungsfamilien nach Split trennen. Zuerst Klassenbalance und Gegenpaare prüfen und Wortzählung, eingefrorene Markerregel und strukturierte Referenz auswerten. Erst danach über einen kleinen Lernarm entscheiden. Die zwölf vorliegenden Freigabevermerke sind Entwicklungsbelege. Die Kalibrierungsfamilie mit zwei Klappen bleibt für einen getrennten Transfer reserviert. [Versuchsableitung](reports/2026-12-31-rw-10-sortierbahn-freigabe.md#nächster-vergleich)

## Offene Fragen und Entscheidungen des Menschen

Offen bleibt, bei welcher sprachlichen Variation ein gelerntes Modell gegenüber der Regelsteuerung mehr korrekte und belegte Lösungen liefert. Laufzeitbeschaffung mit erst nach dem Einfrieren festgelegten Fakten, Revision nach neuer Beobachtung und lokale widersprüchliche Dokumente sind spätere Transferfragen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für die nächste lokale Prüfung ist keine Entscheidung erforderlich. Verifiziertes Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
