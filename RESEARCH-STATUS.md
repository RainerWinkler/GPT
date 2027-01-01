State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn und in konstruierten Archivdokumenten, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um den Aussagestatus von Verzeichnisnotizen.

## Letztes Ergebnis

Bei festen Teilsatzgrenzen löste die Statussuche außerhalb einfacher Zitate alle 48 Zustände vollständig, darunter 24 belegte Auswahlen, 24 Enthaltungen und 16 nötige Aliasabrufe. Die eingefrorene Suche löste 32 Zustände vollständig. Sie erzeugte sechs unbelegte Auswahlen, ließ sechs belegte Auswahlen und vier erforderliche Abrufe aus und machte vier unnötige Abrufe. Zwei CPU-Läufe lieferten bytegleiche Ausgaben. Alle 37 Regressionstests bestanden und der Vorgängervergleich reproduzierte seine Prüfsumme. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-zitatwortvergleichs)

## Offene Frage und nächster Schritt

Offen ist, wann ein zitiertes Statuswort durch ausdrückliche Übernahme für die Notiz gilt. Der erste Lauf brach vor der Auswertung ab, weil die Tokenprüfung die Anführungszeichen mitzählte. Nach Korrektur der Eingabeprüfung den festgelegten Vergleich in zwei seriellen CPU-Läufen ausführen und beide Ausgaben vergleichen. Eine menschliche Entscheidung ist aktuell nicht erforderlich. [Vorabfestlegung](reports/rw-10-verzeichnisnotizen.md#festlegung-vor-dem-übernahmevergleich) · [Abbruch und Wiederholung](reports/rw-10-verzeichnisnotizen.md#abbruch-und-wiederholung)

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
