State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

In RW‑10 geht es um die Geltung konkurrierender Glossarverweise vor dem Rollenabruf. Ein kleiner Satzselektor soll in lokalen Treffertexten das maßgebliche Bezugsdatum erkennen und bei fehlendem Bezug offenlassen.

## Letztes Ergebnis

Das getrennte Rollenmodell mit Negationssperre erfüllte das Hauptkriterium. Es löste 8 von 16 Bezugsprofilen, ließ alle 48 Profile ohne Bezug offen und gewann gegenüber dem gemeinsamen Teilsatzmodell 192 belegte Endauswahlen. Die Rollenregel mit Sperre löste ebenfalls acht Bezugsprofile und ließ vier bejahte Nebendaten durch. Beide CPU-Läufe waren bytegleich und alle 37 Tests bestanden. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-datumsrollenvergleichs)

## Vorbereiteter Einzelversuch

Der Zweidatumsvergleich ist vor der Ausführung festgelegt. Er kombiniert die bisherigen Testformulierungen neu, vertauscht Datumswerte und Teilsatzreihenfolge und prüft je 16 Treffer mit Bezug und Nebendatum, zwei Nebendaten, zwei widersprüchlichen Bezügen sowie einem bejahten und einem verneinten Bezug. Die lokale Regel und der eingefrorene Rollenfit teilen sich Kandidatenbildung und Konfliktprüfung. Als Nächstes zwei serielle CPU-Läufe vergleichen, Tests ausführen und Kandidatenfehler sowie Folgen im Bericht ergänzen. [Festlegung und Reproduktion](reports/rw-10-verzeichnisnotizen.md#festlegung-vor-dem-zweidatumsvergleich)

Eine menschliche Entscheidung ist aktuell nicht erforderlich.

## Bewertung der Forschungsrichtung

Der Vergleich strukturierter Probenwahl mit dem Lernpiloten belegt den Nutzen adaptiver Beobachtung. Ob ein kleines Modell sie auf neue Aufgaben überträgt, bleibt offen. Der Zweidatumsvergleich prüft einen Baustein der Textextraktion. Empfehlung aus der Zwischenbilanz ist, RW‑10 danach zu konsolidieren und vor RW‑11 gezielt Vergleichsansätze für adaptive Werkzeugwahl und beleggebundene Entscheidungen auszuwerten. [Probenwahl](reports/rw-10-probenwahl.md) · [Bisherige Literatursichtung](research_plans/2026-12-30-rw-10-lokale-kognition.md)

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
