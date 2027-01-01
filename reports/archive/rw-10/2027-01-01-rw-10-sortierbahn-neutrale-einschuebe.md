# RW‑10 · Neutrale Einschübe vor relativen Zeitangaben

## Festlegung vor dem Versuch

**Hypothese.** Eine enge Regel für selbstständige Quellen- und Berichtseinschübe findet den Beginn der Zeitfestlegung häufiger als die bisherige Relativsatzregel. Eine vorgegebene Markierung genau des neutralen Einschubs nutzt denselben restlichen Auswerter und zeigt, ob die Markierung für neu formulierte Einschübe genügt.

**Daten.** Die vier Fassungen mit selbstständigem Einschub und die zwei Bedingungskontrollen des [Vorgängers](2027-01-01-rw-10-sortierbahn-relativsatzgrenze.md) dienen der Entwicklung. Zwei neue synthetische Szenarien enthalten je vier Minimalpaare ohne Einschub, mit Relativsatz, mit selbstständigem Einschub bekannter Form und mit selbstständigem Einschub neuer Form. Pro Minimalpaar wandert allein das Hilfsverb der Zeitangabe von der Stelle direkt vor `nach` ans Satzende. Das unterscheidet eine eigenständige Festlegung und die Fortsetzung einer indirekten Frage. Pro Szenario gibt es zusätzlich drei nicht bestätigte Bedingungen und eine direkte Frage. Die Bedingungen verwenden je einen finiten Nebensatz mit einer neuen Einleitung, eine verblöse Präpositionalgruppe und eine verblöse Einschränkung mit demselben `laut`-Anfang wie einer der neutralen Entwicklungsfälle. Ein Satz mit ausdrücklich festgestellter Gegenrichtung belegt jeweils den Widerruf. Alle Fassungen eines Szenarios bleiben im Transfersplit. Der [Korpus](../../2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.json) weist Status und neutralen Einschub anhand der Fallart vorab zu.

**Vergleich.** Handannotierter Aussagestatus, Relativsatzregel, pauschales Überspringen und zwei Erweiterungen der Relativsatzregel. Die erste Erweiterung überspringt entweder `laut` mit genau einem alphabetischen Folgetoken oder die Form Artikel, Rollenwort, `hat das`, ein alphabetisches Wort und `vermerkt`. Die zweite Erweiterung überspringt genau den handmarkierten selbstständigen Einschub, dessen Wortfolge in beiden Seiten eines Minimalpaars gleich ist. Beide Erweiterungen prüfen danach mit derselben Regel auf das Hilfsverb vor `nach`. Alle Arme erhalten dieselben Ereignisse, handannotierten Zeitrichtungen, gezielten Klarstellungsabrufe und Titelprüfungen.

**Erfolgskriterien.** Die Statusreferenz muss 256 Festlegungs- und 512 Enthaltungspaare vollständig lösen. Auch der Arm mit vorgegebener Markierung soll alle Paare lösen. Die enge Textregel soll mehr belegte Endauswahlen erzielen als die Relativsatzregel und alle 512 Enthaltungspaare lösen. Unbelegte Bindungen und unbelegte Endauswahlen müssen bei beiden Erweiterungen bei null liegen. Zusätzlich zählen wir die gelösten Minimalpaare je Form und die Fehler je Bedingungstyp. Die sprachliche Stichprobe umfasst acht Minimalpaare und acht Einzelkontrollen in zwei Szenarien. Die zusätzlichen Sortierbahnvarianten messen Folgen für die Auswahlentscheidung.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Je Lauf gilt eine harte Grenze von 30 Sekunden mit zwei Sekunden Nachfrist. Zwei Hash-Seeds laufen nacheinander. Der Auswerter bricht vor dem Transfervergleich ab, falls Entwicklungsfälle, Kontrastprüfungen oder die Statusreferenz widersprüchlich sind.

## Reproduktion

Der [Auswerter](../../../rw10_sorter_neutral_aside_audit.py) erzeugt die Sortierbahnfassungen aus dem [Transferkorpus](../../2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.json). Er prüft die Verschiebung des Hilfsverbs und die identischen Zeitreferenzen auf beiden Seiten jedes Minimalpaars. Die Markierung liefert ausschließlich den Wortlaut neutraler selbstständiger Einschübe. Der Auswerter verwendet die jüngste Relativsatzregel und die bestehende Auswahlprüfung.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_neutral_aside_audit.py
done
```

## Hauptlauf auf KEKS

Vorab festgelegter Versuchsstand `64a12ed`. Hauptlauf mit `PYTHONHASHSEED=0` in 2,32 s bei 234.788 KiB Spitzen-RSS. Korpus-SHA-256 `06acbd99f9bdca7661258cb1a0911b5f45aa609e1ed4b13e8cdbd38abe78e719`. Die enge Textregel und die Handmarkierung trafen alle sechs Entwicklungsstatus. Die beiden älteren Regeln trafen je vier.

Im Transfer lieferten 24 Profile insgesamt 48 Rahmen und 1.536 Fassungen pro Arm. Jedes Profil enthielt 32 Fassungenpaare. Jede Fassung verwendete denselben gezielten Klarstellungsabruf. Bei allen Armen stimmten die Paarzahlen vor und nach Titelprüfung überein.

| Arm | Festlegungspaare / 256 | Enthaltungspaare / 512 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Entgangene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Handannotierter Aussagestatus | 256 | 512 | 1.024 | 0 | 0 | 0 |
| Relativsatzregel | 128 | 512 | 512 | 0 | 0 | 512 |
| Beliebiges Kommapaar | 256 | 320 | 1.024 | 192 | 768 | 0 |
| Enge Textregel | 192 | 512 | 768 | 0 | 0 | 256 |
| Vorgegebene Markierung | 256 | 512 | 1.024 | 0 | 0 | 0 |

Die enge Textregel erfüllte das Erfolgskriterium. Sie löste 6/8 Minimalpaare und gewann 256 belegte Endauswahlen gegenüber der Relativsatzregel. Hinzu kamen die Einschübe `laut Übergabebuch` und `der Messtechniker hat das Kürzel vermerkt`. Die Festlegungen mit `der Stempel liegt bei` und `zur Orientierung ist die Seitenzahl markiert` blieben offen. Die Handmarkierung löste auch diese beiden Paare und gewann so weitere 256 belegte Endauswahlen. Für diese Fälle genügte es folglich, den neutralen Einschub zu erkennen. Danach konnte dieselbe Hilfsverbregel den Aussagestatus bestimmen.

Pauschales Überspringen löste alle acht Minimalpaare und las alle sechs eingeschobenen Bedingungen als Festlegungen. Jeder Bedingungsfehler führte zu 32 unbelegten Bindungen und 128 unbelegten Endauswahlen. Das betraf auch beide Einschränkungen mit `laut`. Die enge Regel wies diese ab, weil mehr als ein Wort auf `laut` folgte. Ob sich neutrale und einschränkende Quellenangaben bei gleicher Länge unterscheiden lassen, bleibt offen.

Die Anzahl der Sortierbahnfassungen misst die Auswirkung der wenigen Sprachentscheidungen auf Bindung und Endauswahl. Der sprachliche Transfer beruht auf zwei handkonstruierten Szenarien und einem Kommapaar pro Einschub. Abruf, Ereignisse und Zeitrichtung waren vorgegeben. Gemessen wurde die Bestimmung des Aussagestatus in dieser Konstruktion.

## Reproduzierbarkeit

Die beiden seriellen Läufe mit `PYTHONHASHSEED=0` und `PYTHONHASHSEED=1` ergaben identische Standardausgaben mit SHA-256 `4e2d28f43ef062141e1515e21d8be1c8074fdcbcf69ea7d9306fee1bb1e9a6d3`. Der zweite Lauf dauerte 2,23 s bei 234.824 KiB Spitzen-RSS. Das Vorgängeraudit reproduzierte unter Seed 0 seinen dokumentierten Ausgabewert `c84062aecb3dda2ed0bc1c5490b1b8260ef632e4bf9f597732f77d7d50832d2b`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
set -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relative_subject_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Die beiden neu formulierten neutralen Einschübe und die sechs Bedingungen können als Entwicklungsfälle dienen. Frische Gegenpaare sollen mit `laut` beginnen, möglichst gleich lang sein und sich in ihrer Funktion unterscheiden. Eine längere neutrale Quellenangabe soll ebenso vorkommen wie eine ähnlich lange Einschränkung der Zeitangabe. Damit lässt sich eine Regel für sprachliche Merkmale gegen eine reine Längenregel und die vorgegebene Markierung prüfen. Zu messen sind zusätzliche belegte Endauswahlen und jede unbelegte Bindung oder Endauswahl.
