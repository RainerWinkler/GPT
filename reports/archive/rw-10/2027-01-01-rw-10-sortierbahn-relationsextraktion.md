# RW‑10 · Extraktion relativer Zeitbezüge mit vorgegebenen Ereignissen

## Festlegung vor dem Versuch

**Hypothese.** Ein Nachbarschaftsverfahren mit Wortmerkmalen vor, zwischen und nach den beiden Referenzen kann neue Satzmuster mit bekannter Zeitvokabel zuordnen. Eine Voranstellung der Zeitangabe kann die Zuordnung umkehren. Eine offene Frage kann dieselben Wörter wie eine Feststellung enthalten. Beides kann auch bei korrekten Ereignislisten zu falschen Geltungsentscheidungen führen.

**Entwicklung und Transfer.** Pultabschrift und Fachberatungsbogen liefern die zwei ursprünglichen Formen. Spätvermerk und Geltungsblatt liefern die zwei bisher unbekannten Paraphrasen. Diese vier Familien sind die einzigen Entwicklungsdaten. Jede annotierte Relation wird auf die Zeitrichtung der beiden Referenzen in ihrer Reihenfolge im Satz abgebildet. Identische Beispiele nach Maskierung werden einmal gespeichert. Neue Familien prüfen eine bekannte Satzform, eine neue Form mit mittigem `nach`, eine Form mit vorangestelltem `nach` und eine neue Form mit `vor`. In festlegenden Familien ändern sich zwischen aktiver und widerrufener Fassung nur die beiden Referenzen. Vier weitere Familien prüfen fehlende Zeitangabe, expliziten Widerspruch, Teilverlust nach einer lesbaren Relation und eine offene Frage mit vollständig sichtbaren Referenzen. Der Sollstatus zur offenen Frage ist offen. Der Teilverlust lässt im Versuch eine gegenläufige zweite Relation zu und erhält deshalb keine vollständige Relationsannotation. Pro Familie gibt es zwei handannotierte Rahmen und 32 abhängige Paare aus den übernommenen Anordnungs-, Titel- und Signalvarianten.

**Vergleich.** Der strukturierte Arm erhält die vollständige Handannotation oder die Information, dass diese unvollständig ist. Alle Textarme erhalten die annotierte Ereignisliste in Erwähnungsreihenfolge und die Textsätze mit den Zeitangaben. Sie normalisieren Bezüge auf die beiden Ereignisse, verlangen genau zwei verschiedene Referenzen pro Relationssatz und lehnen sichtbare Textlücken ab. Jeder nicht auflösbare Relationssatz lässt den gesamten Rahmen offen. Die Satzregel erkennt die vier vollständigen Entwicklungsmuster. Die Signalwortregel liest `älter` als erste Referenz früher sowie `ersetzt` oder `nach` als zweite Referenz früher, jeweils zwischen den Referenzen. Das reihenfolgesensitive Nachbarschaftsverfahren vergleicht Mengen aus Abschnitt und Wort per Jaccard-Ähnlichkeit. Es übernimmt die Richtung des ähnlichsten Entwicklungsbeispiels, wenn die Ähnlichkeit mindestens 0,20 beträgt und ihr Vorsprung zur besten Gegenrichtung mindestens 0,05 beträgt. Wortmerkmale werden ohne Stoppwortliste übernommen. Schwellenwerte sind vorab gesetzte Pilotwerte. Auflösung der Chronologie, Abruf und Titelprüfung sind für alle Arme identisch mit der relativen Chronologieprüfung.

**Erfolgskriterien.** Die strukturierte Referenz muss alle 128 Festlegungs- und 128 Kontrollpaare treffen. In der Entwicklung müssen beide Tauschrichtungen auf Rahmenebene korrekt sein. Ein Mehrwert des Nachbarschaftsverfahrens erfordert gegenüber der Satzregel zusätzliche vollständige Festlegungspaare und belegte Endauswahlen, bei null unbelegten Endauswahlen und allen Kontrollpaaren korrekt. Die Signalwortregel prüft, ob ein beobachteter Zuwachs bereits durch eine kürzere Regel erklärbar ist. Eine Überlegenheit gegenüber dieser Regel erfordert zusätzlichen Zuwachs unter denselben Bedingungen. Berichtet werden exakte Relationsmengen, Rahmenstatus, offene oder falsch gebundene Rahmen, vollständige Rohpaare, titelgeprüfte Paare, belegte und unbelegte sowie ausgelassene Endauswahlen. Die acht neu konstruierten Familien sind ein gezielter Pilot.

**Ressourcen und Abbruch.** Sequenzieller lokaler CPU-Lauf mit je einem Thread für OMP, OpenBLAS und MKL. Erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden, zwei Sekunden Nachfrist. Abbruch vor dem Textvergleich, wenn die Referenz, Paarprüfung oder Handannotation inkonsistent ist. Ein zweiter Hash-Seed prüft die Reproduzierbarkeit der Standardausgabe. Das Nachbarschaftsverfahren speichert Entwicklungsmerkmale. Es benötigt keine Trainingsschleife.

## Reproduktion

Der [Transferkorpus](../../2027-01-01-rw-10-sortierbahn-relationsextraktion.json) enthält Ereigniskennungen, Status und Handannotationen der Zeitrelationen. Der [Auswerter](../../../rw10_sorter_relation_extraction_audit.py) lädt die Entwicklungsfälle aus dem [Chronologiekorpus](../../2027-01-01-rw-10-sortierbahn-relative-chronologie.json) und dem [Ereignisfolgekorpus](../../2027-01-01-rw-10-sortierbahn-ereignisfolge.json). Er prüft die disjunkten Familien, die Referenztauschpaare und die strukturierte Referenz vor dem Textvergleich.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_extraction_audit.py
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_extraction_audit.py
```

## Hauptlauf auf KEKS

Korpus, Auswerter und Erfolgskriterien wurden vor dem Lauf in `7e94962` festgeschrieben. Der Lauf dauerte 1,88 s bei 233.724 KiB Spitzen-RSS. Pro Arm umfasste er 512 Fassungen in 8.192 Signalwelten mit je einem gezielten Klarstellungsabruf pro Fassung. Die Referenz bestand alle Paar- und Titelprüfungen. In der Entwicklung extrahierten alle Textarme 8/8 Rahmen korrekt. Nach Maskierung speicherte das Nachbarschaftsverfahren vier Muster mit 35 Abschnitt-Wort-Merkmalen insgesamt. Ein Muster steht für die zuerst erwähnte Referenz als früheres Ereignis, drei für die zweite. Transfer-SHA-256 `40105cb542f018c02a8161a78626caca5182f2f4b43a6166d14f023d207ef432`.

| Arm | Festlegungspaare / 128 | Kontrollpaare / 128 | Belegte Endauswahlen | Unbelegte Endauswahlen | Ausgelassene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: |
| Handannotation | 128 | 128 | 512 | 0 | 0 |
| Satzregel | 32 | 128 | 128 | 0 | 384 |
| Signalwortregel | 64 | 96 | 256 | 128 | 256 |
| Nachbarschaftsverfahren | 64 | 96 | 256 | 256 | 256 |

Die Rohpaarzahlen entsprachen bei allen Armen den titelgeprüften Paarzahlen. Die Satzregel traf 9/16 Relationsannotationen und 10/16 Rahmenstatus. Signalwortregel und Nachbarschaftsverfahren trafen jeweils 11/16 Relationsannotationen und 11/16 Rahmenstatus. Bei der offenen Frage gilt die leere Relationsliste als exakte Annotation. Die Satzregel erkannte den Rahmen als unauflösbar und erreichte den richtigen Status.

- **Schienenprotokoll.** Beide flexibleren Extraktoren übertrugen das mittige `nach` auf neue Wörter und Sitzungsnamen. Das ergibt je 32 zusätzliche vollständige Paare und 128 belegte Endauswahlen gegenüber der Satzregel.
- **Umlaufnotiz.** Bei vorangestelltem `nach` vertauschte das Nachbarschaftsverfahren in beiden Rahmen die Zeitrichtung. Es entschied in allen 64 Fassungen roh für das falsche Zitat. Titelprüfung und Signallogik ließen daraus 32 unbelegte Bindungen und 128 unbelegte Endauswahlen zu. Beide Regeln ließen diese Familie offen.
- **Datumsregister.** Beim neuen Signalwort `vor` ließen alle Textarme beide Rahmen offen.
- **Kontrollen.** Alle Arme enthielten sich bei fehlender Relation, Widerspruch und sichtbarem Teilverlust korrekt. Bei der offenen Frage lasen Signalwortregel und Nachbarschaftsverfahren eine frühere Zeit aus dem Fragesatz. Daraus entstanden je 32 unbelegte Bindungen und 128 unbelegte Endauswahlen. Die Satzregel löste 32/32 Kontrollpaare dieser Familie.

Das Nachbarschaftsverfahren verfehlte das Erfolgskriterium. Der Zuwachs gegenüber der Satzregel konzentriert sich auf eine einzelne neue Formulierungsfamilie, die auch die Signalwortregel erfasst. Die 32 Varianten je Familie verwenden dieselben zwei Rahmen. Die zusätzlichen Fehler bei Voranstellung zeigen eine Grenze dieses Merkmalsraums mit vier Entwicklungsbeispielen.

## Reproduzierbarkeit und Regressionen

Sequenzielle Läufe mit `PYTHONHASHSEED=0` und `PYTHONHASHSEED=1` ergaben denselben SHA-256-Wert der vollständigen Standardausgaben `6f2e5a0c97106be61d4f181b38f56b978aad8e168207c5ddf3c3047f1ed39022`. Der gemessene Wiederholungslauf mit Seed 1 dauerte 1,67 s bei 233.736 KiB Spitzen-RSS. Die vorherige Chronologieprüfung reproduzierte ihre Lücke von 64 Paraphrasenpaaren. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -B rw10_sorter_relative_chronology_audit.py
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Folgerung

Die Fehler betreffen zwei getrennt prüfbare Entscheidungen. Der Extraktor muss zuerst erkennen, ob der Text eine Zeitrelation feststellt, und dann deren Richtung den Referenzen zuordnen. In einem nächsten kleinen Versuch kann die jeweils andere Entscheidung als Handannotation vorgegeben werden. Neue Minimalpaare sollten Satzstellung bei gleichbleibender Richtung sowie Frage oder Bedingung bei gleichbleibendem Relationswort variieren. Die heutigen Fehlerfälle können dafür als Entwicklungsmaterial dienen. Eine kurze Regel für Aussageform und Referenzreihenfolge ist die Vergleichsbasis. Der Endpunkt bleibt die Zahl zusätzlicher belegter Auswahlen ohne unbelegte Bindungen oder Endauswahlen.
