State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Die Parser-Regel löst die bisherigen vollständigen Aufgaben in kontrollierten Eingabeformaten. Die früheren Lernpiloten verfehlten die Kriterien für gezielte Probenwahl. Der jüngste Versuch trennt bei bereits abgerufenen Zitaten die Extraktion relativer Zeitangaben von der Anwendung einer Ordnungsregel.

## Letztes Ergebnis

Die Ordnungsregel löste mit Handannotation 128/128 Festlegungs- und 64/64 Kontrollpaare. Die Textextraktion erreichte 64/64 Paare mit bekannten Satzmustern, 0/64 mit neuen Formulierungen und 64/64 Kontrollen. Sie erkannte 12/12 Ereignislisten und 8/12 Relationsmengen. Vorgegebene Ereignisse änderten das Ergebnis nicht. 256 belegte und null unbelegte Endauswahlen, 256 belegbare Auswahlen blieben offen. Hauptlauf 1,57 s bei 233.432 KiB Spitzen-RSS. Zweiter Hash-Seed mit identischer Standardausgabe. Geltungsaudit, 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Versuchsbericht und Reproduktion](reports/2027-01-01-rw-10-sortierbahn-relative-chronologie.md)

## Nächster konkreter Schritt

Versuch zur Extraktion relativer Zeitbezüge vorbereitet. Die [Festlegung mit Reproduktionsbefehl](reports/2027-01-01-rw-10-sortierbahn-relationsextraktion.md) definiert den Vergleich von vier Satzmustern, einer Signalwortregel und einem Nachbarschaftsverfahren mit vorgegebenen Ereignissen. [Korpus](reports/2027-01-01-rw-10-sortierbahn-relationsextraktion.json) und [Auswerter](rw10_sorter_relation_extraction_audit.py) liegen vor. Acht neue Transferfamilien werden von den vier Entwicklungsfamilien getrennt. Als Nächstes die strukturierte Referenz prüfen und den CPU-Lauf mit 30 Sekunden Zeitgrenze ausführen.

## Vergleichsgrundlage und offene Fragen

- Im [Ereignisfolgeversuch](reports/2027-01-01-rw-10-sortierbahn-ereignisfolge.md) kollidierten die Wortzählvektoren aller 128 Festlegungspaare. Beide Modellarme lösten 0/128 Festlegungspaare. Die Regel für die letzte Handlung löste 64/64 Paare mit garantierter Satzfolge oder Uhrzeit und 0/64 mit anderen Zeitbezügen. Bei Uhrzeiten kollidierten auch die geordneten Wortsequenzen aller 32 Paare, da der bisherige Tokenisierer Ziffern verwirft.
- Im [vorigen Zitatstatuspilot](reports/2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.md) erreichten reine Ziellabels bereits 288/288 indirekte Festlegungspaare. Zusätzliche Statuslabels verbesserten 0/3 Starts. Dort änderte der Widerruf den Wortbestand im Block. Die [zeitliche Geltungsregel](reports/2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.md) löste zuvor 224/288 Festlegungspaare gegenüber 64/288 der Satzregel. Der [Zitatrahmenversuch](reports/2026-12-31-rw-10-sortierbahn-zitatrahmen.md) belegt die Bedeutung der Zuordnung zu einzelnen Zitaten.
- Bei gemeinsamer Lücke in Index und ID-Verzeichnis ließ die Revisionsprüfung 64 unbelegte Auswahlen zu und kostete 128 belegbare. Die vollständige direkte Auflistung mit gezieltem Textnachabruf erreichte 384 belegte und null unbelegte Auswahlen. Die Vollständigkeit realer Ablagen, sinngemäße Belege, unterschiedliche Autoritäten und aktive Revisionen bleiben offen. [Verzeichnisrevision](reports/2026-12-31-rw-10-sortierbahn-verzeichnisrevision.md) · [Klauselindex](reports/2026-12-31-rw-10-sortierbahn-klauselindex.md) · [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Die Lernpiloten zur Probenwahl erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die Kalibrierungsfamilie bleibt separat reserviert. [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) · [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) · [Kalibrierung](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md)
- Der RW‑7-Checkpoint mit rund 11,29 Mio. Modellparametern ist inzwischen lokal vorhanden. Das Laden des Gewichtecontainers auf der CPU wurde geprüft. Für einen separaten eingefrorenen Modellarm stehen Modellaufbau, Tokenizer-Eingabelängen und Ausgabeformat noch aus. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) · [Checkpoint-Nachtrag](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints)

Für den nächsten lokalen Versuch ist keine Entscheidung des Menschen erforderlich.
