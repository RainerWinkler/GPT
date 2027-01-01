State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn und in konstruierten Archivdokumenten, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um den Aussagestatus von Verzeichnisnotizen.

## Letztes Ergebnis

Bei festen Teilsatzgrenzen löste die feste Übernahmeregel 56/64 Zustände vollständig, die Suche außerhalb von Zitaten 48/64 und die strukturierte Referenz 64/64. Die Regel gewann im festgelegten Satzmuster sechs belegte Auswahlen und vier erforderliche Aliasabrufe. Beide Textarme lösten die 48 Kontrollen vollständig und erreichten bei den acht anders formulierten Übernahmen 0/8 vollständige Zustände. Zwei CPU-Läufe lieferten bytegleiche Ausgaben. Alle 37 Regressionstests bestanden und der Vorgängervergleich reproduzierte seine Prüfsumme. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-übernahmevergleichs)

## Offene Frage und nächster Schritt

Der Transfervergleich ist vorab festgelegt. Acht wortgleiche Trainingsrahmen und vier getrennte Testfamilien prüfen, ob lokale Wortfolgen die Geltung eines Zitats anzeigen. Vier Arme und die handannotierte Referenz werden über 64 Zustände verglichen. Als Nächstes die zwei seriellen CPU-Läufe ausführen, beide Aliasziele getrennt auswerten und die Übergabe aktualisieren. Eine menschliche Entscheidung ist aktuell nicht erforderlich. [Korpus, Kriterien und Reproduktion](reports/rw-10-verzeichnisnotizen.md#festlegung-vor-dem-transfervergleich)

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
