# RW‑10 · Koordination relativer Zeitangaben

## Festlegung vor dem Versuch

**Hypothese.** Der Beginn eines selbstständigen Teilsatzes hilft, eine festgestellte Zeitrelation von einer benachbarten offenen Fundstellenfrage zu trennen. Eine Teilung bei jedem `und` oder allein nach einem Komma kann auch eine weiter geltende Frage oder Bedingung abschneiden.

**Entwicklung und Transfer.** Die vier Koordinationskontraste aus dem [Vorgängerkorpus](2027-01-01-rw-10-sortierbahn-geltungsbereich.json) dienen der Entwicklung. Der [neue Korpus](2027-01-01-rw-10-sortierbahn-zeitkoordination.json) enthält zwei synthetische Szenarien mit neuen Ereignissen. Je Szenario gibt es zwei Fragekontraste mit `ob` und je einen Kontrast mit `wenn` und `falls`. Jedes Paar verwendet dieselben Wörter und dieselbe annotierte Zeitrichtung. Die Fundstellenfrage mit eingeschobener Nebenangabe behält sogar dieselben Satzzeichen. Die Kontraste variieren die Position der Zeitrelation und die Bindung an den Marker. Zusätzliche Einzelprofile prüfen eine ausdrücklich gemeinsame Bedingung bei Verbzweitstellung, eine direkte Frage und eine feste Zeitrelation mit langer Nominalphrase. Eine Gegenrichtung belegt jeweils den Widerruf. Alle Fassungen eines Szenarios bleiben im Transfersplit. Ereigniszuordnung, Richtungsannotation, Abruf und Titelprüfung sind innerhalb jedes Profils für alle Arme identisch.

**Vergleich.** Die Handannotation gibt Aussagestatus und Richtung vor. Die Vergleichsarme sehen dieselbe Richtung und verwenden die bisherige Teilsatzregel, eine Teilung bei jedem `und`, eine Teilung bei `, und` oder eine konservative Regel für den Satzbeginn. Alle behalten die Prüfung abschließender Fragezeichen und suchen nach beiden Ereignissen und `nach` im selben Abschnitt. Die konservative Regel trennt bei `, und` vor `wenn`, `falls` oder `möglicherweise`, wenn die Zeitrelation links steht. Rechts übernimmt sie die Relation hinter einer offenen `ob`-Frage, wenn links kein weiterer Unsicherheitsmarker steht und rechts ein knapper Anfang mit Artikel, Ereignisname und finitem Hilfsverb erkennbar ist, gegebenenfalls mit vorangestelltem `nach`. Die Regel verwendet eine feste Hilfsverbliste, keine Fallnamen, und greift bei fehlender passender Grenze auf die bisherige Teilsatzregel zurück. Damit ist eine verpasste Festlegung bei langer Nominalphrase erwartbar.

**Erfolgskriterien.** Die strukturierte Referenz muss 320 Festlegungs- und 384 Kontrollpaare vollständig lösen. Die konservative Regel muss gegenüber der bisherigen Regel belegte Endauswahlen gewinnen und sämtliche 384 Kontrollpaare korrekt behandeln. Unbelegte Bindungen und unbelegte Endauswahlen müssen bei null liegen. Zusätzlich zählen wir vollständig gelöste Sprachkontraste und entgangene Endauswahlen. Die zwölf Kontrollprofile umfassen acht Gegenstücke der Sprachkontraste, zwei gemeinsame Bedingungen und zwei direkte Fragen.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Harte Zeitgrenze je Lauf 30 Sekunden mit zwei Sekunden Nachfrist. Abbruch vor dem Regelvergleich, falls die Entwicklungsdaten, die kontrollierten Textänderungen oder die strukturierte Referenz den Prüfungen widersprechen. Zwei sequenzielle Hash-Seeds dienen der Reproduktionsprüfung.

## Reproduktion

Der [Auswerter](../rw10_sorter_temporal_coordination_audit.py) verwendet die vorhandenen Funktionen für Ereignisauflösung, Abruf und Titelprüfung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_temporal_coordination_audit.py
done
```
