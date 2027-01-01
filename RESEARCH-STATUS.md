State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn und in konstruierten Archivdokumenten, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um den Aussagestatus von Verzeichnisnotizen.

## Letztes Ergebnis

Die Trennung mit Zitatgrenzen fand alle 16 annotierten Segmentierungen und löste alle 48 Zustände vollständig, darunter 24 belegte Auswahlen, 24 Enthaltungen und 16 nötige Aliasabrufe. Die eingefrorene Regel löste 32 Zustände vollständig, ließ acht belegte Auswahlen aus und erzeugte vier unbelegte Auswahlen. Die zwei CPU-Läufe lieferten dieselbe Ausgabe, alle 37 Regressionstests bestanden und der Vorgängervergleich reproduzierte seine Prüfsumme. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-zitatgrenzenvergleichs)

## Offene Frage und nächster Schritt

Der Vergleich zur Geltung zitierter Statuswörter ist vorab festgelegt und noch nicht ausgeführt. Er hält die Teilsatzgrenzen fest und vergleicht die eingefrorene Statussuche, eine Suche außerhalb einfacher Zitate und die handannotierte Referenz. Die vier neuen Familien prüfen zwei Statusrollen, Konflikte und beide aktiven Aliasziele. Als Nächstes den festgelegten Auswerter mit zwei Python-Hash-Seeds ausführen und die Registerspuren getrennt von den Entscheidungen auswerten. Eine menschliche Entscheidung ist aktuell nicht erforderlich. [Vorabfestlegung und Reproduktion](reports/rw-10-verzeichnisnotizen.md#statuswörter-innerhalb-einfacher-zitate)

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
