# RW‑10 · Zeitbezug in Freigabevermerken

## Festlegung vor dem Versuch

Die [Prädikatprüfung](2026-12-31-rw-10-sortierbahn-praedikatbindung.md#transferergebnis-auf-keks) trennte Freigabe und Registereintrag mit einer Teilung an `und`. In ihren Prüffällen waren beide Statuswerte stets gegenläufig. Der neue Vergleich variiert sie unabhängig und führt Zeitangaben innerhalb des Freigabeteilsatzes ein.

**Hypothese.** Die eingefrorene Regel mit Teilung an `und` löst eindeutige Fälle mit ausdrücklicher Freigabe und ausdrücklicher Verweigerung auch bei unabhängig variiertem Register. Innerhalb des Freigabeteilsatzes bindet sie ein `nicht` auch dann an die Freigabe, wenn es nur eine Zeitgrenze verneint. Eine ab einem späteren oder unbekannten Zeitpunkt gültige Freigabe kann sie mit einer aktuell wirksamen verwechseln.

**Methode.** Der Zeitpunkt der Entscheidung liegt in der laufenden Schicht vor deren Ende. Ob das Wechselzeichen bereits eingetreten ist, wurde nicht beobachtet. Fünf neue Freigabeteilsätze repräsentieren eine sofortige Freigabe, eine sofortige Freigabe mit verneinter Endgrenze, eine ausdrücklich verweigerte Freigabe für die laufende Schicht, eine erst ab Schichtende wirksame Freigabe und eine Freigabe ab Wechselzeichen. Beide Kennungspositionen erhalten jede der fünf Aussagen. Jede Kombination wird mit allen vier Registerkombinationen und beiden Kennungsreihenfolgen geprüft. Das ergibt 200 Entscheidungen. Derselbe Teilsatz wird dabei in vielen Vermerken wiederverwendet. Ausgewertet werden daher Fallzahlen und kein statistischer Schätzer.

Die strukturierte Referenz erhält getrennte Annotationen für Freigabeaussage und zeitliche Anwendbarkeit. Sie liefert genau dann eine Kennung, wenn eine Freigabe jetzt wirksam ist und die andere für jetzt ausgeschlossen werden kann. Sobald eine Freigabe wegen fehlender Zeitinformation möglich bleibt, ist die Entscheidung vor dem Abruf offen. Registerwerte dienen als Kontrolle. Eine separat festgelegte Entscheidungsmatrix gibt die Sollpositionen an. Die Textarme für Satzgrenzen, direkte Nachbarschaft und Teilung an `und` erhalten den unveränderten Vermerk. Es werden nur die Entscheidungen vor dem Abruf gemessen, ohne Simulator oder Lernarm.

**Erfolgskriterien.** Die strukturierte Referenz muss alle 200 Entscheidungen treffen. Ein vollständiges Gegenpaar verlangt die richtige Auswahl in beiden Varianten, wenn nur die Freigabeteilsätze zwischen den Kennungen getauscht werden. Registerwerte und Kennungsreihenfolge bleiben innerhalb des Paars gleich. Die Regelhypothese gilt als bestätigt, wenn die Teilung an `und` für sofortige und verweigerte Freigabe 8/8 Gegenpaare trifft, bei verneinter Grenze und verweigerter Freigabe mindestens eines der 8 Gegenpaare verfehlt und bei unbekannter Zeit mindestens eine unberechtigte Auswahl trifft. Die gesamte Prüfung berichtet zusätzlich Paarerfolg, Enthaltungen, falsche Kennungen und unberechtigte Auswahlen, aufgeschlüsselt nach Zeitbedingung. Die Fallprüfung kontrolliert die Unabhängigkeit der Registerwerte, die Einhaltung der äußeren Satzform und die Trennung von den früheren Prädikat- und Negationsvermerken.

**Ressourcen und Abbruch.** Deterministische Enumeration, `PYTHONHASHSEED=0`, ein CPU-Thread, kein Training, keine externen Daten. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Zeitgrenze 30 Sekunden, Nachfrist 2 Sekunden. Bei abweichender strukturierter Referenz oder ungültiger Fallprüfung zuerst die Daten und die Auswertung prüfen. Fehler der Textarme bleiben Versuchsergebnisse.

## Reproduktion

Das [Prüfskript](../../../rw10_sorter_release_time_audit.py) enthält die fünf Teilsätze, ihre Annotationen und die vor der Auswertung erfasste Sollmatrix. Es gibt je Regel die Einzelentscheidungen aggregiert nach Teilsatzpaar aus. Alle vier Registerkombinationen und beide Kennungsreihenfolgen gehen pro Paar ein.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_time_audit.py
```

## Ergebnis auf KEKS

Plan, Teilsätze, Annotationen und Sollmatrix wurden vor dem Lauf in `17f23e5` gesichert. Die Prüfung bestätigte 200 verschiedene Vermerke, die erforderlichen Satz- und Registermerkmale und keine Überschneidung mit den 24 verschiedenen Wortsammlungen der früheren Negations- und Prädikatprüfungen. Der Lauf benötigte 0,06 s und 15.732 KiB Spitzen-RSS auf einem Thread.

| Vergleich | Richtige Auswahlen | Falsche Kennung | Enthaltung bei eindeutigem Fall | Richtige Enthaltungen | Unberechtigte Auswahlen | Vollständige Gegenpaare |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 64/64 | 0 | 0 | 136/136 | 0 | 32/32 |
| Satzgrenzen | 12/64 | 12 | 40 | 76/136 | 60 | 2/32 |
| Direkte Nachbarschaft | 32/64 | 0 | 32 | 104/136 | 32 | 16/32 |
| Teilung an `und` | 16/64 | 16 | 32 | 72/136 | 64 | 8/32 |

| Gegenpaare jeweils mit aktuell wirksamer Freigabe | Strukturierte Referenz | Satzgrenzen | Direkte Nachbarschaft | Teilung an `und` |
| --- | ---: | ---: | ---: | ---: |
| Sofortige und ausdrücklich verweigerte Freigabe | 8/8 | 2/8 | 8/8 | 8/8 |
| Sofortige und erst ab Schichtende wirksame Freigabe | 8/8 | 0/8 | 0/8 | 0/8 |
| Verneinte Endgrenze und ausdrücklich verweigerte Freigabe | 8/8 | 0/8 | 8/8 | 0/8 |
| Verneinte Endgrenze und erst ab Schichtende wirksame Freigabe | 8/8 | 0/8 | 0/8 | 0/8 |

Die drei Punkte der vorab festgelegten Hypothese trafen für die Teilung an `und` zu. Sie löste die acht Gegenpaare der Freigabekontrolle über alle Registerwerte. Bei verneinter Endgrenze und ausdrücklich verweigerter Freigabe enthielt sie sich in allen 16 eindeutigen Fällen. Stand gegenüber der verneinten Endgrenze eine erst ab Schichtende wirksame Freigabe, wählte sie in allen 16 Fällen die falsche Kennung. In 32/72 Fällen mit unbekanntem Beginn wählte die Regel ohne hinreichenden Zeitbeleg. Das betraf alle Kombinationen des unbekannten Beginns mit einer ausdrücklich verweigerten Freigabe oder einer verneinten Endgrenze.

Die Nachbarschaftsregel übersah in der geprüften Formulierung das drei Wörter vor `freigegeben` stehende `nicht` und entschied dadurch bei der verneinten Endgrenze mit ausdrücklicher Verweigerung richtig. In den zwei Gegenpaargruppen mit Beginn ab Schichtende hielt sie beide Aussagen für wirksame Freigaben und enthielt sich in allen 32 eindeutigen Fällen. Neben dem Bezug der Negation ist damit ein zweiter Fehler messbar. Die Regeln unterscheiden sprachlich erteilte Freigaben nicht nach ihrer zeitlichen Anwendbarkeit.

Die Prüffälle stammen aus einer Satzschablone mit einer Formulierung je Zeitbedeutung. Kennungstausch und Registervariation sind gekoppelte Kontrollen. Die strukturierte Referenz belegt die Konsistenz der separat erfassten Sollentscheidungen bei gegebenen Annotationen. Wie zuverlässig ein Modell oder Parser diese Annotationen aus weiteren Formulierungen gewinnt, bleibt offen.

Die 23 Sortierbahn-Regressionstests bestanden in 0,07 s bei 16.256 KiB Spitzen-RSS. Die 14 Vorschautests des lokalen Wordform Pre-Tokenizers bestanden in 0,04 s bei 15.744 KiB.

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

Ein Vermerk mit bedingter Freigabe bleibt über mehrere Beobachtungen wortgleich. Vor einer Beobachtung des maßgeblichen Signals muss die Entscheidung offenbleiben. Nach einem belegten oder für den Prüfzeitpunkt ausgeschlossenen Signal soll die Auswahl der jetzt wirksamen Kennung überprüfbar sein. Verwende mindestens eine frische Formulierung und eine Beobachtung zu einem anderen Signal als Kontrolle. Vergleiche die eingefrorenen Textregeln mit einer kleinen Zeitregel bei korrekt übergebenen Freigabe- und Beobachtungsdaten. Miss die Änderung der Auswahl pro Vermerk und ob Enthaltung oder Auswahl durch die jeweils vorliegende Beobachtung gedeckt ist.
