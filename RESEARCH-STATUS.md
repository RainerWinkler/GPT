State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) gezielt fehlende Informationen beschaffen und als Belege verwenden kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die Lernpiloten verfehlten die Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

Der [Revisionsversuch](reports/2026-12-31-rw-10-sortierbahn-geltungsrevision.md#ergebnis-auf-keks) prüfte 192 Freitexteingaben in vier Antwortbedingungen bei je einem Abruf. Bei aktueller Antwort erreichten beide Regeln die Referenz mit 64/64 richtigen Protokollanfragen und 512/512 belegten Endauswahlen. Bei Archivantwort verursachte der bisherige Schlüssel 64 Protokollanfragen ohne eindeutige Sollquelle und 512 unbelegte Endauswahlen. Der Revisionsabgleich verhinderte diese Fehler. Bei veralteter, unversionierter oder fehlender Antwort erreichte er 2.560/2.560 korrekte Endenthaltungen und ließ 512 belegbare Auswahlen aus. Trefferrevisionen und annotierte Antwortwerte waren vorgegeben. Kriterien-Checkpoint `373d203`, korrigierter Lauf 0,13 s bei 20.992 KiB Spitzen-RSS. Der bisherige Geltungsabruf sowie alle 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Reproduktion](reports/2026-12-31-rw-10-sortierbahn-geltungsrevision.md#reproduktion)

## Vergleichsgrundlage

- Der [gezielte Geltungsabruf](reports/2026-12-31-rw-10-sortierbahn-geltungsabruf.md#ergebnis-auf-keks) erreichte mit passenden Metadaten 96/96 richtige Protokollanfragen und 768/768 belegte Endauswahlen. Fehlende, quellenfremde oder kontextfremde Antworten führten wie die strikte Regel zu 32/96 Anfragen und 256/768 Auswahlen, bei jeweils null unbelegten Auswahlen.
- Im [Freitextaudit zur Quellengeltung](reports/2026-12-31-rw-10-sortierbahn-geltungsfreitext.md#ergebnis-auf-keks) löste die strikte Regel bei neuen Satzrahmen mit bekannten Markern alle 768 belegbaren Endauswahlen. Bei der neuen Ausnahmeformulierung verlor sie 512. Übersprungene Sätze führten zu 256 unbelegten Auswahlen, übergangene ungeklärte Quellen zu 512.
- Im [strukturierten Quellenaudit](reports/2026-12-31-rw-10-sortierbahn-quellengeltung.md#ergebnis-auf-keks) löste der direkte Geltungsvergleich 256/256 belegte Auswahlen und 768/768 Enthaltungen. Die erste Fundstelle erreichte 128 belegte und 32 zufällig richtige Auswahlen über eine ungültige Quelle.
- Für die Signalbindung löste das [Verbfenster](reports/2026-12-31-rw-10-sortierbahn-verbfenster.md#ergebnis-auf-keks) 1.152/1.152 Vermerke bei Vorfeldern bis vier Wörtern. Beim [Einbettungstransfer](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md#ergebnis-auf-keks) stieg es durch Ausblenden markierter Einschübe von 32/160 auf 96/160. Beide Regeln scheiterten in allen 64 Komma- und Relativvermerken. Der [Signalvergleich](reports/2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) zeigte 128/128 unbegründete Auswahlen ohne Signalabgleich.
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löste je Fassung 48/48 Train- und 24/24 Dev-Welten.
- Die [Kalibrierungsfamilie](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für getrennten Transfer reserviert. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) liefert die Größenreferenz. Tokenizer und Ausgabeformat für den Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) dient als Methodenvergleich.

## Nächster konkreter Schritt

Prüfe, ob ein Abruf mit der Trefferrevision im Anfrageschlüssel die bei Archivantwort ausgelassenen Entscheidungen im selben Abrufbudget zurückgewinnt. Speise die gepaarten Revisionen des [Versuchsskripts](rw10_sorter_source_revision_audit.py) gemeinsam in einen kleinen lokalen Testspeicher ein und permutiere die Eintragsreihenfolge. Vergleiche einen Abruf nach Quellkennung und Kontext mit anschließender Revisionsprüfung gegen einen Abruf nach Quellkennung, Kontext und Revision. Lege vorab die Sollwerte fest. Bei eindeutiger aktueller Antwort sollen alle 512 belegbaren Auswahlen erreichbar sein. Prüfe getrennt eine fehlende aktuelle Revision sowie widersprüchliche Einträge mit identischem vollständigem Schlüssel. Beide Kontrollen sollen zur Enthaltung führen. Verwende weiterhin höchstens einen Geltungsabruf pro Eingabe, einen Thread und eine Zeitgrenze von 30 Sekunden.

## Offene Fragen und Entscheidungen des Menschen

Offen bleiben Geltungsangaben mit eingebetteten Ausnahmen, unterschiedliche Quellenautorität und die Übertragbarkeit auf reale Handbuchtexte. Ein erneuter Lernvergleich zur Signalbindung braucht unabhängige Textfamilien und eine stärkere Strukturregel für Kommaeinschübe. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Versuch ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
