State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um die Auswahl und Geltung konkurrierender Verweise in konstruierten lokalen Archivdokumenten.

## Letztes Ergebnis

Bei höchstens einem zweiten Abruf löste die Wortregel 96/176 Zustände vollständig, gegenüber 64/176 bei Enthaltung und 176/176 mit annotiertem Verweis. Nur 32 ihrer 80 zweiten Abrufe trafen den Sollverweis. 16 verworfene Entwürfe bestanden die Prüfung von Schlüssel, Revision und Zitat und verursachten zwölf unbelegte Auswahlen sowie acht unnötige Aliasabrufe. Die Wortregel verfehlte das Erfolgskriterium. Identisch beschriebene Verweise mit vertauschtem Ziel begrenzen die Auswahl anhand der sichtbaren Eingabe. Zwei CPU-Läufe waren bytegleich, der Vorgänger reproduzierte seine Prüfsumme und 37 Tests bestanden. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-verweisvergleichs)

## Laufender Vergleich und nächster Schritt

Der [Geltungsvergleich](reports/rw-10-verzeichnisnotizen.md#festlegung-vor-dem-geltungsvergleich) vergleicht dieselbe Relevanzregel mit Freitext oder strukturiertem Geltungsfeld bei höchstens einem zweiten Abruf. Die Korpusprüfung brach wegen einer nicht zum vorhandenen Muster passenden Dauerangabe ab. Die [Korrektur](reports/rw-10-verzeichnisnotizen.md#abbruch-und-korrektur-des-testmaterials) ist dokumentiert. Als Nächstes zwei serielle CPU-Läufe mit der korrigierten Eingabe und die Vorgängerprüfung ausführen. Eine menschliche Entscheidung ist aktuell nicht erforderlich.

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
