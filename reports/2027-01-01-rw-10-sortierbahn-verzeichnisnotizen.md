# RW‑10 · Quellenbelege in freien Verzeichnisnotizen

## Festlegung vor dem Versuch

**Hypothese.** Eine einfache Zuschreibungsregel unterscheidet bestätigte Quellennamen von Zitaten, Vorschlägen und verneinten Zuschreibungen. Wenn bei mehreren Notizen eine unbekannte Formulierung einen Widerspruch ausdrückt, genügt es für eine sichere Endauswahl nicht, nur die erkannten Zuschreibungen abzugleichen. Die Enthaltung bei unverstandenen Notizen soll falsche Freigaben verhindern und kann auch belegbare Auswahlen kosten.

**Daten und Soll.** Zwei neue synthetische Szenarien mit je zwei mehrdeutigen Einschüben. Je Szenario enthält einer bloßes `bei`, der andere eine bekannte Einschränkungsform. Für jeden Einschub bleibt der Wortlaut in elf Verzeichnisständen gleich. Das Soll je Notiz ist aus der vorab festgelegten Lesart bestimmt: Bestätigung des langen Namens, kurze Quelle mit ausdrücklich zur Zeitangabe gehörender Restphrase oder keine solche Zuschreibung. Die Einzelnotizen umfassen beide Lesarten in direkter und paraphrasierter Sprache sowie Zitat, Vorschlag und Verneinung. Drei Mehrnotizfälle kombinieren eine direkte Namensbestätigung jeweils mit einer direkten Bedingung, einer paraphrasierten Bedingung oder einem Zitat. Im elften Fall fehlt ein passender Eintrag. Alle Verzeichnisse enthalten einen Namensbeleg unter einer fremden Klausel. Das Soll für die Feststellungsform lautet nur bei bestätigtem Langnamen, auch mit zusätzlichem Zitat, auf Festlegung. Die [Testdaten](2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.json) enthalten die wörtlichen Notizen und die beiden möglichen Grenzen. Je Zustand gibt es eine Kontrolle mit nachgestelltem Hilfsverb. Weitere Kontrollen je Szenario sind eine direkte Frage, eine Aussage ohne Einschub und eine Feststellung in Gegenrichtung.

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
