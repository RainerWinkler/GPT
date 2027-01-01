# RW‑10 · Probenwahl und Schlussfolgerung

Kann ein kleines Modell aus Handbuch, Beobachtungen und Werkzeugverfügbarkeit die informative Probe wählen und ihr Ergebnis richtig verwenden?

## Bisheriger Befund

Die strukturierte Referenz löste alle acht vollständigen Kalibrierungswelten mit adaptiver Folgeprobe. Eine feste Folgeprobe löste vier. Das Inferenzprotokoll trennt diese Lücke von Fehlern bei der Schlussfolgerung. Auf den kontrollierten Methodentexten löste der Parser alle vollständigen Aufgaben. Die Lernpiloten erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Eine Umkehr des bereitgestellten Gleichheitssignals änderte keine der 216 Klassenausgaben.

## Offene Frage und Weiterarbeit

In strukturierten Dokumentfällen trifft ein gelernter Selektor die Werkzeugwahl der Referenz. Offen bleibt, wie zuverlässig die nötigen Beschreibungen der erwartbaren Antworten aus lückenhaften lokalen Quellen gewonnen werden können. Die Kalibrierungsfamilie bleibt für einen getrennten Transfer reserviert. Der RW‑7-Checkpoint ist lokal vorhanden und sein Gewichtecontainer auf der CPU lesbar. Ein eingefrorener Modellvergleich braucht noch einen geprüften Modellaufbau, passende Eingabelängen und ein Ausgabeformat.

## Versuche

Die verlinkten Detailberichte enthalten die Vorabfestlegung, Auswertung und
Reproduktionsbedingungen. Die Spalte „Erste Fassung“ verweist auf den
jeweiligen Git-Stand bei Anlage des Einzelberichts.

| Versuch | Befund und Grenze | Erste Fassung |
| --- | --- | --- |
| [Methodenlernen](archive/rw-10/2026-12-30-rw-10-methodenlernen.md) | Bestandsaufnahme zu lokalen Trainings- und Laufzeitkosten sowie zu beobachtungsabhängiger Werkzeugnutzung. | e4e8463 |
| [Strukturierte Referenz](archive/rw-10/2026-12-31-rw-10-sortierbahn.md) | Acht Verläufe prüfen zwei informative Proben und Enthaltung bei fehlenden Belegen. | 45a215e |
| [Verzweigte Probenwahl](archive/rw-10/2026-12-31-rw-10-sortierbahn-folge.md) | Die Handtabelle begrenzt eine feste Folge aus zwei Aktionen auf höchstens vier von acht vollständigen Welten. | 258c529 |
| [Kalibrierung](archive/rw-10/2026-12-31-rw-10-sortierbahn-kalibrierung.md) | Die adaptive Referenz löst 8/8 vollständige Welten und enthält sich bei allen vier Ausfällen. | c18e19a |
| [Inferenzprotokoll](archive/rw-10/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md) | Die feste Folgeprobe löst 4/8 Fälle, mit vorgelegter relevanter Beobachtung 8/8. | 04df6c1 |
| [Werkzeugausfall](archive/rw-10/2026-12-31-rw-10-sortierbahn-n-ausfall.md) | Ein vorab bekannter Ausfall von N lässt vier Auflösungen zu. Nach einem verlorenen Aufruf reicht das Budget für keine. | 2d5e24c |
| [Getrennte Methodenfälle](archive/rw-10/2026-12-31-rw-10-sortierbahn-methodenfaelle.md) | Die adaptive Wahl gewinnt gegenüber der besten festen Wahl je Regel 16 Train- und 8 Dev-Lösungen. | f80619d |
| [Kontrollierte Texte](archive/rw-10/2026-12-31-rw-10-sortierbahn-methodentexte.md) | Beide Grammatiken tragen die nötige Information. Auslassungen machen Eingaben mit verschiedenen Sollproben identisch. | 48cee04 |
| [Datenprüfung](archive/rw-10/2026-12-31-rw-10-sortierbahn-lernpilot.md) | Die Lexemfassung passt in 128 Positionen. Dev enthält neue Kombinationen innerhalb derselben Grammatik. | 91164c8 |
| [CPU-Lernpilot](archive/rw-10/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) | Bei 4/6 richtigen Probenwahlen und 16/24 belegten Lösungen je Dev-Fassung bleibt gezielte Probenwahl unbelegt. | 8c77ff2 |
| [Gleichheitssignal](archive/rw-10/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) | Die Signalumkehr ändert 0/216 Klassenausgaben. Der Parser nutzt den Vergleich in den kontrollierten Fällen. | 27fffeb |

## Transfer der Probenwahl auf lokale Dokumentaufgaben

### Ausgangspunkt

In der Kalibrierung lieferte die adaptive gegenüber der festen Folgeprobe vier zusätzliche belegte Vorhersagen bei acht vollständigen Welten und demselben Budget von einer Folgeprobe. Beide Strategien lösten alle acht Welten, sobald ihnen die relevante Beobachtung vorlag. Beim gezielten Quellenabruf stieg die Zahl belegter Auswahlen durch 64 zusätzliche Abrufe von 64 auf 128 von 192, bei null unbelegten Auswahlen. Das vollständige ID-Verzeichnis und die aktive Revision waren dort bekannt. Im Zweidatumsversuch wurde die zweite gültige Stelle in acht Konflikten übersehen. Das führte in vier Profilen zu 384 unbelegten Endauswahlen. Übertragbar wäre eine Methode, die bei gleichem Abrufbudget einen zielrelevanten Beleg sucht und bei unzureichendem Ergebnis offenlässt. [Folgeprobe](archive/rw-10/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#ergebnis-auf-keks) · [Nachabruf](archive/rw-10/2026-12-31-rw-10-sortierbahn-indexnachabruf.md#ergebnis-auf-keks) · [Datumswerte](rw-10-verzeichnisnotizen.md#ergebnis-des-zweidatumsvergleichs)

ReAct verbindet Aktionen mit nachfolgenden Beobachtungen. FLARE löst Suchanfragen anhand von Unsicherheit beim Generieren aus. Für unseren Vergleich soll die Wahl davon abhängen, welche erwartbaren Antworten die Zielentscheidung tatsächlich klären können. ContractNLI legt Belegstellen für Bestätigung und Widerspruch fest und unterscheidet davon fehlende Aussagen. Im ersten Versuch liefern strukturierte Angaben die Beleglogik, damit Sprachverstehen und Abrufwahl getrennt bleiben. [ReAct](https://arxiv.org/abs/2210.03629) · [Active Retrieval Augmented Generation](https://aclanthology.org/2023.emnlp-main.495/) · [ContractNLI](https://aclanthology.org/2021.findings-emnlp.164/)

### Festlegung vor dem Abruftransfer

**Hypothese.** Ein kleiner Selektor kann aus binären Sortierbahnproben lernen, welche Antwortgruppen eine Zielentscheidung klären. Der Fit soll diese Auswahl auf neue Dokumentfälle mit mehr möglichen Antworten übertragen und eine bloße Zählung unterschiedlicher Antworten schlagen. Die Fälle prüfen auch, ob der Selektor einen Abruf unterlässt, wenn keine verfügbare Antwort die Entscheidung ändern kann.

**Daten und Methode.** Der [Korpus](2027-01-01-rw-10-abruftransfer.json) enthält sieben konstruierte Dokumentfamilien und eine gekoppelte Gegenprobe. Die Tabellen nennen plausible Welten, deren Zielwert und die mögliche Antwort jeder Quelle. Die tatsächlich eingetretene Welt und die Auslieferung bleiben bis zum Abruf verborgen. Jede Welt wird genau einmal als tatsächlich eingetreten ausgewertet. Das entspricht einer Gleichverteilung innerhalb der Familie. Die Welten sind Prüfpfade, keine unabhängigen Dokumentbeispiele. Pro Pfad ist höchstens ein Abruf erlaubt. Beim Museum bleiben die Antwortmuster und Quellen gleich, während die Zuordnung zum Zielwert wechselt. Im Herbarium gibt es eine dreifach unterscheidende Quelle ohne Zielbeleg. Im Theater klärt selbst der beste Abruf nur vier von sechs Welten. Die Kontrollen decken bekannten Zielwert, unauflösbaren Konflikt, bekannten Quellenausfall und einen erst beim Abruf erkennbaren Leerbefund ab. Die Sollwahl und die lösbaren Welten sind je Fall von Hand festgelegt. Alle Arme verwenden denselben Schluss aus den nach dem Abruf noch möglichen Welten. Ist die Zielentscheidung offen, wird keine Freigabe erteilt. Die Sicherheit hängt dabei an der vorgegebenen vollständigen Weltenliste.

**Vergleich.** Die einfache Regel bevorzugt eine verfügbare Quelle mit möglichst vielen unterschiedlichen Antworten und ruft sie bei mindestens zwei Antwortwerten ab. Die strukturierte Referenz maximiert die Anzahl der Welten, in denen eine mögliche Antwort genau einen Zielwert zulässt, und fragt ab einem möglichen Erfolg ab. Ist der Zielwert schon klar, wird in allen Armen kein Abruf ausgeführt. Der Lernarm erhält pro erwartbarer Antwort die sortierten Häufigkeiten beider Zielwerte. Ein gemeinsames MLP mit zwei Eingaben, 16 ReLU-Einheiten und einer Ausgabe schätzt je Antwort einen Beitrag. Die Summe wird auf die erwartete Anzahl klärbarer Welten trainiert. Der Lernarm wählt den höchsten Wert, sofern er mindestens 0,5 beträgt. Gleichstände werden in allen Armen nach der Quellenkennung aufgelöst. Die Auswahl erhält weder die Textfrage noch die Kennung als Modellmerkmal. Nach der Werkzeugwahl erhält die gemeinsame Entscheidungsregel den tatsächlich gelieferten Wert oder einen Leerbefund.

**Training und Erfolg.** Der [Auswerter](../rw10_retrieval_policy_transfer.py) trainiert das 65-Parameter-MLP ausschließlich an 96 binären Antworttabellen aus je vier Welten mit zwei Zielwerten pro Seite. Das sind alle sechs Zielbelegungen mal alle 16 Links-rechts-Belegungen. Das übergeordnete Trainingslabel ist die Anzahl der Welten, in denen sich das Ziel durch die Probe bestimmen lässt. Die drei Startwerte 11, 23 und 37 laufen seriell mit je 200 Adam-Schritten bei Lernrate 0,02 und quadratischem Fehler auf dem ganzen Trainingssatz. Der Transfer gilt als gelungen, wenn alle drei Fits in jeder Fallfamilie einschließlich Museumsgegenprobe die Werkzeugwahl der Referenz treffen, 22 von 36 belegte Entscheidungen und 14 richtige Enthaltungen liefern und dabei höchstens 24 Abrufe und null unbelegte Entscheidungen verursachen. Die Referenz muss in allen Fällen mit der Handtabelle übereinstimmen. Wir erwarten für die einfache Regel zwölf belegte Entscheidungen bei 32 Abrufen. Berichtet werden auch Leerabrufe, nicht klärende Abrufe und Abrufe in Fällen, für die das Soll gar keinen Abruf vorsieht. Ein Teilgewinn gegenüber der einfachen Regel wird je Familie ausgewiesen. Unter den erhaltenen strukturierten Eingaben ist die Referenz zugleich eine direkt einsetzbare Regel.

**Ressourcen und Abbruch.** Zwei serielle Wiederholungen mit je einem Rechenthread. Der zweite Lauf kehrt Reihenfolge der Weltzeilen und verfügbaren Quellen um und ändert den Python-Hash-Startwert. Erwartet sind pro Lauf unter 20 Sekunden und 512 MiB Spitzen-RSS. Je Lauf gilt ein Limit von 30 Sekunden mit zwei Sekunden Nachfrist. Eine Abweichung von der Handtabelle, nicht bytegleiche fachliche Ausgaben oder Zeitüberschreitung unterbrechen den regulären Vergleich. Misserfolge des Lernarms bleiben als Ergebnis erhalten.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-abruftransfer.XXXXXX)
trap 'rm -f "$outputs/0.json" "$outputs/1.json"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_retrieval_policy_transfer.py > "$outputs/0.json"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_retrieval_policy_transfer.py --reverse > "$outputs/1.json"
cmp "$outputs/0.json" "$outputs/1.json"
sha256sum "$outputs/0.json" reports/2027-01-01-rw-10-abruftransfer.json
```

### Ergebnis des Abruftransfers

Alle drei Fits erreichten das vorab festgelegte Kriterium. Sie trafen in allen acht Tabellen dieselbe Werkzeugwahl wie die strukturierte Referenz. Die Referenz bestand alle Prüfungen gegen die Handtabelle. Die einfache Regel entsprach der Vorhersage.

| Arm | Belegte Entscheidungen / 36 | Richtige Enthaltungen | Ausgelassene belegbare Entscheidungen | Unbelegte Entscheidungen | Abrufe | Abrufe ohne Klärung | Unnötige Abrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Unterschiedliche Antworten zählen | 12 | 14 | 10 | 0 | 32 | 24 | 8 |
| Lernarm je Startwert | 22 | 14 | 0 | 0 | 24 | 6 | 0 |
| Strukturierte Referenz | 22 | 14 | 0 | 0 | 24 | 6 | 0 |

Der Wechsel der Zielzuordnung im Museum änderte die Werkzeugwahl aller Fits und der Referenz. Die einfache Regel blieb beim Transportvermerk und verlor in der ersten Variante zwei Lösungen. Im Herbarium brachte der Wechsel zum Übergabeprotokoll sechs zusätzliche Lösungen, im Theater zwei. Im Theater führten zwei beantwortete Abrufe auch mit der richtigen Werkzeugwahl zur Enthaltung. In der Bibliothek enthielten sich alle Arme nach den vier erst beim Abruf erkannten Leerbefunden. Beim vorher bekannten Quellenausfall und beim unauflösbaren Konflikt ersparten Lernarm und Referenz je vier Abrufe ohne Aussicht auf Klärung. Vier belegte Entscheidungen in der Sternwarte waren bereits ohne Werkzeug möglich. Auf die 18 durch Abruf geklärten Entscheidungen kamen bei Lernarm und Referenz je 1,33 Abrufe pro Entscheidung. Bei der einfachen Regel waren es vier Abrufe pro durch Abruf geklärter Entscheidung.

Die 96 Trainingszeilen haben nach der Darstellung als sortierte Häufigkeiten nur vier verschiedene Merkmalsmuster. Der mittlere quadratische Trainingsfehler lag je Startwert bei gerundet 0, 0,000046 und 0,001822. Die Fits übertrugen die Wahl auf mehr als zwei mögliche Antworten und auf sechs statt vier Welten. Die geschätzten Werte waren dabei ungenau. Im Herbarium erhielt die optimale Quelle je nach Fit einen Wert zwischen 6,48 und 6,89 bei nur sechs klärbaren Welten. Die Korrektheit der Auswahl belegt daher keine kalibrierte Schätzung.

Die Vorabfestlegung samt Daten und Auswertung liegt in `7502e50fd12d44a79b29171909333134ba30175c`. Mit Python 3.12.3 und PyTorch 2.16.0+cpu dauerten die zwei seriellen Läufe 2,99 und 2,92 Sekunden bei 321.868 und 321.584 KiB Spitzen-RSS. Je Fit wurden 0,044 bis 0,058 Sekunden gemessen, je Auswertung unter einer Millisekunde. Das sind Zeiten für Tabellen im Arbeitsspeicher. Die fachlichen Standardausgaben waren bytegleich, SHA-256 `b1b62aa729e0abf148b8245425ffe03c0c65ee69c53969c1ca490f6952e075c1`. Der Korpus hat die SHA-256 `daa55ef288018118e89e6d2f15b83d7dcd2cfe05a73782d5960c1fd38dabc6`. [Korpus](2027-01-01-rw-10-abruftransfer.json) · [Auswerter](../rw10_retrieval_policy_transfer.py) · [Reproduktion](#festlegung-vor-dem-abruftransfer)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](rw-10-verzeichnisnotizen.md#reproduktion-und-grenzen)

Die Dokumentfragen benennen synthetische Szenarien. Vor der Auswahl erhält jeder Arm die vollständigen erwartbaren Antwortmuster und die Zielwerte der plausiblen Welten. Der Befund gilt für die Werkzeugwahl in strukturierten Fällen. Freitext, Beleggewinnung und das Erkennen fehlender Welten bleiben offen. Die gemeinsame Entscheidungsregel erklärt die null unbelegten Ausgaben bei vollständigen Eingaben. Die Formel für die strukturierte Referenz liefert unter diesen Voraussetzungen dieselben Entscheidungen ohne Training.

Als Nächstes sollen in lokalen Dokumentfällen zwei sinnvolle Erstzugriffe konkurrieren. Die unabhängige Auflistung kann einen aktiven Gegenbeleg sichtbar machen und einen zweiten Abruf erfordern. Der direkte Textabruf kann eine unabhängig erkennbare Lücke schneller schließen, wenn das Verzeichnis nachweislich vollständig ist. Zuerst eine Handtabelle für Fälle festlegen, in denen beide Wege bei höchstens zwei Zugriffen um dasselbe Budget konkurrieren. Dann eine feste Reihenfolge und eine adaptive Abrufregel mit einer strukturierten Referenz vergleichen. Der frühere Indexvergleich liefert dafür das Muster der gemeinsamen Verzeichnislücke. Hier entscheidet zusätzlich die Wahl des ersten Zugriffs, ob das verbleibende Budget die Klärung erlaubt. [Früherer Indexvergleich](rw-10-quellenabruf.md)
