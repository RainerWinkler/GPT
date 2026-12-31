State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

## Vorbereitet zur Ausführung

Der [Einschubversuch](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md#festlegung-vor-dem-versuch) ist festgelegt und implementiert. Er vergleicht das eingefrorene Verbfenster mit einer Regel für Klammer- und Gedankenstricheinschübe sowie der strukturierten Referenz. 160 Vermerke prüfen zwei Familien, fünf Satzformen und beide Reihenfolgen der Signale. Sollwerte, Ressourcen und Reproduktion stehen im Bericht. Die Messung steht aus.

## Letzter abgeschlossener Versuch

[Transfer mit finiten Verben](reports/2026-12-31-rw-10-sortierbahn-verbfenster.md#ergebnis-auf-keks) kreuzte 1.152 Vermerke in 576 Signal-Gegenpaaren mit je 16 Protokollwelten. Die Referenz und das Verbfenster trafen je 18.432/18.432 Anfragen und 9.216/9.216 belegte Auswahlen. Die Regel für feste Anfangstypen traf 12.288 Anfragen und ließ bei anderem Vorfeld jede Anfrage aus. Auf der schwierigen Kombination aus Innenmarker und abweichendem Teilsatzanfang verfehlte sie je Aussagefolge 144/288 Vermerke, das Verbfenster 0/288. Die Schwelle für einen Modellvergleich lag bei 72/288 Fehlern in beiden Folgen. Alle Arme trafen sämtliche Enthaltungen. Checkpoint vor dem Lauf `1bc1d0e`, ein Thread, 0,33 s, 22.016 KiB Spitzen-RSS.

Die [Regressionsprüfung](reports/2026-12-31-rw-10-sortierbahn-verbfenster.md#regressionsprüfung) reproduzierte das Vorgängeraudit. Alle 23 Sortierbahn- und 14 Wordform-Tests bestanden.

## Vergleichsgrundlage

- Bei den [Teilsatzgrenzen](reports/2026-12-31-rw-10-sortierbahn-teilsatzgrenzen.md#ergebnis-auf-keks) ließen beide früheren Teilsatzregeln alle 144 Anfragen bei kombiniertem Innenmarker und vorangestellter Zeitangabe aus.
- In der [Signalbindung](reports/2026-12-31-rw-10-sortierbahn-signalbindung.md#ergebnis-auf-keks) traf die Satzregel separate Freigabesätze und ließ alle 512 Anfragen bei gleichrangigen Teilsätzen aus. Beim [Einzelabruf](reports/2026-12-31-rw-10-sortierbahn-signalabruf.md#ergebnis-auf-keks) führten vorangestellte Klammerangaben die Positionsregel im Kennungsabschnitt in allen 256 Fällen zum Wartungssignal. Im [Signalvergleich](reports/2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) entstanden ohne Signalabgleich 128/128 unbegründete Auswahlen in den Fremdsignal-Kontrollen.
- Die Teilung an `und` löste in der [Prädikatbindung](reports/2026-12-31-rw-10-sortierbahn-praedikatbindung.md#transferergebnis-auf-keks) 4/4 Gegenpaare und 8/8 Enthaltungen. Im [Zeitbezug](reports/2026-12-31-rw-10-sortierbahn-zeitbezug.md#ergebnis-auf-keks) löste dieselbe Heuristik 0/8 Gegenpaare mit verneinter Endgrenze und verweigerter Freigabe und wählte bei unbekanntem Beginn in 32/72 Fällen unbelegt. Weitere Textkontrollen stehen in [Wortabstand und Satzgrenzen](reports/2026-12-31-rw-10-sortierbahn-abstand-und-satzgrenzen.md#transferergebnis-auf-keks), [Negationsbezug](reports/2026-12-31-rw-10-sortierbahn-negationsbezug.md#ergebnis-auf-keks), [Freigabeprüfung](reports/2026-12-31-rw-10-sortierbahn-freigabe.md#ergebnis-der-frischen-prüfung) und [Handbuchregeln](reports/2026-12-31-rw-10-sortierbahn-handbuchregeln.md#ergebnis-der-frischen-prüfung).
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) kamen je Dev-Fassung auf 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löste je Fassung 48/48 Train- und 24/24 Dev-Welten.
- Die [Kalibrierungsfamilie](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für getrennten Transfer reserviert. Die adaptive Regel löste 8/8 intakte Welten und beim späten [Ausfall von N](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks) 0/8 gegenüber 4/8 für L → R.
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz. Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für den Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) dient als Methodenvergleich.

## Nächster konkreter Schritt

Den vorbereiteten Einschubversuch mit [dem dokumentierten Befehl](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md#reproduktion) ausführen. Fallintegrität und strukturierte Referenz zuerst prüfen. Anschließend Fehlanfragen und ausgelassene Anfragen je Form und Signalreihenfolge auswerten und die Folgerung für einen späteren Modellvergleich festhalten.

## Offene Fragen und Entscheidungen des Menschen

Offen bleibt, bei welcher sprachlichen Variation eine gelernte Signalzuordnung korrekter arbeitet als eine einfache Suchregel. Der Einzelabruf verwendete strukturierte Protokollantworten und Freigabebedingungen nach der Anfrage. Lokale widersprüchliche Dokumente bleiben eine spätere Transferfrage. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Vergleich ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
