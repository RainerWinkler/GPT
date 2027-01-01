# RW‑10 · Automatische Satzgliedgrenzen bei Relativsätzen

## Festlegung vor dem Versuch

**Hypothese.** Ein einzelner kommapaariger Abschnitt nach der Ereignisreferenz lässt sich bei einleitendem Relativpronomen und Hilfsverb am Abschnittsende als Teil der Nominalphrase behandeln. Dadurch kann eine konservative Regel das erste Hilfsverb der Zeitangabe häufiger finden und die Fortsetzung einer indirekten Frage weiterhin erkennen. Pauschales Überspringen kann eine eingeschobene Bedingung übergehen und zu einer unbelegten Festlegung führen.

**Daten.** Die vier Minimalpaare des [Satzgliedgrenzenversuchs](2027-01-01-rw-10-sortierbahn-satzgliedgrenze.md) dienen der Entwicklung. Zwei neue synthetische Szenarien erhalten je drei Minimalpaare mit langer Nominalphrase. Die drei Fassungen haben dieselbe Grundform. Sie unterscheiden sich durch einen angehängten Relativsatz, einen selbstständigen Einschub nach dem Satzglied oder das Fehlen eines Einschubs. Innerhalb jedes Minimalpaars ändert sich nur die Position des Hilfsverbs der Zeitangabe. In der Festlegung steht es vor `nach`, in der fortgeführten `ob`-Frage am Ende. Die Einschübe außerhalb des Satzglieds beginnen einmal mit einem Artikel, einmal mit einer Verweisphrase ohne finites Verb. Zwei weitere Kontrollen je Szenario sind eine von einem vorangestellten Adverbialsatz abhängige Zeitangabe und eine direkte Frage. Eine festgestellte Gegenrichtung belegt jeweils den Widerruf. Alle Fassungen eines Szenarios bleiben im Transfersplit.

**Vergleich.** Die Handannotation gibt Aussagestatus und Richtung vor. Die fünf Textarme verwenden die konservative Satzbeginnregel, suchen das nächste Hilfsverb, überspringen ein beliebiges Kommapaar, überspringen ein Kommapaar mit Relativpronomen und Hilfsverb am Ende oder erhalten die genaue Grenze des ersten Satzglieds. Die beiden Kommaregeln überspringen höchstens einen Einschub nach der ersten Ereignisreferenz und vor `nach`. Die vorgegebene Satzgliedgrenze endet bei einem selbstständigen Einschub vor dessen öffnendem Komma. Sie liefert keine Analyse eines möglicherweise folgenden Einschubs. Alle Arme verwenden dieselben Ereignisse, dieselbe vorgegebene Zeitrichtung sowie denselben gezielten Abruf und dieselbe Titelprüfung.

**Erfolgskriterien.** Die Referenz muss 192 Festlegungs- und 320 Enthaltungspaare vollständig lösen. Die Relativsatzregel muss gegenüber der Satzbeginnregel zusätzliche belegte Endauswahlen erzielen und alle Enthaltungspaare lösen. Unbelegte Bindungen und unbelegte Endauswahlen müssen bei null liegen. Zusätzlich zählen wir nach Fassungsart gelöste Minimalpaare und prüfen einzeln, welche Kontrollen welchen Textarm begrenzen. Die Anzahl der Fassungen pro Profil erhöht die Abdeckung der Sortierbahnvarianten. Der sprachliche Transfer umfasst sechs Minimalpaare und vier Einzelkontrollen in zwei Szenarien.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Je Lauf gilt eine harte Grenze von 30 Sekunden mit zwei Sekunden Nachfrist. Zwei Hash-Seeds laufen nacheinander. Brich vor dem Transfervergleich ab, falls die Entwicklungsdaten, die kontrollierten Textänderungen oder die strukturierte Referenz den Prüfungen widersprechen.

## Reproduktion

Der [Auswerter](../../../rw10_sorter_relative_subject_audit.py) erzeugt die Minimalpaare aus dem [Transferkorpus](../../2027-01-01-rw-10-sortierbahn-relativsatzgrenze.json). Er verwendet die bisherigen Funktionen für Ereignisauflösung, Abruf und Titelprüfung. Die Grenzen ergeben sich aus der festgelegten Zuordnung der Einschübe im Korpus und werden beiden Seiten des jeweiligen Minimalpaars gleich zugewiesen.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relative_subject_audit.py
done
```

## Hauptlauf auf KEKS

Vorab festgelegter Versuchsstand `58f8ae1`. Hauptlauf mit `PYTHONHASHSEED=0` in 1,99 s bei 234.424 KiB Spitzen-RSS. Korpus-SHA-256 `0475a1c5baddcf11fda023ce4886ab5a646a470530483eb6fbe3fbb1beee3575`. Die beiden Kommaregeln und die vorgegebene Grenze trafen 8/8 Entwicklungsstatus. Die Satzbeginnregel traf 4/8, die Hilfsverbsuche 6/8.

Im Transfer lieferten 16 Profile insgesamt 32 Rahmen und 1.024 Fassungen je Vergleichsarm. Je Profil gab es 32 Fassungenpaare. Jede Fassung verwendete denselben gezielten Klarstellungsabruf. Bei allen Armen stimmten die Paarzahlen vor und nach Titelprüfung überein.

| Arm | Festlegungspaare / 192 | Enthaltungspaare / 320 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Entgangene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Handannotation | 192 | 320 | 768 | 0 | 0 | 0 |
| Konservative Satzbeginnregel | 0 | 320 | 0 | 0 | 0 | 768 |
| Nächstes Hilfsverb | 192 | 160 | 768 | 160 | 640 | 0 |
| Beliebiges Kommapaar | 192 | 256 | 768 | 64 | 256 | 0 |
| Relativpronomen und Hilfsverb | 128 | 320 | 512 | 0 | 0 | 256 |
| Vorgegebene Satzgliedgrenze | 128 | 320 | 512 | 0 | 0 | 256 |

Die Relativsatzregel erfüllt das vorab festgelegte Erfolgskriterium. Sie löste beide Minimalpaare ohne Einschub und beide mit Relativsatz vollständig. Die Festlegungsseiten mit selbstständigen Einschüben `der Anlagenwart hat das ausdrücklich vermerkt` und `laut Randnotiz` blieben offen. Die vorgegebene Satzgliedgrenze endete vor diesen Einschüben und verpasste dieselben 256 belegbaren Endauswahlen.

Pauschales Überspringen löste alle sechs Minimalpaare. Es behandelte beide `sofern`-Zeitangaben als Festlegungen und erzeugte je 32 unbelegte Bindungen und 128 unbelegte Endauswahlen. Die Hilfsverbsuche machte dieselben Fehler und las zusätzlich zwei offene Zeitangaben mit Relativsatz und eine mit selbstständigem Einschub als festgelegt. Alle Arme behandelten beide direkten Fragen korrekt.

Die kontrollierten Kontraste zeigen, welchen Beitrag die enge Regel im gegebenen Format leistet. Ein Relativsatz mit einleitendem Pronomen und abschließendem Hilfsverb ließ sich in beiden neuen Szenarien erkennen. Die beiden Fehlerfälle bei selbstständigen Einschüben zeigen, dass die Grenze der Nominalphrase allein den Beginn des übrigen Teilsatzes nicht markiert. Der Versuch erfasst ein Kommapaar vor `nach`, sechs Minimalpaare, zwei Bedingungskontrollen mit demselben Marker und zwei direkte Fragen. Für verschachtelte Einschübe, lexikalische Verben am Relativsatzende und andere Wege zum Beleg gibt es hier keine Messung.

## Reproduzierbarkeit

Die beiden seriellen Läufe mit `PYTHONHASHSEED=0` und `PYTHONHASHSEED=1` ergaben identische Standardausgaben mit SHA-256 `c84062aecb3dda2ed0bc1c5490b1b8260ef632e4bf9f597732f77d7d50832d2b`. Der zweite Lauf dauerte 1,90 s bei 234.296 KiB Spitzen-RSS. Das Vorgängeraudit reproduzierte unter Seed 0 seinen dokumentierten Ausgabewert `e1c29415db0ae4465294a374e79a0c307121b839a2ffe07924a21052914cbf4e`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
set -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_subject_boundary_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Die vier Fassungen mit selbstständigem Einschub und die zwei Bedingungskontrollen gehen in die Entwicklung ein. Die nächste Prüfung vergleicht eine vorgegebene Markierung neutraler Einschübe und eine enge Textregel mit der Relativsatzregel. Neue Bedingungseinleitungen prüfen, inwieweit die Entscheidung auf den bisher verwendeten Marker `sofern` übertragbar ist. Abruf und Richtung bleiben fest. Erfolg sind zusätzliche belegte Auswahlen mit neutralen Einschüben bei null unbelegten Bindungen und Endauswahlen.
