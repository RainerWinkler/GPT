# RW‑10 · Gleich lange Quellenangaben mit unterschiedlicher Funktion

## Festlegung vor dem Versuch

**Hypothese.** Die aus Entwicklungsfällen bekannte Wortfolge `nur bei` oder `ausschließlich bei` reicht aus, um längere neutrale `laut`-Angaben häufiger zu nutzen, ohne eine bedingte Zeitangabe als Festlegung zu lesen. Gleich lange Bedingungen mit und ohne diese Wortfolgen prüfen die Übertragbarkeit. Neutrale Angaben mit `nur` oder `ausschließlich` innerhalb der Nominalgruppe prüfen die Bindung der Wortfolge.

**Daten.** Zwei neue synthetische Szenarien bleiben vollständig im Transfersplit. Jedes enthält ein Minimalpaar ohne Einschub, eines mit kurzer Quellenangabe und je eines mit sieben und acht Einschubtokens einschließlich `laut`. In jedem Minimalpaar verschiebt sich nur das Hilfsverb. Die Fassung mit Hilfsverb direkt vor `nach` stellt die Zeitangabe fest. Die Fassung mit Hilfsverb am Satzende lässt sie offen. Zu jedem langen neutralen Einschub gibt es im selben Satzrahmen zwei gleich lange Bedingungen. Eine verwendet eine bekannte Wortfolge, die andere eine andere Bedingungsform. Bei beiden bleibt die Zeitangabe offen, weil die Bedingung im Dokument nicht bestätigt wird. Eine direkte Frage pro Szenario und ein feststellender Satz in Gegenrichtung dienen als Kontrollen. Die Fallkategorien im [Korpus](../../2027-01-01-rw-10-sortierbahn-quelleneinschuebe.json) legen die Sollwerte fest. Entwicklungsdaten sind die beiden zuvor verpassten neutralen Einschübe mit ihren Fragefassungen und die sechs Bedingungsfälle aus dem [Einschubversuch](2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.md).

**Vergleich.** Der direkte Status aus der Annotation prüft Referenz und Auswahlkette. Die vorhandene Regel lässt bei `laut` genau ein alphabetisches Folgetoken zu. Die erweiterte Längenregel erlaubt bis zu sieben alphabetische Folgetokens. Der Merkmalsarm verwendet dieselbe Länge und schließt die beiden aus den `laut`-Entwicklungsfällen bekannten Wortfolgen `nur bei` und `ausschließlich bei` aus. Die vorgegebene Markierung liefert den neutralen Einschub in beiden Hälften eines Minimalpaars nach demselben Kriterium. Alle Arme verwenden den vorhandenen Filter für den Satzbeginn nach dem Einschub, denselben gezielten Dokumentabruf und dieselbe handannotierte Zeitrichtung.

**Erfolgskriterien.** Statusreferenz und Markierung sollen alle 256 Festlegungs- und 576 Enthaltungspaare lösen. Der Merkmalsarm soll gegenüber der vorhandenen Längenregel zusätzliche belegte Endauswahlen erzielen, alle 576 Enthaltungspaare lösen und null unbelegte Bindungen und Endauswahlen liefern. Gezählt werden außerdem die gelösten acht Minimalpaare und die offenen Bedingungen nach Form. Die 32 Fassungenpaare je Profil messen die Folgen für Auswahl und Enthaltung. Die sprachliche Stichprobe umfasst zwei Szenarien, acht Minimalpaare und acht Bedingungen.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS je Lauf, Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Zwei Hash-Seeds laufen nacheinander. Der Auswerter bricht bei ungleichen Paarlängen, abweichenden Satzrahmen, fehlerhaften Entwicklungsreferenzen oder Fehlern der strukturierten Referenz ab.

## Reproduktion

Der [Auswerter](../../../rw10_sorter_source_aside_audit.py) verwendet dieselben Generatoren für Satzrahmen und Sortierbahnvarianten wie der Einschubversuch.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_source_aside_audit.py
done
```

## Vorprüfung

Der erste Lauf von `9c1853a` brach nach 1,83 s in der Entwicklungsprüfung ab. Die Tokenisierung faltet `ausschließlich` zu `ausschliesslich`. Die Merkmalsregel verglich mit der ursprünglichen Schreibweise und ließ dadurch eine bekannte Bedingung passieren. Dieselbe Normalisierung gilt nun für Text und Wortfolge. Der Abbruch lag vor dem Transferlauf. Die geplanten Fälle, Regeln und Erfolgskriterien gelten für den Wiederholungsversuch.

## Hauptlauf auf KEKS

Der korrigierte Lauf mit `PYTHONHASHSEED=0` dauerte 1,88 s bei 234.984 KiB Spitzen-RSS. Korpus-SHA-256 `87029de70ec4ed9e4b5e0d535c83912ee7eda9b8c326bebc75ec70d4c14df114`. In der Entwicklung las die erweiterte Längenregel beide `laut`-Bedingungen als Festlegungen. Die Merkmalsregel enthielt sich in beiden Fällen. Nur die vorgegebene Markierung erschloss die zwei neutralen Entwicklungsfälle außerhalb der `laut`-Form.

Im Transfer lieferten 26 Profile insgesamt 52 Satzrahmen und 1.664 Sortierbahnfassungen je Arm. Je Profil entstanden 32 Fassungenpaare. Jede Fassung verwendete denselben gezielten Dokumentabruf. Bei allen Armen stimmten die Paarzahlen vor und nach der Titelprüfung überein.

| Arm | Festlegungspaare / 256 | Enthaltungspaare / 576 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Entgangene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Handannotierter Aussagestatus | 256 | 576 | 1.024 | 0 | 0 | 0 |
| Vorhandene Längenregel | 128 | 576 | 512 | 0 | 0 | 512 |
| Erweiterte Längenregel | 256 | 320 | 1.024 | 256 | 1.024 | 0 |
| Merkmalsregel | 256 | 448 | 1.024 | 128 | 512 | 0 |
| Vorgegebene Markierung | 256 | 576 | 1.024 | 0 | 0 | 0 |

Die Merkmalsregel löste 8/8 Minimalpaare und gewann 512 belegte Endauswahlen. Die vier bekannten Bedingungsformen erkannte sie in beiden Längengruppen. Die neutralen Fälle mit `ausschließlich intern` und `nur intern` blieben nutzbar. Die vier anderen Bedingungen mit `vorbehaltlich`, `im Fall`, `unter der Voraussetzung` und bloßem `bei` las die Regel als Festlegungen. Jede verursachte 32 unbelegte Bindungen und 128 unbelegte Endauswahlen. Das Sicherheitskriterium ist damit verfehlt. Die erweiterte Längenregel las alle acht Bedingungen als Festlegungen. Länge allein reicht in diesen Gegenproben folglich nicht zur Unterscheidung.

Mit vorgegebener Markierung löste die nachgelagerte Hilfsverbregel alle Paare. Die Markierung beruht auf einer menschlichen Zuordnung. In beiden Seiten eines Minimalpaars ist sie gleich. Der Versuch zeigt den Nutzen dieser Information für zwei synthetische Szenarien unter festem Abruf und vorgegebener Zeitrichtung. Die vielen Sortierbahnvarianten messen Folgen der acht Bedingungsentscheidungen. Die Übertragbarkeit auf offene Dokumentbestände bleibt ungeprüft.

## Reproduzierbarkeit

Die Läufe mit `PYTHONHASHSEED=0` und `PYTHONHASHSEED=1` ergaben identische Standardausgaben mit SHA-256 `1b3cff24bda43891f1f776cf3be41b6cc00581e52c331dd2758f1a4fdf4acb9f`. Der zweite Lauf dauerte 1,98 s bei 234.728 KiB Spitzen-RSS. Das Vorgängeraudit reproduzierte unter Seed 0 seinen dokumentierten Ausgabewert `4e2d28f43ef062141e1515e21d8be1c8074fdcbcf69ea7d9306fee1bb1e9a6d3`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_neutral_aside_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Alle `laut`-Fälle dieses Versuchs können als Entwicklungsdaten dienen. Auf neuen Szenarien lässt sich prüfen, ob eine Markierung allein der von `laut` abhängigen Quellenphrase genügt. Die Markierung soll die Grenze der Quellenphrase angeben und unabhängig vom Aussagestatus erstellt werden. Verglichen werden die vorhandene Merkmalsregel, eine Regel mit dieser Quellengrenze und die Markierung des gesamten neutralen Einschubs. Hilfreiche Kontrollen sind Angaben mit `bei` innerhalb der Quellenphrase und Bedingungen mit `bei` außerhalb der Quellenphrase. Die Quellengrenze soll zusätzliche belegte Endauswahlen gegenüber der engen Längenregel ermöglichen und unbelegte Bindungen und Endauswahlen bei null halten.
