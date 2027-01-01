# RW‑10 · Lernpilot zur Rolle von Verzeichnisnotizen

## Festlegung vor dem Versuch

**Hypothese.** Ein kleiner Klassifikator kann aus dem Satzkontext einer Notiz lernen, ob sie den langen Quellennamen bestätigt, eine zeitliche Einschränkung belegt oder den Wortlaut lediglich erwähnt. Eine Erweiterung der strengen Zuschreibungsregel um diese Klassifikation soll auf unbekannten Szenarien und Satzrahmen mehr belegte Entscheidungen ermöglichen. Besonders aussagekräftig sind die Verzeichnisstände mit derselben direkten Bestätigung neben einem harmlosen Zitat oder neben einer paraphrasierten Einschränkung.

**Daten und Soll.** Die zwei Szenarien des [Notizenaudits](2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.md) liefern nur die zitierten Spannen für trainierte und kalibrierte Satzrahmen. Acht Lernrahmen und vier Kalibrierungsrahmen je Rolle werden auf die zwei Einschübe jeweils eines Szenarios angewandt. Die beiden neuen Testszenarien verwenden die elf Verzeichnisstände des Audits. Pro Einschub kommen neben den zwei direkten Standardrahmen fünf neue Notizen zum Einsatz, darunter Namensparaphrase, Bedingungsparaphrase, Zitat, Vorschlag und Verneinung. Die Rolle jeder Notiz ist vorab annotiert und die Sollentscheidungen bleiben beim Auswerten unabhängig von den Vorhersagen. Die direkten Standardrahmen bleiben eine gemeinsame Regelabkürzung. Der Klassifikator bekommt sie weder im Training noch bei der Kalibrierung zu sehen. Für die neu formulierten Notizen sind Szenarien und komplette delexikalisierte Satzrahmen getrennt. Auch Kontrollbeispiele mit mehreren Zitaten kommen vor, damit die Zitatanzahl alleine die Rolle nicht festlegt.

**Vergleich und Kalibrierung.** Dreiweg-Logistikregression auf binären Wort-Unigrammen und -Bigrammen des Notiztexts mit maskierten Zitaten. Das Vokabular stammt ausschließlich aus den Lernrahmen. Die Regel verarbeitet die beiden direkten Standardrahmen weiterhin zuerst. Für andere Notizen liefert das Modell oberhalb einer Schwelle eine der drei Rollen. Der bestehende Zerlegungsabgleich erhält nur wörtlich passende zitierte Spannen. Eine unbekannte Rolle oder unpassende Spanne blockiert die Freigabe. Eine sicher als bloße Erwähnung klassifizierte Notiz darf bei der Zusammenführung übersprungen werden. Verglichen werden die strenge Regel, der Hybrid, derselbe Hybrid mit alleiniger Zitatanzahl als Kontrollmerkmal und die strukturierte Verzeichnisreferenz. Abrufschlüssel, mögliche zitierte Textspannen, Zeitrichtung, Vertauschungsprüfung und Sortierbahn-Auswertung bleiben gleich. Die beiden Klassifikatoren nutzen getrennt die jeweils kleinste Schwelle mit maximaler Zahl korrekter akzeptierter Kalibrierungsbeispiele unter der Bedingung null falsch akzeptierter Rollen. Schwellenkandidaten sind 0,50, 0,60, 0,70, 0,80, 0,90, 0,95, 0,99 und die Enthaltung bei jeder nicht direkt erkannten Notiz. Die Kalibrierung erfolgt vor der Testauswertung und verwendet keine Testzähler.

**Erfolgskriterien.** Auf 92 Profilen mit je 32 Paaren soll die strukturierte Referenz alle 448 Festlegungs- und 2.496 Enthaltungspaare korrekt lösen. Der Hybrid soll gegenüber der strengen Regel belegte Endauswahlen hinzugewinnen und in sämtlichen Profilen null unbelegte Bindungen und Endauswahlen erreichen. Der Zitatanzahlarm prüft, ob ein etwaiger Gewinn allein mit der Form der Zitate erreichbar ist. Die rollenspezifischen Fehler und Enthaltungen werden auf den 20 neuen Notizen zusätzlich einzeln ausgewiesen. Die vervielfachten Sortierbahnprofile sind keine unabhängigen Sprachbeispiele. Das Ergebnis gilt für den vorliegenden synthetischen Test.

**Ressourcen und Abbruch.** 48 Lern- und 24 Kalibrierungsbeispiele, je 100 Vollbatch-Schritte mit AdamW und Lernrate 0,03, lineare Gewichte und Bias zu Beginn null. Ein CPU-Thread, zwei aufeinanderfolgende Läufe mit unterschiedlichen Python-Hash-Seeds. Erwartet unter 20 Sekunden und 768 MiB Spitzen-RSS je Lauf, Zeitgrenze 45 Sekunden plus zwei Sekunden Nachfrist. Abbruch bei fehlerhafter Split-, Fall- oder Referenzprüfung. Verfehlte Lernkriterien werden dokumentiert. Die Konfiguration bleibt nach der Testauswertung eingefroren.

## Aufbau und Reproduktion

Der [Pilotkorpus](2027-01-01-rw-10-sortierbahn-notizenpilot.json) enthält die Lern- und Kalibrierungsrahmen sowie die annotierten Testnotizen der Bühnen- und Gärtnereiakte. Für die Zitate in den Lernrahmen dient die Kühlhausakte, für die Kalibrierungsrahmen die Kesselhausakte. Die Negationspaare im Test teilen außerhalb des Negationsausdrucks denselben Wortlaut. Zwei Zitate verwenden jeweils die kurzen Teilspannen, die auch in der zugehörigen Bedingungsnotiz zitiert werden. Der [Lernpilot](../rw10_sorter_directory_note_pilot.py) verwendet die unveränderten Abruf- und Zusammenführungsprüfungen des [Notizenauswerters](../rw10_sorter_directory_note_audit.py). Die zusätzlichen Lernarme werden über denselben Auswertungspfad angeschlossen.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 45s .venv/bin/python -Bu rw10_sorter_directory_note_pilot.py
done
```
