State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Die Parser-Regel löst die bisherigen vollständigen Aufgaben in kontrollierten Eingabeformaten. Die früheren Lernpiloten verfehlten die Kriterien für gezielte Probenwahl. Der jüngste Versuch prüft die Extraktion relativer Zeitangaben bei vorgegebenen Ereignissen in bereits abgerufenen Zitaten.

## Letztes Ergebnis

Die strukturierte Referenz löste alle 128 Festlegungs- und 128 Kontrollpaare. Satzregel, Signalwortregel und Nachbarschaftsverfahren erreichten 32, 64 und 64 Festlegungspaare sowie 128, 96 und 96 Kontrollpaare. Die unbelegten Endauswahlen lagen bei 0, 128 und 256. Beide flexibleren Extraktoren interpretierten eine offene Frage als Feststellung. Das Nachbarschaftsverfahren kehrte zusätzlich bei vorangestelltem `nach` beide Zeitrichtungen um. Sein Erfolgskriterium wurde verfehlt. Hauptlauf 1,88 s bei 233.724 KiB Spitzen-RSS. Gleiche Standardausgabe bei zwei Hash-Seeds. Voriger Chronologieaudit, 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Festlegung, Resultate und Reproduktion](reports/2027-01-01-rw-10-sortierbahn-relationsextraktion.md)

## Nächster konkreter Schritt

Die Feststellung einer Zeitrelation und die Zuordnung ihrer Richtung getrennt prüfen. Umlaufnotiz und Klärungsvermerk als Entwicklungsfälle verwenden. Neue Familien sollen bei gleichbleibender Richtung die Satzstellung und bei gleichbleibendem Relationswort den Aussagecharakter variieren. Für die beiden Teilprüfungen jeweils die andere Entscheidung handannotiert vorgeben. Kurze Regeln gegen die strukturierte Referenz vergleichen, bei konstantem Abruf, vorgegebenen Ereignissen und gleicher Titelprüfung. Erfolg sind zusätzliche vollständige Festlegungspaare und belegte Endauswahlen bei null unbelegten Bindungen oder Endauswahlen und korrekten Kontrollen.

## Vergleichsgrundlage und offene Fragen

- Im [Versuch zur relativen Chronologie](reports/2027-01-01-rw-10-sortierbahn-relative-chronologie.md) löste die Ordnungsregel mit Handannotation 128/128 Festlegungs- und 64/64 Kontrollpaare. Die Textextraktion erreichte 64/64 Paare mit bekannten Satzmustern, 0/64 mit neuen Formulierungen und 64/64 Kontrollen. Vorgegebene Ereignisse änderten das Ergebnis nicht. Spätvermerk und Geltungsblatt gingen anschließend in die Entwicklung der Relationsextraktoren ein.
- Im [Ereignisfolgeversuch](reports/2027-01-01-rw-10-sortierbahn-ereignisfolge.md) kollidierten die Wortzählvektoren aller 128 Festlegungspaare. Beide Modellarme lösten 0/128 Festlegungspaare. Die Regel für die letzte Handlung löste 64/64 Paare mit garantierter Satzfolge oder Uhrzeit und 0/64 mit anderen Zeitbezügen. Bei Uhrzeiten kollidierten auch die geordneten Wortsequenzen aller 32 Paare, da der bisherige Tokenisierer Ziffern verwirft.
- Im [vorigen Zitatstatuspilot](reports/2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.md) erreichten reine Ziellabels bereits 288/288 indirekte Festlegungspaare. Zusätzliche Statuslabels verbesserten 0/3 Starts. Dort änderte der Widerruf den Wortbestand im Block. Die [zeitliche Geltungsregel](reports/2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.md) löste zuvor 224/288 Festlegungspaare gegenüber 64/288 der Satzregel. Der [Zitatrahmenversuch](reports/2026-12-31-rw-10-sortierbahn-zitatrahmen.md) belegt die Bedeutung der Zuordnung zu einzelnen Zitaten.
- Bei gemeinsamer Lücke in Index und ID-Verzeichnis ließ die Revisionsprüfung 64 unbelegte Auswahlen zu und kostete 128 belegbare. Die vollständige direkte Auflistung mit gezieltem Textnachabruf erreichte 384 belegte und null unbelegte Auswahlen. Die Vollständigkeit realer Ablagen, sinngemäße Belege, unterschiedliche Autoritäten und aktive Revisionen bleiben offen. [Verzeichnisrevision](reports/2026-12-31-rw-10-sortierbahn-verzeichnisrevision.md) · [Klauselindex](reports/2026-12-31-rw-10-sortierbahn-klauselindex.md) · [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Die Lernpiloten zur Probenwahl erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die Kalibrierungsfamilie bleibt separat reserviert. [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) · [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) · [Kalibrierung](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md)
- Der RW‑7-Checkpoint mit rund 11,29 Mio. Modellparametern ist inzwischen lokal vorhanden. Das Laden des Gewichtecontainers auf der CPU wurde geprüft. Für einen separaten eingefrorenen Modellarm stehen Modellaufbau, Tokenizer-Eingabelängen und Ausgabeformat noch aus. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) · [Checkpoint-Nachtrag](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints)

Für den nächsten lokalen Versuch ist keine Entscheidung des Menschen erforderlich.
