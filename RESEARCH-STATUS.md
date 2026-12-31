State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) gezielt fehlende Informationen beschaffen und als Belege verwenden kann. Für die kontrollierten Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die Lernpiloten verfehlten die Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

Der Klauselindex-Versuch prüfte 96 Eingaben in zwei synthetischen Dokumentfamilien mit je 16 Signalwelten. Von 192 belegbaren Auswahlen erreichte die Zitatprüfung 192 bei 128 unbelegten. Der Klauselindex erreichte 192 bei 64 unbelegten. Mit vorgegebenem ID-Verzeichnis erkannte er 32 Indexlücken und erzielte 128 belegte sowie null unbelegte Auswahlen. Der quellweite Index verlor wegen fremder Gegenstellen 64 belegbare Auswahlen. Kriterien-Checkpoint `48f0b24`. Hauptlauf 0,12 s bei 21.376 KiB Spitzen-RSS. Wiederholung, früheres Belegstellen-Audit und alle 23 Sortierbahn- sowie 14 Wordform-Tests bestanden. [Versuchsbericht, Daten und Reproduktion](reports/2026-12-31-rw-10-sortierbahn-klauselindex.md)

## Vergleichsgrundlage

- Im [Belegstellen-Audit](reports/2026-12-31-rw-10-sortierbahn-klarstellungsbelege.md) erzielte die Prüfung aller zitierten Passagen 64/192 belegte und null unbelegte Auswahlen. Das Überspringen unbekannter Passagen kostete bei einem umschriebenen Gegenbeleg 64 unbelegte Auswahlen bei gleicher Abdeckung.
- Der [Klarstellungsabruf](reports/2026-12-31-rw-10-sortierbahn-klarstellungsabruf.md) klärte mit passenden Antworten 320 von 832 richtig adressierten Abrufen und steigerte die belegten Auswahlen von 2.048 auf 4.608. Unbelegte Konkretisierungen mit passendem Schlüssel erzeugten 4.096 unbelegte Auswahlen.
- Das [Audit zu Alternativebenen](reports/2026-12-31-rw-10-sortierbahn-alternativebenen.md) zeigte über beide Konkurrenzgeltungen 3.072 belegte und 2.048 unbelegte Auswahlen per Wortüberlapp. Die annotierte Alternativebene bewahrte alle belegten Auswahlen und verhinderte alle unbelegten. Die „oder“-Sperre erzielte 1.536 belegte und 512 unbelegte, die Kopfregel 2.560 belegte und 1.024 unbelegte Auswahlen.
- Im [Audit zum Funktionsbezug](reports/2026-12-31-rw-10-sortierbahn-funktionsbezug.md#ergebnis-auf-keks) lag derselbe Worttreffervektor bei richtigem, falschem und offenem Bezug vor. Ein Vorsprung von einem Wort lieferte 2.048 belegte und 512 unbelegte Auswahlen. Ein strengerer Grenzwert erzielte 1.024 belegte und null unbelegte Auswahlen.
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

Vergleiche bei einer vom ID-Verzeichnis erkannten Indexlücke die sofortige Enthaltung mit dem gezielten Nachabruf ausschließlich fehlender IDs aus einer unabhängigen lokalen Ablage. Variiere Zustimmung und Gegenbeleg sowie Erreichbarkeit und Fehlen der Passage. Miss zurückgewonnene belegte Auswahlen, unbelegte Auswahlen und Nachabrufaufwand. [Nächster Versuch](reports/2026-12-31-rw-10-sortierbahn-klauselindex.md#nächster-versuch)

## Offene Fragen und Entscheidungen des Menschen

Offen bleiben die Verlässlichkeit des ID-Verzeichnisses, der Nachabruf ausgelassener Stellen, sinngemäße Belege, unterschiedliche Autoritäten und das Ermitteln der aktiven Revision. Ein erneuter Lernvergleich zur Signalbindung braucht unabhängige Textfamilien und eine stärkere Strukturregel für Kommaeinschübe. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Versuch ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
