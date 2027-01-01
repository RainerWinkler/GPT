# RW‑10 · Datenprüfung vor dem Lernpilot

## Festlegung vor dem Versuch

**Hypothese.** Vollständige sichtbare Eingaben für Probenwahl und Schlussentscheidung bleiben nach Phasen und Split getrennt. Das Entfernen der Sensormeldungen erzeugt erwartete Überschneidungen zwischen den reinen Auslassungskontrollen beider Splits. Ein Zeichen-Tokenizer kann `dunkel` mit aus Train gelernten Token-IDs darstellen. Ein lexikalischer Tokenizer macht die Eingaben kürzer, muss den neuen Sensorwert aber mit Einzelbytes darstellen.

**Methode und Vergleich.** Der Audit verwendet beide [Methodentextfassungen](2026-12-31-rw-10-sortierbahn-methodentexte.md) mit ihren vorhandenen Splits. Die erste Phase erhält Startkontext und Auftrag. Die zweite erhält zusätzlich genau eine Meldung. Sie umfasst reguläre Zielbelege, Zielkanalausfälle und Meldungen des unzuständigen Kanals. Die separat ausgewiesenen Auslassungskontrollen ändern ausschließlich die erste Phase. Sollantworten stammen aus der strukturierten Strategie, die bereits mit der unabhängigen Handtabelle geprüft wurde. Die Kalibrierungsfamilie wird für den Audit nicht eingelesen.

Beide Tokenizer werden ausschließlich auf den vollständigen Train-Eingaben beider Phasen und Fassungen festgelegt. Die Lexemvariante trennt Wörter, Leerraum und Satzzeichen mit einem regulären Ausdruck. Die Zeichenvariante verwendet Unicode-Zeichen als Einheiten. Unbekannte Einheiten werden exakt als UTF-8-Bytes mit eigenen reservierten IDs erhalten. Für beide Varianten werden Länge, Rundlauf und in den vollständigen Train-Eingaben tatsächlich beobachtete IDs geprüft. Labels werden als getrennte Klassen gezählt. Sie fließen nicht in die Eingabetoken oder deren Längen ein. Sichtbare Eingaben werden innerhalb einer Phase und eines Splits dedupliziert. Für die spätere Auswertung bleiben Fallzahlen auf Welt- und auf Eingabeebene unterscheidbar.

**Erfolgskriterien.** Ohne Auslassung gibt es keine Überschneidungen zwischen Train und Dev für `(Phase, sichtbarer Text)` oder `(Phase, Eingabetoken)` und keine widersprüchlichen Labels pro vollständiger Eingabe. Alle Eingaben bleiben beim Kodieren und Dekodieren exakt erhalten. Die Auslassung ohne Sensormeldungen ergibt je zwei gemeinsame Eingaben pro Fassung allein unter den Auslassungskontrollen. Die Kontrolle ohne Handbuch bleibt über die Splitgrenze disjunkt. Als Kandidat für den Lernpilot kommt zuerst die Variante infrage, die sämtliche Dev-Eingaben mit in Train tatsächlich beobachteten IDs und ohne Abschneiden in höchstens 384 Positionen darstellt. Die Längen werden zusätzlich mit den 256 Positionen aus RW‑7 verglichen.

**Konfiguration und Abbruch.** Deterministische Enumeration mit der Standardbibliothek und `PYTHONHASHSEED=0`, ein angeforderter Rechenthread. Regressionsprüfung der vorhandenen Sortierbahn-Tests und anschließend der Daten-Audit. Erwartet sind unter einer Sekunde und 32 MiB Spitzen-RSS je Prozess. Beide Kommandos haben ein Zeitlimit von 30 Sekunden und eine Kill-Frist von 2 Sekunden. Bei Verletzung eines Prüfkriteriums wird der Lernpilot bis zur Klärung zurückgestellt. In diesem Abschnitt ist kein Training vorgesehen.

## Vorab festgelegte Metriken für den Lernpilot

| Prüfgröße | Auswertung |
| --- | --- |
| Probenwahl | Anteil relevanter Proben pro Split und Fassung. Feste Kanalwahl und die beste feste Wahl pro sichtbarer Regel dienen als Vergleich. Im Hauptwert zählt jede unterschiedliche vollständige Eingabe einmal. |
| Regel- und Meldungspaare | Anteil mit beiden Sollproben richtig und zusätzlich Anteil mit beliebigem Kanalwechsel. Verdeckte Ausgangsvarianten zählen auf der Eingabeebene einmal. Ein Wechsel allein kann auch beide Antworten vertauschen. |
| Schluss bei vorgelegter Meldung | Jeweils getrennte Raten für korrekte Zielvorhersagen mit intaktem Zielkanal und korrekte Enthaltung bei Zielkanalausfall oder Meldung des unzuständigen Kanals. Zusätzlich falsche Enthaltungen, falsche Zielvorhersagen und unbelegte Zielvorhersagen zählen. Eine Referenz übernimmt jeden sichtbaren Ausgang und enthält sich nur bei Ausfall. |
| Interaktiver Ablauf | Genau eine vom Modell gewählte Probe ausführen und die resultierende Schlussentscheidung bewerten. Mit der Schlussleistung bei gezielt vorgelegter Zielprobe für dieselben Welten vergleichen. Anteil sinnvoller und unnötiger Abrufe sowie die Schlussfehler nach korrekter und falscher Wahl getrennt berichten. |
| Auslassung vor dem Abruf | Ohne Nachtraining jeweils Handbuch oder beide Startmeldungen entfernen. Trefferquote auf der natürlichen Verteilung und beide korrekten Antworten im entsprechenden Wechselpaar berichten. Die empirischen Mehrheitsgrenzen sind 50 % ohne Handbuch, rund 67 % ohne Meldungen und 50 % pro einzelner Wahl in den durch Auslassung identischen Paaren. |

Die Vollständigkeitsreferenz ist die validierte Parser-Regel. Ein vorläufiges Signal für Methodenlernen im Pilot erfordert auf Dev je Fassung mehr korrekte Probenwahlen als die feste Wahl je Handbuchregel erreicht (mehr als 4/6), bei beiden Paartypen mindestens ein korrekt gelöstes Paar und bei vorgelegter Meldung je Fassung mehr korrekte Schlussentscheidungen als die bloße Übernahme des sichtbaren Ausgangs im Mittel der drei gleich gewichteten Arten. Alle Einzelraten werden berichtet. Der kleine Dev-Split bleibt ein Entwicklungsvergleich. Eine abschließende Transferbewertung benötigt die Evaluation nach dem Einfrieren.

## Prüflauf

Der [Audit](../../../rw10_sorter_learning_audit.py) erzeugt dieselben sichtbaren Eingaben für beide Tokenizer. Die Auslassungskontrollen werden weder zum Festlegen des Vokabulars noch zur Bestimmung der in Train beobachteten IDs verwendet.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text

OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_learning_audit.py
```

### Regression

Alle 23 Sortierbahn-Tests bestanden in 0,013 s Testzeit. Der Prozess dauerte 0,07 s bei 16.128 KiB Spitzen-RSS. Damit ist die bestehende Prüfung der strukturierten Strategie, des Parsers und der unabhängigen Solltabellen für diesen Lauf bestätigt.

### Erster Audit und Wiederholung

Der erste Audit stoppte nach der Lexemvariante, weil diese entgegen der Hypothese keine Bytes für unbekannte Einheiten benötigte. Er zeigte bereits null neue Lexeme in Dev, vollständige Train-Abdeckung und höchstens 108 Tokens. Der Prozess dauerte 0,06 s bei 14.080 KiB Spitzen-RSS. Laut der [unabhängigen Splittabelle](2026-12-31-rw-10-sortierbahn-methodenfaelle.md#handberechnete-sollwerte-und-gruppen) enthält die Train-Gruppe `DH` den Wert `dunkel` in beiden Sensorpositionen. Dev enthält die zurückgehaltenen Paare `DD` und `DM`. Die Vorhersage über unbekannte Einheiten war falsch. Für die Wiederholung wird die Eignung beider Varianten ermittelt. Die tatsächlichen Eignungsgrenzen und die Prüfungen auf Verlustfreiheit, Splitüberschneidungen und widersprüchliche Labels gelten weiter.

### Vollständiges Ergebnis

Der wiederholte Audit bestand in 0,07 s bei 14.464 KiB Spitzen-RSS. In jeder Fassung gab es je 48 Train- und 24 Dev-Welten pro Versuchsarm. Die doppelten sichtbaren Eingaben entstehen etwa dann, wenn nur der verdeckte Ausgang des nicht aufgerufenen Kanals variiert. Nach Deduplikation bleiben je Fassung folgende Nenner für die getrennten Metriken.

| Prüfgröße | Train | Dev |
| --- | ---: | ---: |
| Probenwahl | 12 | 6 |
| Vorgelegter intakter Zielkanal | 24 | 12 |
| Ausfall des Zielkanals | 12 | 6 |
| Vorgelegte Meldung des unzuständigen Kanals | 24 | 12 |
| Summe unterschiedlicher vollständiger Eingaben | 72 | 36 |
| Regelwechselpaare für die Probenwahl | 6 | 3 |
| Meldungswechselpaare für die Probenwahl | 2 | 2 |

Alle vollständigen Eingaben waren ohne Splitüberschneidung und hatten eindeutige Labels. Beide Tokenizer rekonstruierten sämtliche Texte exakt. Bei beiden Tokenizern gab es auch auf Tokenebene genau vier gemeinsame phasengleiche Eingaben zwischen Train und Dev. Diese bestanden aus den beiden Handbuchregeln in je zwei Fassungen nach Entfernung beider Sensormeldungen. Die vollständigen Train-Eingaben hatten keine Überschneidungen mit den Dev-Auslassungskontrollen. Die Kontrolle ohne Handbuch war ebenfalls zwischen den Splits disjunkt.

| Fassung und Phase | Lexeme Train / Dev | Zeichen Train / Dev |
| --- | --- | --- |
| Felder, Probenwahl | 64 / 64 | 180–184 / 184 |
| Felder, Schluss | 69 / 69 | 220–225 / 224–225 |
| Sätze, Probenwahl | 92 / 92 | 251–255 / 255 |
| Sätze, Schluss | 102–108 / 102–108 | 305–323 / 309–323 |

Die Lexemvariante lernte 55 Einheiten aus Train, die Zeichenvariante 50. Keine der Dev-Eingaben einschließlich der Auslassungen nutzte reservierte Byte-IDs oder andere in Train unbeobachtete IDs. Alle 60 Train- und 30 Dev-Satzfassungen der Schlussphase überschritten mit Zeichen die 256 Positionen aus RW‑7. Beide Tokenizer erfüllten die vorab festgelegte Eignungsgrenze von 384 Positionen. Mit Lexemen passten auch alle vollständigen Eingaben einschließlich der Satzfassungen in 128 Positionen.

## Einordnung und nächster Schritt

Der erste Lernpilot soll die kürzere Lexemvariante mit 128 Positionen verwenden. Damit kann er beide Textfassungen bei gleichem Kontextlimit verarbeiten. Dev prüft neue Kombinationen bekannter Sensorstufen in derselben Grammatik. Bei späteren Paraphrasen können reservierte Byte-IDs vorkommen, die im Pilot untrainiert bleiben. Ihre Nutzung ist dann vor der Interpretation der Ergebnisse gesondert auszuweisen.

Nächster Versuch ist ein begrenzter CPU-Lauf mit einem kleinen gemeinsamen Textencoder und separaten Klassen für Probenwahl und Schlussentscheidung. Ein erster Startwert genügt zur technischen Prüfung. Festpunkte für Schritte und Zeit sowie Modellgröße und Speicherbedarf vor dem Lauf dokumentieren. Train umfasst die 144 unterschiedlichen vollständigen Eingaben beider Fassungen. Die 72 unterschiedlichen vollständigen Dev-Eingaben, der interaktive Vergleich und die Auslassungskontrollen werden mit den vorab bestimmten Metriken ausgewertet. Für die Kalibrierungsfamilie erst nach Einfrieren des Checkpoints einen passenden Auswertungsadapter festlegen. Der Audit liefert Daten- und Repräsentationsbefunde. Die Leistung eines trainierten Modells bleibt offen.
