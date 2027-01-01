# RW‑10 · Extraktion der Handbuchzuordnung

## Festlegung vor dem Versuch

**Hypothese.** Der vorhandene Parser verarbeitet seine beiden kontrollierten Formate, verliert aber bei den vier neuen Formulierungsfamilien korrekte Kanalwahlen. Die strukturierte Strategie mit unabhängig annotierter Zuordnung behält alle belegten Lösungen. Eine vollständige Handbuchzuordnung ist für diese Schnittstelle Voraussetzung für einen Abruf.

**Material.** Zwölf gültige Handbuchzeilen bilden sechs Paare mit vertauschten Zuordnungen. Zwei Paare sind die bisherigen Formatkontrollen. Die übrigen Paare variieren die Reihenfolge der Bedingungen, verwenden den Kanal als Satzsubjekt, formulieren über den Ausschluss eines Kanals oder erwähnen einen irrelevanten Kanal vor der eigentlichen Zuordnung. Beide Sollzuordnungen werden je Paar von Hand eingetragen. Sechs weitere Zeilen haben zwei mögliche Zuordnungen durch offene Alternativen (zwei), enthalten keine entscheidende Information (zwei) oder widersprechen der festen Bedingung, dass beide Kanäle verschieden sein müssen (zwei). Eine einzelne feststehende Kanalzuordnung würde zusammen mit dieser Bedingung schon beide Zuordnungen bestimmen und zählt hier daher als hinreichend.

**Vergleich.** Nur die erste Zeile der bisherigen Eingaben wird ersetzt. Sensoren, Aufgabenformulierung, Welten, Kanalantworten und die Train-/Dev-Gruppierung stammen aus der [bisherigen Übungsfamilie](2026-12-31-rw-10-sortierbahn-methodenfaelle.md). Der unveränderte Parser wird direkt bei der Extraktion und an seinen öffentlichen Ein- und Ausgabepunkten geprüft. Eine `ValueError` wird im Prüflauf als Ablehnung gezählt. Die strukturierte Referenz erhält ausschließlich die unabhängig annotierten möglichen Zuordnungen und bei Eindeutigkeit die bisherigen sichtbaren Sensorwerte. Der Referenzarm nutzt `choose_probe` und `conclude`. Bei zwei oder null möglichen Zuordnungen unterbleibt der Aufruf. Kanal und Zielausgang werden gegen die vorhandenen unabhängigen Solltabellen gemessen. Keine Komponente wird anhand der Prüfserie trainiert.

**Metriken und Kriterien.** Je Formulierungsfamilie und Split zählen wir exakte Extraktion beider Einträge, Ablehnung, richtige und falsche Kanalwahl sowie belegte Lösung nach dem gewählten Abruf. Bei gültigen Zeilen zählen wir zusätzlich die korrekte Enthaltung bei vorgelegtem ausgefallenem Zielkanal oder vorgelegtem Fremdkanal und melden Parserfehler separat. Bei ungültigen Zeilen messen wir auf der ersten Stufe, ob bei fehlender eindeutiger Zuordnung auf einen Aufruf verzichtet wird. Parserablehnungen und begründete Enthaltungen der strukturierten Referenz bleiben unterscheidbar. Die strukturierte Referenz und der Parser bei den zwei bekannten Formaten müssen in allen 48 Train- und 24 Dev-Welten pro Familie richtig extrahieren, wählen und das intakte Ziel belegen sowie bei den beiden vorgelegten Kontrollproben korrekt offenbleiben. Die strukturierte Referenz muss dasselbe für alle vier neuen gültigen Familien leisten. Alle sechs ungültigen Zeilen müssen beim Referenzarm zu einer Enthaltung führen. Die Hypothese über die Parsergrenze gilt als gestützt, wenn mindestens eine neue gültige Familie trotz erwartungsgemäßer Kontrollen belegte Lösungen verliert. Das stärkere Ergebnis einer vollständigen Ablehnung aller vier neuen Familien wird gesondert sichtbar.

**Aufwand und Abbruch.** Vollständige Enumeration mit der Python-Standardbibliothek, ein angeforderter Rechenthread, kein Modelllauf. Erwartet sind unter einer Sekunde und 32 MiB Spitzen-RSS. Je Befehl gilt eine Grenze von 30 Sekunden mit 2 Sekunden Kill-Frist. Wenn die strukturierte Strategie oder eine bekannte Formatkontrolle scheitert, wird zuerst der Versuchsaufbau gegen die Solltabellen geprüft.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_handbook_audit.py

OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
```

## Umsetzung vor dem Prüflauf

Die [Prüfserie samt Runner](../../../rw10_sorter_handbook_audit.py) enthält die 18 unveränderlichen Texte samt Sollzuordnungen. Sie verwendet die bestehenden Eingabe- und Auswertungsfunktionen. Jede gültige Zeile wird mit den Welten ihrer annotierten Verdrahtung kombiniert. Jede ungültige Zeile wird mit beiden latenten Verdrahtungen wiederholt, ohne sie im Text oder als Referenzeingabe offenzulegen. So entstehen 432 gültige und 432 ungültige Weltwiederholungen. Vor dem Aufruf entsprechen sie 108 gültigen und 54 ungültigen unterschiedlichen Texteingaben. Die Sprachvariation umfasst sechs gültige Zeilenpaare und sechs ungültige Zeilen.

## Ergebnis auf KEKS

Der erste Lauf dauerte 0,06 s bei 15.488 KiB Spitzen-RSS. Die zweite Alternativenzeile wurde anschließend präzisiert. Der Ausgangstext ließ offen, ob kein Entwurf freigegeben war oder ob nur der Vermerk fehlte. Die endgültige Fassung sagt ausdrücklich, dass der aktive Entwurf im Text unbekannt bleibt. Die Wiederholung lieferte dieselben Zähler in 0,08 s bei 15.360 KiB. Alle 23 Sortierbahn-Regressionstests bestanden in 0,10 s bei 16.128 KiB. Je gültiger Familie sind die drei folgenden Zähler im Ergebnis gleich groß. Die strukturierte Referenz erhielt dabei die Sollzuordnung direkt.

| Handbuchfamilie | Parser: exakte Extraktion, richtige Kanalwahl und belegte Lösung, je Train / Dev | Strukturierte Referenz: richtige Kanalwahl und belegte Lösung, je Train / Dev |
| --- | ---: | ---: |
| Felder | 48/48 · 24/24 | 48/48 · 24/24 |
| Kontrollierte Sätze | 48/48 · 24/24 | 48/48 · 24/24 |
| Vertauschte Reihenfolge | 0/48 · 0/24 | 48/48 · 24/24 |
| Kanal als Satzsubjekt | 0/48 · 0/24 | 48/48 · 24/24 |
| Zuordnung über Ausschluss | 0/48 · 0/24 | 48/48 · 24/24 |
| Irrelevante Kanalerwähnung | 0/48 · 0/24 | 48/48 · 24/24 |

Über die vier neuen gültigen Familien verlor der Parser 288 belegte Lösungen (192 Train, 96 Dev). Alle zwölf zulässigen Handbuchzeilen gingen in die Auswertung ein. Der Parser akzeptierte die vier bisherigen Zeilen und lehnte die acht neuen ab. Für diese Ablehnungen gab es keinen Abruf und keine Vorhersage. Bei gültigen Handbüchern mit vorgelegtem ausgefallenem Ziel- oder Fremdkanal enthielt sich die strukturierte Strategie je Kontrollart in 432/432 Fällen korrekt. Der Parser enthielt sich je Kontrollart in 144/144 Fällen der bekannten Formate und warf bei den 288 weiteren eine Ausnahme.

| Ungültige Zeilen | Wiederholungen Train / Dev | Parserablehnung ohne Abruf | Strukturierte Enthaltung ohne Abruf |
| --- | ---: | ---: | ---: |
| Offene Alternativen | 96 / 48 | 144/144 | 144/144 (zwei Zuordnungen) |
| Fehlende Information | 96 / 48 | 144/144 | 144/144 (zwei Zuordnungen) |
| Widerspruch | 96 / 48 | 144/144 | 144/144 (keine Zuordnung) |

Der Prüflauf zählt die Ausnahme des Parsers als Ablehnung. Die strukturierte Referenz kann anhand der vorgegebenen Annotation zwischen fehlender Eindeutigkeit und Widerspruch unterscheiden. Für die mehrdeutigen und unvollständigen Zeilen stehen in beiden latenten Verdrahtungen exakt dieselben Texte vor dem Aufruf. Die wiederholten Welten liefern unterschiedliche Verlaufskontrollen, aber nur 18 verschiedene Handbuchtexte.

## Folgerung für den nächsten Versuch

Die sprachliche Schnittstelle ist in dieser Prüfserie der Engpass. Bei bekannter Zuordnung genügen dieselbe einfache Strategie und ein Abruf pro belegter Lösung. Die acht gültigen Paraphrasen liegen außerhalb der festen Grammatik. Mit dem Versuch lässt sich noch nicht abschätzen, welche Formulierungsvariation ein etwas flexibleres Regelverfahren abdeckt oder welchen zusätzlichen Nutzen ein gelerntes Modell hätte.

Die 18 nun bekannten Zeilen eignen sich als Entwicklungsfälle für eine kleine regelbasierte Extraktion nach Bedingung, Kanal und Geltung. Danach sollte sie ohne weitere Anpassung auf frische, vorab annotierte Formulierungsfamilien angewendet werden. Die neuen Paare müssen bei Umkehr der Zuordnung beide Kanäle korrekt zuweisen. Bei mehrdeutigen, lückenhaften oder widersprüchlichen Zeilen darf kein Aufruf ausgelöst werden. Ein Lernpilot ist sinnvoll, wenn diese Referenz auf frischen Familien belegte Lösungen verliert und die Restfehler eine konkrete Lernhypothese erlauben. Die Kalibrierungsfamilie mit zwei Klappen bleibt ein eigener Transferfall.
