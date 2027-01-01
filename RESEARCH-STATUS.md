State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

In RW‑10 geht es um die Geltung konkurrierender Glossarverweise vor dem Rollenabruf. Ein kleiner Satzselektor soll in lokalen Treffertexten das maßgebliche Bezugsdatum erkennen und bei fehlendem Bezug offenlassen.

## Letztes Ergebnis

Der lineare Selektor verfehlte das Hauptkriterium. Ein negativer Satz mit ausdrücklich ausgeschlossener Geltung erhielt einen höheren Score als alle vier positiven Kalibrierungssätze. Auf vier neuen Testfamilien traf der Selektor 8 von 16 positiven Datumsprofilen, gewann 384 belegte Auswahlen gegenüber der Feldwortregel und enthielt sich bei allen zwölf Treffern ohne Bezugsdatum korrekt. Die Ausschlussregel traf ebenfalls 8 von 16 positiven Datumsprofilen, erzeugte ohne Bezug aber 768 unbelegte Endauswahlen. Die zwei Läufe waren bytegleich, der Vorgänger reproduzierte seine historische Ausgabe und alle 37 Tests bestanden. [Befund, Grenzen und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-selektorvergleichs)

## Nächster Schritt

Neue Satzpaare mit gleichem Datumswert und gleichem Wortbestand, aber verschiedenem Geltungsbereich der Verneinung festlegen. Am eingefrorenen Selektor prüfen, ob er beide Lesarten gleich bewertet. Wortreihenfolge im Lernarm und eine kleine Satzregel vergleichen. Trainings-, Kalibrierungs- und Testfamilien vorab trennen. Eine menschliche Entscheidung ist aktuell nicht erforderlich.

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
