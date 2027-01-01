State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um die Geltung konkurrierender Archivverweise.

## Letztes Ergebnis

Bei identischen linken Vierwortfenstern lösten beide eingefrorenen Lernarme 0/8 Prädikattauschpaare. Die lokale Wortmenge band auf beiden Seiten jedes Paars dieselbe Zeile. Der geordnete Kontext tat das in vier Paaren und enthielt sich in den übrigen vier. Die auf zwei Prädikatpaare zugeschnittene Regel und die Handannotation lösten 8/8 Paare und alle 64 Testzustände ohne Fehlklärung oder unnötigen Aliasabruf. Beide CPU-Läufe waren bytegleich, der Vorgänger wurde reproduziert und 37 Tests bestanden. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-prädikattauschs)

## Offene Frage und nächster Schritt

Offen ist, ob der rechte Kontext auch bei neuen Prädikaten hilft. Der [Fenstervergleich](reports/rw-10-verzeichnisnotizen.md#festlegung-vor-dem-fenstervergleich) ist vorab festgelegt und implementiert. Jeder Lernsplit enthält 16 Beispiele aus vier Entwicklungsrahmen und genau einem Prädikatpaar. Dieselben 16 Testpaare kommen einmal mit vertrauten und einmal mit ungesehenen Prädikaten zur Auswertung. Als Nächstes die beiden seriellen Läufe und die vorgesehenen Kontrollprüfungen ausführen, anschließend die Ergebnisse im verlinkten Bericht eintragen. Eine menschliche Entscheidung ist aktuell nicht erforderlich.

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
