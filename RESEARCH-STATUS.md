State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn und in konstruierten Archivdokumenten, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um den Aussagestatus von Verzeichnisnotizen.

## Letztes Ergebnis

Auf vier konstruierten Dokumentfamilien löste die Regel mit vorgegebenen Teilsatzgrenzen alle 48 Zustände wie die Referenz, einschließlich 24 belegter Endauswahlen, 24 Enthaltungen und 16 notwendiger Aliasabrufe. Dieselben Statuswörter im gesamten Rahmen lösten 24 Zustände vollständig und führten zu sechs unbelegten Auswahlen. Die eingefrorene Wortregel und der Lernarm lösten 30 bzw. 32 Zustände vollständig und gaben acht bzw. drei unbelegte Auswahlen frei. Beide CPU-Läufe lieferten dieselbe Ausgabe, alle 37 Regressionstests bestanden und der Vorgängervergleich reproduzierte seine Prüfsumme. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-teilsatzvergleichs)

## Offene Frage und nächster Schritt

Der Segmentierungsvergleich ist vorab festgelegt. Vier neue Archivfamilien kreuzen interne Kommas mit Komma, Semikolon oder Gedankenstrich als Haupttrenner. Die Status- und Aliasregeln sind eingefroren. Als Nächstes den dokumentierten Vergleich zweimal seriell ausführen und die Segmentierungs- und Entscheidungsfehler auswerten. Eine menschliche Entscheidung ist aktuell nicht erforderlich. [Versuchsplan und Reproduktion](reports/rw-10-verzeichnisnotizen.md#automatische-segmentierung-der-zuschreibungsrahmen)

## Fortgeschriebene Forschungsberichte

- Die Lernpiloten verfehlten die Kriterien für gezielte Probenwahl. Die Kalibrierungsfamilie bleibt für einen getrennten Transfer reserviert. [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- Eingebettete Handbuchvermerke bleiben eine Grenze der Signalregeln. [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- Die unabhängige Auflistung war bei einer gemeinsamen Lücke von Index und Verzeichnis entscheidend. [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- Vorgegebene Satzgliedgrenzen und Relativsatzregeln halfen bei der Bestimmung geltender Zeitangaben. [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- Der aktuelle Versuchspfad prüft den Aussagestatus freier Verzeichnisnotizen. [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
