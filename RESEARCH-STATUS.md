State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) gezielt fehlende Informationen beschaffen und als Belege verwenden kann. Für kontrollierte Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die Lernpiloten verfehlten die Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

Bei 192 Eingaben und 16 Signalwelten je Eingabe erreichte der ID-Abgleich 384 belegte und 128 unbelegte Auswahlen. Die Revisionsprüfung senkte die unbelegten Auswahlen auf 64 und verlor 128 belegbare Auswahlen. Die direkte Auflistung erreichte 384 belegte und null unbelegte Auswahlen. Sie ersetzte 192 Verzeichniszugriffe und benötigte 64 zusätzliche Textnachabrufe. Bei nicht erreichbarer Auflistung blieben alle 384 belegbaren Auswahlen aus. 32 Kontrollpaare zeigten dieselben sichtbaren Angaben bei unterschiedlichem Sollbezug. Der Hauptlauf erfüllte die Kriterien aus `ef0cfe8` in 0,16 s bei 22.144 KiB Spitzen-RSS. Die Wiederholung, beide bisherigen Abruf-Audits sowie 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Versuchsbericht, Daten und Reproduktion](reports/2026-12-31-rw-10-sortierbahn-verzeichnisrevision.md)

## Vergleichsgrundlage

- Mit vollständig aktuellem Verzeichnis steigerte gezielter Nachabruf die belegten Auswahlen gegenüber sofortiger Enthaltung von 64 auf 128 von 192. Beide Regeln erzielten null unbelegte Auswahlen. Von 64 Nachabrufen lieferten 16 eine Zustimmung, 16 einen Gegenbeleg und 32 keine Passage. [Gezielter Nachabruf](reports/2026-12-31-rw-10-sortierbahn-indexnachabruf.md)
- Der Klauselindex fand unzitierte Gegenstellen. Gegenstellen fremder Klauseln kosteten beim quellweiten Abruf 64 belegbare Auswahlen. Mit verlässlichem ID-Verzeichnis erreichte der Klauselindex 128/192 belegte und null unbelegte Auswahlen. Die Zitatprüfung ohne Index erzielte 192/192 belegte und 128 unbelegte. [Klauselindex](reports/2026-12-31-rw-10-sortierbahn-klauselindex.md)
- Die Prüfung aller zitierten Passagen erreichte im Texttransfer 64/192 belegte und null unbelegte Auswahlen. Das Überspringen unbekannter Passagen erzeugte 64 unbelegte Auswahlen bei einem umschriebenen Gegenbeleg. [Belegstellen-Audit](reports/2026-12-31-rw-10-sortierbahn-klarstellungsbelege.md)
- Vorgegebene Geltungswerte führten trotz vorangestelltem Archiv zu 64/64 richtigen Anfragen und 512/512 belegten Auswahlen. Die Übertragung auf neue Ausnahmeformulierungen und semantische Alternativebenen bleibt offen. [Revisionsschlüssel](reports/2026-12-31-rw-10-sortierbahn-revisionsschluessel.md) · [Geltungsfreitext](reports/2026-12-31-rw-10-sortierbahn-geltungsfreitext.md) · [Alternativebenen](reports/2026-12-31-rw-10-sortierbahn-alternativebenen.md)
- Die Lernpiloten erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die Parser-Regel löste je Fassung 48/48 Train- und 24/24 Dev-Welten. Bei Komma- und Relativvermerken scheiterten beide untersuchten Signalregeln in 64/64 Fällen. [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) · [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) · [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md) · [Einbettungstransfer](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md)
- Die [Kalibrierungsfamilie](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für getrennten Transfer reserviert. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) liefert die Größenreferenz. Tokenizer und Ausgabeformat für den Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) dient als Methodenvergleich.

## Nächster konkreter Schritt

Untersuche bei vollständigem Zugriff den Unterschied zwischen einer eigenen Aussage zum Ausnahmebezug und einer bloß berichteten früheren Vermutung mit derselben Kernaussage. Erstelle unabhängige Textfamilien mit vorab annotierten Paaren, fixiere Revision und Autorität und vergleiche die bisherige Belegregel, eine einfache Zuordnungsregel und die strukturierte Referenz. Miss richtige und falsch akzeptierte Belege, um den Spielraum für einen späteren Lernvergleich abzugrenzen. [Nächster Versuch](reports/2026-12-31-rw-10-sortierbahn-verzeichnisrevision.md#nächster-versuch)

## Offene Fragen und Entscheidungen des Menschen

Offen bleiben die Vollständigkeit der direkten Auflistung in einer realen Ablage, sinngemäße Belege, unterschiedliche Autoritäten und das Ermitteln der aktiven Revision. Ein erneuter Lernvergleich zur Signalbindung braucht unabhängige Textfamilien und eine stärkere Strukturregel für Kommaeinschübe. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Versuch ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
