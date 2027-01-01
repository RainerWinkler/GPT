# RW‑10 · Satzgliedgrenzen in relativen Zeitangaben

## Festlegung vor dem Versuch

**Hypothese.** Die Grenze des vorangestellten Satzglieds hilft, bei langer Nominalphrase eine selbstständige Zeitfestlegung von einer fortgeführten `ob`-Frage zu unterscheiden. Die Suche nach dem nächsten Hilfsverb kann auf das Verb eines eingeschobenen Relativsatzes treffen und damit eine offene Zeitangabe als Festlegung behandeln.

**Daten und Vergleich.** Die beiden langen Nominalphrasen aus dem [Vorgängerkorpus](../../2027-01-01-rw-10-sortierbahn-zeitkoordination.json) dienen der Entwicklung. Der [Transferkorpus](../../2027-01-01-rw-10-sortierbahn-satzgliedgrenze.json) enthält zwei neue synthetische Szenarien. Jedes Szenario hat ein Minimalpaar mit langer Nominalphrase und ein zweites mit genau einem zusätzlichen Relativsatz. Innerhalb jedes Paars wechselt nur die Position des Hilfsverbs der Zeitangabe. Wortbestand, Satzzeichen, Richtung und markiertes Satzglied bleiben gleich. Eine kurze Festlegung, eine gemeinsame Bedingung und eine direkte Frage dienen je Szenario als Kontrollen. Eine festgestellte Gegenrichtung belegt jeweils den Widerruf. Alle Fassungen eines Szenarios bleiben im Transfersplit.

Die Referenz erhält den Aussagestatus und die Zeitrichtung per Handannotation. Die Textarme übernehmen die konservative Satzbeginnregel unverändert, erweitern sie um das nächste Hilfsverb oder erhalten die exakte Grenze des ersten Satzglieds als Eingabe. Beide Erweiterungen verwenden dieselben Bedingungen für den linken Teilsatz und für die Stellung des Hilfsverbs vor `nach`. In der Handannotation tragen beide Seiten eines Paars dieselbe Grenze. Die Grenze allein liefert daher kein Ziellabel für den Kontrast. Ereigniszuordnung, Zeitrichtung, Abruf und Titelprüfung sind für alle Arme identisch.

**Erfolgskriterien.** Die strukturierte Referenz muss 192 Festlegungs- und 256 Enthaltungspaare vollständig lösen. Der Arm mit vorgegebener Satzgliedgrenze muss gegenüber der Satzbeginnregel zusätzliche belegte Endauswahlen erzielen und alle Enthaltungspaare korrekt behandeln. Unbelegte Bindungen und unbelegte Endauswahlen müssen bei null liegen. Zusätzlich zählen wir nach Relativsatz getrennt, auf welcher Seite eines Minimalpaars die Regeln scheitern, und prüfen die beiden kurzen Festlegungen separat.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Je Lauf gilt eine harte Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Abbruch vor dem Regelvergleich, falls die Entwicklungsdaten, die kontrollierten Textänderungen oder die strukturierte Referenz den Prüfungen widersprechen. Die zwei Hash-Seeds werden nacheinander ausgeführt.

## Reproduktion

Der [Auswerter](../../../rw10_sorter_subject_boundary_audit.py) nutzt die bisherigen Funktionen für Ereignisauflösung, Abruf und Titelprüfung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_subject_boundary_audit.py
done
```

## Hauptlauf auf KEKS

Versuchsaufbau, Korpus und Auswerter wurden vor dem Lauf in `0ed0978` festgehalten. Der Hauptlauf dauerte 1,84 s bei 234.204 KiB Spitzen-RSS. Korpus-SHA-256 `899c47751e3bef4b675b97efbf35c0e11db55bf134ea655682f49389abf10bc0`. Die Satzbeginnregel verpasste beide Entwicklungsfestlegungen. Die Hilfsverbsuche und die vorgegebene Grenze erkannten jeweils beide.

Der Transfer umfasst 14 Profile mit 28 Rahmen und 896 Fassungen je Vergleichsarm. Jede Fassung verwendet denselben gezielten Klarstellungsabruf. Ein Profil liefert 32 Fassungenpaare. Die Paarzahlen vor und nach Titelprüfung stimmen für alle Arme überein.

| Arm | Festlegungspaare / 192 | Enthaltungspaare / 256 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Entgangene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Handannotation | 192 | 256 | 768 | 0 | 0 | 0 |
| Konservative Satzbeginnregel | 64 | 256 | 256 | 0 | 0 | 512 |
| Nächstes Hilfsverb | 192 | 192 | 768 | 64 | 256 | 0 |
| Vorgegebene Satzgliedgrenze | 192 | 256 | 768 | 0 | 0 | 0 |

Mit vorgegebener Satzgliedgrenze stimmten 28/28 Rahmenstatus. Alle vier Minimalpaare gelangen, mit und ohne Relativsatz je 2/2. Der Gewinn gegenüber der Satzbeginnregel betrug 128 Festlegungspaare und 512 belegte Endauswahlen. Damit ist das vorab festgelegte Erfolgskriterium erfüllt.

Die Suche nach dem nächsten Hilfsverb traf 26/28 Rahmenstatus. Ohne Relativsatz gelangen beide Minimalpaare. In den beiden offenen Zeitangaben mit Relativsatz behandelte die Suche `ist` in der Messrunde und `hat` in der Beckenrunde als finites Verb der Zeitangabe. Die Hilfsverben der Zeitangabe, `wurde` und `war`, standen dort jeweils am Ende. Die konservative Regel traf 24/28 Rahmenstatus und verpasste die Festlegungsseite aller vier langen Minimalpaare. Alle drei Regeln behandelten die zwei kurzen Festlegungen, die zwei gemeinsamen Bedingungen und die zwei direkten Fragen korrekt.

Die vorgegebene Grenze isoliert den Nutzen der Satzgliedstruktur in diesen Fällen. Die Fallzahl für den sprachlichen Transfer sind vier Minimalpaare in zwei synthetischen Szenarien. Abruf und Zeitrichtung waren vorgegeben und die Fälle enthalten höchstens einen eingeschobenen Relativsatz. Die automatische Grenzerkennung bleibt offen.

## Reproduzierbarkeit

Die seriellen Läufe unter `PYTHONHASHSEED=0` und `PYTHONHASHSEED=1` ergaben identische Standardausgaben mit SHA-256 `e1c29415db0ae4465294a374e79a0c307121b839a2ffe07924a21052914cbf4e`. Der zweite Lauf dauerte 1,97 s bei 234.156 KiB Spitzen-RSS.

Das Vorgängeraudit reproduzierte unter Seed 0 seinen dokumentierten Ausgabewert `a2865cb5d5a37194312d016a7a5284c5e7b0645f26d20f19708c6b8a00a05f1a`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
set -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_temporal_coordination_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
