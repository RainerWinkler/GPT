State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

[Teilsatzgrenzen beim Signalabruf](reports/2026-12-31-rw-10-sortierbahn-teilsatzgrenzen.md#ergebnis-auf-keks) kreuzte 384 Vermerke in 192 Signal-Gegenpaaren mit je 16 Protokollwelten. Von 6.144 Anfragen trafen strukturierte Referenz, erste Zeitangabe, Satzregel, naive Teilsatzregel und Teilsatzregel mit Subjektmuster 6.144, 3.072, 0, 1.536 und 3.072. Die Positionsregel stellte 3.072 Fremdanfragen; die anderen Arme stellten keine. Alle Arme trafen 3.072/3.072 Enthaltungen. Das Subjektmuster beherrschte alle getesteten Innenmarker, ließ aber bei Zeitangabe am Anfang des zweiten Teilsatzes jede Anfrage aus. Bei kombiniertem Innenmarker und Zeitangabe am Teilsatzanfang scheiterten beide Teilsatzregeln an allen 144 Vermerken. Checkpoint vor dem Lauf `849c268`, ein Thread, 0,12 s, 20.348 KiB Spitzen-RSS.

Die [Regression](reports/2026-12-31-rw-10-sortierbahn-teilsatzgrenzen.md#regressionsprüfung) reproduzierte die Signalbindung und bestätigte 23 Sortierbahn- und 14 Wordform-Tests.

## Vergleichsgrundlage

- In der [Signalbindung](reports/2026-12-31-rw-10-sortierbahn-signalbindung.md#ergebnis-auf-keks) traf die Satzregel separate Freigabesätze und ließ alle 512 Anfragen bei gleichrangigen Teilsätzen aus. Beim [Einzelabruf](reports/2026-12-31-rw-10-sortierbahn-signalabruf.md#ergebnis-auf-keks) führten vorangestellte Klammerangaben die Positionsregel im Kennungsabschnitt in allen 256 Fällen zum Wartungssignal. Im [Signalvergleich](reports/2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) entstanden ohne Signalabgleich 128/128 unbegründete Auswahlen in den Fremdsignal-Kontrollen.
- Die Teilung an `und` löste in der [Prädikatbindung](reports/2026-12-31-rw-10-sortierbahn-praedikatbindung.md#transferergebnis-auf-keks) 4/4 Gegenpaare und 8/8 Enthaltungen. Im [Zeitbezug](reports/2026-12-31-rw-10-sortierbahn-zeitbezug.md#ergebnis-auf-keks) löste dieselbe Heuristik 0/8 Gegenpaare mit verneinter Endgrenze und verweigerter Freigabe und wählte bei unbekanntem Beginn in 32/72 Fällen unbelegt. Weitere Textkontrollen stehen in [Wortabstand und Satzgrenzen](reports/2026-12-31-rw-10-sortierbahn-abstand-und-satzgrenzen.md#transferergebnis-auf-keks), [Negationsbezug](reports/2026-12-31-rw-10-sortierbahn-negationsbezug.md#ergebnis-auf-keks), [Freigabeprüfung](reports/2026-12-31-rw-10-sortierbahn-freigabe.md#ergebnis-der-frischen-prüfung) und [Handbuchregeln](reports/2026-12-31-rw-10-sortierbahn-handbuchregeln.md#ergebnis-der-frischen-prüfung).
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) kamen je Dev-Fassung auf 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löste je Fassung 48/48 Train- und 24/24 Dev-Welten.
- Die [Kalibrierungsfamilie](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für getrennten Transfer reserviert. Die adaptive Regel löste 8/8 intakte Welten und beim späten [Ausfall von N](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks) 0/8 gegenüber 4/8 für L → R.
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz. Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für den Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) dient als Methodenvergleich.

## Nächster konkreter Schritt

Einen frischen Transfer für eine Teilsatzregel vorbereiten, die an möglichen Grenzen nach Subjekt mit finitem Verb oder nach vorangestellter Zeitangabe mit anschließendem finiten Verb sucht. Andere Subjekte und Prädikate, Innenmarker und Aussagefolgen kreuzen. Regel und Kriterien vorab festhalten. Bestehende Arme und strukturierte Referenz beibehalten. Ein Modellvergleich ist begründet, wenn selbst die stärkste eingefrorene Regel in beiden Aussagefolgen mindestens ein Viertel der Vermerke mit Innenmarker und abweichendem Teilsatzanfang verfehlt.

## Offene Fragen und Entscheidungen des Menschen

Offen bleibt, bei welcher sprachlichen Variation eine gelernte Signalzuordnung korrekter arbeitet als eine einfache Suchregel. Der Einzelabruf verwendete strukturierte Protokollantworten und Freigabebedingungen nach der Anfrage. Lokale widersprüchliche Dokumente bleiben eine spätere Transferfrage. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Vergleich ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
