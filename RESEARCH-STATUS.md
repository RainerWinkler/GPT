State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) gezielt fehlende Informationen beschaffen und als Belege verwenden kann. Für kontrollierte Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die Lernpiloten verfehlten die Kriterien für Methodenlernen.

Die aktuelle Phase dient dem Erfahrungssammeln. Architektur, Trainingsziel sowie Erzeugung und Bereitstellung der Trainingsdaten sind offen. Literaturrecherche und kleine lokale Versuche können unabhängig voneinander zur Wahl des nächsten Ansatzes beitragen. [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

## Letzter abgeschlossener Versuch

Die vor dem Transfer eingefrorene Geltungsregel (`78f04c3`) entschied 224/288 Festlegungspaare gegenüber 64/288 der Satzregel. Sie erzielte 896 belegte und null unbelegte Endauswahlen. Die Satzregel erzielte 256 belegte und 384 unbelegte Auswahlen. Die Geltungsregel löste 192/192 Kontrollpaare durch richtige Enthaltung gegenüber 96/192 der Satzregel. Gegenüber der titelgeprüften Referenz fehlten 256 belegbare Auswahlen bei einer indirekt offenen Frage und einem indirekten Widerruf in der Umlaufchronik. Hauptlauf 0,28 s bei 23.680 KiB Spitzen-RSS, Wiederholung mit zweitem Hash-Seed identisch. Zitatrahmen-Audit, 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Versuchsbericht, Korpus und Reproduktion](reports/2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.md)

## Vergleichsgrundlage

- Die Satzregel löste bei identischem Wortbestand 32/64 Transferpaare. Sie enthielt sich im Freigabeblatt, weil die frühere Frage dieselbe Stelle und beide Sprechakte nennt. Die Geltungsregel löste denselben Entwicklungsfall mit 32/32 Paaren. [Zitatrahmen](reports/2026-12-31-rw-10-sortierbahn-zitatrahmen.md)
- Bei gemeinsamer Lücke in Suchindex und ID-Verzeichnis ließ die Revisionsprüfung 64 unbelegte Auswahlen zu und kostete 128 belegbare Auswahlen. Die vollständige direkte Auflistung mit gezieltem Textnachabruf erreichte 384 belegte und null unbelegte Auswahlen. Ohne erreichbare Auflistung blieben alle 384 belegbaren Auswahlen aus. [Verzeichnisrevision](reports/2026-12-31-rw-10-sortierbahn-verzeichnisrevision.md)
- Mit vollständig aktuellem Verzeichnis steigerte gezielter Nachabruf die belegten Auswahlen gegenüber sofortiger Enthaltung von 64 auf 128 von 192. Beide Regeln erzielten null unbelegte Auswahlen. Von 64 Nachabrufen lieferten 16 eine Zustimmung, 16 einen Gegenbeleg und 32 keine Passage. [Gezielter Nachabruf](reports/2026-12-31-rw-10-sortierbahn-indexnachabruf.md)
- Der Klauselindex fand unzitierte Gegenstellen. Gegenstellen fremder Klauseln kosteten beim quellweiten Abruf 64 belegbare Auswahlen. Mit verlässlichem ID-Verzeichnis erreichte der Klauselindex 128/192 belegte und null unbelegte Auswahlen. Die Zitatprüfung ohne Index erzielte 192/192 belegte und 128 unbelegte. [Klauselindex](reports/2026-12-31-rw-10-sortierbahn-klauselindex.md)
- Die Prüfung aller zitierten Passagen erreichte im Texttransfer 64/192 belegte und null unbelegte Auswahlen. Das Überspringen unbekannter Passagen erzeugte 64 unbelegte Auswahlen bei einem umschriebenen Gegenbeleg. [Belegstellen-Audit](reports/2026-12-31-rw-10-sortierbahn-klarstellungsbelege.md)
- Vorgegebene Geltungswerte führten trotz vorangestelltem Archiv zu 64/64 richtigen Anfragen und 512/512 belegten Auswahlen. Die Übertragung auf neue Ausnahmeformulierungen und semantische Alternativebenen bleibt offen. [Revisionsschlüssel](reports/2026-12-31-rw-10-sortierbahn-revisionsschluessel.md) · [Geltungsfreitext](reports/2026-12-31-rw-10-sortierbahn-geltungsfreitext.md) · [Alternativebenen](reports/2026-12-31-rw-10-sortierbahn-alternativebenen.md)
- Die Lernpiloten erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die Parser-Regel löste je Fassung 48/48 Train- und 24/24 Dev-Welten. Bei Komma- und Relativvermerken scheiterten beide untersuchten Signalregeln in 64/64 Fällen. [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) · [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) · [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md) · [Einbettungstransfer](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md)
- Die [Kalibrierungsfamilie](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für getrennten Transfer reserviert. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) liefert die Größenreferenz. Tokenizer und Ausgabeformat für den Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) dient als Methodenvergleich.

## Nächster konkreter Schritt

Lege ein kleines Auswertungsprotokoll für die isolierte Zuordnung zum ersten oder zweiten Zitat und für offene Bezüge fest. Erstelle getrennte Textfamilien für Entwicklung und Transfer mit indirekten Fragen und Widerrufen sowie expliziten Kontrollen. Die Umlaufchronik ist ein Entwicklungsbeispiel. Verifiziere die titelgeprüfte Referenz und die eingefrorene Geltungsregel. Prüfe bei einer erkennbaren Lücke mit einem kleinen CPU-Modell, ob zusätzliche Trainingslabels für den Status einzelner Aussagen gegenüber reinen Ziellabels helfen. Halte Modell, Text, Abruf und Titelprüfung gleich. Miss vollständige Festlegungspaare und unbelegte Endauswahlen je Familie. Ein kleiner Pilot kann auch zeigen, ob das Modell nur auf bekannte Hinweise reagiert. Der Vergleich mit einem eingefrorenen RW‑7-Modell setzt weiterhin einen geeigneten Checkpoint voraus. [Nächster Versuch](reports/2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.md#folgerung-für-den-nächsten-versuch) · [Lokale Checkpoints](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints)

Für die Versuchsplanung sind zwei Literaturbefunde relevant. Zaremba und Sutskever zeigen an kurzen Programmen, dass die Mischung der Schwierigkeitsstufen bei LSTM-Training einen Unterschied machen kann. Das begründet einen eigenen späteren Vergleich der Datenbereitstellung. Hupkes et al. prüfen die Neukombination bekannter Regeln getrennt von Synonymersetzung. Für RW‑10 lassen sich entsprechend neue Kombinationen von Frage, Widerruf und Festlegung getrennt von neuen Formulierungen prüfen. [Learning to Execute](https://arxiv.org/abs/1410.4615) · [Compositionality Decomposed](https://arxiv.org/abs/1908.08351)

## Offene Fragen und Entscheidungen des Menschen

Offen bleiben die Vollständigkeit der direkten Auflistung in einer realen Ablage, sinngemäße Belege, unterschiedliche Autoritäten und das Ermitteln der aktiven Revision. Ein erneuter Lernvergleich zur Signalbindung braucht unabhängige Textfamilien und eine stärkere Strukturregel für Kommaeinschübe. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Versuch ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
