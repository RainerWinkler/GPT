# RW‑10 · Bedingte Freigaben vor und nach einer Signalbeobachtung

## Festlegung vor dem Versuch

Die [Zeitbezug-Prüfung](2026-12-31-rw-10-sortierbahn-zeitbezug.md#ergebnis-auf-keks) zeigte unberechtigte Auswahlen, wenn der Beginn einer Freigabe vom unbeobachteten Wechselzeichen abhing. Der neue Versuch isoliert die Verwendung eines zur Laufzeit verfügbaren Fakts. Je Vermerk bleibt der Wortlaut fest. Alle Nachbeobachtungen werden einzeln mit derselben Ausgangslage verglichen.

**Hypothese.** Mit korrekt strukturierten Freigaben genügt eine kleine Regel, um eine offene Entscheidung anhand des maßgeblichen Signals aufzulösen. Eine Regel, die nur den beobachteten Wahrheitswert verwendet, wird von Meldungen über ein anderes Signal zu einer unbelegten Auswahl verleitet. Die eingefrorenen Textregeln aus der Zeitbezug-Prüfung bilden einen Vergleich ohne Beobachtungszugriff.

**Daten und Methode.** Zwei frische Satzschablonen drücken je eine Freigabe nach Eintritt und eine Freigabe vor Eintritt desselben Signals aus. Die Prüfung liegt entweder davor oder danach. Gleichzeitigkeit und wiederholte Signalereignisse sind ausgeschlossen. Die beiden Kennungen werden unabhängig von der Position der Vor- und Nachbedingungen vertauscht. Zwei erfundene Signalnamen und vier Registerkombinationen werden vollständig gekreuzt. Das ergibt 64 verschiedene Vermerke aus zwei Schablonen. Pro Vermerk gibt es sechs Sichtstände. Vor dem Abruf liegt keine Beobachtung vor. Danach kann das maßgebliche Signal nachweislich eingetreten, bis zur Prüfung nachweislich ausgeblieben oder ausdrücklich unbekannt sein. Zwei Kontrollen melden den Eintritt oder das Ausbleiben des jeweils anderen Signals. Die Signale sind unabhängig. Registereinträge liefern keinen Freigabebeleg. Die Beobachtungen werden vorgegeben. Die Wahl der Abfrage, mehrere Meldungen in Folge und die Verarbeitung von Rohtextmeldungen werden hier nicht gemessen.

Die strukturierte Regel gleicht Signalnamen ab und prüft je Kennung, ob die beobachtete Tatsache ihre Freigabebedingung erfüllt. Eine Auswahl setzt voraus, dass genau eine Freigabe bestätigt und die andere ausgeschlossen ist. Eine zweite Variante verwendet dieselbe Logik und bekommt denselben Wahrheitswert, ignoriert aber den Signalnamen. Die drei eingefrorenen Textregeln bekommen ausschließlich den unveränderten Vermerk. Das [Prüfskript](../../../rw10_sorter_release_observation_audit.py) erfasst Sollpositionen je Beobachtung und Bedingungen der Referenz separat.

**Erfolgskriterien.** Die strukturierte Regel muss 128/128 belegte Auswahlen und 256/256 Enthaltungen treffen. In allen 64 Vermerken muss sie vor dem Abruf offenbleiben. Bei den beiden gegensätzlichen relevanten Beobachtungen muss sie die beiden verschiedenen Sollkennungen auswählen. Bei unbekanntem Status und beiden Fremdsignal-Kontrollen muss sie sich enthalten. Die Variante ohne Signalabgleich soll die 128 belegten Auswahlen treffen und in allen 128 Fremdsignal-Kontrollen unbegründet auswählen. Für die Textregeln werden dieselben Kennzahlen und die vollständigen Folgen pro Vermerk berichtet. Die Fallprüfung kontrolliert verschiedene Texte, balancierte Sollkennungen und Registerwerte sowie den konstanten Wortlaut über die sechs Sichtstände. Die gruppierten Fälle dienen als deterministische Kontrollen.

**Ressourcen und Abbruch.** Lokale synthetische Daten, Standardbibliothek, ein CPU-Thread, `PYTHONHASHSEED=0`, kein Training. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Zeitgrenze 30 Sekunden mit 2 Sekunden Nachfrist. Bei ungültiger Fallprüfung oder abweichender strukturierter Referenz zuerst die Daten und Auswertung prüfen. Fehler der Vergleichsregeln werden berichtet.

## Reproduktion

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_observation_audit.py
```

## Ergebnis auf KEKS

Plan, Prüfskript und Sollpositionen wurden vor dem Lauf in `a1987f9` gesichert. Die Fallprüfung bestätigte 64 verschiedene Vermerke, die unabhängige Registervariation und je 32 Sollauswahlen für A und B bei beiden entscheidbaren Beobachtungen. Der Lauf benötigte 0,07 s und 15.744 KiB Spitzen-RSS auf einem Thread.

| Vergleich | Richtige Auswahlen | Falsche Kennung | Enthaltung bei eindeutigem Fall | Richtige Enthaltungen | Unbelegte Auswahlen | Alle sechs Sichtstände richtig |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Zeitregel | 128/128 | 0 | 0 | 256/256 | 0 | 64/64 |
| Strukturierte Zeitregel ohne Signalabgleich | 128/128 | 0 | 0 | 128/256 | 128 | 0/64 |
| Satzgrenzen | 32/128 | 32 | 64 | 128/256 | 128 | 0/64 |
| Direkte Nachbarschaft | 0/128 | 0 | 128 | 256/256 | 0 | 0/64 |
| Teilung an `und` | 0/128 | 0 | 128 | 256/256 | 0 | 0/64 |

| Beobachtung | Soll | Strukturierte Zeitregel | Ohne Signalabgleich |
| --- | --- | ---: | ---: |
| Vor dem Abruf | Enthaltung | 64/64 | 64/64 |
| Maßgebliches Signal eingetreten | Kennung für die Zeit danach | 64/64 | 64/64 |
| Maßgebliches Signal bis zur Prüfung ausgeblieben | Kennung für die Zeit davor | 64/64 | 64/64 |
| Maßgebliches Signal weiterhin unbekannt | Enthaltung | 64/64 | 64/64 |
| Anderes Signal eingetreten | Enthaltung | 64/64 | 0/64 |
| Anderes Signal bis zur Prüfung ausgeblieben | Enthaltung | 64/64 | 0/64 |

Beide strukturierten Varianten wechselten bei 64/64 Vermerken von der anfänglichen Enthaltung zur jeweils richtigen Kennung, sowohl beim nachgewiesenen Eintritt als auch beim nachgewiesenen Ausbleiben. Erst die Fremdsignal-Kontrollen trennten die Varianten. Ohne Signalabgleich führte jede dieser 128 Meldungen zu einer unbelegten Auswahl. Die Treffer auf den beiden entscheidbaren Varianten allein würden daher auch eine Regel bestätigen, die den Bezug zwischen Freigabe und beobachtetem Signal ignoriert.

Die Textregeln erhielten je Vermerk denselben Eingabetext, und ihre Auswahl blieb über alle Sichtstände konstant. Die Satzgrenzenregel wählte in 32 Vermerken vorzeitig und traf bei diesen Vermerken je eine der beiden späteren Sollkennungen. In diesen 32 Fällen hatte jeweils nur eine Kennung einen negierten Registereintrag. Direkte Nachbarschaft und Teilung an `und` deuteten beide Freigabeteilsätze als positiv und enthielten sich durchgehend. Keine Textregel zeigte einen belegten Wechsel aus der anfänglichen Enthaltung.

Die Referenz prüft die Entscheidung bei gegebenen Annotationen und vorgegebenen Beobachtungen. Zwei Satzschablonen, zwei Signale und kombinierte Kontrollvarianten messen weder Sprachtransfer noch die selbstständige Wahl einer Quelle. Es wurde kein Modell trainiert oder ausgeführt.

Die 23 Sortierbahn-Regressionstests bestanden in 0,07 s bei 16.128 KiB Spitzen-RSS. Die 14 Vorschautests des lokalen Wordform Pre-Tokenizers bestanden in 0,05 s bei 15.744 KiB.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Vergleich

Ein einziges lokales Nachschlagen soll den Informationsabruf von der anschließenden Freigabeentscheidung trennen. Aus einer frischen Freigabeformulierung muss ein System das maßgebliche Signal bestimmen und aus einem kleinen Protokoll genau einen Eintrag anfordern. Gib beiden Signalen unabhängig den Status eingetreten, ausgeblieben oder unbekannt. Friere die Regeln vor der Festlegung der konkreten Protokollwerte ein. Vergleiche den Abruf mit korrekt strukturierter Signalzuordnung, eine einfache Suchregel auf Rohtext und eine Variante ohne gezielten Abruf. Miss separat die passende Anfrage, die belegte Auswahl und die Enthaltung bei fehlendem Eintrag. Ein zusätzlicher Modellarm braucht eine konkrete Hypothese zu beobachteten Fehlern der Suchregel.
