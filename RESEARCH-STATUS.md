State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um den Geltungsstatus von Zitatübernahmen in konstruierten lokalen Archivdokumenten.

## Letztes Ergebnis

Rechter Satzkontext löste 4/4 neue transitive Koordinationspaare und alle kurzen Partizipialfragmente. Die Regel verfehlte das Erfolgskriterium. Fragmente mit artikeleröffneter Zeitangabe erzeugten zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe. Objektlose Folgesätze kosteten zwölf belegte Auswahlen und acht notwendige Aliasabrufe. Alle drei automatischen Arme lösten je 144/176 vollständige Zustände, beide Referenzen je 176/176. Zwei serielle CPU-Läufe waren bytegleich, der Vorgängervergleich reproduzierte seine Prüfsumme und 37 Tests bestanden. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-kontextvergleichs)

## Offene Frage und nächster Schritt

Der [Vollfassungsversuch](reports/rw-10-verzeichnisnotizen.md#festlegung-vor-dem-vollfassungsversuch) ist vorab festgelegt und der [Auswerter](rw10_sorter_attribution_full_note.py) implementiert. Der erste Lauf brach wegen eines fehlerhaften Sollwerts für geltende Wiedergaben ab. Die [Korrektur anhand der bestehenden Zitatreferenz](reports/rw-10-verzeichnisnotizen.md#abbruch-und-korrektur-des-sollwerts) ist dokumentiert. Nächster Schritt sind die zwei seriellen CPU-Läufe und die Regressionstests. Genitivattribute bleiben eine dokumentierte Grenze der Subjekterkennung. Eine menschliche Entscheidung ist aktuell nicht erforderlich.

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
