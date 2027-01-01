# RW‑10 · Lernpilot zur Rolle von Verzeichnisnotizen

## Festlegung vor dem Versuch

**Hypothese.** Ein kleiner Klassifikator kann aus dem Satzkontext einer Notiz lernen, ob sie den langen Quellennamen bestätigt, eine zeitliche Einschränkung belegt oder den Wortlaut lediglich erwähnt. Eine Erweiterung der strengen Zuschreibungsregel um diese Klassifikation soll auf unbekannten Szenarien und Satzrahmen mehr belegte Entscheidungen ermöglichen. Besonders aussagekräftig sind die Verzeichnisstände mit derselben direkten Bestätigung neben einem harmlosen Zitat oder neben einer paraphrasierten Einschränkung.

**Daten und Soll.** Die zwei Szenarien des [Notizenaudits](2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.md) liefern nur die zitierten Spannen für trainierte und kalibrierte Satzrahmen. Acht Lernrahmen und vier Kalibrierungsrahmen je Rolle werden auf die zwei Einschübe jeweils eines Szenarios angewandt. Die beiden neuen Testszenarien verwenden die elf Verzeichnisstände des Audits. Pro Einschub kommen neben den zwei direkten Standardrahmen fünf neue Notizen zum Einsatz, darunter Namensparaphrase, Bedingungsparaphrase, Zitat, Vorschlag und Verneinung. Die Rolle jeder Notiz ist vorab annotiert und die Sollentscheidungen bleiben beim Auswerten unabhängig von den Vorhersagen. Die direkten Standardrahmen bleiben eine gemeinsame Regelabkürzung. Der Klassifikator bekommt sie weder im Training noch bei der Kalibrierung zu sehen. Für die neu formulierten Notizen sind Szenarien und komplette delexikalisierte Satzrahmen getrennt. Auch Kontrollbeispiele mit mehreren Zitaten kommen vor, damit die Zitatanzahl alleine die Rolle nicht festlegt.

**Vergleich und Kalibrierung.** Dreiweg-Logistikregression auf binären Wort-Unigrammen und -Bigrammen des Notiztexts mit maskierten Zitaten. Das Vokabular stammt ausschließlich aus den Lernrahmen. Die Regel verarbeitet die beiden direkten Standardrahmen weiterhin zuerst. Für andere Notizen liefert das Modell oberhalb einer Schwelle eine der drei Rollen. Der bestehende Zerlegungsabgleich erhält nur wörtlich passende zitierte Spannen. Eine unbekannte Rolle oder unpassende Spanne blockiert die Freigabe. Eine sicher als bloße Erwähnung klassifizierte Notiz darf bei der Zusammenführung übersprungen werden. Verglichen werden die strenge Regel, der Hybrid, derselbe Hybrid mit alleiniger Zitatanzahl als Kontrollmerkmal und die strukturierte Verzeichnisreferenz. Abrufschlüssel, mögliche zitierte Textspannen, Zeitrichtung, Vertauschungsprüfung und Sortierbahn-Auswertung bleiben gleich. Die beiden Klassifikatoren nutzen getrennt die jeweils kleinste Schwelle mit maximaler Zahl korrekter akzeptierter Kalibrierungsbeispiele unter der Bedingung null falsch akzeptierter Rollen. Schwellenkandidaten sind 0,50, 0,60, 0,70, 0,80, 0,90, 0,95, 0,99 und die Enthaltung bei jeder nicht direkt erkannten Notiz. Die Kalibrierung erfolgt vor der Testauswertung und verwendet keine Testzähler.

**Erfolgskriterien.** Auf 92 Profilen mit je 32 Paaren soll die strukturierte Referenz alle 448 Festlegungs- und 2.496 Enthaltungspaare korrekt lösen. Der Hybrid soll gegenüber der strengen Regel belegte Endauswahlen hinzugewinnen und in sämtlichen Profilen null unbelegte Bindungen und Endauswahlen erreichen. Der Zitatanzahlarm prüft, ob ein etwaiger Gewinn allein mit der Form der Zitate erreichbar ist. Die rollenspezifischen Fehler und Enthaltungen werden auf den 20 neuen Notizen zusätzlich einzeln ausgewiesen. Die vervielfachten Sortierbahnprofile sind keine unabhängigen Sprachbeispiele. Das Ergebnis gilt für den vorliegenden synthetischen Test.

**Ressourcen und Abbruch.** 48 Lern- und 24 Kalibrierungsbeispiele, je 100 Vollbatch-Schritte mit AdamW und Lernrate 0,03, lineare Gewichte und Bias zu Beginn null. Ein CPU-Thread, zwei aufeinanderfolgende Läufe mit unterschiedlichen Python-Hash-Seeds. Erwartet unter 20 Sekunden und 768 MiB Spitzen-RSS je Lauf, Zeitgrenze 45 Sekunden plus zwei Sekunden Nachfrist. Abbruch bei fehlerhafter Split-, Fall- oder Referenzprüfung. Verfehlte Lernkriterien werden dokumentiert. Die Konfiguration bleibt nach der Testauswertung eingefroren.

## Aufbau und Reproduktion

Der [Pilotkorpus](../../2027-01-01-rw-10-sortierbahn-notizenpilot.json) enthält die Lern- und Kalibrierungsrahmen sowie die annotierten Testnotizen der Bühnen- und Gärtnereiakte. Für die Zitate in den Lernrahmen dient die Kühlhausakte, für die Kalibrierungsrahmen die Kesselhausakte. Die Negationspaare im Test teilen außerhalb des Negationsausdrucks denselben Wortlaut. Zwei Zitate verwenden jeweils die kurzen Teilspannen, die auch in der zugehörigen Bedingungsnotiz zitiert werden. Der [Lernpilot](../../../rw10_sorter_directory_note_pilot.py) verwendet die unveränderten Abruf- und Zusammenführungsprüfungen des [Notizenauswerters](../../../rw10_sorter_directory_note_audit.py). Die zusätzlichen Lernarme werden über denselben Auswertungspfad angeschlossen.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 45s .venv/bin/python -Bu rw10_sorter_directory_note_pilot.py
done
```

## Ergebnisse

Der Textklassifikator mit 223 Merkmalen und 672 Parametern klassifizierte 48/48 Lernbeispiele richtig. Die Kalibrierung akzeptierte bei Schwelle 0,50 genau 20/24 Rollen fehlerfrei. Im Test waren 8/20 Rollen korrekt akzeptiert, neun falsch akzeptiert und drei enthielten sich. Der Zitatanzahlarm mit neun Parametern klassifizierte 28/48 Lernbeispiele richtig und enthielt sich bei Schwelle 0,70 bei allen Kalibrierungs- und Testnotizen.

| Sollrolle der neuen Testnotizen | Als Namensbestätigung | Als Bedingung | Als bloße Erwähnung | Enthaltung |
| --- | ---: | ---: | ---: | ---: |
| Namensbestätigung | 4 | 0 | 0 | 0 |
| Zeitliche Einschränkung | 3 | 0 | 0 | 1 |
| Bloße Erwähnung | 6 | 0 | 4 | 2 |

Die neun falsch akzeptierten Rollen führten in sechs Fällen zu einem falschen Namensbeleg. Bei drei als Namensbestätigung klassifizierten Einschränkungen fehlte der zitierte Langname, sodass der Spanabgleich die Freigabe verhinderte. Im vierten gemischten Widerspruch enthielt sich der Klassifikator bereits bei der Rollenwahl. Von vier Zitaten neben einer direkten Bestätigung wurden zwei korrekt ignoriert. In den zwei anderen Fällen stimmte die Endauswahl, obwohl das Modell das Zitat fälschlich als zweite Bestätigung wertete.

| Arm | Festlegungspaare / 448 | Enthaltungspaare / 2.496 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Entgangene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strenge Zuschreibungsregel | 192 | 2.496 | 768 | 0 | 0 | 1.024 |
| Hybrid mit Zitatanzahl | 192 | 2.496 | 768 | 0 | 0 | 1.024 |
| Hybrid mit Textmerkmalen | 448 | 2.304 | 1.792 | 192 | 768 | 0 |
| Strukturierte Verzeichnisreferenz | 448 | 2.496 | 1.792 | 0 | 0 | 0 |

Der Texthybrid verfehlte das Erfolgskriterium. Gegenüber der strengen Regel gewann er 1.024 belegte Endauswahlen, erzeugte zugleich 768 unbelegte Endauswahlen. Davon entfielen 256 auf zwei alleinstehende Zitate, 128 auf einen Vorschlag und 384 auf drei Verneinungen. Alle Arme in der Tabelle hatten je 44 simulierte Verzeichnisabrufe auf Satzrahmenebene, davon 40 Treffer. Umgekehrte Reihenfolge der Notizen änderte keine Entscheidung und keinen Zugriff. In jedem Arm erfolgte der gezielte Dokumentabruf in allen 5.888 Sortierbahnfassungen.

### Diagnose der Negationspaare

In beiden vorab festgelegten Negationspaaren erzeugen Bestätigung und Verneinung exakt dieselben Eingabevektoren. Die beiden Negationswörter `keineswegs` und `keinesfalls` sowie die unterscheidenden Bigramme fehlen im Lernvokabular. Der Klassifikator bewertet deshalb Bestätigung und Verneinung in der Bühnenakte jeweils mit 0,931671 für Namensbestätigung, in der Gärtnereiakte jeweils mit 0,676748. Bei identischer Eingabedarstellung liefert jede Gewichtung in einem Paar dieselbe Prognose. Jede gemeinsame Schwelle akzeptiert daher in jedem dieser Paare beide Notizen oder enthält sich bei beiden.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -B - <<'PY'
import json
from rw10_sorter_directory_note_pilot import CORPUS, DEVELOPMENT, design_rows, text_features

corpus = json.loads(CORPUS.read_text())
development = json.loads(DEVELOPMENT.read_text())
train = design_rows(development[0], corpus["train"], 8)
vocabulary = set().union(*(text_features(note) for _, note in train))
for scenario in corpus["test"]:
    notes = scenario["contrasts"]["bare"]["notes"]
    affirmed = text_features(notes["name_paraphrase"]) & vocabulary
    negated = text_features(notes["negation"]) & vocabulary
    print(scenario["name"], affirmed == negated, sorted(affirmed))
PY
```

Die vier korrekt abgefangenen gemischten Widersprüche belegen hier den Beitrag der Spanprüfung und der Enthaltung. Ob zusätzliche Negationsmerkmale oder kontrastive Lernbeispiele neuen Satzrahmen standhalten und zugleich Zitate und Vorschläge zuverlässig abgrenzen, bleibt offen. Der Pilot untersuchte zwanzig neue, von Hand formulierte Notizen aus zwei Szenarien bei vorgegebener Zeitrichtung und festen Abrufschlüsseln.

## Reproduzierbarkeit

| `PYTHONHASHSEED` | Laufzeit in s | Spitzen-RSS in KiB |
| --- | ---: | ---: |
| 0 | 5,21 | 330.016 |
| 1 | 5,30 | 329.932 |

Python 3.12.3 und PyTorch 2.16.0+cpu auf KEKS. Die Standardausgaben waren bytegleich, SHA-256 `573d83031c0f24ae5bd4301ea2d823e276b1f7161f374f90a4381479dcf25fc0`. Der SHA-256 des Pilotkorpus lautet `366b9224fa5bc55cf4452d362bb36de591e64d55d7af2b87acb4f6361f126a7b`. Eingabedateien, Rollenprognosen und Profilzähler werden auf der Standardausgabe protokolliert.

Das Vorgängeraudit reproduzierte seinen dokumentierten Ausgabewert `a6f66e4bd41ecb67e58180d5062e69a37904027861ca8362881c2833fe900159`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
