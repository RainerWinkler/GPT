# RW‑10 · Relative Chronologie bei bereits abgerufenen Zitaten

## Festlegung vor dem Versuch

**Hypothese.** Zwei Handlungen derselben zuständigen Stelle, Übernahme und Widerruf, lassen sich bei einer eindeutigen relativen Zeitrelation mit einer einfachen Ordnungsregel auflösen. Bei fehlender Relation oder widersprüchlichen Richtungen bleibt die Geltung offen. Auf neuen Texten mit unveränderten Ereignisformulierungen sollte eine kleine Extraktion aus zwei Entwicklungsmustern bei neuen Zeitformulierungen hinter der strukturierten Eingabe zurückbleiben. Die Teilablation mit vorgegebenen Ereignissen prüft, ob die Lücke in der Erfassung der Ereignisse oder in der Zeitrelation liegt.

**Daten.** Pultabschrift und Fachberatungsbogen aus dem [Ereignisfolgeversuch](2027-01-01-rw-10-sortierbahn-ereignisfolge.md) sind die einzigen Entwicklungsfamilien. Sechs neue synthetische Transferfamilien prüfen jeweils ein bekanntes oder neu formuliertes Muster mit Ordnungszahlen und Sitzungsnamen sowie fehlende und widersprüchliche Relationen. Beide Reihenfolgen der Erwähnung kommen vor. Die Position eines Satzes im Dokument liefert keine Zeitfolge. Pro Familie werden beide Fassungen durch Tausch der vollständigen Zitatrahmen erzeugt. Die Titelprüfung, der gezielte Abruf, 32 abhängige Paare je Familie und 16 Signalwelten pro Fassung folgen dem Vorgängerversuch. Handannotiert werden pro Rahmen der Sollstatus, die Ereigniskennungen in Erwähnungsreihenfolge und die Zeitrelationen als Paare von früherem und späterem Ereignis. Die Familien wurden für diesen Vergleich konstruiert. Die 32 Varianten je Familie teilen die Rahmen und sind abhängige Prüfungen.

**Vergleich.** Alle Arme nutzen dieselbe Regel für genau zwei Ereignisse. Eine eindeutige Richtung bestimmt die letzte Handlung. Fehlende, mehrdeutige oder widersprüchliche Angaben bleiben offen. Der strukturierte Arm erhält Ereignisse und Relationen aus der Annotation. Der zweite Arm erhält die annotierten Ereignisse und extrahiert die Relationen. Der Textarm extrahiert beides. Die Ereigniserkennung verwendet die bisherige Satzregel und übernimmt gegebenenfalls den Sitzungsnamen aus dem Satzanfang. Die Relationserkennung wird auf die zwei Entwicklungsformen begrenzt, einen Nachsatz mit `älter als` und einen Nachsatz mit `ersetzt`. Bei einem unlesbaren Nachsatz wird auch eine eventuell erkannte Teilrelation nicht benutzt. Regeln und Sollwerte werden vor dem Transferlauf festgeschrieben. Es wird kein Modell trainiert.

**Erfolgskriterien.** Die strukturierte Regel muss jeden handannotierten Rahmenstatus und alle 128 Festlegungs- und 64 Kontrollpaare des Transfers treffen. Der Textarm soll 64/64 Festlegungspaare mit bekannten Mustern und 64/64 Kontrollen erreichen, mit null unbelegten Endauswahlen. Für die neu formulierten Familien erwarten wir eine nachweisbare Lücke bei Vorlage korrekter Ereignisse. Gemessen werden je Familie exakte Ereignis- und Relationsannotationen pro Rahmen, korrekte Rahmenstatus, vollständige Rohpaare, titelgeprüfte Paare, offene Rohentscheidungen sowie belegte, unbelegte und ausgelassene Endauswahlen. Entwicklungsfälle bestätigen die Unterstützung der beiden Formen. Die festgeschriebenen Transferdaten dienen allein der Auswertung.

**Ressourcen und Abbruch.** Lokaler sequenzieller CPU-Lauf mit einem Thread für OMP, OpenBLAS und MKL. Erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden plus zwei Sekunden Nachfrist. Abbruch vor dem Textvergleich bei fehlerhafter strukturierter Referenz oder verletzter Paar- und Titelprüfung. Fehler in der Textextraktion sind Messergebnisse. Ein zweiter Hash-Seed prüft die Reproduzierbarkeit der Standardausgabe.

## Reproduktion

Der [Korpus](2027-01-01-rw-10-sortierbahn-relative-chronologie.json) enthält die Transfertexte und die Handannotation beider Teilmengen. Der [Auswerter](../rw10_sorter_relative_chronology_audit.py) lädt die Entwicklungstexte aus dem [vorigen Korpus](2027-01-01-rw-10-sortierbahn-ereignisfolge.json) und übernimmt dessen Abruf und Titelprüfung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relative_chronology_audit.py
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relative_chronology_audit.py
```
