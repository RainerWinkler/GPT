# RW‑10 · Signalwahl bei eingebetteten Wartungshinweisen

## Festlegung vor dem Versuch

Das [Verbfenster](2026-12-31-rw-10-sortierbahn-verbfenster.md#ergebnis-auf-keks) traf 1.152/1.152 Vermerke, deren Aufzählungen kein finites Verb enthielten. Hier prüfen wir die Zuordnung vor einer einzigen Protokollanfrage, wenn zwei Signale in einem Hauptsatz mit Einschub oder in zwei gleichrangigen Hauptsätzen stehen.

**Hypothese.** Ein finites Verb nach einem Komma kann den Beginn eines Wartungseinschubs ebenso anzeigen wie eine echte Hauptsatzgrenze. Steht die eigentliche Freigabezeit vor einem solchen Einschub, sollte das eingefrorene Verbfenster das Fremdsignal anfragen. Steht sie dahinter, sollte es wegen zweier Kandidaten keine Anfrage stellen. Eine Regel, die Inhalt in runden Klammern und zwischen Gedankenstrichen ausblendet, sollte diese beiden Formate vollständig lösen. Bei bloßen Kommas und Relativsätzen erwartet sie dieselben Fehler wie das Verbfenster.

**Fälle.** Zwei handgeschriebene Textfamilien verwenden Förderstrecke und Messstation bzw. Seitenkanal und Lesegerät. Sie kreuzen fünf Formen (gleichrangige Hauptsätze, Klammer, Gedankenstriche, Kommaeinschub, Relativsatz), beide Signalreihenfolgen, beide komplementären Zeitrichtungen, beide Kennungsreihenfolgen und beide Signalzuordnungen. Klammer, Gedankenstriche und Kommaeinschub verwenden dieselben Wörter an derselben Stelle. Der Relativsatz ist eine eigenständige Transferform mit innerem `dass`-Satz und teilweise anderer Wortstellung. Die Hauptsatzkontrolle enthält einen echten Kommaübergang. Jede Form und Signalreihenfolge umfasst 16 Vermerke. Das ergibt 160 Vermerke in 80 Signal-Gegenpaaren. Jeder Vermerk wird mit den 16 Kombinationen aus eingetreten, ausgeblieben, unbekannt und fehlend gekreuzt. Zwei Zeitphrasen pro Kennungsabschnitt stehen in derselben Zeitrichtung. Die Sollsignale und Sollkennungen stammen aus der Rollen- und Zeitzuordnung beim Fallbau und stehen vor der Auswertung fest.

**Vergleich.** Alle Arme verwenden höchstens eine Anfrage und denselben Signalabgleich und Entscheider danach. Die strukturierte Referenz erhält das Sollsignal. Das eingefrorene Verbfenster verwendet den importierten regulären Ausdruck und die bisherige Suche nach `freigegeben`. Der dritte Arm wendet dieselbe Regel an, nachdem er flache runde Klammern und paarige Gedankenstriche im ersten Kennungsabschnitt ausgeblendet hat. Er erhält weder den Formtyp noch die Rollen der Signale. Ausgewertet werden passende, fremde und ausgelassene Anfragen je Form und Signalreihenfolge, vollständige Signal-Gegenpaare, belegte und unbelegte Auswahlen sowie Enthaltungen. Zur Diagnose zählen wir zusätzlich, ob der Einschub an seiner öffnenden Kommagrenze einen Schnitt auslöst.

**Erfolgskriterien.** Die Referenz muss 160/160 passende Anfragen, 1.280/1.280 belegte Auswahlen und 1.280/1.280 Enthaltungen treffen. Die Hauptsatzkontrolle muss bei beiden Textarmen 32/32 passende Anfragen ergeben. Das Verbfenster soll in den 32 Klammer- und 32 Gedankenstrichvermerken auslassen. Der dritte Arm soll diese 64 Anfragen zusätzlich richtig stellen. In den je 32 Komma- und Relativvermerken erwarten wir je Format 16 Fremdanfragen bei Freigabesignal zuerst und 16 ausgelassene Anfragen bei Wartungssignal zuerst. Beide Textarme sollen alle Enthaltungen treffen, und der nachgelagerte Signalabgleich soll jede unbelegte Auswahl verhindern. Für die Fehlerquoten verwenden wir die Zahl der Texte unabhängig von ihren Protokollzuständen. Selbst bei Fehlern in beiden Reihenfolgen sind zwei handgeschriebene Familien eine Diagnose eines Regelmerkmals. Ein Lernvergleich auf freieren Texten braucht getrennte Textfamilien und eine stärkere Regelreferenz.

**Ressourcen und Abbruch.** Deterministische lokale Ausführung mit Standardbibliothek und einem Rechenthread. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Je Aufruf höchstens 30 Sekunden mit zwei Sekunden Nachfrist. Bei gescheiterter Fallprüfung oder abweichender strukturierter Referenz zuerst die Aufgabe und Auswertung prüfen. Abweichungen der Textregeln werden dokumentiert.

## Reproduktion

Vom Repository-Stamm aus.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_embedding_audit.py
```
