State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) gezielt fehlende Informationen beschaffen und als Belege verwenden kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die Lernpiloten verfehlten die Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

Das [Freitextaudit zur Quellengeltung](reports/2026-12-31-rw-10-sortierbahn-geltungsfreitext.md#ergebnis-auf-keks) vergleicht eine strukturierte Referenz mit drei Regelarmen bei zwei gleichrangigen Quellen. Mit bekannten Markern in neuen Satzrahmen erreichte die strikte Regel 96/96 richtige Anfragen und 768/768 belegte Endauswahlen. Bei einer neuen Formulierung desselben Ausnahmesatzes sank sie auf 32/96 Anfragen und 256/768 belegte Endauswahlen bei 2.816/2.816 korrekten Endenthaltungen. Das Überspringen unerkannter Sätze führte zu 256 unbelegten Auswahlen. Mit ignorierter unbekannter Quellengeltung entstanden 512. Die Referenz blieb in beiden Testfamilien vollständig korrekt. Trefferliste, Signalbindung und Auftragskontext waren vorgegeben. Regel-Checkpoint `785f818`, Fallbau und Entwicklung `a3ada3c`, Testlauf 0,12 s mit einem Thread bei 21.248 KiB Spitzen-RSS. Alle 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Reproduktion und Grenzen](reports/2026-12-31-rw-10-sortierbahn-geltungsfreitext.md#reproduktion)

## Vergleichsgrundlage

- Im [strukturierten Quellenaudit](reports/2026-12-31-rw-10-sortierbahn-quellengeltung.md#ergebnis-auf-keks) löste der direkte Geltungsvergleich 256/256 belegte Auswahlen und 768/768 Enthaltungen. Die erste Fundstelle erreichte 128 belegte und 32 zufällig richtige Auswahlen über eine ungültige Quelle.
- Für die Signalbindung löste das [Verbfenster](reports/2026-12-31-rw-10-sortierbahn-verbfenster.md#ergebnis-auf-keks) 1.152/1.152 Vermerke bei Vorfeldern bis vier Wörtern. Beim [Einbettungstransfer](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md#ergebnis-auf-keks) stieg es durch Ausblenden markierter Einschübe von 32/160 auf 96/160. Beide Regeln scheiterten in allen 64 Komma- und Relativvermerken. Der [Signalvergleich](reports/2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) zeigte 128/128 unbegründete Auswahlen ohne Signalabgleich.
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löste je Fassung 48/48 Train- und 24/24 Dev-Welten.
- Die [Kalibrierungsfamilie](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für getrennten Transfer reserviert. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) liefert die Größenreferenz. Tokenizer und Ausgabeformat für den Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) dient als Methodenvergleich.

## Nächster konkreter Schritt

Prüfe, ob ein gezielter lokaler Geltungsabruf einen Teil der 512 verlorenen Endauswahlen bei der neuen Ausnahmeformulierung zurückgewinnen kann. Verwende die Fälle mit problematischer Einzelgeltung aus dem [Freitextaudit](reports/2026-12-31-rw-10-sortierbahn-geltungsfreitext.md) und ergänze paarweise Metadatenantworten, die zur angefragten Quelle und zum Kontext passen, fehlen oder zu einer fremden Quelle gehören. Lege Sollentscheidungen vor der Ausführung fest. Vergleiche strikte Enthaltung, adaptive Regel mit höchstens einem zusätzlichen Geltungsabruf vor dem Protokollabruf und eine vollständig strukturierte Referenz. Zähle wiedergewonnene belegte Lösungen, unbelegte Entscheidungen sowie notwendige und unnötige Abrufe. Erfolg bedeutet belegte Gewinne bei passenden Antworten und null zusätzliche unbelegte Entscheidungen in den Kontrollen. Ein Thread, lokale Testdaten und ein enger Zeitrahmen genügen.

## Offene Fragen und Entscheidungen des Menschen

Offen bleiben Geltungsangaben mit eingebetteten Ausnahmen, unterschiedliche Quellenautorität und die Übertragbarkeit auf reale Handbuchtexte. Ein erneuter Lernvergleich zur Signalbindung braucht unabhängige Textfamilien und eine stärkere Strukturregel für Kommaeinschübe. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Versuch ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
