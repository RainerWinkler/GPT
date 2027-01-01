State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

In RW‑10 geht es um die Geltung konkurrierender Glossarverweise vor dem Rollenabruf. Ein kleiner Satzselektor soll in lokalen Treffertexten das maßgebliche Bezugsdatum erkennen und bei fehlendem Bezug offenlassen.

## Letztes Ergebnis

Der Vergleich auf wortgleichen Sätzen mit wechselndem Geltungsbereich von „nicht“ verfehlte das Hauptkriterium. Beide wortbasierten Lernarme gaben identische Scores je Paar aus. Der Teilsatzarm trennte eine von vier Familien bei der festgelegten Schwelle, löste 4 von 16 positiven Datumsprofilen und ließ alle 24 Profile ohne Bezug korrekt offen. Die Satzregel verwarf alle verneinten Bezugsdaten und akzeptierte vier Nebendaten mit Geltungswörtern. Beide Läufe waren bytegleich, die historische Ausgabe des Vorgängers stimmte überein und alle 37 Tests bestanden. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-negationsvergleichs)

## Laufender Vergleich und nächster Schritt

Der Datumsrollenvergleich hält das Geltungswort innerhalb jeder Familie gleich und vergleicht Regel und Lernmodell jeweils mit und ohne Negationssperre. Der erste Start stoppte bei „maßgeblich“ in der Korpusprüfung vor dem Training. Die neue Wortliste wird wie der Text normalisiert. Als Nächstes die zwei seriellen CPU-Läufe ausführen und Fehlannahmen sowie Wiedergewinn je Familie auswerten. [Vorabfestlegung und Befehl](reports/rw-10-verzeichnisnotizen.md#festlegung-vor-dem-datumsrollenvergleich) · [Korrektur](reports/rw-10-verzeichnisnotizen.md#abbruch-bei-der-korpusprüfung)

Eine menschliche Entscheidung ist aktuell nicht erforderlich.

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
