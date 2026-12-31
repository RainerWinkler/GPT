# RW‑10 · Gezielter Nachabruf bei Indexlücken

## Festlegung vor dem Versuch

**Hypothese.** Wenn ein vertrauenswürdiges Verzeichnis eine Indexlücke meldet, kann ein gezielter Nachabruf die Kosten der Enthaltung senken. Eine erreichbare Zustimmung soll belegbare Auswahlen zurückgewinnen. Bei einem erreichbaren Widerspruch oder einer weiterhin fehlenden Passage soll der Bezug offen bleiben.

**Daten und Soll.** Wir verwenden die zwei [synthetischen Dokumentfamilien des Klauselindex-Audits](2026-12-31-rw-10-sortierbahn-klauselindex.json). Die Lückenfälle kreuzen den Inhalt der fehlenden Stelle (Zustimmung oder Gegenbeleg) mit ihrer Erreichbarkeit in einer zweiten lokalen Ablage. Das vollständige Dokument bestimmt den Sollbezug unabhängig von der Erreichbarkeit. Die zwei Kontrollen enthalten einen vollständigen Index mit Zustimmung allein oder mit einer nur dort auffindbaren Gegenstelle. Je Bedingung gibt es 16 Eingaben aus zwei Familien, zwei behaupteten Zielen, zwei Konkurrenzgeltungen und zwei Quelltrefferreihenfolgen. Jede Eingabe wird in 16 Signalwelten ausgewertet. Textformen, Autorität, aktiver Geltungsschlüssel, Sollannotation und Auswertung stammen aus dem [Klauselindex-Audit](2026-12-31-rw-10-sortierbahn-klauselindex.md).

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
