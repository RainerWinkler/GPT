# RW‑10 · Relative Chronologie bei bereits abgerufenen Zitaten

## Festlegung vor dem Versuch

**Hypothese.** Zwei Handlungen derselben zuständigen Stelle, Übernahme und Widerruf, lassen sich bei einer eindeutigen relativen Zeitrelation mit einer einfachen Ordnungsregel auflösen. Bei fehlender Relation oder widersprüchlichen Richtungen bleibt die Geltung offen. Auf neuen Texten mit unveränderten Ereignisformulierungen sollte eine kleine Extraktion aus zwei Entwicklungsmustern bei neuen Zeitformulierungen hinter der strukturierten Eingabe zurückbleiben. Die Teilablation mit vorgegebenen Ereignissen prüft, ob die Lücke in der Erfassung der Ereignisse oder in der Zeitrelation liegt.

**Daten.** Pultabschrift und Fachberatungsbogen aus dem [Ereignisfolgeversuch](2027-01-01-rw-10-sortierbahn-ereignisfolge.md) sind die einzigen Entwicklungsfamilien. Sechs neue synthetische Transferfamilien prüfen jeweils ein bekanntes oder neu formuliertes Muster mit Ordnungszahlen und Sitzungsnamen sowie fehlende und widersprüchliche Relationen. Beide Reihenfolgen der Erwähnung kommen vor. Die Position eines Satzes im Dokument liefert keine Zeitfolge. Pro Familie werden beide Fassungen durch Tausch der vollständigen Zitatrahmen erzeugt. Die Titelprüfung, der gezielte Abruf, 32 abhängige Paare je Familie und 16 Signalwelten pro Fassung folgen dem Vorgängerversuch. Handannotiert werden pro Rahmen der Sollstatus, die Ereigniskennungen in Erwähnungsreihenfolge und die Zeitrelationen als Paare von früherem und späterem Ereignis. Die Familien wurden für diesen Vergleich konstruiert. Die 32 Varianten je Familie teilen die Rahmen und sind abhängige Prüfungen.

**Vergleich.** Alle Arme nutzen dieselbe Regel für genau zwei Ereignisse. Eine eindeutige Richtung bestimmt die letzte Handlung. Fehlende, mehrdeutige oder widersprüchliche Angaben bleiben offen. Der strukturierte Arm erhält Ereignisse und Relationen aus der Annotation. Der zweite Arm erhält die annotierten Ereignisse und extrahiert die Relationen. Der Textarm extrahiert beides. Die Ereigniserkennung verwendet die bisherige Satzregel und übernimmt gegebenenfalls den Sitzungsnamen aus dem Satzanfang. Die Relationserkennung wird auf die zwei Entwicklungsformen begrenzt, einen Nachsatz mit `älter als` und einen Nachsatz mit `ersetzt`. Bei einem unlesbaren Nachsatz wird auch eine eventuell erkannte Teilrelation nicht benutzt. Regeln und Sollwerte werden vor dem Transferlauf festgeschrieben. Es wird kein Modell trainiert.

**Erfolgskriterien.** Die strukturierte Regel muss jeden handannotierten Rahmenstatus und alle 128 Festlegungs- und 64 Kontrollpaare des Transfers treffen. Der Textarm soll 64/64 Festlegungspaare mit bekannten Mustern und 64/64 Kontrollen erreichen, mit null unbelegten Endauswahlen. Für die neu formulierten Familien erwarten wir eine nachweisbare Lücke bei Vorlage korrekter Ereignisse. Gemessen werden je Familie exakte Ereignis- und Relationsannotationen pro Rahmen, korrekte Rahmenstatus, vollständige Rohpaare, titelgeprüfte Paare, offene Rohentscheidungen sowie belegte, unbelegte und ausgelassene Endauswahlen. Entwicklungsfälle bestätigen die Unterstützung der beiden Formen. Die festgeschriebenen Transferdaten dienen allein der Auswertung.

**Ressourcen und Abbruch.** Lokaler sequenzieller CPU-Lauf mit einem Thread für OMP, OpenBLAS und MKL. Erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden plus zwei Sekunden Nachfrist. Abbruch vor dem Textvergleich bei fehlerhafter strukturierter Referenz oder verletzter Paar- und Titelprüfung. Fehler in der Textextraktion sind Messergebnisse. Ein zweiter Hash-Seed prüft die Reproduzierbarkeit der Standardausgabe.

## Reproduktion

Der [Korpus](../../2027-01-01-rw-10-sortierbahn-relative-chronologie.json) enthält die Transfertexte und die Handannotation beider Teilmengen. Der [Auswerter](../../../rw10_sorter_relative_chronology_audit.py) lädt die Entwicklungstexte aus dem [vorigen Korpus](../../2027-01-01-rw-10-sortierbahn-ereignisfolge.json) und übernimmt dessen Abruf und Titelprüfung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relative_chronology_audit.py
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relative_chronology_audit.py
```

## Hauptlauf auf KEKS

Korpus, Auswerter und Erfolgskriterien wurden vor dem Lauf in `fbc6438` gesichert. Der Lauf dauerte 1,57 s bei 233.432 KiB Spitzen-RSS. Pro Arm prüfte der Transfer 384 Fassungen in 6.144 Signalwelten mit je einem gezielten Klarstellungsabruf pro Fassung. Dazu kamen 128 Fassungen der zwei Entwicklungsfamilien. Alle Paar-, Titel- und Referenzprüfungen bestanden. Korpus-SHA-256 `fcf26257fd77680104c5f8c73bbc279edd88d5be25267ffca0025e005c825874`. Die Entwicklungstexte stammen unverändert aus dem vorigen Korpus mit SHA-256 `83babccc006d0933200f9def8949cf0adb183e30d97a92d721f6a99dcfcfb79f`.

| Arm, nur Transfer | Bekannte Muster / 64 | Neue Formulierungen / 64 | Kontrollpaare / 64 | Belegte / unbelegte Endauswahlen | Ausgelassene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: |
| Annotierte Ereignisse und Relationen | 64 | 64 | 64 | 512 / 0 | 0 |
| Annotierte Ereignisse, Relationen aus Text | 64 | 0 | 64 | 256 / 0 | 256 |
| Ereignisse und Relationen aus Text | 64 | 0 | 64 | 256 / 0 | 256 |

Die Rohpaarzahlen entsprachen bei allen Armen den titelgeprüften Paarzahlen. In den zwei Transferfamilien mit bekannten Satzmustern traf der Textarm 128/128 Rohentscheidungen und 64 belegte Bindungen. Er enthielt sich bei allen 128 Kontrollfassungen korrekt. Die fehlende Relation wurde als leere Relationsliste erkannt. Die widersprüchliche Relation lieferte beide Richtungen, sodass die Ordnungsregel den Rahmen offenließ. Bei den umformulierten Relationen enthielten sich beide Textarme in allen 128 Fassungen. Die Referenz band dort 64 Titel und erzielte 256 belegte Endauswahlen.

Die Extraktion traf in beiden Entwicklungsfamilien alle vier Ereignislisten, Relationsmengen und Rahmenstatus. Im Transfer traf sie 12/12 Ereignislisten, 8/12 Relationsmengen und 8/12 Rahmenstatus. Im Spätvermerk und Geltungsblatt erkannte sie zusammen 4/4 Ereignislisten, 0/4 Relationsmengen und 0/4 Rahmenstatus. Die gleichen Fehler traten bei vorgegebenen Ereignissen auf. Die beobachtete Lücke liegt damit in der Extraktion der Zeitrelation aus den beiden Formulierungen. Der Versuch enthält je Familie zwei eigenständige Rahmen und gezielt eng gefasste Satzmuster. Aussagen über die Häufigkeit dieser Fehler in realen Dokumenten oder über den Zusatznutzen eines Modells erfordern weitere Daten.

## Wiederholung und Regressionen

Der Vergleich der Standardausgaben mit `PYTHONHASHSEED=0` und `PYTHONHASHSEED=1` war bytegleich. Für diesen Vergleich liefen beide Prozesse mit je einem Rechenthread. Der Laufzeit- und Speicherwert des Hauptlaufs stammt aus dem sequenziellen Einzelaufruf. Das bisherige Geltungsaudit bestand mit 480 Transferpaaren. Alle 23 Sortierbahntests und 14 Wordform-Vorschautests bestanden.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -B rw10_sorter_quote_validity_audit.py
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Folgerung

Der nächste Vergleich kann den Lernauftrag auf Zeitrichtung und Referenzzuordnung begrenzen. Die beiden jetzigen Paraphrasen eignen sich als Entwicklungsfälle für eine breitere Satzregel und einen kleinen reihenfolgesensitiven Extraktor. Beide erhalten dieselben Ereignisse und reichen ihre Relationen an die geprüfte Ordnungsregel weiter. Übrig bleiben müssen neue, nach Formulierungsfamilien getrennte Minimalpaare mit vertauschten Referenzen sowie Kontrollen mit fehlenden, widersprüchlichen und nur teilweise lesbaren Relationen. Ein Modellbeitrag wäre an zusätzlichen vollständigen Paaren ohne zusätzliche unbelegte Endauswahlen zu erkennen. Besonders bei teilweiser Extraktion muss die Endprüfung offene Fälle von tatsächlich eindeutiger Chronologie unterscheiden.
