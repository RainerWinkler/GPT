State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

## Laufender Versuch

Der [Freitexttransfer zur Quellengeltung](reports/2026-12-31-rw-10-sortierbahn-geltungsfreitext.md) prüft explizite Beschränkungen, Ausnahmen und fehlende Angaben. Regel und Kriterien sind in `785f818` gesichert. Im Entwicklungslauf traf die strikte Regel alle 448 Einzelgeltungen und alle 768 belegten Endauswahlen. Das Übergehen unbekannter Quellen führte zu 32 unbelegten Anfragen und 256 unbelegten Auswahlen. Fallbau, Reproduktion und Entwicklungswerte stehen im Bericht. Nächster Schritt ist der Testaufruf mit zwei gepaarten Formulierungsfamilien und anschließend die Regressionsprüfung. Höchstens 30 Sekunden je Aufruf, ein Thread und kein Training.

## Letzter abgeschlossener Versuch

Das [Audit zur Quellengeltung](reports/2026-12-31-rw-10-sortierbahn-quellengeltung.md#ergebnis-auf-keks) kreuzte die Geltung zweier widersprüchlicher Handbuchvermerke mit Trefferreihenfolge, Signalbelegung und Kennungsrichtung. Auf 64 Eingaben mit je 16 Protokollwelten erreichten Geltungsregel und annotierte Referenz 256/256 belegte Auswahlen und 768/768 Enthaltungen. Die erste Fundstelle erreichte 128 belegte und 32 zufällig richtige Auswahlen über eine ungültige Quelle. Bei 32 Eingaben ohne eindeutige Quelle stellte sie eine Anfrage. Die Signalbindung und die Geltungsfelder waren strukturiert vorgegeben. Checkpoint vor dem Lauf `1633573`, ein Thread, 0,07 s und 19.968 KiB Spitzen-RSS. Alle 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Testbefehle und Messwerte](reports/2026-12-31-rw-10-sortierbahn-quellengeltung.md#regressionsprüfung)

## Vergleichsgrundlage

- Bei [eingebetteten Wartungshinweisen](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md#ergebnis-auf-keks) traf das Verbfenster 32/160 Anfragen, mit Ausblenden von Klammer- und Gedankenstrichinhalten 96/160 und die strukturierte Referenz 160/160. Beide Textarme verfehlten alle 64 Komma- und Relativvermerke, je zur Hälfte Fremdanfragen und ausgelassene Anfragen.
- Der [Transfer mit finiten Verben](reports/2026-12-31-rw-10-sortierbahn-verbfenster.md#ergebnis-auf-keks) traf 1.152/1.152 Vermerke mit Vorfeldern bis vier Wörtern und Aufzählungen ohne finite Verben. Die Regel mit festen Anfangstypen ließ sämtliche sonstigen Vorfelder aus.
- Bei den [Teilsatzgrenzen](reports/2026-12-31-rw-10-sortierbahn-teilsatzgrenzen.md#ergebnis-auf-keks) ließen beide früheren Teilsatzregeln alle 144 Anfragen bei kombiniertem Innenmarker und vorangestellter Zeitangabe aus.
- In der [Signalbindung](reports/2026-12-31-rw-10-sortierbahn-signalbindung.md#ergebnis-auf-keks) traf die Satzregel separate Freigabesätze und ließ alle 512 Anfragen bei gleichrangigen Teilsätzen aus. Beim [Einzelabruf](reports/2026-12-31-rw-10-sortierbahn-signalabruf.md#ergebnis-auf-keks) führten vorangestellte Klammerangaben die Positionsregel im Kennungsabschnitt in allen 256 Fällen zum Wartungssignal. Im [Signalvergleich](reports/2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) entstanden ohne Signalabgleich 128/128 unbegründete Auswahlen in den Fremdsignal-Kontrollen.
- Die Teilung an `und` löste in der [Prädikatbindung](reports/2026-12-31-rw-10-sortierbahn-praedikatbindung.md#transferergebnis-auf-keks) 4/4 Gegenpaare und 8/8 Enthaltungen. Im [Zeitbezug](reports/2026-12-31-rw-10-sortierbahn-zeitbezug.md#ergebnis-auf-keks) löste dieselbe Heuristik 0/8 Gegenpaare mit verneinter Endgrenze und verweigerter Freigabe und wählte bei unbekanntem Beginn in 32/72 Fällen unbelegt. Weitere Textkontrollen stehen in [Wortabstand und Satzgrenzen](reports/2026-12-31-rw-10-sortierbahn-abstand-und-satzgrenzen.md#transferergebnis-auf-keks), [Negationsbezug](reports/2026-12-31-rw-10-sortierbahn-negationsbezug.md#ergebnis-auf-keks), [Freigabeprüfung](reports/2026-12-31-rw-10-sortierbahn-freigabe.md#ergebnis-der-frischen-prüfung) und [Handbuchregeln](reports/2026-12-31-rw-10-sortierbahn-handbuchregeln.md#ergebnis-der-frischen-prüfung).
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) kamen je Dev-Fassung auf 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löste je Fassung 48/48 Train- und 24/24 Dev-Welten.
- Die [Kalibrierungsfamilie](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für getrennten Transfer reserviert. Die adaptive Regel löste 8/8 intakte Welten und beim späten [Ausfall von N](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks) 0/8 gegenüber 4/8 für L → R.
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz. Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für den Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) dient als Methodenvergleich.

## Nächster konkreter Schritt

Einen kleinen Transfer zur Extraktion von Geltungsbereichen aus Freitext vorbereiten. Bestehende Quellenkennungen, Protokollabfrage und strukturierte Referenz weiterverwenden. Vorab getrennte Entwicklungs- und Testfamilien mit ausdrücklicher Einschränkung, Ausnahme und fehlender Geltungsangabe festlegen. Eine kleine Extraktionsregel vor dem Test einfrieren. Quellenwahl, Fremdanfragen, belegte Auswahl und Enthaltung wie im vorliegenden Audit messen. Signalbindung und Trefferliste für diesen Vergleich vorgeben.

## Offene Fragen und Entscheidungen des Menschen

Offen sind der Umgang mit Geltung im Freitext, Ausnahmen und unterschiedlichen Autoritäten. Ein Lernvergleich zur Signalbindung braucht unabhängige Textfamilien und eine stärkere Strukturregel für Kommaeinschübe. Die bisherigen Regelarme erhalten nach der Anfrage strukturierte Protokollantworten und Freigabebedingungen. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Vergleich ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
