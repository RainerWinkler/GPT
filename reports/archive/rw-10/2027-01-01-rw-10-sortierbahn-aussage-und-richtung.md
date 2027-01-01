# RW‑10 · Aussageform und Richtung relativer Zeitbezüge

## Festlegung vor dem Versuch

**Hypothese.** Bei gegebenen Ereignissen und einem eindeutigen `nach` kann die Position des Wortes gegenüber den beiden Referenzen die Richtung auch bei bisher ungesehenem Satzbau bestimmen. Eine getrennte Regel für Frage- und Bedingungsmarker kann unbelegte Entscheidungen reduzieren. Die bloße Anwesenheit eines Markers sagt wenig über seinen Geltungsbereich aus. Eine grammatische Feststellung kann außerdem eine Unsicherheit ausdrücken.

**Methode.** Die vier Muster aus der [Relationsextraktion](2027-01-01-rw-10-sortierbahn-relationsextraktion.md) sowie deren Umlaufnotiz und Klärungsvermerk dienen als Entwicklungsmaterial. Die Transferdaten enthalten zwei neue Szenarien mit je zwei Fassungen derselben `nach`-Relation, einmal mittig und einmal vorangestellt. Ein weiteres Festlegungsprofil prüft eine Bedingung, die sich nur auf eine ergänzende Blattangabe bezieht. Drei Kontrollen verwenden dasselbe Ereignispaar wie ein Festlegungsprofil. Sie variieren die Aussageform durch direkte Frage, indirekte Frage und Bedingung. Ein unsicherer Vermerk prüft die Grenze des grammatischen Filters. Fehlende, widersprüchliche und sichtbar beschädigte Angaben prüfen die Behandlung des gesamten Rahmens. Pro Profil gibt es 32 abhängige Paare aus Anordnungs-, Titel- und Signalvarianten. Alle Varianten eines Szenarios bleiben im Transfersplit. Ereignislisten, Abruf und Titelprüfung sind für alle Arme identisch. Alle Satzannotationen und Sollstatus stehen im Korpus.

**Vergleich.** Die unveränderte Satzregel und mittige Signalwortregel aus dem Vorversuch bilden die Textbaselines. Die neue Richtungsregel übernimmt die mittige Signalwortregel und behandelt zusätzlich genau ein vor beiden Referenzen stehendes `nach` als Bezug auf das zuerst erwähnte frühere Ereignis. Die Aussageregel verwirft mit Fragezeichen endende Sätze sowie Sätze mit den Wörtern `ob`, `wenn` oder `falls`. Sichtbare Lücken oder unauflösbare Referenzen lassen den gesamten Rahmen offen. Bei vollständigen Sätzen, die keine Relation feststellen, wird keine Zeitkante übernommen. Zwei Diagnosearme verwenden die handannotierte Entscheidung der jeweils anderen Komponente. Die strukturierte Referenz verwendet beide Annotationen. Die Positionsvergleiche halten die Zeitkante konstant. Die Aussagevergleiche halten Referenzfolge, Relationswort und die bedingt gemeinte Zeitkante konstant.

**Erfolgskriterien.** Die strukturierte Referenz muss 160/160 Festlegungs- und 224/224 Kontrollpaare lösen. Die Richtungsregel muss bei gegebener Aussageannotation alle vier Positionsprofile lösen. Der Aussagefilter muss bei gegebener Richtung die drei grammatischen Aussagekontrollen offen lassen. Für einen Nutzen der kombinierten Textregel müssen gegenüber beiden Textbaselines mehr vollständige Festlegungspaare und belegte Endauswahlen entstehen. Gleichzeitig müssen alle Kontrollen korrekt bleiben und sowohl unbelegte Bindungen als auch unbelegte Endauswahlen bei null liegen. Zusätzlich werden Fehlentscheidungen der beiden Komponenten, Rahmenstatus, Rohpaare, titelgeprüfte Paare und ausgelassene belegbare Endauswahlen berichtet.

**Ressourcen und Abbruch.** Ein CPU-Thread, keine Trainingsschleife. Erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Abbruch vor dem Textvergleich bei inkonsistenten Annotationen, Misslingen der Referenz oder überlappenden Entwicklungs- und Transferprofilen. Zwei sequenzielle Hash-Seeds prüfen die Standardausgabe.

## Reproduktion

Der [Korpus](../../2027-01-01-rw-10-sortierbahn-aussage-und-richtung.json) enthält getrennte Annotationen der Aussageform und der gemeinten Zeitrichtung. `asserts: null` und `before: null` markieren einen sichtbaren Teilverlust. Der [Auswerter](../../../rw10_sorter_relation_components_audit.py) nutzt die bisherigen Funktionen für Ereignisauflösung, Abruf und Titelprüfung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_components_audit.py
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_components_audit.py
```

## Hauptlauf auf KEKS

Korpus, Auswerter und Erfolgskriterien wurden vor dem Lauf in `923cc17` festgeschrieben. Der Hauptlauf dauerte 1,69 s bei 234.156 KiB Spitzen-RSS. Die sechs Entwicklungsfamilien bestanden mit allen zwölf Rahmen. Der Transfer umfasst zwölf Profile mit 24 Rahmen und 25 Relationssätzen, darunter ein unvollständiger Satz. Pro Arm wurden 768 Fassungen mit jeweils einem gezielten Klarstellungsabruf ausgewertet. Korpus-SHA-256 `0c7aab447edc257f31f3cf00cdcb6428fd40f200422db8f7c5fa83950f019cde`.

| Arm | Festlegungspaare / 160 | Kontrollpaare / 224 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Ausgelassene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Handannotation | 160 | 224 | 640 | 0 | 0 | 0 |
| Satzregel | 0 | 224 | 0 | 0 | 0 | 640 |
| Mittige Signalwortregel | 96 | 128 | 384 | 96 | 384 | 256 |
| Richtungsregel mit gegebener Aussageannotation | 160 | 224 | 640 | 0 | 0 | 0 |
| Aussageregel mit gegebener Richtung | 128 | 192 | 512 | 32 | 128 | 128 |
| Beide Textregeln | 128 | 192 | 512 | 32 | 128 | 128 |

Die Rohpaarzahlen entsprachen bei allen Armen den titelgeprüften Paarzahlen. Die Satzregel enthielt sich auf allen neuen Profilen. Die Positionsregel traf alle 24 lesbaren Richtungen, einschließlich der vier Zeitkanten in nicht festlegenden Sätzen. Mit gegebener Aussageannotation traf sie alle 24 Rahmenstatus und löste sämtliche Positionsprofile einschließlich beider vorangestellter Varianten. Der grammatische Filter traf 22/25 Aussageannotationen, einschließlich des erkannten Teilverlusts. Mit gegebener Richtung löste er alle drei grammatischen Kontrollen. Beide Teilkriterien wurden erreicht.

- **Pressenbeiblatt.** Das `wenn` in der Klammer bedingt die Blattangabe. Die Zeitrelation bleibt festgestellt. Der Filter verwarf beide Rahmen und verlor 32 vollständige Paare und 128 belegbare Endauswahlen. Die mittige Signalwortregel löste dieses Profil.
- **Pressenvermutung.** `Möglicherweise` lässt die Zeitrelation offen. Der Filter las sie als festgestellt. Diese Kontrolle verursachte sämtliche 32 unbelegten Bindungen und 128 unbelegten Endauswahlen der kombinierten Regel.
- **Fragen und Bedingung.** Der neue Filter enthielt sich bei der direkten Frage, der indirekten Frage und der Bedingung korrekt. Die mittige Signalwortregel enthielt sich schon bei der direkten Frage. Bei indirekter Frage und Bedingung erzeugte sie zusammen 256 unbelegte Endauswahlen.
- **Weitere Kontrollen.** Beide Komponenten zusammen behandelten fehlende, widersprüchliche und sichtbar beschädigte Angaben korrekt.

Die kombinierte Regel gewann gegenüber der mittigen Signalwortregel 32 Festlegungspaare und 128 belegte Endauswahlen hinzu. Das gemeinsame Erfolgskriterium wurde wegen der Pressenvermutung verfehlt. Der Arm mit vorgegebener Richtung erzielte denselben Endwert wie die kombinierte Regel. In diesem gezielten Korpus erklären die drei Fehler der Aussageentscheidung damit vollständig den Abstand der kombinierten Regel zur strukturierten Referenz. Die 32 Varianten je Profil teilen ihre Rahmen. Der Transferbefund zur Richtung beschränkt sich auf zwei Ereignisszenarien mit dem Signalwort `nach`.

## Reproduzierbarkeit und Regressionen

Die Standardausgaben mit `PYTHONHASHSEED=0` und `PYTHONHASHSEED=1` hatten denselben SHA-256-Wert `3c515d009fd5fd5a624e7797be16e3d2e640b5138bfa33cc97f95ef6794bd115`. Der zweite Lauf dauerte 1,65 s bei 234.024 KiB Spitzen-RSS. Die vorherige Relationsextraktion reproduzierte ihren dokumentierten Ausgabewert unter Seed 0. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_extraction_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
PYTHONDONTWRITEBYTECODE=1 timeout -k 2s 30s .venv/bin/python -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Folgerung

Der nächste kleine Versuch kann die beiden Pressenprofile als Entwicklungsmaterial nutzen. In neuen Szenarien sollen dieselben Bedingungs- und Unsicherheitswörter abwechselnd die Zeitrelation selbst und nur eine Nebenangabe betreffen. Der Abruf und die handannotierte Richtung können dabei konstant bleiben. Ein Vergleich des satzweiten Wortfilters mit einer kurzen Teilsatzregel zeigt, ob die Zuordnung zum richtigen Teilsatz die falsche Bindung und die falsche Enthaltung gemeinsam reduziert.
