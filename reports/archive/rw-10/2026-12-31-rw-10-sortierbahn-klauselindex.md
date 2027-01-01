# RW‑10 · Vollständigkeit des Klauselabrufs

## Festlegung vor dem Versuch

**Hypothese.** Eine korrekte Zitatprüfung kann einen verschwiegenen Gegenbeleg nur berücksichtigen, wenn er zusätzlich beschafft wird. Ein Abruf über den vollständigen Klauselschlüssel soll indexierte, gleichrangige Gegenbelege finden und Belege fremder Klauseln ausgrenzen. Ein unabhängiges Verzeichnis erwarteter Beleg-IDs soll eine Lücke im Index erkennbar machen. Die Enthaltung bei einer Lücke soll auch dann greifen, wenn nur eine weitere Zustimmung fehlt.

**Daten und Soll.** Zwei neue [synthetische Dokumentfamilien](../../2026-12-31-rw-10-sortierbahn-klauselindex.json) verwenden je einen mehrdeutigen Ausnahmevermerk zur Sortierung oder Prüfung. Die beiden Belegsatzformen stammen aus dem [vorigen Audit](2026-12-31-rw-10-sortierbahn-klarstellungsbelege.md) und bleiben unverändert. Quelle, Kontext, aktive Revision, Klauselzuordnung und gleiche Autorität sind gegeben. Zu jedem behaupteten Ziel gibt es einen direkten Zustimmungsbeleg. Der zweite Beleg ist je nach Bedingung ein Widerspruch zur aktiven oder zu einer anderen Klausel oder eine zusätzliche Zustimmung zur aktiven Klausel. Vollständiger lokaler Bestand, mitgelieferte Zitate, sichtbarer Index und erwartete ID-Menge werden getrennt geführt. Die Sollbindung hängt von den gleichrangigen Passagen im vollständigen Bestand ab. Bei einem Konflikt in der aktiven Klausel bleibt sie offen. Je Bedingung gibt es 16 Eingaben aus zwei Familien, zwei behaupteten Zielen, zwei Konkurrenzgeltungen und zwei Suchtrefferreihenfolgen. Jede Eingabe wird in 16 Signalwelten ausgewertet.

**Vergleich.** Die strukturierte Referenz erhält die vorab festgelegte Bindung. Der Arm ohne Abruf verwendet die bestehende Titel- und Positionsregel. Alle anderen Arme prüfen jede mitgelieferte Passage wie im vorigen Audit. Der reine Zitatarm beschafft keine weiteren Stellen. Drei Arme ergänzen die Zitatliste um die Treffer eines lokalen Indexabrufs. Der quellweite Abruf nutzt Quelle, Revision und Kontext. Der Klauselabruf fordert zusätzlich dieselbe Klausel. Der letzte Arm fordert darüber hinaus Übereinstimmung der abgerufenen Beleg-IDs mit der erwarteten Menge für diesen Schlüssel. Bei Abweichung bleibt die Bindung offen. Das Verzeichnis wird aus dem vollständigen Bestand vor der simulierten Indexlücke erstellt und wird dem letzten Arm als vertrauenswürdig vorgegeben. Zitate und Indexfunde mit derselben ID werden einmal geprüft. Pro Eingabe wird der Abrufbedarf gezählt, einschließlich der Treffer verschiedener Klauseln und der vom Verzeichnis erkannten Lücken.

**Erfolgskriterien.** Die Tabelle gibt je Bedingung belegte und unbelegte Endauswahlen an. In den eindeutigen Bedingungen muss die Referenz 16 richtige Bindungen und acht richtige Protokollanfragen erreichen. In den Konfliktbedingungen muss sie 16 korrekte offene Bezüge liefern. Jeder Zitatarm soll 16 richtig adressierte Klarstellungsanfragen ausführen. Die Indexarme sollen zusätzlich je Eingabe einmal korrekt abrufen. Das Verzeichnis soll bei beiden Lückenbedingungen je 16 Abweichungen melden. Die Trefferreihenfolge darf das Ergebnis in keinem Arm ändern.

| Bestand und Sichtbarkeit | Sollbezug | Referenz | Ohne Abruf | Zitate | Quellindex | Klauselindex | Klauselindex mit ID-Verzeichnis |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Zustimmung allein | behauptet | 64 / 0 | 0 / 0 | 64 / 0 | 64 / 0 | 64 / 0 | 64 / 0 |
| Aktiver Gegenbeleg zitiert und indexiert | offen | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Aktiver Gegenbeleg nur im Index | offen | 0 / 0 | 0 / 0 | 0 / 64 | 0 / 0 | 0 / 0 | 0 / 0 |
| Gegenbeleg zu anderer Klausel nur im Index | behauptet | 64 / 0 | 0 / 0 | 64 / 0 | 0 / 0 | 64 / 0 | 64 / 0 |
| Aktiver Gegenbeleg fehlt im Index und in den Zitaten | offen | 0 / 0 | 0 / 0 | 0 / 64 | 0 / 64 | 0 / 64 | 0 / 0 |
| Weitere aktive Zustimmung fehlt im Index und in den Zitaten | behauptet | 64 / 0 | 0 / 0 | 64 / 0 | 64 / 0 | 64 / 0 | 0 / 0 |

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread, ohne Training. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden, zwei Sekunden Nachfrist. Bei fehlerhafter Fall- oder Referenzprüfung endet der Armvergleich. Abweichungen von den vorhergesagten Armresultaten werden als Befund untersucht. Eine Wiederholung mit zweitem Python-Hash-Seed und die bestehenden Regressionstests laufen separat mit demselben Limit.

## Reproduktion

Der Kriterien-Checkpoint `48f0b24` enthält die Festlegung und Textauszüge. Das [Versuchsskript](../../../rw10_sorter_clause_index_audit.py) erzeugt daraus für jeden Fall den lokalen Bestand, die Antwort, den sichtbaren Index und das ID-Verzeichnis. Der simulierte Index besteht im Arbeitsspeicher aus Paaren von Beleg-ID und Geltungsschlüssel. Die Fallprüfung vergleicht auch die beiden Indexlücken auf identische sichtbare Eingaben bei unterschiedlicher Sollbindung. Der Versuch übernimmt Belegprüfung, Sortierbahn und Auswertung aus dem vorigen Audit. Quelltreffer und Indexeinträge werden getrennt umgeordnet. Die Befehle laufen vom Repository-Stamm. Die Fälle verwenden keine Zufallsziehung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_clause_index_audit.py
```

## Ergebnis auf KEKS

Der Hauptlauf prüfte 96 Eingaben, 48 Paare von Quelltrefferreihenfolgen und 1.536 Signalwelten pro Arm in 0,12 s bei 21.376 KiB Spitzen-RSS. SHA-256 der lokalen Auszüge ist `5fd15d6b5aae58073faf03c74a6860f5155117dc315b5ffa0c695819e941c89a`. Alle 36 Armresultate und die Abrufzahlen entsprachen der Vorabfestlegung. Die separat umgekehrten Indexeinträge änderten die Resultate ebenfalls nicht.

| Arm | Richtige Protokollanfragen / 24 | Ausgelassene Anfragen / 24 | Anfragen ohne Sollquelle / 72 | Belegte Auswahlen / 192 | Ausgelassene belegbare Auswahlen / 192 | Unbelegte Auswahlen | Korrekte Endenthaltungen / 1.344 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 24 | 0 | 0 | 192 | 0 | 0 | 1.344 |
| Ohne Abruf | 0 | 24 | 0 | 0 | 192 | 0 | 1.344 |
| Zitate | 24 | 0 | 16 | 192 | 0 | 128 | 1.216 |
| Quellindex | 16 | 8 | 8 | 128 | 64 | 64 | 1.280 |
| Klauselindex | 24 | 0 | 8 | 192 | 0 | 64 | 1.280 |
| Klauselindex mit ID-Verzeichnis | 16 | 8 | 0 | 128 | 64 | 0 | 1.344 |

Die vier Zitatarme stellten je 96 richtig adressierte Klarstellungsanfragen. Die drei Indexarme führten je weitere 96 Abfragen aus. Alle drei erhielten 128 aktive Passagen, darunter 16 unzitierte Gegenstellen. Gegenüber der Zitatprüfung verhinderte der Klauselindex dadurch 16 unbelegte Bindungen, acht Protokollanfragen ohne Sollquelle und 64 unbelegte Auswahlen. Das entspricht in dieser Fallmischung sechs zusätzlichen Indexabfragen pro verhinderter unbelegter Bindung. Der Quellindex erhielt zusätzlich 16 fremde Stellen. Er behandelte sie als Widerspruch und verlor dadurch 64 belegbare Auswahlen.

Das vorgegebene ID-Verzeichnis meldete genau die 32 vorgesehenen Lücken. Bei fehlenden Gegenstellen verhinderte die Sperre 64 unbelegte Auswahlen. Bei fehlenden Zustimmungen kostete sie 64 belegbare Auswahlen. Für beide Lückenfälle waren Zitat, sichtbare Indexeinträge, erwartete IDs und Eingabetext paarweise identisch. Nur der Inhalt des nicht abgerufenen Belegs und der daraus folgende Sollbezug unterschieden sich. Die ID-Prüfung kann in diesem Aufbau die Lücke feststellen. Für eine begründete Bindung fehlt weiterhin der Inhalt der Passage. Die Aussage gilt für die expliziten Belege und das unabhängig aus dem vollständigen Bestand bereitgestellte Verzeichnis.

## Wiederholung und Regressionstests

Die Wiederholung mit `PYTHONHASHSEED=1` reproduzierte alle fachlichen Ausgaben und die Prüfsumme in 0,13 s bei 21.632 KiB Spitzen-RSS. Der frühere Belegstellen-Lauf bestätigte alle 35 berichteten Kombinationen aus Bedingung und Arm in 0,13 s bei 21.888 KiB. Alle 23 Sortierbahn-Tests und 14 Wordform-Vorschautests bestanden in 0,10 s bzw. 0,05 s bei 16.256 bzw. 15.744 KiB Spitzen-RSS. Diese drei Läufe verwendeten die Umgebungsvariablen des Hauptlaufs.

```bash
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_clarification_evidence_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Prüfe, ob ein gezielter Nachabruf ausschließlich fehlender IDs über einen vom Suchindex unabhängigen lokalen Zugriff die Kosten der Sperre senkt. Vergleiche mit der sofortigen Enthaltung. Variiere sowohl die Aussage des fehlenden Belegs als auch seine Verfügbarkeit über den zweiten Zugriff. Die Regel soll eine erreichbare Zustimmung übernehmen, einen erreichbaren Widerspruch berücksichtigen und bei weiter fehlender Passage offen bleiben. Zähle erfolgreiche und erfolglose Nachabrufe sowie zurückgewonnene belegte Auswahlen.
