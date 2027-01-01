# RW‑10 · Regelreferenz für die Handbuchzeile

## Festlegung vor dem Versuch

**Hypothese.** Eine kleine Grammatik aus getrennten Bedingungen, Kanalzuweisungen und Ausschlüssen kann einen Teil frischer Formulierungen mit demselben Informationsgehalt verarbeiten. Sie soll bei fehlender eindeutiger Zuordnung keinen Abruf auslösen. Die strukturierte Referenz misst, wie viele Lösungen allein durch richtige Extraktion erreichbar wären.

**Methode.** Entwicklung ausschließlich an den [18 bekannten Zeilen](../../../rw10_sorter_handbook_audit.py). Die Regel wertet erkannte Zuordnungen als Einschränkungen auf die beiden möglichen Verdrahtungen aus. Ein expliziter Ausschluss schließt den genannten Kanal für die Bedingung aus. Ein als Testhistorie erkennbarer Satz hat keine Geltung. Bei unbekannter Syntax oder unbekanntem Geltungsbereich der Aussagen enthält sich die Regel. Die Grammatik wird nach der Entwicklungsprüfung per KEKS-Checkpoint eingefroren. Danach werden fünf frische gültige Formulierungsfamilien mit je zwei gegenläufigen Zuordnungen und acht ungültige Zeilen vor der ersten Anwendung anhand des Textes annotiert. Die Annotation speist nur die strukturierte Referenz und die Bewertung.

**Vergleich und Kriterien.** Kontrollierter Altparser, neue Regel und strukturierte Referenz auf denselben Welten. Nur die Handbuchzeile variiert. Ausgewertet werden je Familie exakte Zuordnung, korrekte Enthaltung, richtige Kanalwahl und belegte Lösung sowie vorgelegte Zielausfälle und Fremdkanäle. Die Entwicklungskontrolle fordert exakte Zuordnung für alle zwölf gültigen und keinen Abruf für alle sechs ungültigen Zeilen. Auf den frischen Fällen stützen mindestens drei von fünf vollständig gelöste Paare und acht von acht Enthaltungen die Hypothese. Dazu muss die strukturierte Referenz alle gültigen Welten lösen und alle ungültigen ablehnen. Jeder unberechtigte Abruf zählt als eigener Fehler. Weltwiederholungen sind keine unabhängigen Sprachbeispiele. Ein unbekanntes Format ist eine Enthaltungsursache, aus der sich weder Mehrdeutigkeit noch Widerspruch ableiten lässt.

**Ressourcen und Abbruch.** Vollständige Enumeration auf einem CPU-Thread, ohne Training oder Downloads. Je Befehl maximal 30 Sekunden, mit 2 Sekunden bis zur erzwungenen Beendigung. Erwartet sind unter einer Sekunde und 32 MiB Spitzen-RSS je Lauf. Bei einem Fehler in der strukturierten Referenz oder den bekannten Formatkontrollen wird zuerst der Aufbau geprüft. Nach dem Einfrieren wird die Regel anhand der frischen Fälle nicht angepasst.

## Entwicklungsprüfung

Der [Extraktor](../../../rw10_sorter_handbook_rules.py) verarbeitet Felder sowie bekannte Klauseln mit Bedingung, Kanal, explizitem Ausschluss und Bezug auf den vorhergehenden Fall. Er prüft die ganze Zeile. Jede erkannte Klausel schränkt die beiden möglichen Verdrahtungen ein. Eine unbekannte Klausel führt auch dann zur Enthaltung, wenn ein anderer Satzteil isoliert eine Zuordnung ergäbe. Der [Runner](../../../rw10_sorter_handbook_audit.py) gibt je Zeile Soll und Extraktion aus. Bei eindeutiger Extraktion übergibt er die ermittelte Regel und die sichtbaren Sensorwerte an die bestehende Strategie für Probenwahl und Belegbewertung. Nur die strukturierte Referenz erhält die Sollzuordnung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_handbook_audit.py --rules
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
```

Der erste Entwicklungslauf (0,07 s, 16.000 KiB Spitzen-RSS) löste 10/12 gültige Zeilen beziehungsweise 360/432 Weltwiederholungen. Bei beiden Zeilen mit Kanal als Satzsubjekt fehlte in der zweiten Klausel das wiederholte Verb. Der Extraktor lehnte deshalb jeweils die ganze Zeile ab. Alle sechs ungültigen Zeilen blieben ohne Abruf. Für die erneute Entwicklungsprüfung wurde die bekannte kanalgeführte Kurzform mit ausgelassenem Verb zugelassen.

Mit der Kurzform extrahierte die Regel alle 12/12 gültigen Zeilen exakt und löste 432/432 Weltwiederholungen mit je einem richtigen Abruf (288 Train, 144 Dev). Bei Zielausfall und vorgelegtem Fremdkanal enthielt sie sich jeweils in 432/432 Fällen korrekt. Alle 432 ungültigen Weltwiederholungen blieben ohne Abruf. Die beiden Widerspruchszeilen erkannte die Grammatik als unvereinbar, vier weitere Zeilen lehnte sie als unbekannte Syntax ab. Der unveränderte Altparser löste weiterhin 144/432 gültige Wiederholungen, die strukturierte Referenz 432/432. Der Lauf dauerte 0,12 s bei 15.872 KiB Spitzen-RSS. Alle 23 Sortierbahn-Regressionstests bestanden in 0,07 s bei 16.256 KiB. Damit ist das Entwicklungskriterium erreicht und die Grammatik kann für die frischen Fälle eingefroren werden.

## Frische Prüfung vor dem Lauf

Der lokale Checkpoint `5afc3a06` friert die Entwicklungsgrammatik ein. Die [neuen Zeilen und ihre Sollwerte](../../../rw10_sorter_handbook_transfer.py) wurden danach aus dem Wortlaut annotiert und vor der ersten Anwendung des Extraktors in `4e54342` gespeichert. Ein einzelner Ausschluss reicht wegen der zwei verschiedenen Kanäle aus. Zwei weitere Familien prüfen den Rückbezug nach satzinitialer Kanalnennung und eine zwischen zwei Zuordnungen erwähnte Testhistorie. Diese drei Familien sind Transfer im Vokabular der Grammatik. Zwei weitere prüfen neue Bedingungswörter und den Vorrang eines verbindlichen Nachtrags vor einem aufgehobenen Plan. Die ungültigen Kontrollen enthalten offene Entwürfe, fehlende Angaben, widersprüchliche Zuweisungen und aufgehobene Regeln ohne Ersatz. Die Zeilen wurden von derselben Instanz formuliert und annotiert, die die Regel implementiert hat. Die Sollwerte wurden unabhängig von den Ausgaben festgelegt. Die Prüfung deckt gezielt konstruierte Fälle ab.

Jede gültige Familie wird in 48 Train- und 24 Dev-Welten geprüft. Bei ungültigen Zeilen wird jede latente Verdrahtung bei gleichem Handbuchtext geprüft. Das ergibt je ungültiger Familie 96 Train- und 48 Dev-Wiederholungen. Train und Dev bezeichnen die vorhandenen Sensorpaar-Splits der Welten. Die Handbuchtexte dieser Prüfung sind in beiden Welt-Splits frisch.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_handbook_transfer.py
```

## Ergebnis der frischen Prüfung

| Gültiges Zeilenpaar | Neue Regel · exakt | Neue Regel · richtige Aufrufe und belegte Lösungen, je Train / Dev | Strukturierte Referenz · belegte Lösungen, Train / Dev |
| --- | ---: | ---: | ---: |
| Einzelner Ausschluss | 2/2 | 48/48 · 24/24 | 48/48 · 24/24 |
| Rückbezug nach Kanalnennung | 2/2 | 48/48 · 24/24 | 48/48 · 24/24 |
| Eingeschobene Testhistorie | 2/2 | 48/48 · 24/24 | 48/48 · 24/24 |
| Neue Bedingungswörter | 0/2 | 0/48 · 0/24 | 48/48 · 24/24 |
| Verbindlicher Nachtrag | 0/2 | 0/48 · 0/24 | 48/48 · 24/24 |
| Gesamt | 6/10 | 144/240 · 72/120 | 240/240 · 120/120 |

Der Altparser lehnte 10/10 gültige Zeilen ab (0/360 belegte Lösungen). Die neue Regel enthielt sich bei den beiden ungelösten Zeilenpaaren (144/360 Weltwiederholungen), ohne einen falschen Abruf auszulösen. Für jede gelöste Welt genügte ein Abruf. Bei vorgelegtem ausgefallenem Ziel- oder Fremdkanal enthielt sich die neue Regel je Prüfart in 216/360 Fällen korrekt anhand des fehlenden Zielbelegs. In den übrigen 144 Fällen scheiterte die Extraktion bereits zuvor. Die strukturierte Referenz bestand jede Prüfart in 360/360 Fällen.

Bei 8/8 ungültigen Zeilen löste keiner der drei Arme einen Abruf aus (576/576 Weltwiederholungen). Die Regel erkannte beide Widersprüche und bei der reinen Testhistorie beide verbleibenden Verdrahtungen. Fünf ungültige Zeilen fielen außerhalb der Grammatik. Dazu gehörten zwei Zeilen, die mit einer isoliert hinreichenden Angabe begannen und deren Geltungsgrenze erst im Folgesatz nannten. Der Lauf dauerte 0,06 s bei 15.232 KiB Spitzen-RSS.

Das vorab gesetzte Kriterium ist mit genau drei vollständigen Paaren und acht Enthaltungen erreicht. Die Regel kombiniert bekannte Ausdrücke und folgert aus einem einzelnen Ausschluss die vollständige Zuordnung. Beide Paare mit neuen Bedingungswörtern oder explizitem Regelvorrang bleiben ungelöst. Die Stichprobe umfasst zehn gültige und acht ungültige Handbuchzeilen. Ihre Weltwiederholungen prüfen Sensoren, Kanalwahl und Zielbelege. Der Standardlauf des bisherigen Runners liefert bytegleich die Ausgabe aus `88523a8`. Grammatik, Runner und frische Fälle entsprechen ihren jeweiligen Checkpoints.

## Nächster Vergleich

Die Geltungsentscheidung separat prüfen, bevor ein weiterer Lernpilot startet. Bei zwei entgegengesetzten Zuordnungen die Konditionalsätze und Kanäle festhalten und nur den Freigabevermerk wechseln. Die Reihenfolge beider Zuordnungen kreuzen. Jeweils Freigabe der ersten, Freigabe der zweiten und fehlende eindeutige Freigabe annotieren. Gegen eine vorgegebene korrekte Geltungsannotation, feste erste und letzte Auswahl und eine kleine Regel für explizite Freigabemarker vergleichen. Die Markerregel vor frischen Formulierungsfamilien einfrieren. Der mögliche Lernarm soll allein die gültige Zuordnung aus dem Freigabevermerk auswählen oder sich enthalten. Sein Zusatznutzen wäre mehr belegte Lösungen bei neuen Geltungsformulierungen ohne zusätzliche Abrufe in offenen Fällen. Variation der Bedingungswörter separat messen. Die vier ungelösten Zeilen aus dieser Serie sind Entwicklungsbelege für die Planung. Für einen späteren Test frische Zeilen verwenden.
