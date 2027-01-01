# RW‑10 · Quellenbelege in freien Verzeichnisnotizen

## Festlegung vor dem Versuch

**Hypothese.** Eine einfache Zuschreibungsregel unterscheidet bestätigte Quellennamen von Zitaten, Vorschlägen und verneinten Zuschreibungen. Wenn bei mehreren Notizen eine unbekannte Formulierung einen Widerspruch ausdrückt, genügt es für eine sichere Endauswahl nicht, nur die erkannten Zuschreibungen abzugleichen. Die Enthaltung bei unverstandenen Notizen soll falsche Freigaben verhindern und kann auch belegbare Auswahlen kosten.

**Daten und Soll.** Zwei neue synthetische Szenarien mit je zwei mehrdeutigen Einschüben. Je Szenario enthält einer bloßes `bei`, der andere eine bekannte Einschränkungsform. Für jeden Einschub bleibt der Wortlaut in elf Verzeichnisständen gleich. Das Soll je Notiz ist aus der vorab festgelegten Lesart bestimmt: Bestätigung des langen Namens, kurze Quelle mit ausdrücklich zur Zeitangabe gehörender Restphrase oder keine solche Zuschreibung. Die Einzelnotizen umfassen beide Lesarten in direkter und paraphrasierter Sprache sowie Zitat, Vorschlag und Verneinung. Drei Mehrnotizfälle kombinieren eine direkte Namensbestätigung jeweils mit einer direkten Bedingung, einer paraphrasierten Bedingung oder einem Zitat. Im elften Fall fehlt ein passender Eintrag. Alle Verzeichnisse enthalten einen Namensbeleg unter einer fremden Klausel. Das Soll für die Feststellungsform lautet nur bei bestätigtem Langnamen, auch mit zusätzlichem Zitat, auf Festlegung. Die [Testdaten](../../2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.json) enthalten die wörtlichen Notizen und die beiden möglichen Grenzen. Je Zustand gibt es eine Kontrolle mit nachgestelltem Hilfsverb. Weitere Kontrollen je Szenario sind eine direkte Frage, eine Aussage ohne Einschub und eine Feststellung in Gegenrichtung.

**Vergleich.** Enge Längenregel ohne Verzeichnis, Vollnamensuche (zusammenhängende Wortfolge je Notiz), direkte Zuschreibung mit eindeutiger Zerlegung, dieselbe Zuschreibung mit zusätzlicher Enthaltung bei unverstandener Notiz und die strukturierte Verzeichnisreferenz aus dem [Vorgängerexperiment](2027-01-01-rw-10-sortierbahn-quellenverzeichnis.md). Die direkte Regel verwendet zwei vorab definierte vollständige Satzrahmen, `Als Quellenname ist „…“ eingetragen.` und `Die Quelle heißt „…“. Für die Zeitangabe gilt der Zusatz „…“.` Paraphrasen benutzen andere Zuschreibungsformen. Pro Notiz werden vor der Sortierbahn-Auswertung richtige, falsch akzeptierte und verpasste Zuschreibungen ausgewiesen. Bei der strukturierten Referenz erhält der vorhandene Zerlegungsabgleich die annotierten Datensätze. Die vorkonditionierte Zeitrichtung und der Dokumentabruf bleiben in allen Armen gleich. Die Verzeichnisarme erhalten dieselben Notizen über den Schlüssel aus Dokumentreferenz und Einschubwortlaut und prüfen eine umgekehrte Eintragsreihenfolge.

**Erfolgskriterien.** 92 Profile mit je 32 Sortierbahn-Fassungenpaaren, davon 448 Festlegungs- und 2.496 Enthaltungspaare. Je Verzeichnisarm 44 Abrufversuche, darunter vier ohne passende Notiz, und 52 geprüfte Notizen, darunter 20 Namensbestätigungen, 16 Quellen mit Bedingung und 16 neutrale Notizen. Die strukturierte Verzeichnisreferenz soll alle Paare lösen. Ein Textarm erfüllt das Hauptkriterium, wenn er gegenüber der Längenregel belegte Endauswahlen hinzugewinnt und dabei null unbelegte Bindungen und Endauswahlen erzeugt. Die Enthaltung bei unverstandenen Notizen soll alle vier gemischten Widersprüche abfangen. Der Preis dafür wird anhand der vier Bestätigungen mit zusätzlichem Zitat gemessen. 92 Profile und 5.888 Sortierbahnfassungen pro Arm beruhen auf vier voneinander verschiedenen Einschüben. Die Vervielfachung im Scorer erhöht die Fallabdeckung des Folgeprozesses, aber nicht die Zahl unabhängiger Sprachbeispiele.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 20 Sekunden und 512 MiB Spitzen-RSS pro Lauf. Je 30 Sekunden Zeitgrenze, zwei Sekunden Nachfrist, zwei Hash-Seeds nacheinander. Abbruch bei fehlerhafter Fall- oder Referenzprüfung. Fehler der Textarme sind Teil des Ergebnisses.

## Reproduktion

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_audit.py
done
```

## Hauptlauf auf KEKS

Der [Auswerter](../../../rw10_sorter_directory_note_audit.py) bestätigte für acht Satzrahmen je 64 identische Sortierbahn-Eingaben in allen elf Verzeichnisständen. Die strukturierte Verzeichnisreferenz reproduzierte alle 184 vorab festgelegten Aussagen, Gegenrichtungen und Enthaltungen. Jeder Verzeichnisarm simulierte dieselben 44 Abrufversuche auf Satzrahmenebene, davon 40 Treffer und vier Lücken. Die Belege unter fremder Klausel blieben unberücksichtigt. Umgekehrte Reihenfolge änderte weder Entscheidungen noch Zugriffszahlen. Der gezielte Dokumentabruf wurde in allen 5.888 Sortierbahnfassungen je Arm ausgeführt.

| Auswertung je Notiz | Bestätigter Langname / 20 | Kurze Quelle mit Bedingung / 16 | Korrekt ohne Zuschreibung / 16 | Falsch akzeptierte Notizen |
| --- | ---: | ---: | ---: | ---: |
| Vollnamensuche | 20 | 0 | 0 | 16 |
| Direkte Zuschreibung | 16 | 8 | 16 | 0 |

Die direkte Zuschreibung ließ zwölf Vorkommen belegender Paraphrasen unerkannt. Das sind vier Namensbestätigungen und acht Bedingungen, letztere mit je einer Wiederverwendung in einem gemischten Widerspruch. Beide Varianten der Zuschreibungsregel verwenden denselben Extraktor. Die strengere Variante wertet erst beim Zusammenführen der Notizen eine unverstandene Notiz als Grund zur Enthaltung.

| Arm | Festlegungspaare / 448 | Enthaltungspaare / 2.496 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Entgangene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Enge Längenregel | 64 | 2.496 | 256 | 0 | 0 | 1.536 |
| Vollnamensuche | 448 | 1.856 | 1.792 | 640 | 2.560 | 0 |
| Direkte Zuschreibung | 320 | 2.368 | 1.280 | 128 | 512 | 512 |
| Zuschreibung mit Enthaltung bei unverstandener Notiz | 192 | 2.496 | 768 | 0 | 0 | 1.024 |
| Strukturierte Verzeichnisreferenz | 448 | 2.496 | 1.792 | 0 | 0 | 0 |

Die Vollnamensuche ließ die vier Widerspruchsfälle je Widerspruchstyp sowie je vier bloße Zitate, Vorschläge und Verneinungen als Beleg gelten. Die direkte Zuschreibung enthielt sich bei allen vier direkt formulierten Widersprüchen. In allen vier gemischten Fällen erkannte sie nur die Namensbestätigung und löste je Profil 32 unbelegte Bindungen und 128 unbelegte Endauswahlen aus. Die strengere Variante erfüllte das Hauptkriterium mit 512 zusätzlichen belegten Endauswahlen gegenüber der Längenregel bei null unbelegten Bindungen und Auswahlen. Ihre 1.024 entgangenen belegbaren Auswahlen gegenüber der strukturierten Referenz verteilen sich gleichmäßig auf alleinstehende paraphrasierte Namensbestätigungen und direkte Namensbestätigungen neben harmlosen Zitaten.

Auf diesen vier Einschüben genügte eine fehlerfreie Teilmenge erkannter Zuschreibungen für die sichere Gesamtentscheidung nur, wenn der Auswerter auch seine Erkennungslücken berücksichtigte. Für eine höhere Abdeckung muss er unter anderem unterscheiden, ob eine zusätzliche Notiz ein bloßes Zitat oder eine zeitliche Einschränkung enthält. Die Notizen sind von Hand formuliert, die direkte Regel passt genau auf zwei kontrollierte Satzrahmen und der Versuch isoliert die Belegauswertung bei vorgegebenem Abruf und vorgegebener Zeitrichtung. Die Zahlen erlauben keine Schätzung für reale Verzeichnisse. Ein Lernmodell wurde in diesem Vergleich nicht geprüft.

## Reproduzierbarkeit

| `PYTHONHASHSEED` | Laufzeit in s | Spitzen-RSS in KiB |
| --- | ---: | ---: |
| 0 | 3,42 | 240.756 |
| 1 | 3,60 | 240.744 |

Die Standardausgaben waren bytegleich. SHA-256 der Standardausgabe `a6f66e4bd41ecb67e58180d5062e69a37904027861ca8362881c2833fe900159`. SHA-256 des Testkorpus `5d418911a029f96cb2a6c366077abc9beef85804f9e3f5e4dfcf9c87a9d68ca8` und des Vorgängerkorpus `e9fbd9c3817d7a98808b0cb514762d0b36876e36c459929174dd0af2312d25bd`. Der Auswerter gibt die Abweichungen je Notiz und die Zähler pro Profil aus.

Das Vorgängeraudit reproduzierte den dokumentierten Ausgabewert `4cf9af76a283eac81945f73858bd85c5da259cb61416c1ba797365b6061ac76c`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_source_directory_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
