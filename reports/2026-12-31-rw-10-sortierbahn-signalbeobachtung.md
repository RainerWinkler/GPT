# RW‑10 · Bedingte Freigaben vor und nach einer Signalbeobachtung

## Festlegung vor dem Versuch

Die [Zeitbezug-Prüfung](2026-12-31-rw-10-sortierbahn-zeitbezug.md#ergebnis-auf-keks) zeigte unberechtigte Auswahlen, wenn der Beginn einer Freigabe vom unbeobachteten Wechselzeichen abhing. Der neue Versuch isoliert die Verwendung eines zur Laufzeit verfügbaren Fakts. Je Vermerk bleibt der Wortlaut fest. Alle Nachbeobachtungen werden einzeln mit derselben Ausgangslage verglichen.

**Hypothese.** Mit korrekt strukturierten Freigaben genügt eine kleine Regel, um eine offene Entscheidung anhand des maßgeblichen Signals aufzulösen. Eine Regel, die nur den beobachteten Wahrheitswert verwendet, wird von Meldungen über ein anderes Signal zu einer unbelegten Auswahl verleitet. Die eingefrorenen Textregeln aus der Zeitbezug-Prüfung bilden einen Vergleich ohne Beobachtungszugriff.

**Daten und Methode.** Zwei frische Satzschablonen drücken je eine Freigabe nach Eintritt und eine Freigabe vor Eintritt desselben Signals aus. Die Prüfung liegt entweder davor oder danach. Gleichzeitigkeit und wiederholte Signalereignisse sind ausgeschlossen. Die beiden Kennungen werden unabhängig von der Position der Vor- und Nachbedingungen vertauscht. Zwei erfundene Signalnamen und vier Registerkombinationen werden vollständig gekreuzt. Das ergibt 64 verschiedene Vermerke aus zwei Schablonen. Pro Vermerk gibt es sechs Sichtstände. Vor dem Abruf liegt keine Beobachtung vor. Danach kann das maßgebliche Signal nachweislich eingetreten, bis zur Prüfung nachweislich ausgeblieben oder ausdrücklich unbekannt sein. Zwei Kontrollen melden den Eintritt oder das Ausbleiben des jeweils anderen Signals. Die Signale sind unabhängig. Registereinträge liefern keinen Freigabebeleg. Die Beobachtungen werden vorgegeben. Die Wahl der Abfrage, mehrere Meldungen in Folge und die Verarbeitung von Rohtextmeldungen werden hier nicht gemessen.

Die strukturierte Regel gleicht Signalnamen ab und prüft je Kennung, ob die beobachtete Tatsache ihre Freigabebedingung erfüllt. Eine Auswahl setzt voraus, dass genau eine Freigabe bestätigt und die andere ausgeschlossen ist. Eine zweite Variante verwendet dieselbe Logik und bekommt denselben Wahrheitswert, ignoriert aber den Signalnamen. Die drei eingefrorenen Textregeln bekommen ausschließlich den unveränderten Vermerk. Das [Prüfskript](../rw10_sorter_release_observation_audit.py) erfasst Sollpositionen je Beobachtung und Bedingungen der Referenz separat.

**Erfolgskriterien.** Die strukturierte Regel muss 128/128 belegte Auswahlen und 256/256 Enthaltungen treffen. In allen 64 Vermerken muss sie vor dem Abruf offenbleiben. Bei den beiden gegensätzlichen relevanten Beobachtungen muss sie die beiden verschiedenen Sollkennungen auswählen. Bei unbekanntem Status und beiden Fremdsignal-Kontrollen muss sie sich enthalten. Die Variante ohne Signalabgleich soll die 128 belegten Auswahlen treffen und in allen 128 Fremdsignal-Kontrollen unbegründet auswählen. Für die Textregeln werden dieselben Kennzahlen und die vollständigen Folgen pro Vermerk berichtet. Die Fallprüfung kontrolliert verschiedene Texte, balancierte Sollkennungen und Registerwerte sowie den konstanten Wortlaut über die sechs Sichtstände. Die gruppierten Fälle dienen als deterministische Kontrollen.

**Ressourcen und Abbruch.** Lokale synthetische Daten, Standardbibliothek, ein CPU-Thread, `PYTHONHASHSEED=0`, kein Training. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Zeitgrenze 30 Sekunden mit 2 Sekunden Nachfrist. Bei ungültiger Fallprüfung oder abweichender strukturierter Referenz zuerst die Daten und Auswertung prüfen. Fehler der Vergleichsregeln werden berichtet.

## Reproduktion

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_observation_audit.py
```
