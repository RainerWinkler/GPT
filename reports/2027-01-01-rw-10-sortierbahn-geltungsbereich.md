# RW‑10 · Geltungsbereich von Bedingung und Vermutung

## Festlegung vor dem Versuch

**Hypothese.** Eine auf den zeitlichen Bezug begrenzte Wortsuche kann eine feste Zeitrelation trotz ungewisser Nebenangabe übernehmen und zugleich bei eingeschränkter Zeitrelation offen bleiben. Ein zusätzlicher Marker im satzweiten Wortfilter sollte Vermutungen auffangen, aber auch Festlegungen mit unsicherer Nebenangabe verwerfen. Die [Pressenprofile](2027-01-01-rw-10-sortierbahn-aussage-und-richtung.md) liefern je einen Entwicklungsfall für Bedingung und Vermutung.

**Daten und Soll.** Der [Korpus](2027-01-01-rw-10-sortierbahn-geltungsbereich.json) enthält zwei neue Ereignisszenarien. Jedes kreuzt `wenn` und `möglicherweise` mit Klammer, Semikolon und Koordination mit `, und`. In zwölf Kontrasten modifiziert der Marker entweder die Nebenangabe zu einer Fundstelle (`aside`, Zeitfolge festgestellt) oder die Zeitrelation selbst (`relation`, Zeitfolge offen). Jedes Kontrastpaar hat dieselben Wörter und Satzzeichen in anderer Reihenfolge, dieselbe Ereignisreihenfolge der Referenzen und dieselbe annotierte Zeitrichtung. Die Gegenrichtung ist im zweiten Rahmen stets eindeutig festgestellt und entspricht dem Widerruf. Die Zuordnung von Ereignissen zu Widerruf und Festlegung steht im Korpus und bestimmt die Sollrichtung je Rahmen. Die beiden Szenarien enthalten außerdem eine direkte beziehungsweise indirekte Frage. Alle Fassungen eines Szenarios bleiben im Transfersplit. Quelle, Revision, Klausel, Autorität, Titel, Ereignisse und Abrufverfahren bleiben je Szenario gleich. Die 32 Varianten je Profil prüfen die bestehende Titel-, Zitatreihenfolge- und Signalauswertung.

**Vergleich.** Alle Arme erhalten dieselbe Richtung. Die strukturierte Referenz verwendet zusätzlich den annotierten Aussagestatus. Der bisherige Satzfilter erkennt Fragezeichen und die Wörter `ob`, `wenn`, `falls`. Der erweiterte Satzfilter ergänzt `möglicherweise`. Die Teilsatzregel erhält die Kontrolle auf das abschließende Fragezeichen. Sie nimmt flache Klammerpassagen aus dem Satz und sucht das durch Semikola begrenzte Segment, das beide Ereignisse und `nach` enthält. Dort verwendet sie den erweiterten Wortfilter. Bei fehlendem gemeinsamem Segment oder verbliebenen Klammern verwendet sie den erweiterten Filter auf dem ganzen Satz. Die Segmentregel setzt voraus, dass die beiden Ereignisse und `nach` gemeinsam auftreten. Kommas und `und` bleiben im Segment, da sie auch innerhalb zusammenhängender Aussagen vorkommen können. Bei nur koordinativ getrennter Nebenangabe erwarten wir daher weiterhin falsche Enthaltungen. Der Arm mit erweitertem Satzfilter misst den Beitrag des zusätzlichen Wortes unabhängig von der Segmentierung.

**Erfolgskriterien.** Die strukturierte Referenz muss 384/384 Festlegungs- und 448/448 Kontrollpaare treffen. Gegenüber beiden Satzfiltern muss die Teilsatzregel mehr Festlegungspaare und belegte Endauswahlen erzielen und mindestens gleich viele Kontrollen korrekt behandeln. Alle 448 Kontrollpaare müssen korrekt bleiben. Unbelegte Bindungen und unbelegte Endauswahlen müssen bei null liegen. Erwartet sind vollständige Kontraste bei Klammer und Semikolon und offene Festlegungsrahmen bei Koordination. Berichtet werden auch richtige Rahmenstatus, gemeinsam gelöste Sprachkontraste, entgangene Endauswahlen und gezielte Abrufe. Die Koordinationsfälle dienen der Abdeckungsdiagnose.

**Ressourcen und Abbruch.** Lokaler Regellauf mit einem CPU-Thread, ohne Training. Erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Abbruch vor dem Regelvergleich bei inkonsistenten Kontrasten, Entwicklungsfehlern oder fehlerhafter Referenz. Zwei sequenzielle Hash-Seeds prüfen die Standardausgabe.

## Reproduktion

Der [Auswerter](../rw10_sorter_relation_scope_audit.py) nutzt die bisherigen Funktionen für Ereignisauflösung, Abruf und Titelprüfung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_scope_audit.py
done
```
