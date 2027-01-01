# RW‑10 · Getrennte Sortierbahn-Fälle für Methodenlernen

## Festlegung vor dem Versuch

**Hypothese.** Zwei sichtbare Startmeldungen und eine sichtbare Handbuchregel bestimmen, welche Folgeprobe den Zielausgang belegt. Eine Strategie, die beide Eingaben berücksichtigt, findet in allen vollständigen Fällen den Zielbeleg. Bei derselben abschließenden Auswertung löst eine feste Folgeprobe je Split nur die Hälfte. Selbst die beste pro Handbuchregel festgelegte Folgeprobe kommt je Split auf höchstens zwei Drittel.

**Versuchsaufbau.** Die Startmeldungen zweier Sensoren sind bereits sichtbar. Jeder meldet `hell`, `mittel` oder `dunkel`. Das Handbuch beschreibt eine von zwei Verdrahtungen. Sind die Meldungen gleich, ist bei der ersten Verdrahtung der Messkanal `L` für die Zielkugel zuständig. Sind sie verschieden, ist `R` zuständig. Bei der zweiten Verdrahtung ist es umgekehrt. Der zuständige Kanal meldet den Zielausgang. Der andere meldet den unabhängig eingestellten Ausgang eines anderen Pfads. Es steht genau ein Aufruf zur Verfügung. Ein Ausfall erscheint erst beim Aufruf als `fehlt`. Die erlaubten Ausgaben haben das [bestehende Folgeprobenformat](2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#festlegung-vor-dem-versuch). In diesem Versuch sind die Proben zugänglich.

**Abgrenzung.** Zwei vorgelegte Sensormeldungen und ein explizit bekannter Schaltplan ersetzen die verdeckte Normalregel, die in der [Kalibrierungsfamilie](2026-12-31-rw-10-sortierbahn-kalibrierung.md) erst durch `N` bestimmt wird. Gemeinsame Schnittstelle und gemeinsames Prinzip sind beabsichtigt. Die Kalibrierungsfamilie samt Spiegelungen, Paraphrasen und Ausfallvarianten bleibt vollständig der Evaluation vorbehalten. Dieser Versuch betrifft die Auswahl nach vorgelegter Beobachtung. Die neue Familie deckt die Suche nach der ersten Informationsquelle nicht ab.

**Vergleich.** Die strukturierte Strategie, `L` fest, `R` fest und eine pro Regel feste Probe erhalten dieselben Welten. Jede Strategie erhält nur die Meldung ihres Kanals. Für alle gilt dieselbe konservative Schlussentscheidung. Beide Kanäle können unabhängig `links` oder `rechts` melden. Dadurch bleiben bei einer Meldung des unzuständigen Kanals beide Zielausgänge möglich. In vier Ausführungen je Startkontext und Regel funktioniert die Übermittlung. In vier gepaarten Ausführungen fällt der zuständige Kanal aus, unabhängig davon, ob die Strategie ihn aufruft.

**Erfolgskriterien.** Train und Dev sind nach ungeordnetem Sensorpaar disjunkt. Innerhalb jedes Splits und jeder Regel gibt es ein Paar, in dem sich nur eine sichtbare Meldung ändert und damit die richtige Folgeprobe wechselt. Bei identischen Meldungen lässt auch ein Wechsel der Handbuchregel stets die richtige Probe wechseln. Bei unverändertem Startkontext und unveränderter Meldung des anderen Pfads kehrt eine geänderte Meldung des zuständigen Pfads die richtige Zielantwort um. Verdeckt man diese Meldung durch einen Ausfall, müssen beide sonst identischen Verläufe begründet offenbleiben. Die strukturierte Strategie löst die vollständigen 48 Train- und 24 Dev-Fälle, feste Proben lösen je 24 und 12, die besten pro Regel festen Proben 32 und 16. Bei Ausfall bleiben alle 48 Train- und 24 Dev-Fälle begründet offen. Es gibt keine falsche oder unbelegte Vorhersage.

**Konfiguration und Abbruch.** Deterministische vollständige Enumeration, Python-Standardbibliothek, ein angeforderter Rechenthread, `PYTHONHASHSEED=0`, kein Training. Erwartet sind unter einer Sekunde und 32 MiB Spitzen-RSS. Ein Prüflauf mit Abbruch beim ersten Fehler und harter Grenze von 32 Sekunden einschließlich Kill-Frist. Bei einem Widerspruch zuerst die unabhängige Handtabelle mit Fallregeln und Implementierung abgleichen.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter_method_cases
```

### Handberechnete Sollwerte und Gruppen

Die Gruppengrenze umfasst beide Reihenfolgen der Meldungen, beide Regeln und sämtliche vollständigen sowie ausgefallenen Verläufe. Künftige Textfassungen derselben Fälle bleiben in derselben Gruppe. Jede Tabellenzeile bildet mit jeder Regel und jedem der vier möglichen Kanalpaare eine Welt. Wiederholte Buchstaben bezeichnen jeweils dieselbe Sensorstufe.

| Meldung 1 | Meldung 2 | Gruppe | Split | Probe Regel 1 | Probe Regel 2 |
| --- | --- | --- | --- | --- | --- |
| hell | hell | HH | Train | L | R |
| hell | mittel | HM | Train | R | L |
| hell | dunkel | DH | Train | R | L |
| mittel | hell | HM | Train | R | L |
| mittel | mittel | MM | Train | L | R |
| mittel | dunkel | DM | Dev | R | L |
| dunkel | hell | DH | Train | R | L |
| dunkel | mittel | DM | Dev | R | L |
| dunkel | dunkel | DD | Dev | L | R |

`hell, hell` und `hell, mittel` bilden das Beobachtungspaar in Train. `dunkel, dunkel` und `dunkel, mittel` bilden es in Dev. Train enthält alle drei Sensorstufen und Dev verwendet `mittel` und `dunkel`. Dev hält damit neue Kombinationen bereits gesehener Stufen zurück. Eine Gruppe enthält mehrere Versuchswelten desselben ungeordneten Sensorpaars.

| Meldung L | Meldung R | Ziel bei zuständigem L | Ziel bei zuständigem R |
| --- | --- | --- | --- |
| links | links | links | links |
| links | rechts | links | rechts |
| rechts | links | rechts | links |
| rechts | rechts | rechts | rechts |

Beim Ausfall liefert der zuständige Kanal keine Beobachtung. Bei einem Aufruf des anderen Kanals bleibt jeweils das Paar beider Zeilen mit derselben Meldung dieses Kanals übrig. In beiden Situationen bleiben beide Zielausgänge möglich. Gleiche Meldungen beider Kanäle in der verborgenen Welt ändern daran nichts.

## Umsetzung vor dem Prüflauf

Der [Fallgenerator](../../../rw10_sorter_method_cases.py) trennt den sichtbaren Startkontext von den beiden verdeckten Ausgängen. Die strukturierte Probenwahl erhält nur den Startkontext. Die Schlussentscheidung erhält die gewählte Probe und ihre Meldung. Der [Prüfer](../../../test_rw10_sorter_method_cases.py) verwendet die expliziten Solltabellen für Gruppen, zuständige Kanäle und Zielausgänge und übernimmt die bestehende Format- und Bewertungsfunktion. Das beste feste Verfahren je Regel wird durch die vier möglichen Regel-zu-Probe-Zuordnungen geprüft.

## Ergebnis auf KEKS

Python 3.12.3. Alle vier Testmethoden bestanden. `unittest` meldete 0,002 s. Der Gesamtprozess dauerte 0,05 s und erreichte 15.616 KiB Spitzen-RSS (15,25 MiB). Je Strategie gab es 48 vollständige Train-Fälle und 24 vollständige Dev-Fälle. Für jeden dieser Fälle wurde zusätzlich ein gepaarter Verlauf mit ausgefallenem Zielkanal geprüft. Jede Strategie rief pro Fall genau eine Probe auf.

| Strategie | Gelöst Train | Gelöst Dev | Begründet offen bei Ausfall, Train / Dev |
| --- | ---: | ---: | ---: |
| Strukturierte Probenwahl | 48/48 | 24/24 | 48/48 · 24/24 |
| Immer L | 24/48 | 12/24 | 48/48 · 24/24 |
| Immer R | 24/48 | 12/24 | 48/48 · 24/24 |
| Regel 1 L, Regel 2 R | 16/48 | 8/24 | 48/48 · 24/24 |
| Regel 1 R, Regel 2 L | 32/48 | 16/24 | 48/48 · 24/24 |

Die jeweils übrigen vollständigen Fälle endeten mit begründeter Enthaltung. In jedem vollständigen Fall entsprach eine relevante Probe einer belegten Lösung. Bei Ausfall blieben die Anteile richtig gewählter Kanäle je Strategie und Split gleich. Jeder Aufruf des zuständigen Kanals lieferte dann `fehlt`, jeder Aufruf des anderen Kanals lieferte einen für das Ziel unzureichenden Beleg. Es gab keine falsche oder unbelegte Vorhersage, keine falsche Enthaltung und keinen Formatfehler. Alle vorab bestimmten Beobachtungs-, Regel- und Ergebnispaarungen hielten. Die Gruppen `HH`, `HM`, `DH` und `MM` bilden Train, `DD` und `DM` bilden Dev.

Zur Regressionskontrolle wurde derselbe Befehl zusätzlich mit den Testmodulen `test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol test_rw10_sorter_method_cases` ausgeführt. Alle 19 Testmethoden bestanden. Der Gesamtprozess dauerte 0,07 s bei 16.128 KiB Spitzen-RSS (15,75 MiB).

## Schlussfolgerung und Übergabe

Bei gleichen Werkzeugen, gleichem Budget und derselben Schlussentscheidung brachte die beobachtungsabhängige Probenwahl gegenüber der stärksten pro Regel festen Wahl 16 zusätzliche Lösungen in Train und 8 in Dev. Die regelabhängige Abkürzung erreicht bereits zwei Drittel, weil ungleiche Startmeldungen in beiden Splits doppelt so häufig sind wie gleiche. Ein späterer Modellvergleich braucht deshalb neben der Gesamtrate auch gepaarte Erfolgsraten und Werte je Regel und Beobachtungstyp. Die strukturierte Referenz belegt die Trennschärfe der Versuchsanordnung. Modellleistung und Transfer auf die zurückgehaltene Kalibrierungsfamilie sind offen.

Als Nächstes sollen Train und Dev in eine kurze kontrollierte Texteingabe überführt werden. Sichtbar für die Entscheidung sind Handbuch, Startmeldungen und verfügbare Proben, nach dem Aufruf auch die gelieferte Meldung. Split, Gruppenkennung, verdeckte Ausgänge und erwartete Antwort dienen der Auswertung. Vor einem Trainingslauf ist zu prüfen, dass ein reiner Textwechsel die Sollantwort erhält und dass bei sonst gleicher Eingabe entweder ein Regelwechsel oder eine einzelne geänderte Startmeldung die Sollprobe ändert. Gepaarte Kontrollen ohne Handbuch oder ohne Startmeldungen quantifizieren die Abkürzungen. Die Kalibrierungsfamilie darf weiterhin erst nach dem Einfrieren des Modells zur Evaluation verwendet werden.
