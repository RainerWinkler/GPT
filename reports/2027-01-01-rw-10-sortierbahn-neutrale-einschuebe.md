# RW‑10 · Neutrale Einschübe vor relativen Zeitangaben

## Festlegung vor dem Versuch

**Hypothese.** Eine enge Regel für selbstständige Quellen- und Berichtseinschübe findet den Beginn der Zeitfestlegung häufiger als die bisherige Relativsatzregel. Eine vorgegebene Markierung genau des neutralen Einschubs nutzt denselben restlichen Auswerter und zeigt, ob die Markierung für neu formulierte Einschübe genügt.

**Daten.** Die vier Fassungen mit selbstständigem Einschub und die zwei Bedingungskontrollen des [Vorgängers](2027-01-01-rw-10-sortierbahn-relativsatzgrenze.md) dienen der Entwicklung. Zwei neue synthetische Szenarien enthalten je vier Minimalpaare ohne Einschub, mit Relativsatz, mit selbstständigem Einschub bekannter Form und mit selbstständigem Einschub neuer Form. Pro Minimalpaar wandert allein das Hilfsverb der Zeitangabe von der Stelle direkt vor `nach` ans Satzende. Das unterscheidet eine eigenständige Festlegung und die Fortsetzung einer indirekten Frage. Pro Szenario gibt es zusätzlich drei nicht bestätigte Bedingungen und eine direkte Frage. Die Bedingungen verwenden je einen finiten Nebensatz mit einer neuen Einleitung, eine verblöse Präpositionalgruppe und eine verblöse Einschränkung mit demselben `laut`-Anfang wie einer der neutralen Entwicklungsfälle. Ein Satz mit ausdrücklich festgestellter Gegenrichtung belegt jeweils den Widerruf. Alle Fassungen eines Szenarios bleiben im Transfersplit. Der [Korpus](2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.json) weist Status und neutralen Einschub anhand der Fallart vorab zu.

**Vergleich.** Handannotierter Aussagestatus, Relativsatzregel, pauschales Überspringen und zwei Erweiterungen der Relativsatzregel. Die erste Erweiterung überspringt entweder `laut` mit genau einem alphabetischen Folgetoken oder die Form Artikel, Rollenwort, `hat das`, ein alphabetisches Wort und `vermerkt`. Die zweite Erweiterung überspringt genau den handmarkierten selbstständigen Einschub, dessen Wortfolge in beiden Seiten eines Minimalpaars gleich ist. Beide Erweiterungen prüfen danach mit derselben Regel auf das Hilfsverb vor `nach`. Alle Arme erhalten dieselben Ereignisse, handannotierten Zeitrichtungen, gezielten Klarstellungsabrufe und Titelprüfungen.

**Erfolgskriterien.** Die Statusreferenz muss 256 Festlegungs- und 512 Enthaltungspaare vollständig lösen. Auch der Arm mit vorgegebener Markierung soll alle Paare lösen. Die enge Textregel soll mehr belegte Endauswahlen erzielen als die Relativsatzregel und alle 512 Enthaltungspaare lösen. Unbelegte Bindungen und unbelegte Endauswahlen müssen bei beiden Erweiterungen bei null liegen. Zusätzlich zählen wir die gelösten Minimalpaare je Form und die Fehler je Bedingungstyp. Die sprachliche Stichprobe umfasst acht Minimalpaare und acht Einzelkontrollen in zwei Szenarien. Die zusätzlichen Sortierbahnvarianten messen Folgen für die Auswahlentscheidung.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Je Lauf gilt eine harte Grenze von 30 Sekunden mit zwei Sekunden Nachfrist. Zwei Hash-Seeds laufen nacheinander. Der Auswerter bricht vor dem Transfervergleich ab, falls Entwicklungsfälle, Kontrastprüfungen oder die Statusreferenz widersprüchlich sind.

## Reproduktion

Der [Auswerter](../rw10_sorter_neutral_aside_audit.py) erzeugt die sortierten Fassungen aus dem [Transferkorpus](2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.json). Er prüft die Verschiebung des Hilfsverbs und die identischen Zeitreferenzen auf beiden Seiten jedes Minimalpaars. Die Markierung liefert ausschließlich den Wortlaut neutraler selbstständiger Einschübe. Der Auswerter verwendet die jüngste Relativsatzregel und die bestehende Auswahlprüfung.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_neutral_aside_audit.py
done
```
