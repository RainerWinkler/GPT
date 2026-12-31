# RW‑10 · Gemeinsame Lücken in Suchindex und ID-Verzeichnis

## Festlegung vor dem Versuch

**Hypothese.** Der Revisionsabgleich erkennt ein veraltetes Verzeichnis, das dieselben Beleg-IDs auslässt wie der Suchindex. Bei einer Lücke mit aktueller Revisionsangabe soll er weiterhin unbelegte Auswahlen zulassen. Eine vollständige direkte ID-Auflistung aus der aktiven Dokumentablage und ein gezielter Textabruf sollen zwischen fehlender Zustimmung und fehlendem Gegenbeleg unterscheiden können. Ohne Zugriff auf diese Ablage können dieselben sichtbaren Angaben zu verschiedenen Sollbezügen gehören.

**Daten und Soll.** Vier Inhalte aus den zwei [synthetischen Dokumentfamilien des Klauselindex-Audits](2026-12-31-rw-10-sortierbahn-klauselindex.json) bilden den Inhalt des aktiven Dokuments und seines Suchindex ab. Die Zustimmung allein und der dort sichtbare Gegenbeleg sind Kontrollen. Bei fehlender Zustimmung und fehlendem Gegenbeleg lässt der Suchindex `p-2` aus. Jeder Inhalt wird mit drei Verzeichniszuständen gekreuzt. Das vollständig aktuelle Verzeichnis enthält alle aktiven Beleg-IDs. Das alte Verzeichnis trägt die vorangegangene Revisionsnummer und führt nur `p-1`. Das gekürzte Verzeichnis führt dieselben IDs mit aktueller Revisionsnummer. Bei Zustimmung allein ist `p-1` bereits vollständig. Pro Zelle gibt es 16 Eingaben aus zwei Familien, zwei behaupteten Zielen, zwei Konkurrenzgeltungen und zwei Quelltrefferreihenfolgen. Jede Eingabe wird in 16 Signalwelten ausgewertet. Das vollständige Dokument und die bestehende manuelle Annotation legen das Soll fest. Die aktive Revision ist vorgegeben.

**Vergleich.** Die strukturierte Referenz erhält den annotierten Sollbezug. Die beiden Verzeichnisarme lesen den aktiven Suchindex, gleichen ihn mit den Verzeichnis-IDs ab und rufen fehlende Texte einzeln ab. Der zweite Arm verlangt zusätzlich Gleichheit von Verzeichnisrevision und aktiver Revision. Die direkte Variante verwendet die IDs aus dem aktiven Dokumentablagezugriff, prüft sie gegen den Index und ruft fehlende Texte mit derselben Methode ab. Sie wird mit verfügbarer und mit nicht erreichbarer Auflistung ausgewertet. Die Erreichbarkeit des Textabrufs bei bekannter ID bleibt in allen Armen gleich. Die Auflistung gibt ausschließlich IDs zurück. Ablage und Index werden aus denselben synthetischen Dokumenten abgeleitet und als getrennte Speicherzugriffe simuliert.

**Erfolgskriterien.** Die Paare in der Tabelle zählen belegte und unbelegte Endauswahlen je 16 Eingaben. Die verfügbare direkte Auflistung soll je Zeile die Referenz erreichen. Bei nicht erreichbarer Auflistung soll der direkte Arm in jeder Zeile `0 / 0` erzielen. Die beiden Verzeichnisarme und beide direkten Ausführungen sollen je 192 gezielte Klarstellungsanfragen und Suchindexabfragen stellen. Für die Arme in Tabellenreihenfolge erwarten wir 32, 32, 96 und 0 Textnachabrufe sowie 0, 0, 192 und 192 direkte ID-Auflistungen. Der Revisionsarm soll alle 64 alten Verzeichnisse erkennen. Umgekehrte Quelltreffer und Suchindexeinträge sollen dieselben Auswahlen und Zugriffszahlen ergeben. Zusätzlich prüfen wir, wie viele belegbare Auswahlen ausbleiben, und zählen Kontrollpaare mit unterschiedlichem Soll bei gleicher beobachtbarer Eingabe.

| Inhalt | Verzeichnis | Referenz und direkte Auflistung | ID-Abgleich | Mit Revisionsprüfung |
| --- | --- | ---: | ---: | ---: |
| Zustimmung allein | Vollständig | 64 / 0 | 64 / 0 | 64 / 0 |
| Zustimmung allein | Alt | 64 / 0 | 64 / 0 | 0 / 0 |
| Zustimmung allein | Gekürzt | 64 / 0 | 64 / 0 | 64 / 0 |
| Gegenbeleg im Index | Vollständig | 0 / 0 | 0 / 0 | 0 / 0 |
| Gegenbeleg im Index | Alt | 0 / 0 | 0 / 0 | 0 / 0 |
| Gegenbeleg im Index | Gekürzt | 0 / 0 | 0 / 0 | 0 / 0 |
| Zustimmung fehlt im Index | Vollständig | 64 / 0 | 64 / 0 | 64 / 0 |
| Zustimmung fehlt im Index | Alt | 64 / 0 | 64 / 0 | 0 / 0 |
| Zustimmung fehlt im Index | Gekürzt | 64 / 0 | 64 / 0 | 64 / 0 |
| Gegenbeleg fehlt im Index | Vollständig | 0 / 0 | 0 / 0 | 0 / 0 |
| Gegenbeleg fehlt im Index | Alt | 0 / 0 | 0 / 64 | 0 / 0 |
| Gegenbeleg fehlt im Index | Gekürzt | 0 / 0 | 0 / 64 | 0 / 64 |

Bei fehlender Auflistung erwarten wir 32 Paare aus Zustimmung allein und Gegenbeleg außerhalb des Index, jeweils beim alten und gekürzten Verzeichnis. Zustimmung und Gegenbeleg außerhalb des Index bilden zudem 48 Paare, bei denen auch die erreichbare direkte Auflistung dieselben IDs liefert. Erst der Text von `p-2` unterscheidet diese Paare.

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread, ohne Training. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Eine fehlerhafte Fall- oder Referenzprüfung beendet den Vergleich. Abweichungen der Regelarme werden untersucht und berichtet. Der Wiederholungslauf und die lokalen Regressionstests verwenden dasselbe Limit.

## Reproduktion

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_inventory_revision_audit.py
```
