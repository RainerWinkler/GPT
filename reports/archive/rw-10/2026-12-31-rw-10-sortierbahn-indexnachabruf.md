# RW‑10 · Gezielter Nachabruf bei Indexlücken

## Festlegung vor dem Versuch

**Hypothese.** Wenn ein vertrauenswürdiges Verzeichnis eine Indexlücke meldet, kann ein gezielter Nachabruf die Kosten der Enthaltung senken. Eine erreichbare Zustimmung soll belegbare Auswahlen zurückgewinnen. Bei einem erreichbaren Widerspruch oder einer weiterhin fehlenden Passage soll der Bezug offen bleiben.

**Daten und Soll.** Wir verwenden die zwei [synthetischen Dokumentfamilien des Klauselindex-Audits](../../2026-12-31-rw-10-sortierbahn-klauselindex.json). Die Lückenfälle kreuzen den Inhalt der fehlenden Stelle (Zustimmung oder Gegenbeleg) mit ihrer Erreichbarkeit in einer zweiten lokalen Ablage. Das vollständige Dokument bestimmt den Sollbezug unabhängig von der Erreichbarkeit. Die zwei Kontrollen enthalten einen vollständigen Index mit Zustimmung allein oder mit einer nur dort auffindbaren Gegenstelle. Je Bedingung gibt es 16 Eingaben aus zwei Familien, zwei behaupteten Zielen, zwei Konkurrenzgeltungen und zwei Quelltrefferreihenfolgen. Jede Eingabe wird in 16 Signalwelten ausgewertet. Textformen, Autorität, aktiver Geltungsschlüssel, Sollannotation und Auswertung stammen aus dem [Klauselindex-Audit](2026-12-31-rw-10-sortierbahn-klauselindex.md).

**Vergleich.** Die strukturierte Referenz erhält den annotierten Sollbezug. Beide Regelarme rufen den aktiven Klauselindex ab und gleichen seine Treffer mit dem erwarteten ID-Verzeichnis ab. Bei einer Lücke enthält sich der erste Arm sofort. Der zweite versucht jede fehlende ID einmal über eine separate Zuordnung von Geltungsschlüssel und Beleg-ID zum Text. Der erste Zugriff stellt nur die sichtbaren Passagen bereit. Beide Arme prüfen die tatsächlich verfügbaren Texte. Die zweite Ablage wird durch eine separate In-Memory-Zuordnung simuliert. Die beiden Zugriffswege teilen sich die synthetischen Ausgangsdaten. Die Zuordnung simuliert ausschließlich die Erreichbarkeit des bekannten, aktiven Belegs.

**Erfolgskriterien.** Die Tabelle zeigt je Bedingung die Zahl belegter und unbelegter Auswahlen sowie die erwarteten Abrufe des Nachabrufarms. Der Enthaltungsarm stellt keine Nachabrufe. Beide Regelarme sollen alle 64 Indexlücken erkennen und je Eingabe einmal die richtige Klausel abfragen. Die Reihenfolge der Quellen und Indexeinträge soll Ergebnis und Abrufzahl unverändert lassen. Gemessen werden außerdem richtige und ausgelassene Protokollanfragen sowie korrekte Endenthaltungen.

| Bedingung | Referenz | Sofortige Enthaltung | Mit Nachabruf | Nachabrufe gesamt / erfolgreich |
| --- | ---: | ---: | ---: | ---: |
| Vollständig mit Zustimmung | 64 / 0 | 64 / 0 | 64 / 0 | 0 / 0 |
| Vollständig mit Gegenbeleg | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Fehlende Zustimmung erreichbar | 64 / 0 | 0 / 0 | 64 / 0 | 16 / 16 |
| Fehlende Zustimmung unerreichbar | 64 / 0 | 0 / 0 | 0 / 0 | 16 / 0 |
| Fehlender Gegenbeleg erreichbar | 0 / 0 | 0 / 0 | 0 / 0 | 16 / 16 |
| Fehlender Gegenbeleg unerreichbar | 0 / 0 | 0 / 0 | 0 / 0 | 16 / 0 |

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread, ohne Training. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Eine fehlerhafte Fall- oder Referenzprüfung beendet den Vergleich. Abweichungen der Regelarme werden untersucht und berichtet. Der Wiederholungslauf und die lokalen Regressionstests verwenden dasselbe Limit.

## Reproduktion

Der Kriterien-Checkpoint `b3fd10c` enthält die Festlegung. Das [Versuchsskript](../../../rw10_sorter_index_recovery_audit.py) lädt die Klauselindex-Daten und prüft zunächst die annotierten Fälle des vorigen Audits. Aus ihnen konstruiert es die sichtbaren Passagen und die getrennte Ablage. Die Fallprüfung vergleicht die sichtbare Eingabe bei erreichbarer und unerreichbarer Stelle. Sie prüft außerdem für jede Eingabe die tatsächlich nachgefragten IDs sowie die Umkehrung der Quelltreffer und Indexeinträge. Die Ausgabe zählt jede Eingabe einmal. Die Prüfläufe zur Umkehrung erhöhen die berichteten Abrufzahlen nicht. Die Fälle verwenden keine Zufallsziehung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_index_recovery_audit.py
```

## Ergebnis auf KEKS

Der Hauptlauf prüfte 96 Eingaben, 48 Paare von Quelltrefferreihenfolgen und 1.536 Signalwelten pro Arm in 0,11 s bei 21.632 KiB Spitzen-RSS. Die SHA-256-Prüfsumme der wiederverwendeten Textauszüge lautet `5fd15d6b5aae58073faf03c74a6860f5155117dc315b5ffa0c695819e941c89a`. Alle 18 Vergleiche der Auswahlen und alle Abrufzahlen entsprachen der Festlegung. Umgekehrte Quelltreffer und Indexeinträge ergaben dieselben Resultate.

| Arm | Richtige Bezüge / 48 | Korrekt offene Bezüge / 48 | Richtige Protokollanfragen / 24 | Belegte Auswahlen / 192 | Ausgelassene belegbare Auswahlen | Unbelegte Auswahlen | Korrekte Endenthaltungen / 1.344 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 48 | 48 | 24 | 192 | 0 | 0 | 1.344 |
| Sofortige Enthaltung | 16 | 48 | 8 | 64 | 128 | 0 | 1.344 |
| Gezielter Nachabruf | 32 | 48 | 16 | 128 | 64 | 0 | 1.344 |

Beide Regelarme stellten je 96 richtig adressierte Klarstellungsanfragen und je 96 Klauselindexabfragen. Sie erkannten je 64 Indexlücken. Der Nachabrufarm fragte dafür genau 64-mal `p-2` zum aktiven Klauselschlüssel an. Er erhielt 16 Zustimmungen und 16 Gegenbelege. In 32 Fällen blieb die Passage unerreichbar. Bei vollständigem Index gab es keinen Nachabruf. Bei allen 16 Eingaben mit erreichbarem Gegenbeleg blieb der Bezug offen. Bei unerreichbarer Zustimmung blieben 16 Bezüge, acht Protokollanfragen und 64 belegbare Auswahlen aus.

Die erreichbaren Zustimmungen stellten 16 richtige Bezüge, acht richtige Protokollanfragen und 64 belegte Auswahlen wieder her. In dieser ausgewogenen Fallmischung waren dafür im Mittel vier zusätzliche Abrufe pro zurückgewonnenem Bezug erforderlich. Die 64 Auswahlen entstanden in den acht Eingaben mit wiedergewonnener Protokollanfrage, jeweils in acht Signalwelten. Der Befund setzt ein vollständiges, richtiges ID-Verzeichnis und passend zugeordnete, explizite Belege voraus. Gemessen wurden der lokale Regellauf und die Zahl der Zugriffe auf eine In-Memory-Zuordnung.

## Wiederholung und Regressionstests

Der Wiederholungslauf mit `PYTHONHASHSEED=1` lieferte dieselbe fachliche Ausgabe einschließlich Prüfsumme in 0,12 s bei 21.632 KiB Spitzen-RSS.

Das vorige Klauselindex-Audit bestätigte alle 36 berichteten Kombinationen aus Bedingung und Arm in 0,13 s bei 21.632 KiB Spitzen-RSS. Alle 23 Sortierbahn-Tests und 14 Wordform-Vorschautests bestanden in 0,08 s bzw. 0,04 s bei 16.256 bzw. 15.744 KiB Spitzen-RSS. Diese Läufe verwendeten die Umgebungsvariablen des Hauptlaufs.

```bash
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_clause_index_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Prüfe, wie ein unvollständiges ID-Verzeichnis die Entscheidung beeinflusst, wenn der Suchindex dieselbe Gegenstelle auslässt. Vergleiche ID-Abgleich, zusätzliche Prüfung der Verzeichnisrevision und die direkte Auflistung aktiver Beleg-IDs aus einer separaten lokalen Dokumentablage. Verwende ein vollständig aktuelles Verzeichnis als Kontrolle, eine erkennbare alte Revision und ein lückenhaftes Verzeichnis mit aktueller Revisionsangabe. Miss verhinderte unbelegte Auswahlen, entgangene belegbare Auswahlen und zusätzliche Zugriffe. Prüfe bei fehlender direkter Auflistung, welche Fälle dieselben sichtbaren Metadaten bei unterschiedlichem Sollbezug haben.
