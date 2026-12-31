State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Die Parser-Regel löst die bisherigen vollständigen Aufgaben in kontrollierten Eingabeformaten. Die früheren Lernpiloten verfehlten die Kriterien für gezielte Probenwahl. Der jüngste Versuch prüft die zeitliche Geltung bereits abgerufener Zitate bei entgegengesetzter Ereignisfolge.

## Letzter abgeschlossener Versuch

Bei sechs synthetischen Familien löste die Referenz 128/128 Festlegungs- und 64/64 Kontrollpaare. Alle Festlegungspaare erzeugten identische Wortzählvektoren pro Block. Beide Varianten des Klassifikators mit 3.750 Parametern enthielten sich bei je drei Starts durchgehend und erzielten wie die eingefrorene Geltungsregel 0/128 Festlegungspaare und 64/64 Kontrollpaare. Die einfache Regel für die letzte Handlung erreichte 64/64 Paare mit garantierter Satzfolge oder ausdrücklicher Uhrzeit, 0/64 bei zwei anderen Zeitbezügen und 64/64 Kontrollen. Sie traf 256 belegte und null unbelegte Endauswahlen. Im Uhrzeitprofil kollidieren auch alle 32 geordneten Wortsequenzen paarweise, da der bisherige Tokenisierer Ziffern verwirft. Hauptlauf 3,31 s bei 325.200 KiB Spitzen-RSS. Wiederholung bei zweitem Hash-Seed mit identischer Standardausgabe. Geltungsaudit, 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Versuchsbericht und Reproduktion](reports/2027-01-01-rw-10-sortierbahn-ereignisfolge.md)

## Laufender Versuch und nächster konkreter Schritt

Der [Versuch zur relativen Chronologie](reports/2027-01-01-rw-10-sortierbahn-relative-chronologie.md) ist vorbereitet. Korpus, Auswerter, Ressourcenlimit und Erfolgskriterien für zwei Entwicklungs- und sechs Transferfamilien sind festgeschrieben. Als Nächstes Hauptlauf und Wiederholung mit zweitem Hash-Seed durchführen. Titelprüfung und Abruf stammen aus dem Ereignisfolgeversuch. Eine verbleibende Referenzlücke bei der Textextraktion begründet einen gezielten Lernvergleich mit einer Eingabe, die Reihenfolge und Ziffern erhält.

## Vergleichsgrundlage und offene Fragen

- Im [vorigen Zitatstatuspilot](reports/2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.md) erreichten reine Ziellabels bereits 288/288 indirekte Festlegungspaare. Zusätzliche Statuslabels verbesserten 0/3 Starts. Dort änderte der Widerruf den Wortbestand im Block. Die [zeitliche Geltungsregel](reports/2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.md) löste zuvor 224/288 Festlegungspaare gegenüber 64/288 der Satzregel. Der [Zitatrahmenversuch](reports/2026-12-31-rw-10-sortierbahn-zitatrahmen.md) belegt die Bedeutung der Zuordnung zu einzelnen Zitaten.
- Bei gemeinsamer Lücke in Index und ID-Verzeichnis ließ die Revisionsprüfung 64 unbelegte Auswahlen zu und kostete 128 belegbare. Die vollständige direkte Auflistung mit gezieltem Textnachabruf erreichte 384 belegte und null unbelegte Auswahlen. Die Vollständigkeit realer Ablagen, sinngemäße Belege, unterschiedliche Autoritäten und aktive Revisionen bleiben offen. [Verzeichnisrevision](reports/2026-12-31-rw-10-sortierbahn-verzeichnisrevision.md) · [Klauselindex](reports/2026-12-31-rw-10-sortierbahn-klauselindex.md) · [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Die Lernpiloten zur Probenwahl erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die Kalibrierungsfamilie bleibt separat reserviert. [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) · [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) · [Kalibrierung](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md)
- Der RW‑7-Checkpoint mit rund 11,29 Mio. Modellparametern ist inzwischen lokal vorhanden. Das Laden des Gewichtecontainers auf der CPU wurde geprüft. Für einen separaten eingefrorenen Modellarm stehen Modellaufbau, Tokenizer-Eingabelängen und Ausgabeformat noch aus. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) · [Checkpoint-Nachtrag](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints)

Für den nächsten lokalen Versuch ist keine Entscheidung des Menschen erforderlich.
