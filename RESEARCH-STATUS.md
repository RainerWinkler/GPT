State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) gezielt fehlende Informationen beschaffen und als Belege verwenden kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die Lernpiloten verfehlten die Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

Das [Audit zum Funktionsbezug](reports/2026-12-31-rw-10-sortierbahn-funktionsbezug.md#ergebnis-auf-keks) prüfte zehn Kontraste mit 640 Eingaben, vorgegebenen Klauseln und Geltungskontext. Die annotierte Referenz erreichte 512/512 richtige Anfragen und 4.096/4.096 belegte Auswahlen. Ein Mindestvorsprung von einem Wort erhöhte die belegten Auswahlen von 1.024 auf 2.048 und verursachte 512 unbelegte Auswahlen in einer echten Alternative. Der gleiche Punktvektor lag bei richtigem, falschem und offenem Bezug vor. Ein strengerer Vorsprung erzielte wieder 1.024 belegte und null unbelegte Auswahlen. Kriterien-Checkpoint `41ca14c`, korrigierter Lauf 0,19 s, 25.108 KiB Spitzen-RSS. Das Vorgängeraudit reproduzierte die früheren Werte. Alle 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Reproduktion](reports/2026-12-31-rw-10-sortierbahn-funktionsbezug.md#reproduktion)

## Vergleichsgrundlage

- Im [Audit zum Ausnahmebezug](reports/2026-12-31-rw-10-sortierbahn-ausnahmebezug.md#ergebnis-auf-keks) erreichte die Titel- und Positionsregel 3.584 bzw. 2.560 der je 4.608 belegbaren Auswahlen bei null unbelegten Auswahlen. Sie ließ Funktionsumschreibungen und neue Positionsformulierungen offen. Gleichbleibende Geltung lieferte trotz offenem Bezug alle 1.024 belegbaren Auswahlen je Familie.
- Im [Audit zu eingebetteten Ausnahmen](reports/2026-12-31-rw-10-sortierbahn-eingebettete-ausnahmen.md#ergebnis-auf-keks) erzielten der strikte Extraktor 256/1.280 und vorbereitete Markersätze 1.024/1.280 belegte Auswahlen. Die Markersätze erzeugten 256 unbelegte Auswahlen bei unbestimmtem Bezug und verloren 256 bei der Ausnahme für die Prüfvorschrift.
- Das [Audit zum Revisionsschlüssel](reports/2026-12-31-rw-10-sortierbahn-revisionsschluessel.md#ergebnis-auf-keks) erreichte mit vorgegebenen Geltungswerten 64/64 richtige Anfragen und 512/512 belegte Auswahlen trotz vorangestelltem Archiv. Bei fehlender oder widersprüchlicher aktueller Fassung gab es mit vollständigem Schlüssel null unbelegte Auswahlen.
- Im [vorigen Revisionsversuch](reports/2026-12-31-rw-10-sortierbahn-geltungsrevision.md#ergebnis-auf-keks) verhinderte der Revisionsabgleich bei vorgegebener veralteter Antwort 512 unbelegte Endauswahlen. Er ließ dabei 512 belegbare Auswahlen aus.
- Der [gezielte Geltungsabruf](reports/2026-12-31-rw-10-sortierbahn-geltungsabruf.md#ergebnis-auf-keks) erreichte mit passenden Metadaten 96/96 richtige Protokollanfragen und 768/768 belegte Endauswahlen. Fehlende, quellenfremde oder kontextfremde Antworten führten wie die strikte Regel zu 32/96 Anfragen und 256/768 Auswahlen, bei jeweils null unbelegten Auswahlen.
- Im [Freitextaudit zur Quellengeltung](reports/2026-12-31-rw-10-sortierbahn-geltungsfreitext.md#ergebnis-auf-keks) löste die strikte Regel bei neuen Satzrahmen mit bekannten Markern alle 768 belegbaren Endauswahlen. Bei der neuen Ausnahmeformulierung verlor sie 512. Übersprungene Sätze führten zu 256 unbelegten Auswahlen, übergangene ungeklärte Quellen zu 512.
- Im [strukturierten Quellenaudit](reports/2026-12-31-rw-10-sortierbahn-quellengeltung.md#ergebnis-auf-keks) löste der direkte Geltungsvergleich 256/256 belegte Auswahlen und 768/768 Enthaltungen. Die erste Fundstelle erreichte 128 belegte und 32 zufällig richtige Auswahlen über eine ungültige Quelle.
- Für die Signalbindung löste das [Verbfenster](reports/2026-12-31-rw-10-sortierbahn-verbfenster.md#ergebnis-auf-keks) 1.152/1.152 Vermerke bei Vorfeldern bis vier Wörtern. Beim [Einbettungstransfer](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md#ergebnis-auf-keks) stieg es durch Ausblenden markierter Einschübe von 32/160 auf 96/160. Beide Regeln scheiterten in allen 64 Komma- und Relativvermerken. Der [Signalvergleich](reports/2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) zeigte 128/128 unbegründete Auswahlen ohne Signalabgleich.
- [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md#ergebnis-auf-keks) und [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md#ergebnis-auf-keks) erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md#ergebnis-auf-keks) löste je Fassung 48/48 Train- und 24/24 Dev-Welten.
- Die [Kalibrierungsfamilie](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für getrennten Transfer reserviert. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) liefert die Größenreferenz. Tokenizer und Ausgabeformat für den Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) dient als Methodenvergleich.

## Nächster konkreter Schritt

Der [Versuch zu Alternativebenen](reports/2026-12-31-rw-10-sortierbahn-alternativebenen.md) ist geplant, die Auswertung steht aus. Vergleiche an den festgelegten Satzkontrasten Wortüberlapp mit annotierter Alternativebene, einer „oder“-Sperre und einer Regel für koordinierte Vorschriftenköpfe. Erhebe unbelegte Auswahlen und verlorene klare Bezüge. Der Bericht hält Kriterien, Reproduktionsbefehl und die Zeitgrenze von 30 Sekunden fest.

## Offene Fragen und Entscheidungen des Menschen

Offen bleiben das Ermitteln der aktiven Revision, unterschiedliche Quellenautorität und die Übertragbarkeit auf reale Handbuchtexte. Ein erneuter Lernvergleich zur Signalbindung braucht unabhängige Textfamilien und eine stärkere Strukturregel für Kommaeinschübe. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Versuch ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
