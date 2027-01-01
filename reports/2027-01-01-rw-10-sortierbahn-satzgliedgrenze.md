# RW‑10 · Satzgliedgrenzen in relativen Zeitangaben

## Festlegung vor dem Versuch

**Hypothese.** Die Grenze des vorangestellten Satzglieds hilft, bei langer Nominalphrase eine selbstständige Zeitfestlegung von einer fortgeführten `ob`-Frage zu unterscheiden. Die Suche nach dem nächsten Hilfsverb kann auf das Verb eines eingeschobenen Relativsatzes treffen und damit eine offene Zeitangabe als Festlegung behandeln.

**Daten und Vergleich.** Die beiden langen Nominalphrasen aus dem [Vorgängerkorpus](2027-01-01-rw-10-sortierbahn-zeitkoordination.json) dienen der Entwicklung. Der [Transferkorpus](2027-01-01-rw-10-sortierbahn-satzgliedgrenze.json) enthält zwei neue synthetische Szenarien. Jedes Szenario hat ein Minimalpaar mit langer Nominalphrase und ein zweites mit genau einem zusätzlichen Relativsatz. Innerhalb jedes Paars wechselt nur die Position des Hilfsverbs der Zeitangabe. Wortbestand, Satzzeichen, Richtung und markiertes Satzglied bleiben gleich. Eine kurze Festlegung, eine gemeinsame Bedingung und eine direkte Frage dienen je Szenario als Kontrollen. Eine festgestellte Gegenrichtung belegt jeweils den Widerruf. Alle Fassungen eines Szenarios bleiben im Transfersplit.

Die Referenz erhält den Aussagestatus und die Zeitrichtung per Handannotation. Die Textarme übernehmen die konservative Satzbeginnregel unverändert, erweitern sie um das nächste Hilfsverb oder erhalten die exakte Grenze des ersten Satzglieds als Eingabe. Beide Erweiterungen verwenden dieselben Bedingungen für den linken Teilsatz und für die Stellung des Hilfsverbs vor `nach`. In der Handannotation tragen beide Seiten eines Paars dieselbe Grenze. Die Grenze allein liefert daher kein Ziellabel für den Kontrast. Ereigniszuordnung, Zeitrichtung, Abruf und Titelprüfung sind für alle Arme identisch.

**Erfolgskriterien.** Die strukturierte Referenz muss 192 Festlegungs- und 256 Enthaltungspaare vollständig lösen. Der Arm mit vorgegebener Satzgliedgrenze muss gegenüber der Satzbeginnregel zusätzliche belegte Endauswahlen erzielen und alle Enthaltungspaare korrekt behandeln. Unbelegte Bindungen und unbelegte Endauswahlen müssen bei null liegen. Zusätzlich zählen wir nach Relativsatz getrennt, auf welcher Seite eines Minimalpaars die Regeln scheitern, und prüfen die beiden kurzen Festlegungen separat.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Je Lauf gilt eine harte Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Abbruch vor dem Regelvergleich, falls die Entwicklungsdaten, die kontrollierten Textänderungen oder die strukturierte Referenz den Prüfungen widersprechen. Die zwei Hash-Seeds werden nacheinander ausgeführt.

## Reproduktion

Der [Auswerter](../rw10_sorter_subject_boundary_audit.py) nutzt die bisherigen Funktionen für Ereignisauflösung, Abruf und Titelprüfung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_subject_boundary_audit.py
done
```
