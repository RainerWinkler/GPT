State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

## Laufender Versuch

[Teilsatzgrenzen beim Signalabruf](reports/2026-12-31-rw-10-sortierbahn-teilsatzgrenzen.md#festlegung-vor-dem-versuch) ist vorab spezifiziert und in [Fallgenerator und Auswertung](rw10_sorter_release_lookup_clause_audit.py) implementiert. Echte Grenzen, interne Aufzählungsmarker, Aussagefolge und Anfang des zweiten Teilsatzes werden gekreuzt. Als Nächstes den dokumentierten Einthread-Vergleich ausführen. Für die Auswertung liegt noch kein Lauf vor.

## Letzter abgeschlossener Versuch

[Signalbindung bei gleichen Zeitwörtern](reports/2026-12-31-rw-10-sortierbahn-signalbindung.md#ergebnis-auf-keks) kreuzte 96 Vermerke in 48 Gegenpaaren mit je 16 Protokollwelten. Die strukturierte Referenz traf 1.536/1.536 Anfragen und 768/768 belegte Auswahlen. Die erste Erwähnung traf 768/1.536 und 384/768. Erste Zeitangabe ohne Klammern und Bindung an den Freigabesatz trafen je 1.024/1.536 und 512/768. Die Satzregel gewann 256 passende Anfragen bei separater vorangestellter Wartung und verlor 256 bei nachgestellter Wartung im selben Satz. Sie ließ 512 Anfragen aus und machte null Fremdanfragen. Alle Arme trafen 768/768 Enthaltungen. Checkpoint vor dem Lauf `369e472`. Ein Thread, 0,08 s, 19.840 KiB Spitzen-RSS, kein Training.

Die [Regression](reports/2026-12-31-rw-10-sortierbahn-signalbindung.md#regressionsprüfung) reproduzierte den Einzelabruf und bestätigte 23 Sortierbahn- sowie 14 Wordform-Tests.

## Vergleichsgrundlage

- Der [Einzelabruf](reports/2026-12-31-rw-10-sortierbahn-signalabruf.md#ergebnis-auf-keks) fand 1.024/1.024 passende Anfragen bei strukturierter Zuordnung, 512/1.024 bei erster Erwähnung im Text und 768/1.024 bei erster Erwähnung im Kennungsabschnitt. Vorangestellte Klammern lenkten auch die Abschnittsregel in allen 256 Fällen auf das Wartungssignal.
- Im [Signalvergleich](reports/2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) löste die strukturierte Regel bei vorgegebenen Beobachtungen 128/128 Auswahlen und 256/256 Enthaltungen. Ohne Signalabgleich löste sie alle belegten Auswahlen und wählte in 128/128 Fremdsignal-Kontrollen unbegründet. Drei Textregeln ohne Beobachtung zeigten keinen belegten Wechsel.
- In der [Zeitbezug-Prüfung](reports/2026-12-31-rw-10-sortierbahn-zeitbezug.md#ergebnis-auf-keks) traf die strukturierte Referenz bei 200 Vermerken 64/64 Auswahlen und 136/136 Enthaltungen. Die Teilung an `und` löste 8/8 Gegenpaare mit sofortiger und verweigerter Freigabe und 0/8 mit verneinter Endgrenze und verweigerter Freigabe. Bei unbekanntem Beginn traf sie 32/72 unbelegte Auswahlen.
- Die [Prüfung der Prädikatbindung](reports/2026-12-31-rw-10-sortierbahn-praedikatbindung.md#transferergebnis-auf-keks) umfasste 16 Entscheidungen aus 14 Vermerken mit gegenläufigen Freigabe- und Registerwerten. Die Teilung an `und` löste 4/4 Gegenpaare und traf 8/8 Enthaltungen. Die Nachbarschaftsregel löste 2/2 direkte Gegenpaare und 0/2 mit drei Zwischenwörtern.
- Die [Prüfung zu Wortabstand und Satzgrenzen](reports/2026-12-31-rw-10-sortierbahn-abstand-und-satzgrenzen.md#transferergebnis-auf-keks) fand über 24 Vermerke 6/6 Gegenpaare und 10/12 richtige Enthaltungen für die Satzgrenzenregel gegenüber 2/6 und 8/12 für den Wortabstand. In zwei gekoppelten offenen Registerfällen wählte die Satzgrenzenregel unberechtigt eine Kennung.
- Die [frühere Negationsprüfung](reports/2026-12-31-rw-10-sortierbahn-negationsbezug.md#ergebnis-auf-keks) zeigte an 40 Vermerken, dass Wortzählung kein vollständiges Gegenpaar lösen kann. Die Markerregel traf in der [Freigabeprüfung](reports/2026-12-31-rw-10-sortierbahn-freigabe.md#ergebnis-der-frischen-prüfung) 2/8 eindeutige Vermerke mit rekombinierten Einzelstatus und 0/6 zu Ablösung, zitierten Feldern oder Negation.
- Die [Handbuchregel](reports/2026-12-31-rw-10-sortierbahn-handbuchregeln.md#ergebnis-der-frischen-prüfung) löste 3/5 frische gültige Zeilenpaare (216/360 Weltwiederholungen), der Altparser 0/360 und die strukturierte Referenz 360/360.
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) kamen je Dev-Fassung auf 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Ein Vertauschen des Signals änderte 0/216 Klassenausgaben. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löst je Fassung 48/48 Train- und 24/24 Dev-Welten.
- In der separaten [Kalibrierungsfamilie mit zwei Klappen](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) löst die adaptive Regel 8/8 intakte Welten, jede feste Zweierfolge 4/8. Beim späten [Ausfall von N](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks) sinkt der adaptive Erfolg auf 0/8, während L → R 4/8 löst. Diese Familie bleibt für getrennten Transfer reserviert.
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz. Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für einen Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) zeigt den Wert einfacher Referenzen und unabhängiger Transferkontrollen. Für Wortform-Vorverarbeitung steht die [lokale Pre-Tokenizer-Kopie](research_dependencies/Wordform-Pre-Tokenizer/README.md) zur Verfügung.

## Nächster konkreter Schritt

Einen frischen Satz koordinierter Vermerke für den Vergleich einer Teilsatzregel mit der Satzregel vorbereiten. Die Reihenfolge von Wartung und Freigabe sowie echte Teilsatzgrenzen und Vorkommen von `und` oder Kommas innerhalb derselben Aussage unabhängig variieren. Die strukturierte Referenz beibehalten, passende und fremde Anfragen vor den Endentscheidungen auswerten. Vorab festlegen, welche Transferfehler einen Modellvergleich begründen würden.

## Offene Fragen und Entscheidungen des Menschen

Offen bleibt, bei welcher sprachlichen Variation eine gelernte Signalzuordnung korrekter arbeitet als eine einfache Suchregel. Der Einzelabruf verwendete strukturierte Protokollantworten und Freigabebedingungen nach der Anfrage. Lokale widersprüchliche Dokumente bleiben eine spätere Transferfrage. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Vergleich ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
