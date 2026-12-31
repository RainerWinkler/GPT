State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob ein Modell in der Größenordnung von RW‑7 (11,29 Mio. Parameter) gezielt fehlende Informationen beschaffen und als Belege verwenden kann. Für kontrollierte Eingabeformate löst die Parser-Regel alle vollständigen Aufgaben. Die Lernpiloten verfehlten die Kriterien für Methodenlernen.

## Letzter abgeschlossener Versuch

Bei 128 Minimalpaaren mit identischem Wortbestand löste die Satzregel 64/64 Entwicklungs- und 32/64 Transferpaare. Sie gewann im Transfer gegenüber der Präfixregel 128 belegte Auswahlen bei null unbelegten. Weitere 128 belegbare Auswahlen der titelgeprüften Referenz blieben im Freigabeblatt aus. Eine frühere offene Frage nennt dort beide Sprechakte und dieselbe Stelle wie die später ausdrücklich getroffene Entscheidung. Die Satzregel enthielt sich. Jede Transferfamilie variiert ein eigenes Rahmensatzpaar. Der Hauptlauf folgte `d83f2df` und dauerte 0,17 s bei 22.400 KiB Spitzen-RSS. Die Wiederholung erzeugte dieselbe Ausgabe. Das vorherige Audit sowie 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Versuchsbericht, Daten und Reproduktion](reports/2026-12-31-rw-10-sortierbahn-zitatrahmen.md)

## Vergleichsgrundlage

- Bei der vorherigen Aussagezuordnung erzielte die Präfixregel 192 belegte und null unbelegte Auswahlen. Die Kernaussagensuche erzielte 192 belegte und 128 unbelegte. Die titelgeprüfte Referenz erreichte 320 belegte Auswahlen. [Aussagezuordnung](reports/2026-12-31-rw-10-sortierbahn-aussagezuordnung.md)
- Bei gemeinsamer Lücke in Suchindex und ID-Verzeichnis ließ die Revisionsprüfung 64 unbelegte Auswahlen zu und kostete 128 belegbare Auswahlen. Die vollständige direkte Auflistung mit gezieltem Textnachabruf erreichte 384 belegte und null unbelegte Auswahlen. Ohne erreichbare Auflistung blieben alle 384 belegbaren Auswahlen aus. [Verzeichnisrevision](reports/2026-12-31-rw-10-sortierbahn-verzeichnisrevision.md)
- Mit vollständig aktuellem Verzeichnis steigerte gezielter Nachabruf die belegten Auswahlen gegenüber sofortiger Enthaltung von 64 auf 128 von 192. Beide Regeln erzielten null unbelegte Auswahlen. Von 64 Nachabrufen lieferten 16 eine Zustimmung, 16 einen Gegenbeleg und 32 keine Passage. [Gezielter Nachabruf](reports/2026-12-31-rw-10-sortierbahn-indexnachabruf.md)
- Der Klauselindex fand unzitierte Gegenstellen. Gegenstellen fremder Klauseln kosteten beim quellweiten Abruf 64 belegbare Auswahlen. Mit verlässlichem ID-Verzeichnis erreichte der Klauselindex 128/192 belegte und null unbelegte Auswahlen. Die Zitatprüfung ohne Index erzielte 192/192 belegte und 128 unbelegte. [Klauselindex](reports/2026-12-31-rw-10-sortierbahn-klauselindex.md)
- Die Prüfung aller zitierten Passagen erreichte im Texttransfer 64/192 belegte und null unbelegte Auswahlen. Das Überspringen unbekannter Passagen erzeugte 64 unbelegte Auswahlen bei einem umschriebenen Gegenbeleg. [Belegstellen-Audit](reports/2026-12-31-rw-10-sortierbahn-klarstellungsbelege.md)
- Vorgegebene Geltungswerte führten trotz vorangestelltem Archiv zu 64/64 richtigen Anfragen und 512/512 belegten Auswahlen. Die Übertragung auf neue Ausnahmeformulierungen und semantische Alternativebenen bleibt offen. [Revisionsschlüssel](reports/2026-12-31-rw-10-sortierbahn-revisionsschluessel.md) · [Geltungsfreitext](reports/2026-12-31-rw-10-sortierbahn-geltungsfreitext.md) · [Alternativebenen](reports/2026-12-31-rw-10-sortierbahn-alternativebenen.md)
- Die Lernpiloten erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die Parser-Regel löste je Fassung 48/48 Train- und 24/24 Dev-Welten. Bei Komma- und Relativvermerken scheiterten beide untersuchten Signalregeln in 64/64 Fällen. [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) · [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) · [Parser-Regel](reports/2026-12-31-rw-10-sortierbahn-methodentexte.md) · [Einbettungstransfer](reports/2026-12-31-rw-10-sortierbahn-einbettungen.md)
- Die [Kalibrierungsfamilie](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md) bleibt für getrennten Transfer reserviert. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) liefert die Größenreferenz. Tokenizer und Ausgabeformat für den Inferenzarm sind offen. [RW‑9](reports/2026-12-30-rw-9-typescript-repair.md) dient als Methodenvergleich.

## Nächster konkreter Schritt

Entwickle am Freigabeblatt eine kleine Regel, die frühere offene Fragen von aktuell gültigen Entscheidungen unterscheidet. Prüfe sie an neuen, getrennten Textfamilien mit einer noch offenen aktuellen Frage und einer früher verbindlichen, inzwischen aufgehobenen Festlegung als Kontrollen. Bei gleichem Zugriff und gleicher Titelprüfung muss sie mehr vollständige Paare als die Satzregel richtig entscheiden und null unbelegte Endauswahlen erzielen. Bleibt gegenüber der titelgeprüften Referenz eine reproduzierbare Lücke, vergleiche ein kleines Modell nur für diese Zuordnungsentscheidung auf weiteren unberührten Familien. [Folgerung und Versuchsgrenze](reports/2026-12-31-rw-10-sortierbahn-zitatrahmen.md#folgerung-für-den-nächsten-versuch)

## Offene Fragen und Entscheidungen des Menschen

Offen bleiben die Vollständigkeit der direkten Auflistung in einer realen Ablage, sinngemäße Belege, unterschiedliche Autoritäten und das Ermitteln der aktiven Revision. Ein erneuter Lernvergleich zur Signalbindung braucht unabhängige Textfamilien und eine stärkere Strukturregel für Kommaeinschübe. [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)

Für den nächsten lokalen Versuch ist keine Entscheidung erforderlich. Nutzungsbudget und Zeittrigger betreffen die spätere KEKS-Planung. [Betriebsentwurf](research_plans/2026-12-31-keks-forschungsbetrieb.md)
