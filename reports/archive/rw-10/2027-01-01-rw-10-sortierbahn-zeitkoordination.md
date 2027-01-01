# RW‑10 · Koordination relativer Zeitangaben

## Festlegung vor dem Versuch

**Hypothese.** Der Beginn eines selbstständigen Teilsatzes hilft, eine festgestellte Zeitrelation von einer benachbarten offenen Fundstellenfrage zu trennen. Eine Teilung bei jedem `und` oder allein nach einem Komma kann auch eine weiter geltende Frage oder Bedingung abschneiden.

**Entwicklung und Transfer.** Die vier Koordinationskontraste aus dem [Vorgängerkorpus](../../2027-01-01-rw-10-sortierbahn-geltungsbereich.json) dienen der Entwicklung. Der [neue Korpus](../../2027-01-01-rw-10-sortierbahn-zeitkoordination.json) enthält zwei synthetische Szenarien mit neuen Ereignissen. Je Szenario gibt es zwei Fragekontraste mit `ob` und je einen Kontrast mit `wenn` und `falls`. Jedes Paar verwendet dieselben Wörter und dieselbe annotierte Zeitrichtung. Die Fundstellenfrage mit eingeschobener Nebenangabe behält sogar dieselben Satzzeichen. Die Kontraste variieren die Position der Zeitrelation und die Bindung an den Marker. Zusätzliche Einzelprofile prüfen eine ausdrücklich gemeinsame Bedingung bei Verbzweitstellung, eine direkte Frage und eine feste Zeitrelation mit langer Nominalphrase. Eine Gegenrichtung belegt jeweils den Widerruf. Alle Fassungen eines Szenarios bleiben im Transfersplit. Ereigniszuordnung, Richtungsannotation, Abruf und Titelprüfung sind innerhalb jedes Profils für alle Arme identisch.

**Vergleich.** Die Handannotation gibt Aussagestatus und Richtung vor. Die Vergleichsarme sehen dieselbe Richtung und verwenden die bisherige Teilsatzregel, eine Teilung bei jedem `und`, eine Teilung bei `, und` oder eine konservative Regel für den Satzbeginn. Alle behalten die Prüfung abschließender Fragezeichen und suchen nach beiden Ereignissen und `nach` im selben Abschnitt. Die konservative Regel trennt bei `, und` vor `wenn`, `falls` oder `möglicherweise`, wenn die Zeitrelation links steht. Rechts übernimmt sie die Relation hinter einer offenen `ob`-Frage, wenn links kein weiterer Unsicherheitsmarker steht und rechts ein knapper Anfang mit Artikel, Ereignisname und finitem Hilfsverb erkennbar ist, gegebenenfalls mit vorangestelltem `nach`. Die Regel verwendet eine feste Hilfsverbliste, keine Fallnamen, und greift bei fehlender passender Grenze auf die bisherige Teilsatzregel zurück. Damit ist eine verpasste Festlegung bei langer Nominalphrase erwartbar.

**Erfolgskriterien.** Die strukturierte Referenz muss 320 Festlegungs- und 384 Kontrollpaare vollständig lösen. Die konservative Regel muss gegenüber der bisherigen Regel belegte Endauswahlen gewinnen und sämtliche 384 Kontrollpaare korrekt behandeln. Unbelegte Bindungen und unbelegte Endauswahlen müssen bei null liegen. Zusätzlich zählen wir vollständig gelöste Sprachkontraste und entgangene Endauswahlen. Die zwölf Kontrollprofile umfassen acht Gegenstücke der Sprachkontraste, zwei gemeinsame Bedingungen und zwei direkte Fragen.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Harte Zeitgrenze je Lauf 30 Sekunden mit zwei Sekunden Nachfrist. Abbruch vor dem Regelvergleich, falls die Entwicklungsdaten, die kontrollierten Textänderungen oder die strukturierte Referenz den Prüfungen widersprechen. Zwei sequenzielle Hash-Seeds dienen der Reproduktionsprüfung.

## Reproduktion

Der [Auswerter](../../../rw10_sorter_temporal_coordination_audit.py) verwendet die vorhandenen Funktionen für Ereignisauflösung, Abruf und Titelprüfung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_temporal_coordination_audit.py
done
```

## Hauptlauf auf KEKS

Aufbau, Korpus und Auswerter wurden vor dem Lauf in `be71e62` festgeschrieben. Der Hauptlauf dauerte 1,94 s bei 234.696 KiB Spitzen-RSS. Korpus-SHA-256 `2d75ae52dfdc3c4938b89df8e12ca7a00451ff23c1d5afc14e56f40a957ff28e`. Die vier Entwicklungskontraste umfassen acht Rahmen. Die bisherige Regel traf 4/8 Rahmenstatus, alle drei Teilungsarme trafen 8/8. Im Transfer umfassen zwei Szenarien 22 Profile mit 44 Rahmen. Jeder Arm wertete 1.408 Fassungen mit je einem gezielten Klarstellungsabruf aus. Die Rohpaarzahlen entsprachen bei allen Armen den titelgeprüften Paarzahlen.

| Arm | Festlegungspaare / 320 | Kontrollpaare / 384 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Entgangene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Handannotation | 320 | 384 | 1.280 | 0 | 0 | 0 |
| Bisherige Teilsatzregel | 0 | 384 | 0 | 0 | 0 | 1.280 |
| Teilung bei jedem `und` | 320 | 64 | 1.280 | 320 | 1.280 | 0 |
| Teilung bei `, und` | 320 | 256 | 1.280 | 128 | 512 | 0 |
| Konservative Satzbeginnregel | 256 | 384 | 1.024 | 0 | 0 | 256 |

Die konservative Regel traf 42/44 Rahmenstatus und löste alle acht Sprachkontraste vollständig. Ihr Gewinn gegenüber der bisherigen Regel betrug 256 Festlegungspaare und 1.024 belegte Endauswahlen. Alle Kontrollpaare blieben korrekt. Damit erreichte sie das vorab festgelegte Erfolgskriterium. Die beiden langen Nominalphrasen verursachten zusammen 64 entgangene Festlegungspaare und 256 entgangene belegbare Endauswahlen.

Die Teilung bei jedem `und` löste 0/8 Sprachkontraste vollständig. Sie löste die Festlegungsseite aller acht Kontraste und übernahm zugleich sämtliche acht offenen Zeitrelationen sowie die beiden Zeitrelationen unter ausdrücklich gemeinsamer Bedingung. Die Teilung bei `, und` löste 6/8 Sprachkontraste vollständig. Ihre vier falschen Freigaben betrafen beide Fragen mit eingeschobener Nebenangabe und beide gemeinsamen Bedingungen mit Verbzweitstellung. Alle vier Regeln behandelten die beiden direkten Fragen korrekt.

Die Ergebnisse stützen die Kombination aus Teilsatzbeginn und Prüfung auf eine gemeinsame Bedingung in diesen Szenarien. Die vorgesehene Hilfsverbliste, die kurzen Namen als Ereignisträger und die eingeschränkten Markertypen begrenzen die Übertragbarkeit. Die 32 Varianten je Profil teilen ihren Sprachkontrast. Das Experiment prüfte Aussagestatus bei handannotierter Richtung und festem Abruf. Der Beitrag eines Lernmodells bleibt offen.

## Reproduzierbarkeit

Die seriellen Läufe unter `PYTHONHASHSEED=0` und `PYTHONHASHSEED=1` ergaben identische Standardausgaben mit SHA-256 `a2865cb5d5a37194312d016a7a5284c5e7b0645f26d20f19708c6b8a00a05f1a`. Der zweite Lauf dauerte 2,10 s bei 234.740 KiB Spitzen-RSS.

Das Vorgängeraudit reproduzierte unter Seed 0 seinen dokumentierten Ausgabewert `bc96ad9a02da547f6501b365487efc2c411ae9331c377053eb6a8e339765331f`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
set -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_relation_scope_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Nutze die beiden langen Nominalphrasen als Entwicklungssatz. Prüfe an frischen Paaren, ob eine vorgegebene linke Satzgliedgrenze die Festlegungen wiederherstellt. Halte die Richtungsannotation fest und vergleiche die bisherige Satzbeginnregel, eine Suche nach dem nächsten Hilfsverb und die manuell markierte Satzgliedgrenze. Kontrastiere selbstständige Zeitangaben mit offenen `ob`-Zeitangaben und variiere eingeschobene Relativsätze mit eigenen Hilfsverben. Die strukturierte Grenze soll zeigen, ob sich zuerst die Erkennung der Grenze lohnt. Erfolg sind zusätzliche belegte Auswahlen ohne unbelegte Bindungen und Endauswahlen.
