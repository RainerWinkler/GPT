# RW‑10 · Automatische Satzgliedgrenzen bei Relativsätzen

## Festlegung vor dem Versuch

**Hypothese.** Ein einzelner kommapaariger Abschnitt nach der Ereignisreferenz lässt sich bei einleitendem Relativpronomen und Hilfsverb am Abschnittsende als Teil der Nominalphrase behandeln. Dadurch kann eine konservative Regel das erste Hilfsverb der Zeitangabe häufiger finden und die Fortsetzung einer indirekten Frage weiterhin erkennen. Pauschales Überspringen kann eine eingeschobene Bedingung übergehen und zu einer unbelegten Festlegung führen.

**Daten.** Die vier Minimalpaare des [Satzgliedgrenzenversuchs](2027-01-01-rw-10-sortierbahn-satzgliedgrenze.md) dienen der Entwicklung. Zwei neue synthetische Szenarien erhalten je drei Minimalpaare mit langer Nominalphrase. Die drei Fassungen haben dieselbe Grundform. Sie unterscheiden sich durch einen angehängten Relativsatz, einen selbstständigen Einschub nach dem Satzglied oder das Fehlen eines Einschubs. Innerhalb jedes Minimalpaars ändert sich nur die Position des Hilfsverbs der Zeitangabe. In der Festlegung steht es vor `nach`, in der fortgeführten `ob`-Frage am Ende. Die Einschübe außerhalb des Satzglieds beginnen einmal mit einem Artikel, einmal mit einer Verweisphrase ohne finites Verb. Zwei weitere Kontrollen je Szenario sind eine von einem vorangestellten Adverbialsatz abhängige Zeitangabe und eine direkte Frage. Eine festgestellte Gegenrichtung belegt jeweils den Widerruf. Alle Fassungen eines Szenarios bleiben im Transfersplit.

**Vergleich.** Die Handannotation gibt Aussagestatus und Richtung vor. Die fünf Textarme verwenden die konservative Satzbeginnregel, suchen das nächste Hilfsverb, überspringen ein beliebiges Kommapaar, überspringen ein Kommapaar mit Relativpronomen und Hilfsverb am Ende oder erhalten die genaue Grenze des ersten Satzglieds. Die beiden Kommaregeln überspringen höchstens einen Einschub nach der ersten Ereignisreferenz und vor `nach`. Die vorgegebene Satzgliedgrenze endet bei einem selbstständigen Einschub vor dessen öffnendem Komma. Sie liefert keine Analyse eines möglicherweise folgenden Einschubs. Alle Arme verwenden dieselben Ereignisse, dieselbe vorgegebene Zeitrichtung sowie denselben gezielten Abruf und dieselbe Titelprüfung.

**Erfolgskriterien.** Die Referenz muss 192 Festlegungs- und 320 Enthaltungspaare vollständig lösen. Die Relativsatzregel muss gegenüber der Satzbeginnregel zusätzliche belegte Endauswahlen erzielen und alle Enthaltungspaare lösen. Unbelegte Bindungen und unbelegte Endauswahlen müssen bei null liegen. Zusätzlich zählen wir nach Fassungsart gelöste Minimalpaare und prüfen einzeln, welche Kontrollen welchen Textarm begrenzen. Die Anzahl der Fassungen pro Profil erhöht die Abdeckung der Sortierbahnvarianten. Der sprachliche Transfer umfasst sechs Minimalpaare und vier Einzelkontrollen in zwei Szenarien.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Je Lauf gilt eine harte Grenze von 30 Sekunden mit zwei Sekunden Nachfrist. Zwei Hash-Seeds laufen nacheinander. Brich vor dem Transfervergleich ab, falls die Entwicklungsdaten, die kontrollierten Textänderungen oder die strukturierte Referenz den Prüfungen widersprechen.

## Reproduktion

Der [Auswerter](../rw10_sorter_relative_subject_audit.py) erzeugt die Minimalpaare aus dem [Transferkorpus](2027-01-01-rw-10-sortierbahn-relativsatzgrenze.json). Er verwendet die bisherigen Funktionen für Ereignisauflösung, Abruf und Titelprüfung. Die Grenzen ergeben sich aus der festgelegten Zuordnung der Einschübe im Korpus und werden beiden Seiten des jeweiligen Minimalpaars gleich zugewiesen.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relative_subject_audit.py
done
```
