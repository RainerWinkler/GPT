# RW‑10 · Aussageform und Richtung relativer Zeitbezüge

## Festlegung vor dem Versuch

**Hypothese.** Bei gegebenen Ereignissen und einem eindeutigen `nach` kann die Position des Wortes gegenüber den beiden Referenzen die Richtung auch bei bisher ungesehenem Satzbau bestimmen. Eine getrennte Regel für Frage- und Bedingungsmarker kann unbelegte Entscheidungen reduzieren. Die bloße Anwesenheit eines Markers sagt wenig über seinen Geltungsbereich aus. Eine grammatische Feststellung kann außerdem eine Unsicherheit ausdrücken.

**Methode.** Die vier Muster aus der [Relationsextraktion](2027-01-01-rw-10-sortierbahn-relationsextraktion.md) sowie deren Umlaufnotiz und Klärungsvermerk dienen als Entwicklungsmaterial. Die Transferdaten enthalten zwei neue Szenarien mit je zwei Fassungen derselben `nach`-Relation, einmal mittig und einmal vorangestellt. Ein weiteres Festlegungsprofil prüft eine Bedingung, die sich nur auf eine ergänzende Blattangabe bezieht. Drei Kontrollen verwenden dasselbe Ereignispaar wie ein Festlegungsprofil. Sie variieren die Aussageform durch direkte Frage, indirekte Frage und Bedingung. Ein unsicherer Vermerk prüft die Grenze des grammatischen Filters. Fehlende, widersprüchliche und sichtbar beschädigte Angaben prüfen die Behandlung des gesamten Rahmens. Pro Profil gibt es 32 abhängige Paare aus Anordnungs-, Titel- und Signalvarianten. Alle Varianten eines Szenarios bleiben im Transfersplit. Ereignislisten, Abruf und Titelprüfung sind für alle Arme identisch. Alle Satzannotationen und Sollstatus stehen im Korpus.

**Vergleich.** Die unveränderte Satzregel und mittige Signalwortregel aus dem Vorversuch bilden die Textbaselines. Die neue Richtungsregel übernimmt die mittige Signalwortregel und behandelt zusätzlich genau ein vor beiden Referenzen stehendes `nach` als Bezug auf das zuerst erwähnte frühere Ereignis. Die Aussageregel verwirft mit Fragezeichen endende Sätze sowie Sätze mit den Wörtern `ob`, `wenn` oder `falls`. Sichtbare Lücken oder unauflösbare Referenzen lassen den gesamten Rahmen offen. Bei vollständigen Sätzen, die keine Relation feststellen, wird keine Zeitkante übernommen. Zwei Diagnosearme verwenden die handannotierte Entscheidung der jeweils anderen Komponente. Die strukturierte Referenz verwendet beide Annotationen. Die Positionsvergleiche halten die Zeitkante konstant. Die Aussagevergleiche halten Referenzfolge, Relationswort und die bedingt gemeinte Zeitkante konstant.

**Erfolgskriterien.** Die strukturierte Referenz muss 160/160 Festlegungs- und 224/224 Kontrollpaare lösen. Die Richtungsregel muss bei gegebener Aussageannotation alle vier Positionsprofile lösen. Der Aussagefilter muss bei gegebener Richtung die drei grammatischen Aussagekontrollen offen lassen. Für einen Nutzen der kombinierten Textregel müssen gegenüber beiden Textbaselines mehr vollständige Festlegungspaare und belegte Endauswahlen entstehen. Gleichzeitig müssen alle Kontrollen korrekt bleiben und sowohl unbelegte Bindungen als auch unbelegte Endauswahlen bei null liegen. Zusätzlich werden Fehlentscheidungen der beiden Komponenten, Rahmenstatus, Rohpaare, titelgeprüfte Paare und ausgelassene belegbare Endauswahlen berichtet.

**Ressourcen und Abbruch.** Ein CPU-Thread, keine Trainingsschleife. Erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Abbruch vor dem Textvergleich bei inkonsistenten Annotationen, Misslingen der Referenz oder überlappenden Entwicklungs- und Transferprofilen. Zwei sequenzielle Hash-Seeds prüfen die Standardausgabe.

## Reproduktion

Der [Korpus](2027-01-01-rw-10-sortierbahn-aussage-und-richtung.json) enthält getrennte Annotationen der Aussageform und der gemeinten Zeitrichtung. `asserts: null` und `before: null` markieren einen sichtbaren Teilverlust. Der [Auswerter](../rw10_sorter_relation_components_audit.py) nutzt die bisherigen Funktionen für Ereignisauflösung, Abruf und Titelprüfung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_components_audit.py
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_components_audit.py
```
