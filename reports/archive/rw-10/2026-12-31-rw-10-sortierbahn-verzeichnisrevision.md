# RW‑10 · Gemeinsame Lücken in Suchindex und ID-Verzeichnis

## Festlegung vor dem Versuch

**Hypothese.** Der Revisionsabgleich erkennt ein veraltetes Verzeichnis, das dieselben Beleg-IDs auslässt wie der Suchindex. Bei einer Lücke mit aktueller Revisionsangabe soll er weiterhin unbelegte Auswahlen zulassen. Eine vollständige direkte ID-Auflistung aus der aktiven Dokumentablage und ein gezielter Textabruf sollen zwischen fehlender Zustimmung und fehlendem Gegenbeleg unterscheiden können. Ohne Zugriff auf diese Ablage können dieselben sichtbaren Angaben zu verschiedenen Sollbezügen gehören.

**Daten und Soll.** Vier Inhalte aus den zwei [synthetischen Dokumentfamilien des Klauselindex-Audits](../../2026-12-31-rw-10-sortierbahn-klauselindex.json) bilden den Inhalt des aktiven Dokuments und seines Suchindex ab. Die Zustimmung allein und der dort sichtbare Gegenbeleg sind Kontrollen. Bei fehlender Zustimmung und fehlendem Gegenbeleg lässt der Suchindex `p-2` aus. Jeder Inhalt wird mit drei Verzeichniszuständen gekreuzt. Das vollständig aktuelle Verzeichnis enthält alle aktiven Beleg-IDs. Das alte Verzeichnis trägt die vorangegangene Revisionsnummer und führt nur `p-1`. Das gekürzte Verzeichnis führt dieselben IDs mit aktueller Revisionsnummer. Bei Zustimmung allein ist `p-1` bereits vollständig. Pro Zelle gibt es 16 Eingaben aus zwei Familien, zwei behaupteten Zielen, zwei Konkurrenzgeltungen und zwei Quelltrefferreihenfolgen. Jede Eingabe wird in 16 Signalwelten ausgewertet. Das vollständige Dokument und die bestehende manuelle Annotation legen das Soll fest. Die aktive Revision ist vorgegeben.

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

Der Kriterien-Checkpoint `ef0cfe8` enthält die Festlegung. Das [Versuchsskript](../../../rw10_sorter_inventory_revision_audit.py) prüft zuerst die Sollannotation des Ausgangsversuchs und dann die beobachtbar gleichen Fallpaare. Für sämtliche Zellen zählt es die tatsächlichen Nachabrufe. Die Prüfung mit umgekehrten Quelltreffern und Suchindexeinträgen erhöht die berichtete Zugriffszahl nicht. Die Fälle verwenden keine Zufallsziehung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_inventory_revision_audit.py
```

## Hauptlauf auf KEKS

Der Lauf prüfte 192 Eingaben, 96 Paare von Quelltrefferreihenfolgen und 3.072 Signalwelten pro Arm in 0,16 s bei 22.144 KiB Spitzen-RSS. Die SHA-256-Prüfsumme der wiederverwendeten Textauszüge lautet `5fd15d6b5aae58073faf03c74a6860f5155117dc315b5ffa0c695819e941c89a`. Alle 60 Zellvergleiche und alle Zugriffszahlen entsprachen der Festlegung. Umgekehrte Quelltreffer und Suchindexeinträge lieferten dieselben Ergebnisse.

| Arm | Richtige Bezüge / 96 | Korrekt offene Bezüge / 96 | Richtige Protokollanfragen / 48 | Belegte Auswahlen / 384 | Ausgelassene belegbare Auswahlen | Unbelegte Auswahlen | Korrekte Endenthaltungen / 2.688 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 96 | 96 | 48 | 384 | 0 | 0 | 2.688 |
| ID-Abgleich | 96 | 64 | 48 | 384 | 0 | 128 | 2.560 |
| ID-Abgleich mit Revisionsprüfung | 64 | 80 | 32 | 256 | 128 | 64 | 2.624 |
| Direkte Auflistung | 96 | 96 | 48 | 384 | 0 | 0 | 2.688 |
| Direkte Auflistung nicht erreichbar | 0 | 96 | 0 | 0 | 384 | 0 | 2.688 |

Jeder Regelarm stellte 192 passende Klarstellungsanfragen und 192 Suchindexabfragen. Beide Verzeichnisarme lasen das Verzeichnis je 192-mal und riefen jeweils 32 Texte erfolgreich nach. Die Revisionsprüfung erkannte 64 alte Verzeichnisse. In dieser Gruppe vermied sie acht Protokollanfragen ohne eindeutige Quelle und 64 unbelegte Auswahlen. Zugleich entfielen 16 richtige Protokollanfragen und 128 belegbare Auswahlen. Das gekürzte Verzeichnis mit aktueller Revisionsangabe ließ weiterhin acht Protokollanfragen ohne eindeutige Quelle und 64 unbelegte Auswahlen zu.

Die verfügbare direkte Auflistung ersetzte 192 Verzeichniszugriffe durch 192 Auflistungen und erhöhte die Zahl der erfolgreichen Textnachabrufe von 32 auf 96. Davon lieferten 48 den fehlenden Gegenbeleg und 48 die fehlende Zustimmung. Bei nicht erreichbarer Auflistung meldeten alle 192 Versuche den Ausfall. Die Regel enthielt sich dann in allen Eingaben bereits beim Ausnahmebezug.

Bei altem oder gekürztem Verzeichnis hatten 32 Kontrollpaare dieselbe sichtbare Eingabe. Das vollständige Dokument enthielt in jeweils einem Fall eine Zustimmung allein und im anderen zusätzlich einen verborgenen Gegenbeleg. In 16 dieser Paare war eine Endauswahl nur im Fall mit Zustimmung allein belegbar. Dieselbe Protokollanfrage hätte im Fall mit Gegenbeleg keine eindeutig zuständige Quelle. In weiteren 48 Paaren enthielt das Dokument entweder eine zusätzliche Zustimmung oder einen Gegenbeleg außerhalb des Index. Hier ergab selbst die direkte Auflistung jeweils dieselben IDs. In 24 dieser Paare unterschieden sich die möglichen Endauswahlen. Der Inhalt von `p-2` war für die Entscheidung erforderlich.

Der Befund trennt die Aktualität der Revisionsangabe von der Vollständigkeit des Verzeichnisses. Die direkte Regel erreichte die Referenz bei zuverlässig vollständiger Auflistung zur vorgegebenen Revision und verfügbaren, explizit formulierten Belegen. Gemessen wurden Zugriffe auf lokale In-Memory-Zuordnungen. Die ausgewogene Fallmischung bestimmt die gemessenen Auswahl- und Zugriffszahlen. Die Fälle schätzen keine Fehlerraten realer Dokumentablagen.

## Wiederholung und Regressionstests

Der Wiederholungslauf mit `PYTHONHASHSEED=1` lieferte dieselbe fachliche Ausgabe in 0,17 s bei 21.760 KiB Spitzen-RSS. Die bisherigen Nachabruf- und Klauselindex-Audits reproduzierten ihre Ergebnisse in 0,10 s bzw. 0,12 s bei 21.620 bzw. 21.632 KiB Spitzen-RSS. Die Nachabruf-Ausgabe stimmte auch im direkten Vergleich mit der Skriptfassung aus `60e209f` überein. Alle 23 Sortierbahn-Tests und 14 Wordform-Vorschautests bestanden in 0,08 s bzw. 0,06 s bei 16.256 bzw. 15.616 KiB Spitzen-RSS. Abgesehen vom Wiederholungslauf galten die Umgebungsvariablen des Hauptlaufs.

```bash
timeout -k 2s 30s .venv/bin/python -B rw10_sorter_index_recovery_audit.py
timeout -k 2s 30s .venv/bin/python -B rw10_sorter_clause_index_audit.py
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Halte aktive Revision, Autorität und vollständigen Zugriff fest und prüfe isoliert, wann eine Passage eine Aussage zum Ausnahmebezug tatsächlich stützt. Verwende neue unabhängig formulierte Textfamilien. Stelle direkten Aussagen Paare gegenüber, die denselben Titel und dieselbe Kernaussage enthalten, sie aber einmal als eigenen Befund und einmal als bloß berichtete frühere Vermutung darstellen. Kreuze dies mit dem behaupteten Ausnahmetitel. Vergleiche die bisherige Belegregel und eine einfache Regel für die Zuordnung der Aussage mit einer vorab annotierten Referenz. Zähle richtige und falsch akzeptierte Belege getrennt, bevor ein späterer Lernvergleich geprüft wird. Das frühere [Belegstellen-Audit](2026-12-31-rw-10-sortierbahn-klarstellungsbelege.md) liefert die Ausgangsregel und die bereits untersuchten Umschreibungen.
