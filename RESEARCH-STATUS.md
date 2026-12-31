State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

## Laufender Versuch

Das [Audit zur Quellengeltung](reports/2026-12-31-rw-10-sortierbahn-quellengeltung.md) ist vorab spezifiziert und das [Versuchsskript](rw10_sorter_source_scope_audit.py) liegt vor. Zwei widersprüchliche Vermerke werden in beiden Reihenfolgen angeboten. Der Versuch kreuzt ihre Geltung und prüft Quellenwahl, Protokollanfrage und belegte Auswahl getrennt. Die getrennte Signal- und Kennungszuordnung pro Quelle ist strukturiert vorgegeben. Die lokale Messung mit einem Thread steht aus.

## Letzter abgeschlossener Versuch

[Eingebettete Wartungshinweise](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md#ergebnis-auf-keks) kreuzten 160 Vermerke in 80 Signal-Gegenpaaren mit je 16 Protokollwelten. Die Referenz traf 160/160 Anfragen, das eingefrorene Verbfenster 32/160 und mit Ausblenden von Klammer- und Gedankenstrichinhalten 96/160. Beide Textarme verfehlten sämtliche 64 Komma- und Relativvermerke. Das Öffnungskomma löste in allen 64 Fällen einen Schnitt aus. Stand das Freigabesignal zuerst, fragten die Regeln 32-mal ein Fremdsignal an, andernfalls ließen sie 32-mal die Anfrage aus. Der strukturierte Signalabgleich verhinderte unbelegte Auswahlen. Checkpoint vor dem Lauf `4177c86`, ein Thread, 0,09 s und 20.224 KiB Spitzen-RSS.

Die [Regressionsprüfung](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md#regressionsprüfung) reproduzierte das eingefrorene Verbfensteraudit. Alle 23 Sortierbahn- und 14 Wordform-Tests bestanden.

## Vergleichsgrundlage

- Der [Transfer mit finiten Verben](reports/2026-12-31-rw-10-sortierbahn-verbfenster.md#ergebnis-auf-keks) traf 1.152/1.152 Vermerke mit Vorfeldern bis vier Wörtern und Aufzählungen ohne finite Verben. Die Regel mit festen Anfangstypen ließ sämtliche sonstigen Vorfelder aus.
- Bei den [Teilsatzgrenzen](reports/2026-12-31-rw-10-sortierbahn-teilsatzgrenzen.md#ergebnis-auf-keks) ließen beide früheren Teilsatzregeln alle 144 Anfragen bei kombiniertem Innenmarker und vorangestellter Zeitangabe aus.
- In der [Signalbindung](reports/2026-12-31-rw-10-sortierbahn-signalbindung.md#ergebnis-auf-keks) traf die Satzregel separate Freigabesätze und ließ alle 512 Anfragen bei gleichrangigen Teilsätzen aus. Beim [Einzelabruf](reports/2026-12-31-rw-10-sortierbahn-signalabruf.md#ergebnis-auf-keks) führten vorangestellte Klammerangaben die Positionsregel im Kennungsabschnitt in allen 256 Fällen zum Wartungssignal. Im [Signalvergleich](reports/2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) entstanden ohne Signalabgleich 128/128 unbegründete Auswahlen in den Fremdsignal-Kontrollen.
- Die Teilung an `und` löste in der [Prädikatbindung](reports/2026-12-31-rw-10-sortierbahn-praedikatbindung.md#transferergebnis-auf-keks) 4/4 Gegenpaare und 8/8 Enthaltungen. Im [Zeitbezug](reports/2026-12-31-rw-10-sortierbahn-zeitbezug.md#ergebnis-auf-keks) löste dieselbe Heuristik 0/8 Gegenpaare mit verneinter Endgrenze und verweigerter Freigabe und wählte bei unbekanntem Beginn in 32/72 Fällen unbelegt. Weitere Textkontrollen stehen in [Wortabstand und Satzgrenzen](reports/2026-12-31-rw-10-sortierbahn-abstand-und-satzgrenzen.md#transferergebnis-auf-keks), [Negationsbezug](reports/2026-12-31-rw-10-sortierbahn-negationsbezug.md#ergebnis-auf-keks), [Freigabeprüfung](reports/2026-12-31-rw-10-sortierbahn-freigabe.md#ergebnis-der-frischen-prüfung) und [Handbuchregeln](reports/2026-12-31-rw-10-sortierbahn-handbuchregeln.md#ergebnis-der-frischen-prüfung).
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) kamen je Dev-Fassung auf 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löste je Fassung 48/48 Train- und 24/24 Dev-Welten.
- Die [Kalibrierungsfamilie](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für getrennten Transfer reserviert. Die adaptive Regel löste 8/8 intakte Welten und beim späten [Ausfall von N](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks) 0/8 gegenüber 4/8 für L → R.
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz. Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für den Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) dient als Methodenvergleich.

## Nächster konkreter Schritt

Das spezifizierte Audit mit strukturierter Geltungsregel, erster Fundstelle und annotierter Referenz ausführen. Die Ergebnisprüfung beginnt bei der strukturierten Referenz.

## Offene Fragen und Entscheidungen des Menschen

Ein Lernvergleich zur Signalbindung braucht unabhängige Textfamilien und eine stärkere Strukturregel für Kommaeinschübe. Die bisherigen Regelarme erhalten nach der Anfrage strukturierte Protokollantworten und Freigabebedingungen. Der nächste Transfer prüft die Quellenauswahl als eigene Fähigkeit zur Nutzung von Laufzeitwissen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Vergleich ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
