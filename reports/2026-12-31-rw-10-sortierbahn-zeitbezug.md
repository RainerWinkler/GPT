# RW‑10 · Zeitbezug in Freigabevermerken

## Festlegung vor dem Versuch

Die [Prädikatprüfung](2026-12-31-rw-10-sortierbahn-praedikatbindung.md#transferergebnis-auf-keks) trennte Freigabe und Registereintrag mit einer Teilung an `und`. In ihren Prüffällen waren beide Statuswerte stets gegenläufig. Der neue Vergleich variiert sie unabhängig und führt Zeitangaben innerhalb des Freigabeteilsatzes ein.

**Hypothese.** Die eingefrorene Regel mit Teilung an `und` löst eindeutige Fälle mit ausdrücklicher Freigabe und ausdrücklicher Verweigerung auch bei unabhängig variiertem Register. Innerhalb des Freigabeteilsatzes bindet sie ein `nicht` auch dann an die Freigabe, wenn es nur eine Zeitgrenze verneint. Eine ab einem späteren oder unbekannten Zeitpunkt gültige Freigabe kann sie mit einer aktuell wirksamen verwechseln.

**Methode.** Der Zeitpunkt der Entscheidung liegt in der laufenden Schicht vor deren Ende. Ob das Wechselzeichen bereits eingetreten ist, wurde nicht beobachtet. Fünf neue Freigabeteilsätze repräsentieren eine sofortige Freigabe, eine sofortige Freigabe mit verneinter Endgrenze, eine ausdrücklich verweigerte Freigabe für die laufende Schicht, eine erst ab Schichtende wirksame Freigabe und eine Freigabe ab Wechselzeichen. Beide Kennungspositionen erhalten jede der fünf Aussagen. Jede Kombination wird mit allen vier Registerkombinationen und beiden Kennungsreihenfolgen geprüft. Das ergibt 200 Entscheidungen. Derselbe Teilsatz wird dabei in vielen Vermerken wiederverwendet. Ausgewertet werden daher Fallzahlen und kein statistischer Schätzer.

Die strukturierte Referenz erhält getrennte Annotationen für Freigabeaussage und zeitliche Anwendbarkeit. Sie liefert genau dann eine Kennung, wenn eine Freigabe jetzt wirksam ist und die andere für jetzt ausgeschlossen werden kann. Sobald eine Freigabe wegen fehlender Zeitinformation möglich bleibt, ist die Entscheidung vor dem Abruf offen. Registerwerte dienen als Kontrolle. Eine separat festgelegte Entscheidungsmatrix gibt die Sollpositionen an. Die Textarme für Satzgrenzen, direkte Nachbarschaft und Teilung an `und` erhalten den unveränderten Vermerk. Es werden nur die Entscheidungen vor dem Abruf gemessen, ohne Simulator oder Lernarm.

**Erfolgskriterien.** Die strukturierte Referenz muss alle 200 Entscheidungen treffen. Ein vollständiges Gegenpaar verlangt die richtige Auswahl in beiden Varianten, wenn nur die Freigabeteilsätze zwischen den Kennungen getauscht werden. Registerwerte und Kennungsreihenfolge bleiben innerhalb des Paars gleich. Die Regelhypothese gilt als bestätigt, wenn die Teilung an `und` für sofortige und verweigerte Freigabe 8/8 Gegenpaare trifft, bei verneinter Grenze und verweigerter Freigabe mindestens eines der 8 Gegenpaare verfehlt und bei unbekannter Zeit mindestens eine unberechtigte Auswahl trifft. Die gesamte Prüfung berichtet zusätzlich Paarerfolg, Enthaltungen, falsche Kennungen und unberechtigte Auswahlen, aufgeschlüsselt nach Zeitbedingung. Die Fallprüfung kontrolliert die Unabhängigkeit der Registerwerte, die Einhaltung der äußeren Satzform und die Trennung von den früheren Prädikat- und Negationsvermerken.

**Ressourcen und Abbruch.** Deterministische Enumeration, `PYTHONHASHSEED=0`, ein CPU-Thread, kein Training, keine externen Daten. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Zeitgrenze 30 Sekunden, Nachfrist 2 Sekunden. Bei abweichender strukturierter Referenz oder ungültiger Fallprüfung zuerst die Daten und die Auswertung prüfen. Fehler der Textarme bleiben Versuchsergebnisse.

## Reproduktion

Das [Prüfskript](../rw10_sorter_release_time_audit.py) enthält die fünf Teilsätze, ihre Annotationen und die vor der Auswertung erfasste Sollmatrix. Es gibt je Regel die Einzelentscheidungen aggregiert nach Teilsatzpaar aus. Alle vier Registerkombinationen und beide Kennungsreihenfolgen gehen pro Paar ein.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_time_audit.py
```
