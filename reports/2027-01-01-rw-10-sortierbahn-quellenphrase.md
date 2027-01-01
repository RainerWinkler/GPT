# RW‑10 · Grenze der Quellenphrase bei `laut`

## Festlegung vor dem Versuch

**Hypothese.** Eine handannotierte syntaktische Quellengrenze erschließt zusätzliche Zeitfestlegungen. Die Regel akzeptiert einen kommagetrennten Einschub, wenn die von `laut` eingeleitete Quellenphrase den gesamten Einschub ausfüllt. `bei` innerhalb der Phrase soll dabei verwendbar bleiben. Zusätzliche Wörter außerhalb der Phrase führen zur Enthaltung; ein neutraler Zusatz prüft deren Kosten.

**Daten.** Alle 20 `laut`-Satzrahmen des [Quelleneinschubversuchs](2027-01-01-rw-10-sortierbahn-quelleneinschuebe.md) dienen als Entwicklungskontrolle. Zwei frische synthetische Szenarien bleiben vollständig im Transfer. Je Szenario gibt es fünf Minimalpaare mit verschobenem Hilfsverb: ohne Einschub, mit kurzer Quellenphrase, mit internem `nur bei` oder `ausschließlich bei`, mit internem bloßem `bei` und mit einem zusätzlichen neutralen Ausdruck vor der Quellenphrase. Drei Einschübe enthalten eine unbestätigte Bedingung, einmal nach der Quellenphrase mit bloßem `bei`, einmal danach mit bekannter Wortfolge und einmal davor. Die langen Einschübe haben jeweils acht Tokens. Eine direkte Frage und eine Feststellung in Gegenrichtung dienen als Kontrollen. Die [Testdaten](2027-01-01-rw-10-sortierbahn-quellenphrase.json) geben für jeden `laut`-Einschub Beginn und exklusives Ende der Quellenphrase im Einschub an. Die Markierung beruht auf der syntaktischen Zugehörigkeit zu `laut` und gilt für beide Hilfsverbpositionen. Die Kategorien des Korpus legen die Sollwerte fest.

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
