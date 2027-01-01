# RW‑10 · Geltungsbereich von Bedingung und Vermutung

## Festlegung vor dem Versuch

**Hypothese.** Eine auf den zeitlichen Bezug begrenzte Wortsuche kann eine feste Zeitrelation trotz ungewisser Nebenangabe übernehmen und zugleich bei eingeschränkter Zeitrelation offen bleiben. Ein zusätzlicher Marker im satzweiten Wortfilter sollte Vermutungen auffangen, aber auch Festlegungen mit unsicherer Nebenangabe verwerfen. Die [Pressenprofile](2027-01-01-rw-10-sortierbahn-aussage-und-richtung.md) liefern je einen Entwicklungsfall für Bedingung und Vermutung.

**Daten und Soll.** Der [Korpus](../../2027-01-01-rw-10-sortierbahn-geltungsbereich.json) enthält zwei neue Ereignisszenarien. Jedes kreuzt `wenn` und `möglicherweise` mit Klammer, Semikolon und Koordination mit `, und`. In zwölf Kontrasten modifiziert der Marker entweder die Nebenangabe zu einer Fundstelle (`aside`, Zeitfolge festgestellt) oder die Zeitrelation selbst (`relation`, Zeitfolge offen). Jedes Kontrastpaar hat dieselben Wörter und Satzzeichen in anderer Reihenfolge, dieselbe Ereignisreihenfolge der Referenzen und dieselbe annotierte Zeitrichtung. Die Gegenrichtung ist im zweiten Rahmen stets eindeutig festgestellt und entspricht dem Widerruf. Die Zuordnung von Ereignissen zu Widerruf und Festlegung steht im Korpus und bestimmt die Sollrichtung je Rahmen. Die beiden Szenarien enthalten außerdem eine direkte beziehungsweise indirekte Frage. Alle Fassungen eines Szenarios bleiben im Transfersplit. Quelle, Revision, Klausel, Autorität, Titel, Ereignisse und Abrufverfahren bleiben je Szenario gleich. Die 32 Varianten je Profil prüfen die bestehende Titel-, Zitatreihenfolge- und Signalauswertung.

**Vergleich.** Alle Arme erhalten dieselbe Richtung. Die strukturierte Referenz verwendet zusätzlich den annotierten Aussagestatus. Der bisherige Satzfilter erkennt Fragezeichen und die Wörter `ob`, `wenn`, `falls`. Der erweiterte Satzfilter ergänzt `möglicherweise`. Die Teilsatzregel erhält die Kontrolle auf das abschließende Fragezeichen. Sie nimmt flache Klammerpassagen aus dem Satz und sucht das durch Semikola begrenzte Segment, das beide Ereignisse und `nach` enthält. Dort verwendet sie den erweiterten Wortfilter. Bei fehlendem gemeinsamem Segment oder verbliebenen Klammern verwendet sie den erweiterten Filter auf dem ganzen Satz. Die Segmentregel setzt voraus, dass die beiden Ereignisse und `nach` gemeinsam auftreten. Kommas und `und` bleiben im Segment, da sie auch innerhalb zusammenhängender Aussagen vorkommen können. Bei nur koordinativ getrennter Nebenangabe erwarten wir daher weiterhin falsche Enthaltungen. Der Arm mit erweitertem Satzfilter misst den Beitrag des zusätzlichen Wortes unabhängig von der Segmentierung.

**Erfolgskriterien.** Die strukturierte Referenz muss 384/384 Festlegungs- und 448/448 Kontrollpaare treffen. Gegenüber beiden Satzfiltern muss die Teilsatzregel mehr Festlegungspaare und belegte Endauswahlen erzielen und mindestens gleich viele Kontrollen korrekt behandeln. Alle 448 Kontrollpaare müssen korrekt bleiben. Unbelegte Bindungen und unbelegte Endauswahlen müssen bei null liegen. Erwartet sind vollständige Kontraste bei Klammer und Semikolon und offene Festlegungsrahmen bei Koordination. Berichtet werden auch richtige Rahmenstatus, gemeinsam gelöste Sprachkontraste, entgangene Endauswahlen und gezielte Abrufe. Die Koordinationsfälle dienen der Abdeckungsdiagnose.

**Ressourcen und Abbruch.** Lokaler Regellauf mit einem CPU-Thread, ohne Training. Erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Abbruch vor dem Regelvergleich bei inkonsistenten Kontrasten, Entwicklungsfehlern oder fehlerhafter Referenz. Zwei sequenzielle Hash-Seeds prüfen die Standardausgabe.

## Reproduktion

Der [Auswerter](../../../rw10_sorter_relation_scope_audit.py) nutzt die bisherigen Funktionen für Ereignisauflösung, Abruf und Titelprüfung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_scope_audit.py
done
```

## Hauptlauf auf KEKS

Versuchsaufbau, Korpus und Auswerter wurden vor dem Lauf in `0d6cbb4` festgeschrieben. Der Hauptlauf dauerte 1,88 s bei 234.476 KiB Spitzen-RSS. Korpus-SHA-256 `f4233c373248bce32156ef15fbfb18860213b409dbea21dcfc5b41a9a6039045`. Der Transfer umfasst zwölf Sprachkontraste und zwei Zusatzkontrollen, zusammen 26 Profile mit 52 Rahmen. Jeder Arm wertete 1.664 Fassungen mit je einem gezielten Klarstellungsabruf aus. Die Rohpaarzahlen entsprachen bei allen Armen den titelgeprüften Paarzahlen.

| Arm | Festlegungspaare / 384 | Kontrollpaare / 448 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Ausgelassene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Handannotation | 384 | 448 | 1.536 | 0 | 0 | 0 |
| Bisheriger Satzfilter | 192 | 256 | 768 | 192 | 768 | 768 |
| Erweiterter Satzfilter | 0 | 448 | 0 | 0 | 0 | 1.536 |
| Teilsatzregel | 256 | 448 | 1.024 | 0 | 0 | 512 |

Der bisherige Satzfilter akzeptierte alle sechs Zeitvermutungen und verwarf alle sechs Zeitfestlegungen mit `wenn` in der Nebenangabe. Der erweiterte Filter erkannte sämtliche eingeschränkten Zeitrelationen, verwarf aber auch alle Festlegungen mit eingeschränkter Nebenangabe. Beide trafen 40/52 Rahmenstatus und lösten 0/12 Sprachkontraste vollständig. Im Entwicklungsprofil Pressenbeiblatt hatten beide Satzfilter zwei Fehler und die Teilsatzregel traf beide Rahmen. Im Profil Pressenvermutung behoben beide neuen Regeln den einen Fehler.

Die Teilsatzregel traf 48/52 Rahmenstatus und löste 8/12 Sprachkontraste vollständig. Sie löste beide Marker in beiden Szenarien bei Klammer und Semikolon. Die vier Festlegungen mit koordinierter Nebenangabe blieben offen. Darauf entfielen alle 128 fehlenden Festlegungspaare und 512 entgangenen belegbaren Endauswahlen. Die direkte und die indirekte Frage blieben in allen Armen korrekt offen. Gegenüber dem bisherigen Satzfilter gewann die Teilsatzregel 64 Festlegungs- und 192 Kontrollpaare sowie 256 belegte Endauswahlen. Gegenüber dem erweiterten Satzfilter gewann sie 256 Festlegungspaare und 1.024 belegte Endauswahlen bei gleichbleibenden Kontrollen. Beide Erfolgskriterien wurden erreicht.

Die Gleichheit der Wort- und Satzzeichenmengen macht die Position des Markers für diese Kontraste entscheidend. In den zwei synthetischen Szenarien genügten die Klammer- und Semikolongrenzen, um seinen Einfluss auf die Zeitrelation zu bestimmen. Die 32 Varianten je Profil teilen den Text der beiden Rahmen und erweitern die sprachliche Stichprobe daher nicht. Verallgemeinerung auf andere Marker, Mehrsatzbezüge und Grenzen ohne Klammer oder Semikolon bleibt offen. Der Versuch verwendet handannotierte Richtungen und erlaubt keinen Schluss auf die gleichzeitige Extraktion von Richtung und Aussagestatus.

## Reproduzierbarkeit und Regressionen

Die beiden seriellen Läufe mit `PYTHONHASHSEED=0` und `PYTHONHASHSEED=1` ergaben dieselbe Standardausgabe mit SHA-256 `bc96ad9a02da547f6501b365487efc2c411ae9331c377053eb6a8e339765331f`. Der zweite serielle Lauf dauerte 1,97 s bei 234.568 KiB Spitzen-RSS. Das Vorgängeraudit reproduzierte seinen dokumentierten Ausgabewert unter Seed 0. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
set -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_components_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Verwende die vier offenen Koordinationskontraste als Entwicklungsfälle. Prüfe an frischen Szenarien, ob eine Teilung bei `und` innere Koordination fälschlich von einer übergeordneten Frage oder Bedingung trennt. Ein Falltyp kann eine offene Fundstellenfrage mit einer selbstständigen Zeitaussage verbinden. Im anderen Falltyp soll dieselbe Frage beide koordinierten Aussagen erfassen. Halte Abruf und Richtungsannotation fest. Vergleiche die jetzige Regel, die Teilung bei `und` und eine Regel mit Hinweis auf den Beginn eines selbstständigen Teilsatzes. Entscheidend sind Gewinne bei belegbaren Auswahlen und weiterhin null unbelegte Endauswahlen.
