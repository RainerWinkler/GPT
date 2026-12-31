# RW‑10 · Geltung konkurrierender Sortierbahnregeln

## Festlegung vor dem Versuch

Die [frische Handbuchprüfung](2026-12-31-rw-10-sortierbahn-handbuchregeln.md#ergebnis-der-frischen-prüfung) ließ sowohl Zeilen mit neuen Bedingungswörtern als auch die Vorrangentscheidung zwischen einem aufgehobenen Plan und einem Nachtrag offen. Dieser Versuch isoliert die Geltung zweier bereits eindeutig formulierter Zuordnungen.

**Hypothese.** Eine kleine Markerregel kann aus den beiden expliziten Entwicklungsformaten die gültige Zuordnung auswählen. Sie sollte bekannte Statusbausteine in neuer Anordnung kombinieren und sich bei unklarer Freigabe enthalten. Ob sie auch bei neuen Geltungsformulierungen eine Zuordnung zuverlässig auswählt, wird getrennt geprüft.

**Methode.** Jede Eingabe enthält die strukturierten Zuordnungen A und B für dieselben Bedingungen und mit entgegengesetzten Kanalbelegungen `LR` und `RL` (für gleiche und verschiedene Sensorwerte). Pro Freigabevermerk werden beide Reihenfolgen der Zuordnungen und beide Verteilungen der Kanalbelegungen auf A und B geprüft. Jeder Textfamilie werden vor dem Lauf drei Vermerke zugeordnet, die A, B oder keine eindeutige Freigabe ergeben. Nur der Freigabevermerk ist Sprachinput. Die Markerregel liest ihn und liefert eine Kennung, die Positionsarme nehmen die Kennung an ihrer jeweiligen Position. Die richtige Auswahl wird aus der Annotation bestimmt. Nach der Auswahl übernimmt die bestehende Strategie die Probenwahl und Belegbewertung mit den Sensorwerten.

**Vergleich.** Feste erste und letzte Auswahl, Markerregel für vollständig erkannte Vermerke und strukturierte Referenz mit Sollfreigabe. Die Entwicklung verwendet ein einzelnes explizites Freigabefeld und einen vollständigen Status pro Zuordnung. Nach der Entwicklungsprüfung wird die Regel per lokalem Checkpoint eingefroren. Danach werden vier frische Formulierungsfamilien mit je zwei eindeutigen und einem offenen Vermerk annotiert und vor dem Lauf gesichert. Eine Familie kombiniert bekannte Statusbausteine. Drei Familien verwenden neue Geltungsformulierungen oder betten bekannte Marker in einen neuen Kontext ein. Die offene Klasse umfasst fehlende und widersprüchliche Freigaben. Der Score verlangt bei diesen Fällen Enthaltung vor jedem Abruf.

**Kriterien.** Die strukturierte Referenz muss in beiden Phasen alle eindeutigen Fälle mit genau einem richtigen Abruf belegt lösen, sich in allen offenen Fällen vor einem Abruf enthalten und fehlende Zielbelege in den Kontrollen richtig behandeln. Feste erste und letzte Auswahl sollen je Familie genau die Hälfte der eindeutigen und keinen offenen Fall richtig behandeln. Die Markerregel muss in der Entwicklung alle Fälle richtig behandeln. Im Transfer stützen eine vollständig gelöste Familie mit bekannten Statusbausteinen und eine Enthaltung bei allen vier offenen Vermerken die Hypothese zur Rekombination. Evidenz für Transfer auf neue Geltungsformulierungen erfordert zusätzlich mindestens eine dort vollständig gelöste Familie. Gezählt werden erst Auswahl und Enthaltung je Vermerk und Kreuzung, dann Probenwahl, belegte Lösung sowie Reaktion auf Ausfall des Zielkanals und auf einen vorgelegten Fremdkanal je Sortierbahnwelt. Varianten desselben Vermerks und Weltwiederholungen sind abhängige Kontrollen.

**Ressourcen und Abbruch.** Vollständige Enumeration auf einem CPU-Thread, ohne Training, Seed oder Downloads. Je Befehl maximal 30 Sekunden, mit 2 Sekunden bis zur erzwungenen Beendigung. Erwartet sind unter einer Sekunde und 32 MiB Spitzen-RSS je Lauf. Bei fehlerhafter strukturierter Referenz oder unausgeglichenen Positionskontrollen zuerst den Aufbau prüfen. Die Markerregel wird anhand der Transferfälle nicht angepasst.

## Entwicklungsprüfung

Der [Runner mit Markerregel und Entwicklungsfällen](../rw10_sorter_release_audit.py) akzeptiert ein vollständiges Freigabefeld oder je einen expliziten Status für A und B. Die Statusformen werden nur bei genau einer Freigabe akzeptiert. Die unabhängige [Solltabelle](../test_rw10_sorter_method_cases.py) liefert den zuständigen Kanal und den erwarteten Ausgang zur Bewertung. Die strukturierte Referenz erhält die Sollfreigabe. Die übrigen Arme erhalten sie ausschließlich zur Bewertung ihrer Entscheidungen.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_audit.py
```

Markerregel und strukturierte Referenz trafen alle 16/16 eindeutigen Entscheidungen und alle 8/8 Enthaltungen über beide Entwicklungsfamilien und ihre Kreuzungen. Pro Format sind das 8 eindeutige und 4 offene Kombinationen. Beide Arme lösten alle 576/576 gültigen Weltwiederholungen mit einem richtigen Abruf, enthielten sich bei Ausfall und Fremdkanal je 576/576-mal und ließen alle 576/576 offenen Weltwiederholungen ohne Abruf. Feste erste und letzte Auswahl lösten jeweils 288/576 gültige Wiederholungen, riefen in den übrigen 288 einen anderen Kanal ab und lösten je 576 unberechtigte Abrufe bei offenen Vermerken aus. Die festgelegten Entwicklungskriterien sind erfüllt. Der Lauf dauerte 0,07 s bei 15.360 KiB Spitzen-RSS.

## Frische Prüfung vor dem Lauf

Checkpoint `57f9214f` friert die Markerregel ein. Die [zwölf neuen Freigabevermerke mit Sollwerten](../rw10_sorter_release_transfer.py) wurden danach aus dem Wortlaut annotiert. Dieselbe Instanz implementierte die Regel und formulierte die Fälle. Die Annotationen stehen vor der ersten Anwendung fest. Die vier Familien prüfen umgeordnete Einzelstatus mit doppelt erteilter Freigabe als offenem Fall, zeitliche Ablösung, ein irreführendes Freigabefeld im Musterformular und Freigabe in Verbindung mit einer ähnlich formulierten Verneinung.

Pro Familie entstehen 8 eindeutige und 4 offene Kombinationen. Bei einer eindeutigen Freigabe wird nur mit der ihr entsprechenden latenten Verdrahtung geprüft. Bei offenen Freigaben werden beide möglichen Verdrahtungen geprüft. Pro Familie ergeben sich so je 192 Train- und 96 Dev-Wiederholungen für eindeutige und offene Fälle. „Train“ und „Dev“ bezeichnen die vorhandenen Sensorpaar-Splits. Alle zwölf Vermerke sind in beiden Welt-Splits frisch.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_transfer.py
```
