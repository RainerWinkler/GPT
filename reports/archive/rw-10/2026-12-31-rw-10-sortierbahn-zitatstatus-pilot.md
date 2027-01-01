# RW‑10 · Zusatzlabels für den Status einzelner Zitate

## Festlegung vor dem Versuch

**Hypothese.** Zusätzliche Labels für den Status des einzelnen Zitats helfen einem kleinen Lernmodell, indirekt offene Fragen und aufgehobene Festlegungen von einer wirksamen Festlegung zu unterscheiden. Die Umlaufchronik aus dem [Vorversuch](2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.md) motiviert die Formen. Sie fließt weder als Trainingsmaterial noch als neue Transferfamilie ein.

**Aufgabe.** Aus einer bereits abgerufenen Passage mit genau zwei Zitatblöcken soll der erste Block, der zweite Block oder ein offener Bezug ausgegeben werden. Ein Paar vertauscht die Rahmensätze zwischen beiden Titeln. Eine Festlegung steht jeweils einer früheren Frage, einer offenen Frage oder einem Widerruf gegenüber. Die drei Kontrollprofile kombinieren zwei nicht bindende Status. Die Kontrollen mit Widerruf enthalten eine ausdrückliche Übernahme, deren Wirkung anschließend entfällt. Pro Profil bleiben die 32 Paarvarianten und 16 Signalwelten pro Fassung des früheren Prüfstands erhalten. Erst die gemeinsame Titelprüfung vergleicht den Titel des gewählten Zitats mit dem Antwortvorschlag. Die Praxisnähe beschränkt sich auf Passagen mit vorgegebener Autorität, korrektem Abruf und erkennbarem Zitatblock.

**Daten und Referenz.** Sechs neue Trainingsfamilien und vier neue Transferfamilien mit je einer eigenen Form pro Zitatstatus. Drei Transferfamilien haben indirekte offene Fragen und indirekte Widerrufe. Die vierte verwendet in beiden Fällen ausdrückliche Formulierungen. Die manuell festgelegten Funktionen sind vor den Modellläufen zu prüfen. Aus den sechs Profilen und zwei Blockreihenfolgen entstehen 72 Trainingseingaben. Vokabular und Modellparameter werden allein aus dem Trainingssplit ermittelt. Die eingefrorene Geltungsregel dient als Textbaseline, die titelgeprüfte Annotation als Referenz. Ein Tausch der Rahmen ändert den Wortbestand der Passage nicht und kehrt bei Festlegungen das Rohziel um. Eine positionslose Wortzählung auf Dokumentebene kann deshalb vor der Titelprüfung kein Festlegungspaar vollständig zuordnen.

**Lernvergleich.** Gemeinsame Kodierung der beiden Zitatrahmen mit normalisierten Wortzählungen und einer verborgenen Schicht mit 32 Einheiten. Name der ausfertigenden Stelle und Zitatinhalt werden durch Platzhalter abgedeckt. Das Modell sieht die Wörter je Block, einschließlich der Wörter eines späteren Widerrufs. Die Modelle erhalten keine Titel, Antwortvorschläge oder Signalwelten beim Training. Zwei geteilte Block-Scores und ein symmetrischer Score für offenen Bezug bilden die drei Ausgaben. Beide Arme haben denselben zusätzlichen Kopf mit vier Rahmenstatus. Er trägt nur im Zusatzlabelarm mit Gewicht 1,0 zur Zielfunktion bei. Dieser Kopf wird für die Endentscheidung nicht benötigt. Fester Vollbatch mit 100 AdamW-Schritten bei Lernrate 0,01, drei gepaarte Initialisierungen (1729, 1730, 1731), keine Auswahl oder Anpassung anhand des Transfers.

**Erfolgskriterium.** Der Zusatzlabelarm muss in mindestens zwei gepaarten Starts mehr vollständige titelgeprüfte Festlegungspaare auf den drei indirekten Familien lösen als der Arm mit reinen Ziellabels. Für einen praktisch brauchbaren Gewinn muss er in diesen Starts auch die eingefrorene Regel auf den indirekten Familien übertreffen und in allen vier Transferfamilien null unbelegte Endauswahlen erzielen. Ein Gewinn mit unbelegten Auswahlen oder ohne Zusatzlabelvorteil bleibt ein negativer Befund für das zusammengesetzte Kriterium. Berichtet werden auch Rohzuordnung vor Titelprüfung, Kontrollpaare, belegte und ausgelassene Auswahlen, unbelegte Bindungen, Rahmenverwechslungen des Zusatzkopfes und Wortabdeckung je Transferfamilie. Die 32 Permutationen sind abhängige Kontrollen, keine 32 unabhängigen Texte.

**Ressourcen und Abbruch.** PyTorch auf der lokalen CPU mit einem Rechen- und einem Interop-Thread. Sechs sequenzielle kurze Trainingsläufe ohne Checkpoint-Ausgaben. Erwartet unter 20 Sekunden und 512 MiB Spitzen-RSS, harte Zeitgrenze 60 Sekunden plus zwei Sekunden Nachfrist. Eine fehlerhafte Paar-, Titel- oder Referenzprüfung stoppt den Versuch vor dem Training. Abweichungen zwischen Initialisierungen und Modellfehler werden ausgewertet. Wiederholung mit zweitem Python-Hash-Seed dient der Reproduktionsprüfung.

## Vorprüfung

Die [Textfamilien](../../2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.json) und der [Auswerter](../../../rw10_sorter_quote_status_pilot.py) sind angelegt. Der erste Referenzlauf brach vor dem Training ab. Der Auswerter setzte vier mögliche Endauswahlen pro zutreffendem Titel an. Tatsächlich hängt die Zahl pro Fassung auch von der Konkurrenzgeltung ab. Der Auswerter liest deshalb die Zahl möglicher Endauswahlen aus dem vorhandenen strukturierten Sortierbahn-Audit für jede Fassung. Texte, Sollstatus und Versuchskonfiguration bleiben wie geplant.

Die korrigierte Vorprüfung bestätigte Wortgleichheit, Paarinvarianten und die Referenz für 192 verschiedene Passagen und 768 Transferpaare. Die titelgeprüfte Referenz löste alle 384 Festlegungs- und 384 Kontrollpaare. Die Geltungsregel löste 96/288 indirekte und 96/96 explizite Festlegungspaare sowie 384/384 Kontrollpaare. Sie erzielte 768 belegte und null unbelegte Endauswahlen. Die 768 ausgelassenen Auswahlen liegen in indirekten Profilen mit offener Frage oder Widerruf. Damit liegt die für den Lernvergleich vorgesehene Lücke vor. Die Vorprüfung dauerte 3,06 s bei 310.868 KiB Spitzen-RSS. Korpus-SHA-256 `577967b9366ff0b8feefd8f01c4c9e7df040f5c1063fff7abb8659967f8fb58f`.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_quote_status_pilot.py --validate-only
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 60s .venv/bin/python -Bu rw10_sorter_quote_status_pilot.py
```

## Hauptlauf auf KEKS

Das Protokoll und der Korpus wurden vor dem Hauptlauf in `f5ead25` gesichert. Das Modell hat 3.750 Parameter. Trainiert wurde pro Lauf auf 72 Eingaben mit einem Vokabular von 110 Wörtern. Alle sechs Läufe entschieden die 72 Trainingseingaben richtig. Der Hauptlauf dauerte 3,95 s bei 327.268 KiB Spitzen-RSS, einschließlich Einlesen, Vorprüfung, sechs Trainingsläufen und gemeinsamer Auswertung. Pro Arm und Startwert umfasste der Transfer 1.536 Fassungen und 24.576 Signalwelten.

| Arm | Indirekte Festlegungspaare / 288 | Explizite Festlegungspaare / 96 | Kontrollpaare / 384 | Belegte / unbelegte Endauswahlen | Ausgelassene Auswahlen |
| --- | ---: | ---: | ---: | ---: | ---: |
| Titelgeprüfte Referenz | 288 | 96 | 384 | 1.536 / 0 | 0 |
| Eingefrorene Geltungsregel | 96 | 96 | 384 | 768 / 0 | 768 |
| Reine Ziellabels, je Start | 288 | 96 | 384 | 1.536 / 0 | 0 |
| Ziellabels und Statuslabels, je Start | 288 | 96 | 384 | 1.536 / 0 | 0 |

In Hallenlaufbuch, Umladespiegel und Rampenbericht löste die Geltungsregel je 32/96 Festlegungspaare. Sie löste die Kombination mit früherer Frage und enthielt sich bei den beiden anderen Kombinationen. In der expliziten Steuerungsakte löste sie 96/96. Beide Lernarme lösten in jeder Familie 96/96 Festlegungs- und 96/96 Kontrollpaare, bereits bei der Rohzuordnung vor Titelprüfung. Auch der Zusatzkopf klassifizierte die 16 Statusformulierungen in allen Permutationen richtig (384/384 Blockvorkommen pro Start). Der Anteil unbekannter Wortvorkommen über die permutierten Passagen lag bei 312/1.344 im Hallenlaufbuch, 264/1.320 im Umladespiegel, 336/1.536 im Rampenbericht und 264/1.320 in der Steuerungsakte.

Das Zusatzlabelkriterium ist mit 0/3 Verbesserungen verfehlt. Beide Lernarme gewinnen je 192 indirekte Festlegungspaare und 768 belegte Endauswahlen gegenüber der Geltungsregel, bei null unbelegten Bindungen oder Endauswahlen. Die Ziellabels allein erreichen hier bereits die Obergrenze. Ein möglicher Nutzen zusätzlicher Labels in schwierigeren Fällen bleibt offen.

Die Texte sind familiengetrennt, teilen aber Wörter und teilweise Formulierungsbausteine zwischen den Splits. Alle vier aktiven Transferrahmen enthalten „übernimmt“, ebenso alle vier Widerrufsrahmen. Der Zusatztext eines Widerrufs ändert den Wortbestand innerhalb des Blocks. Beide Modelle können diese Verteilung ausnutzen. Die Wortgleichheit des gesamten Dokuments prüft daher die Zuordnung zum Zitatblock. Ein Verständnis der Ereignisreihenfolge innerhalb des Blocks lässt sich damit nicht nachweisen.

## Wiederholung und Regressionen

Bei `PYTHONHASHSEED=1` war die Standardausgabe bytegleich. SHA-256 beider Standardausgaben `fac3e2b5d1b5a9ea7acae94d07654db3be3f129204f741fd1536c5a934095047`. Die Wiederholung benötigte 4,18 s bei 327.268 KiB Spitzen-RSS. Das eingefrorene Geltungsaudit, 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
timeout -k 2s 30s .venv/bin/python -B rw10_sorter_quote_validity_audit.py
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Erzeuge von Hand wenige Gegenpaare mit wortgleichen Zitatblöcken, in denen eine Übernahme und ein Widerruf in entgegengesetzter chronologischer Reihenfolge auftreten. Bei gleichem Anfangsstatus soll die letzte maßgebliche Handlung die Geltung ändern. Prüfe explizite Zeitfolge und bloße Satzreihenfolge getrennt. Ergänze Kontrollen mit ungeklärter Chronologie, bei denen der Bezug offen bleiben muss. Lege Sollstatus und Titelentscheidungen vor der Auswertung fest. Vergleiche die strukturierte Referenz, die eingefrorene Geltungsregel, den aktuellen Wortzählklassifikator und eine einfache Regel für die letzte wirksame Handlung, sofern die Chronologie im Text eindeutig ist. Identische Eingabevektoren innerhalb der Blöcke setzen eine Obergrenze für den Wortzählansatz. Erst eine verbleibende Lücke bei unabhängig formulierten Zeitbezügen begründet einen weiteren Lernlauf mit reihenfolgesensitiver Eingabe.
