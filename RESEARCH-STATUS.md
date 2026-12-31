State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md)

RW‑10 prüft an einer lokalen Sortierbahn, welche Teile von Informationsbeschaffung und Belegbewertung ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) übernehmen kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die beiden bisherigen Lernpiloten verfehlten ihre Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

Im [Signalvergleich](reports/2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) blieb der Wortlaut von 64 Vermerken über je sechs Sichtstände konstant. Bei Eintritt oder Ausbleiben des maßgeblichen Signals wechselte die strukturierte Referenz in 128/128 Fällen von der Enthaltung zur richtigen Kennung und traf 256/256 Enthaltungen. Ohne Signalabgleich traf dieselbe Regel alle belegten Auswahlen und wählte in 128/128 Fremdsignal-Kontrollen unbegründet. Keine eingefrorene Textregel ohne Beobachtungszugriff zeigte einen belegten Wechsel. Plan und Fälle wurden vorab in `a1987f9` gesichert. Zwei Satzschablonen, ein Thread, 0,07 s, 15.744 KiB Spitzen-RSS, kein Training. 23 Sortierbahn- und 14 Wordform-Tests bestanden.

## Vergleichsgrundlage

- In der [Zeitbezug-Prüfung](reports/2026-12-31-rw-10-sortierbahn-zeitbezug.md#ergebnis-auf-keks) traf die strukturierte Referenz bei 200 Vermerken 64/64 Auswahlen und 136/136 Enthaltungen. Die Teilung an `und` löste 8/8 Gegenpaare mit sofortiger und verweigerter Freigabe und 0/8 mit verneinter Endgrenze und verweigerter Freigabe. Bei unbekanntem Beginn traf sie 32/72 unbelegte Auswahlen.
- Die [Prüfung der Prädikatbindung](reports/2026-12-31-rw-10-sortierbahn-praedikatbindung.md#transferergebnis-auf-keks) umfasste 16 Entscheidungen aus 14 Vermerken mit gegenläufigen Freigabe- und Registerwerten. Die Teilung an `und` löste 4/4 Gegenpaare und traf 8/8 Enthaltungen. Die Nachbarschaftsregel löste 2/2 direkte Gegenpaare und 0/2 mit drei Zwischenwörtern.
- Die [Prüfung zu Wortabstand und Satzgrenzen](reports/2026-12-31-rw-10-sortierbahn-abstand-und-satzgrenzen.md#transferergebnis-auf-keks) fand über 24 Vermerke 6/6 Gegenpaare und 10/12 richtige Enthaltungen für die Satzgrenzenregel gegenüber 2/6 und 8/12 für den Wortabstand. In zwei gekoppelten offenen Registerfällen wählte die Satzgrenzenregel unberechtigt eine Kennung.
- Die [frühere Negationsprüfung](reports/2026-12-31-rw-10-sortierbahn-negationsbezug.md#ergebnis-auf-keks) zeigte an 40 Vermerken, dass Wortzählung kein vollständiges Gegenpaar lösen kann. Die Markerregel traf in der [Freigabeprüfung](reports/2026-12-31-rw-10-sortierbahn-freigabe.md#ergebnis-der-frischen-prüfung) 2/8 eindeutige Vermerke mit rekombinierten Einzelstatus und 0/6 zu Ablösung, zitierten Feldern oder Negation.
- Die [Handbuchregel](reports/2026-12-31-rw-10-sortierbahn-handbuchregeln.md#ergebnis-der-frischen-prüfung) löste 3/5 frische gültige Zeilenpaare (216/360 Weltwiederholungen), der Altparser 0/360 und die strukturierte Referenz 360/360.
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) kamen je Dev-Fassung auf 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Ein Vertauschen des Signals änderte 0/216 Klassenausgaben. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löst je Fassung 48/48 Train- und 24/24 Dev-Welten.
- In der separaten [Kalibrierungsfamilie mit zwei Klappen](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) löst die adaptive Regel 8/8 intakte Welten, jede feste Zweierfolge 4/8. Beim späten [Ausfall von N](reports/2026-12-31-rw-10-sortierbahn-n-ausfall.md#ergebnis-auf-keks) sinkt der adaptive Erfolg auf 0/8, während L → R 4/8 löst. Diese Familie bleibt für getrennten Transfer reserviert.
- [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) ist die Größenreferenz. Die [Gewichte laden lokal](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#lokale-rw7-referenz). Tokenizer und Ausgabeformat für einen Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) zeigt den Wert einfacher Referenzen und unabhängiger Transferkontrollen. Für Wortform-Vorverarbeitung steht die [lokale Pre-Tokenizer-Kopie](research_dependencies/Wordform-Pre-Tokenizer/README.md) zur Verfügung.

## Nächster konkreter Schritt

Der [Versuch mit genau einer Abfrage](reports/2026-12-31-rw-10-sortierbahn-signalabruf.md#festlegung-vor-dem-versuch) ist spezifiziert und implementiert. Er trennt Anfrage und Freigabe bei 64 neuen Vermerken mit je 16 Protokollwelten. Als Nächstes Regeln und Kriterien per KEKS-Checkpoint einfrieren, dann einen Startwert für die Zuordnung der Protokollwerte festlegen, den Vergleich auf einem Thread ausführen und die Ergebnisse sichern. Der frühere Signalvergleich bleibt eine Regression für die gemeinsam verwendete Entscheidungsfunktion.

## Offene Fragen und Entscheidungen des Menschen

Offen bleibt, bei welcher sprachlichen Variation eine gelernte Signalzuordnung korrekter arbeitet als eine einfache Suchregel. Der abgeschlossene Vergleich setzte die Beobachtung voraus. Lokale widersprüchliche Dokumente bleiben eine spätere Transferfrage. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Vergleich ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
