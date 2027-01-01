State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um Auswahl und Geltung konkurrierender Archivverweise.

## Letztes Ergebnis

Die Registraturvariante mit verschobener Zeitangabe verdrängt bei neuem Wortschatz je nach Näheposition `die` oder `OBJEKT` aus dem Vierwortfenster. Die lokale Wortmenge fällt von acht auf vier richtige Paare und lässt 32 Belegbindungen offen. Sie löst noch die Erfassung mit `für die`. Der geordnete Kontext bleibt bei vier Paaren. Mit vertrautem Wortschatz lösen beide Modelle acht, die Handannotation löst in jeder Gruppe acht. Bei den Modellen bleiben Fehlklärungen und unnötige Aliasabrufe aus. Zwei vollständige CPU-Läufe waren bytegleich, der Vorgängervergleich wurde reproduziert und alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-zeitangabenvergleichs)

## Offene Frage und nächster Schritt

Offen ist, wie ein Modell die Rolle erfasst, wenn sie erst nach dem Objekt erkennbar ist. Als Nächstes einen gepaarten Prädikatwechsel rechts vom Objekt bei identischen linken Vierwortfenstern festlegen. Die unveränderten Lernarme gegen eine enge Prädikatregel und die Handannotation prüfen. Eine menschliche Entscheidung ist aktuell nicht erforderlich.

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
