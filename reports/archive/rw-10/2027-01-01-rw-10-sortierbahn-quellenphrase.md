# RW‑10 · Grenze der Quellenphrase bei `laut`

## Festlegung vor dem Versuch

**Hypothese.** Eine handannotierte syntaktische Quellengrenze erschließt zusätzliche Zeitfestlegungen. Die Regel akzeptiert einen kommagetrennten Einschub, wenn die von `laut` eingeleitete Quellenphrase den gesamten Einschub ausfüllt. `bei` innerhalb der Phrase soll dabei verwendbar bleiben. Zusätzliche Wörter außerhalb der Phrase führen zur Enthaltung; ein neutraler Zusatz prüft deren Kosten.

**Daten.** Alle 20 `laut`-Satzrahmen des [Quelleneinschubversuchs](2027-01-01-rw-10-sortierbahn-quelleneinschuebe.md) dienen als Entwicklungskontrolle. Zwei frische synthetische Szenarien bleiben vollständig im Transfer. Je Szenario gibt es fünf Minimalpaare mit verschobenem Hilfsverb: ohne Einschub, mit kurzer Quellenphrase, mit internem `nur bei` oder `ausschließlich bei`, mit internem bloßem `bei` und mit einem zusätzlichen neutralen Ausdruck vor der Quellenphrase. Drei Einschübe enthalten eine unbestätigte Bedingung, einmal nach der Quellenphrase mit bloßem `bei`, einmal danach mit bekannter Wortfolge und einmal davor. Die langen Einschübe haben jeweils acht Tokens. Eine direkte Frage und eine Feststellung in Gegenrichtung dienen als Kontrollen. Die [Testdaten](../../2027-01-01-rw-10-sortierbahn-quellenphrase.json) geben für jeden `laut`-Einschub Beginn und exklusives Ende der Quellenphrase im Einschub an. Die Markierung beruht auf der syntaktischen Zugehörigkeit zu `laut` und gilt für beide Hilfsverbpositionen. Die Kategorien des Korpus legen die Sollwerte fest.

**Vergleich.** Direkter handannotierter Aussagestatus als Referenz. Enge Längenregel und bestehende Merkmalsregel aus dem Vorgängerversuch als Textarme. Die Quellengrenzenregel vergleicht die annotierte Quellenspanne mit der gesamten kommagetrennten Wortfolge. Der Arm mit vollständig markiertem neutralem Einschub erhält zusätzlich die Entscheidung, welche außerhalb der Quellenphrase stehenden Wörter neutral sind. Die Hilfsverbregel, die Zeitrichtung und der gezielte Dokumentabruf sind in allen Armen identisch.

**Erfolgskriterien.** Statusreferenz und vollständige Markierung sollen alle 320 Festlegungs- und 576 Enthaltungspaare lösen. Die Quellengrenze soll gegenüber der engen Längenregel zusätzliche belegte Endauswahlen erzielen und bei null unbelegten Bindungen und Endauswahlen bleiben. Alle sechs äußeren Bedingungen sollen offen bleiben. Für die Vollständigkeit zählen außerdem die zehn sprachlichen Minimalpaare nach Typ. Die 32 Sortierbahn-Fassungenpaare je Profil messen die Folgen der Statusentscheidung.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS je Lauf, Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Zwei Hash-Seeds laufen nacheinander. Der Auswerter bricht bei unpassenden Testkontrasten, Entwicklungsfehlern oder Fehlern der strukturierten Referenz ab.

## Reproduktion

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_source_span_audit.py
done
```

## Hauptlauf auf KEKS

Versuchsstand `016080c`. Die Entwicklungskontrolle bestätigte alle 20 vorgegebenen Erwartungen. Die strukturierte Referenz bestand alle Prüfungen. Im Transfer liefen 28 Profile mit 56 Satzrahmen und 1.792 Sortierbahnfassungen je Arm. Je Profil entstanden 32 Fassungenpaare mit je einem gezielten Abruf pro Fassung.

| Arm | Festlegungspaare / 320 | Enthaltungspaare / 576 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Entgangene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Handannotierter Aussagestatus | 320 | 576 | 1.280 | 0 | 0 | 0 |
| Enge Längenregel | 128 | 576 | 512 | 0 | 0 | 768 |
| Merkmalsregel | 192 | 512 | 768 | 64 | 256 | 512 |
| Quellengrenze | 256 | 576 | 1.024 | 0 | 0 | 256 |
| Vollständig markierter neutraler Einschub | 320 | 576 | 1.280 | 0 | 0 | 0 |

| Sprachlicher Kontrast | Enge Längenregel | Merkmalsregel | Quellengrenze | Vollständige Markierung |
| --- | ---: | ---: | ---: | ---: |
| Minimalpaar ohne Einschub | 2/2 | 2/2 | 2/2 | 2/2 |
| Minimalpaar mit kurzer Quelle | 2/2 | 2/2 | 2/2 | 2/2 |
| Minimalpaar mit internem `nur bei` oder `ausschließlich bei` | 0/2 | 0/2 | 2/2 | 2/2 |
| Minimalpaar mit internem bloßem `bei` | 0/2 | 2/2 | 2/2 | 2/2 |
| Minimalpaar mit neutralem Zusatz | 0/2 | 0/2 | 0/2 | 2/2 |
| Enthaltung bei bekannter Bedingung nach der Quelle | 2/2 | 2/2 | 2/2 | 2/2 |
| Enthaltung bei bloßem `bei` nach der Quelle | 2/2 | 0/2 | 2/2 | 2/2 |
| Enthaltung bei Bedingung vor der Quelle | 2/2 | 2/2 | 2/2 | 2/2 |

Die Quellengrenze erschloss vier zusätzliche Minimalpaare und 512 belegte Endauswahlen gegenüber der engen Längenregel. Sie hielt alle sechs äußeren Bedingungen offen. Die Merkmalsregel verwarf beide internen bekannten Wortfolgen und behandelte beide bloßen `bei`-Bedingungen nach der Quelle als Festlegung. Gleiche Wörter können innerhalb der Quellenphrase die Quelle näher bestimmen und außerhalb davon die Zeitangabe einschränken.

Die Quellengrenzenregel enthielt sich auch bei den beiden Festlegungen mit `übrigens` und `wohlgemerkt` vor der Quelle. Deren Quellenphrasen waren korrekt markiert. Die Enthaltungen kosteten 256 belegbare Endauswahlen. Die vollständige Markierung erkannte die Zusätze als neutral und löste alle zehn Minimalpaare. Der Befund gilt für zwei synthetische Szenarien mit Handannotation, festem Abruf und vorgegebener Zeitrichtung. Die automatische Bestimmung der Phrase bleibt offen.

## Reproduzierbarkeit

| `PYTHONHASHSEED` | Laufzeit in s | Spitzen-RSS in KiB |
| --- | ---: | ---: |
| 0 | 1,99 | 235.120 |
| 1 | 1,86 | 234.884 |

Beide Standardausgaben waren bytegleich. SHA-256 der Ausgabe `b094bce6f0b8cb0002b9b709bec5b5a766e587be5928cf85645264124dc17b97`. SHA-256 des Transferkorpus `57d3f72af505b634493f5e9202f602485e9046e8d03e7de9e9588aa9f8eb9caa`, des Entwicklungskorpus `87029de70ec4ed9e4b5e0d535c83912ee7eda9b8c326bebc75ec70d4c14df114`. Der [Auswerter](../../../rw10_sorter_source_span_audit.py) gibt die verwendeten Quellenspannen, die einzelnen Statusfehler und die Zähler pro Profil aus.

Das Vorgängeraudit reproduzierte seinen dokumentierten Ausgabewert `1b3cff24bda43891f1f776cf3be41b6cc00581e52c331dd2758f1a4fdf4acb9f`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_source_aside_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
