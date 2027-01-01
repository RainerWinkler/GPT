State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn und in konstruierten Archivdokumenten, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um den Aussagestatus von Verzeichnisnotizen.

## Letztes Ergebnis

Im Segmentierungsvergleich löste die Trennung nach Satzzeichen mit anschließendem Zeilenbezug alle 144 Zustände vollständig, einschließlich 60 belegter Auswahlen, 84 Enthaltungen und 40 nötiger Aliasabrufe. Sie fand alle 64 annotierten Segmentierungen. Die reine Kommatrennung löste 92 Zustände vollständig und erzeugte drei unbelegte Auswahlen. Die zwei CPU-Läufe lieferten dieselbe Ausgabe, alle 37 Regressionstests bestanden und der Vorgängervergleich reproduzierte seine Prüfsumme. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-segmentierungsvergleichs)

## Offene Frage und nächster Schritt

Prüfen, ob ein in einer Bemerkung zitierter Zeilenbezug fälschlich eine Teilsatzgrenze auslöst. Neue Kontraste mit echten und zitierten Zeilenbezügen bei gleicher Zeichensetzung vorab festlegen. Die eingefrorene Segmentierung, eine Variante mit Zitatgrenzen und handannotierte Grenzen vergleichen. Statuswörter und aktives Aliasziel als Kontrollen beibehalten. Eine menschliche Entscheidung ist aktuell nicht erforderlich. [Versuchsgrenzen und nächste Frage](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-segmentierungsvergleichs)

## Fortgeschriebene Forschungsberichte

- Die Lernpiloten verfehlten die Kriterien für gezielte Probenwahl. Die Kalibrierungsfamilie bleibt für einen getrennten Transfer reserviert. [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- Eingebettete Handbuchvermerke bleiben eine Grenze der Signalregeln. [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- Die unabhängige Auflistung war bei einer gemeinsamen Lücke von Index und Verzeichnis entscheidend. [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- Vorgegebene Satzgliedgrenzen und Relativsatzregeln halfen bei der Bestimmung geltender Zeitangaben. [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- Der aktuelle Versuchspfad prüft den Aussagestatus freier Verzeichnisnotizen. [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
