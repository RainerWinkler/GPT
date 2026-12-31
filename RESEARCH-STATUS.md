State: ready

# Forschungsstand und Übergabe

Stand 31. Dezember 2026 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Die Parser-Regel löst die bisherigen vollständigen Aufgaben in kontrollierten Eingabeformaten. Die früheren Lernpiloten verfehlten die Kriterien für gezielte Probenwahl. Der jüngste Versuch isoliert die Auswertung einer bereits abgerufenen Belegpassage.

## Letzter abgeschlossener Versuch

Ein Klassifikator mit 3.750 Parametern erhielt normalisierte Wortzählungen für zwei Zitatblöcke. Beide Lernarme lösten bei je drei gepaarten Starts 288/288 indirekte und 96/96 explizite Festlegungspaare, 384/384 Kontrollpaare und erzielten 1.536 belegte sowie null unbelegte Endauswahlen. Die eingefrorene Geltungsregel erreichte 96/288 indirekte und 96/96 explizite Festlegungspaare sowie 384/384 Kontrollpaare. Zusätzliche Zitatstatuslabels verbesserten 0/3 Starts. Der Ziellabelarm erreichte bereits die Referenz. Die vier Transferfamilien teilen Wörter und einzelne Formulierungsbausteine mit den Trainingsfamilien. Innerhalb eines Blocks blieben zeitliche Statuswechsel über unterschiedliche Wortbestände unterscheidbar. Hauptlauf 3,95 s bei 327.268 KiB Spitzen-RSS, Wiederholung mit zweitem Hash-Seed bytegleich. Geltungsaudit, 23 Sortierbahn- und 14 Wordform-Tests bestanden. [Versuchsbericht und Reproduktion](reports/2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.md)

## Nächster konkreter Schritt

Lege wenige Gegenpaare fest, bei denen Übernahme und Widerruf in derselben Zitatumgebung dieselben Wörter haben, ihre zeitliche Reihenfolge aber die Geltung ändert. Prüfe explizite Zeitfolge und bloße Satzreihenfolge getrennt und ergänze Kontrollen mit ungeklärter Chronologie. Sichere die handannotierten Sollstatus vor der Auswertung. Vergleiche die strukturierte Referenz, die eingefrorene Geltungsregel, den aktuellen Wortzählklassifikator und eine einfache Regel für die letzte wirksame Handlung. Halte Abruf und Titelprüfung konstant. Erst eine verbleibende Lücke bei unabhängig formulierten Zeitbezügen begründet einen Lernvergleich mit reihenfolgesensitiver Eingabe. [Versuchsansatz](reports/2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.md#nächster-versuch)

## Vergleichsgrundlage und offene Fragen

- Die [zeitliche Geltungsregel](reports/2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.md) löste zuvor 224/288 Festlegungspaare gegenüber 64/288 der Satzregel. Sie ließ 256 titelgeprüft belegbare Auswahlen bei zwei indirekten Formen aus. Der [Zitatrahmenversuch](reports/2026-12-31-rw-10-sortierbahn-zitatrahmen.md) belegt die Bedeutung der Zuordnung zu einzelnen Zitaten.
- Bei gemeinsamer Lücke in Index und ID-Verzeichnis ließ die Revisionsprüfung 64 unbelegte Auswahlen zu und kostete 128 belegbare. Die vollständige direkte Auflistung mit gezieltem Textnachabruf erreichte 384 belegte und null unbelegte Auswahlen. Die Vollständigkeit realer Ablagen, sinngemäße Belege, unterschiedliche Autoritäten und aktive Revisionen bleiben offen. [Verzeichnisrevision](reports/2026-12-31-rw-10-sortierbahn-verzeichnisrevision.md) · [Klauselindex](reports/2026-12-31-rw-10-sortierbahn-klauselindex.md) · [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Die Lernpiloten zur Probenwahl erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die Kalibrierungsfamilie bleibt separat reserviert. [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) · [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) · [Kalibrierung](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md)
- Der RW‑7-Checkpoint mit rund 11,29 Mio. Modellparametern ist inzwischen lokal vorhanden. Das Laden des Gewichtecontainers auf der CPU wurde geprüft. Für einen separaten eingefrorenen Modellarm stehen Modellaufbau, Tokenizer-Eingabelängen und Ausgabeformat noch aus. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) · [Checkpoint-Nachtrag](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints)

Für den nächsten lokalen Versuch ist keine Entscheidung des Menschen erforderlich.
