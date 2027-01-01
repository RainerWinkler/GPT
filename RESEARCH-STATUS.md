State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn und in konstruierten Archivdokumenten, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um den Aussagestatus von Verzeichnisnotizen.

## Letztes Ergebnis

Bei festen Teilsatzgrenzen lösten gelernte Wortpaare 4/4 zurückgehaltene Kontrastpaare vollständig, Wortzählung und feste Übernahmeregel 0/4. Der Wortpaararm verfehlte das Gesamtkriterium durch sechs unbelegte Auswahlen und vier unnötige Aliasabrufe bei offener Freigabe. Vollständig richtig waren 56/64 Zustände mit Wortpaaren, 48/64 bei den drei anderen Textarmen und 64/64 in der strukturierten Referenz. Zwei CPU-Läufe lieferten bytegleiche Ausgaben, alle 37 Regressionstests bestanden und der Vorgänger reproduzierte seine Prüfsumme. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-transfervergleichs)

## Offene Frage und nächster Schritt

Zwei richtige Übernahmen und beide falsch übernommenen Freigaben hatten dieselbe Bewertung. Offen ist, ob eigene Trainingsbeispiele für ausstehende Freigaben helfen. Als Nächstes aktive und aufgeschobene Freigaben mit identischem Übernahmewortlaut paaren und neue Freigabekonstruktionen familienweise zurückhalten. Den eingefrorenen Wortpaararm, eine vorab festgelegte Freigaberegel und einen Lernarm mit eigener Freigabeklasse vergleichen. Beide Aliasziele und verneinte Übernahmen als Kontrollen behalten. Eine menschliche Entscheidung ist aktuell nicht erforderlich. [Grenzen und Folgefrage](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-transfervergleichs)

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
