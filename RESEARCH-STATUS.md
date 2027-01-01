State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Die Parser-Regel löst vollständige Aufgaben in kontrollierten Eingabeformaten. Die früheren Lernpiloten verfehlten die Kriterien für gezielte Probenwahl. Aktuell geht es um die Quellenbindung von Einschüben in relativen Zeitangaben.

## Letztes Ergebnis

Im [Quellengrenzenversuch](reports/2027-01-01-rw-10-sortierbahn-quellenphrase.md) gewann die Regel mit handannotierter Grenze 512 belegte Endauswahlen gegenüber der engen Längenregel. Sie löste 8/10 Minimalpaare und 576/576 Enthaltungspaare bei null unbelegten Bindungen und Endauswahlen. Die Merkmalsregel verwarf zwei interne bekannte `bei`-Wortfolgen und las zwei äußere `bei`-Bedingungen als Festlegungen. Das ergab 64 unbelegte Bindungen und 256 unbelegte Endauswahlen. Zwei neutrale Zusätze außerhalb der Quellenphrase kosteten die Quellengrenzenregel 256 belegbare Endauswahlen. Mit vollständiger Markierung waren alle 10 Minimalpaare und 320 Festlegungspaare lösbar. Zwei synthetische Szenarien mit festem Abruf und vorgegebener Zeitrichtung, 1,99 s bei 235.120 KiB Spitzen-RSS im Hauptlauf. Beide Hash-Seeds ergaben identische Ausgaben. Vorgängeraudit und 37 Regressionstests bestanden.

## Nächster konkreter Schritt

Der [Quellenverzeichnisversuch](reports/2027-01-01-rw-10-sortierbahn-quellenverzeichnis.md) ist festgelegt und der [Auswerter](rw10_sorter_source_directory_audit.py) implementiert. Die vier neuen Wortlaut-Gegenpaare und ihre Belegvarianten liegen vor. Führe die beiden begrenzten CPU-Läufe aus und prüfe dabei wortgleiche Sortierbahn-Eingaben, Referenz, Zugriffszahlen und unbelegte Entscheidungen. Eine menschliche Entscheidung ist dafür nicht erforderlich.

## Vergleichsgrundlage und offene Fragen

- Bei [gleich langen Quellenangaben](reports/2027-01-01-rw-10-sortierbahn-quelleneinschuebe.md) erkannte die Merkmalsregel 4/4 bekannte und 0/4 anders formulierte Bedingungen. Vollständige Markierung löste alle acht Minimalpaare. Der [frühere Einschubversuch](reports/2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.md) dokumentiert die Entwicklung der engen Längenregel und verlinkt frühere Versuche zur Satzstruktur.
- In der [Chronologiereihe](reports/2027-01-01-rw-10-sortierbahn-relative-chronologie.md) half die Handannotation dort, wo die Textextraktion an neuen Formen scheiterte. Die [Positionsregel](reports/2027-01-01-rw-10-sortierbahn-aussage-und-richtung.md) traf 24/24 lesbare Zeitrichtungen. Der [Ereignisfolgeversuch](reports/2027-01-01-rw-10-sortierbahn-ereignisfolge.md) dokumentiert Kollisionen bei Wortzählvektoren und beim Wegfall von Ziffern. Im [Zitatstatuspilot](reports/2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.md) erreichten reine Ziellabels 288/288 Festlegungspaare und ließen damit keinen Spielraum für die zusätzlichen Statuslabels.
- Bei gemeinsamer Lücke in Index und ID-Verzeichnis ließ die Revisionsprüfung 64 unbelegte Auswahlen zu und kostete 128 belegbare. Die vollständige direkte Auflistung mit gezieltem Textnachabruf erreichte 384 belegte und null unbelegte Auswahlen. Die Vollständigkeit realer Ablagen, sinngemäße Belege, unterschiedliche Autoritäten und aktive Revisionen bleiben offen. [Verzeichnisrevision](reports/2026-12-31-rw-10-sortierbahn-verzeichnisrevision.md) · [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Die Lernpiloten zur Probenwahl erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die Kalibrierungsfamilie bleibt separat reserviert. [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) · [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) · [Kalibrierung](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md)
- Der lokale RW‑7-Checkpoint enthält rund 11,29 Mio. Modellparameter. Das Laden des Gewichtecontainers auf der CPU wurde geprüft. Für einen separaten eingefrorenen Modellarm stehen Modellaufbau, Tokenizer-Eingabelängen und Ausgabeformat aus. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) · [Checkpoint-Nachtrag](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints)
