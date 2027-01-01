State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

In RW‑10 geht es um die Geltung konkurrierender Glossarverweise vor dem Rollenabruf. Ein kleiner Satzselektor soll in lokalen Treffertexten das maßgebliche Bezugsdatum erkennen und bei fehlendem Bezug offenlassen.

## Letztes Ergebnis

Das getrennte Rollenmodell mit Negationssperre erfüllte das Hauptkriterium. Es löste 8 von 16 Bezugsprofilen, ließ alle 48 Profile ohne Bezug offen und gewann gegenüber dem gemeinsamen Teilsatzmodell 192 belegte Endauswahlen. Die Rollenregel mit Sperre löste ebenfalls acht Bezugsprofile und ließ vier bejahte Nebendaten durch. Beide CPU-Läufe waren bytegleich und alle 37 Tests bestanden. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-datumsrollenvergleichs)

## Offener Einzelversuch

Offen ist die Bindung der Datumsrolle an einen von zwei konkurrierenden Werten im selben Treffertext. Für einen Anschlussversuch Rollenfit und Schwelle einfrieren und pro datiertem Teilsatz einen Kandidaten prüfen. Dabei beide Datumswerte und die Reihenfolge der Teilsätze tauschen sowie je zwei Nebendaten und zwei widersprüchliche Bezugsdaten als Kontrollen aufnehmen. [Anschlussversuch](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-datumsrollenvergleichs)

Eine menschliche Entscheidung ist aktuell nicht erforderlich.

## Bewertung der Forschungsrichtung

Der Vergleich strukturierter Probenwahl mit dem Lernpiloten belegt den Nutzen adaptiver Beobachtung. Ob ein kleines Modell sie auf neue Aufgaben überträgt, bleibt offen. Der Datumsvergleich prüft inzwischen vor allem einen Baustein der Textextraktion. Empfehlung aus der Zwischenbilanz ist, RW‑10 zu konsolidieren und vor RW‑11 gezielt Vergleichsansätze für adaptive Werkzeugwahl und beleggebundene Entscheidungen auszuwerten. Der Zweidatumsvergleich bleibt eine Option, falls der Selektor weiterverwendet werden soll. [Probenwahl](reports/rw-10-probenwahl.md) · [Bisherige Literatursichtung](research_plans/2026-12-30-rw-10-lokale-kognition.md) · [ReAct](https://arxiv.org/abs/2210.03629) · [Toolformer](https://arxiv.org/html/2302.04761) · [ContractNLI](https://aclanthology.org/2021.findings-emnlp.164/) · [ConflictBank](https://proceedings.neurips.cc/paper_files/paper/2024/hash/baf4b960d118f838ad0b2c08247a9ebe-Abstract-Datasets_and_Benchmarks_Track.html)

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
