State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn und in konstruierten Archivdokumenten, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um den Aussagestatus von Verzeichnisnotizen.

## Letztes Ergebnis

Der aus zwölf Rahmen gelernte Klassifikator erreichte 6 von 8 belegbaren Auswahlen gegenüber 4 mit der eingefrorenen Textregel. Beide trafen alle 8 Sollenthaltungen. Die zwei gewonnenen Auswahlen betrafen neue Rahmen mit vertrauten Wörtern. Zwei neue Umschreibungen blieben offen. Der pauschale Doppelpunkt-Arm traf vier unbelegte Auswahlen. Der Hybrid erkannte alle vier direkten Verneinungen und fragte dort das Register ab. Drei ausdrücklich geltend gerahmte Verneinungen blieben offen. Die strukturierte Referenz löste alle 16 Zustände und hatte sieben Registertreffer gegenüber vier beim Hybrid. Zwei Läufe ergaben bytegleiche Ausgaben. Alle 37 Regressionstests bestanden und das Vorgängeraudit reproduzierte seine Prüfsumme. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-lernpiloten)

## Offene Frage und nächster Schritt

Der Vergleich des eingefrorenen Klassifikators mit einer Wortregel aus denselben Entwicklungsrahmen ist vorab dokumentiert. Sechs neue Dokumentfamilien prüfen Signalwortüberschneidungen und Wiedergaben ohne Signalwörter. Zwei gegenläufige Registerstände prüfen, wann sich das Erkennen geltender Verneinungen auf die Auswahl auswirkt. Nächster Schritt ist der eingefrorene Vergleich in zwei seriellen CPU-Läufen samt Referenzprüfung. Eine menschliche Entscheidung ist aktuell nicht erforderlich. [Vorabfestlegung und Reproduktion](reports/rw-10-verzeichnisnotizen.md#wortregel-und-lernarm-bei-wechselndem-aliasziel)

## Fortgeschriebene Forschungsberichte

- Die Lernpiloten verfehlten die Kriterien für gezielte Probenwahl. Die Kalibrierungsfamilie bleibt für einen getrennten Transfer reserviert. [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- Eingebettete Handbuchvermerke bleiben eine Grenze der Signalregeln. [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- Die unabhängige Auflistung war bei einer gemeinsamen Lücke von Index und Verzeichnis entscheidend. [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- Vorgegebene Satzgliedgrenzen und Relativsatzregeln halfen bei der Bestimmung geltender Zeitangaben. [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- Der aktuelle Versuchspfad prüft den Aussagestatus freier Verzeichnisnotizen. [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
