# RW‑10 · Signalwahl bei eingebetteten Wartungshinweisen

## Festlegung vor dem Versuch

Das [Verbfenster](2026-12-31-rw-10-sortierbahn-verbfenster.md#ergebnis-auf-keks) traf 1.152/1.152 Vermerke, deren Aufzählungen kein finites Verb enthielten. Hier prüfen wir die Zuordnung vor einer einzigen Protokollanfrage, wenn zwei Signale in einem Hauptsatz mit Einschub oder in zwei gleichrangigen Hauptsätzen stehen.

**Hypothese.** Ein finites Verb nach einem Komma kann den Beginn eines Wartungseinschubs ebenso anzeigen wie eine echte Hauptsatzgrenze. Steht die eigentliche Freigabezeit vor einem solchen Einschub, sollte das eingefrorene Verbfenster das Fremdsignal anfragen. Steht sie dahinter, sollte es wegen zweier Kandidaten keine Anfrage stellen. Eine Regel, die Inhalt in runden Klammern und zwischen Gedankenstrichen ausblendet, sollte diese beiden Formate vollständig lösen. Bei bloßen Kommas und Relativsätzen erwartet sie dieselben Fehler wie das Verbfenster.

**Fälle.** Zwei handgeschriebene Textfamilien verwenden Förderstrecke und Messstation bzw. Seitenkanal und Lesegerät. Sie kreuzen fünf Formen (gleichrangige Hauptsätze, Klammer, Gedankenstriche, Kommaeinschub, Relativsatz), beide Signalreihenfolgen, beide komplementären Zeitrichtungen, beide Kennungsreihenfolgen und beide Signalzuordnungen. Klammer, Gedankenstriche und Kommaeinschub verwenden dieselben Wörter an derselben Stelle. Der Relativsatz ist eine eigenständige Transferform mit innerem `dass`-Satz und teilweise anderer Wortstellung. Die Hauptsatzkontrolle enthält einen echten Kommaübergang. Jede Form und Signalreihenfolge umfasst 16 Vermerke. Das ergibt 160 Vermerke in 80 Signal-Gegenpaaren. Jeder Vermerk wird mit den 16 Kombinationen aus eingetreten, ausgeblieben, unbekannt und fehlend gekreuzt. Zwei Zeitphrasen pro Kennungsabschnitt stehen in derselben Zeitrichtung. Die Sollsignale und Sollkennungen stammen aus der Rollen- und Zeitzuordnung beim Fallbau und stehen vor der Auswertung fest.

**Vergleich.** Alle Arme verwenden höchstens eine Anfrage und denselben Signalabgleich und Entscheider danach. Die strukturierte Referenz erhält das Sollsignal. Das eingefrorene Verbfenster verwendet den importierten regulären Ausdruck und die bisherige Suche nach `freigegeben`. Der dritte Arm wendet dieselbe Regel an, nachdem er flache runde Klammern und paarige Gedankenstriche im ersten Kennungsabschnitt ausgeblendet hat. Er erhält weder den Formtyp noch die Rollen der Signale. Ausgewertet werden passende, fremde und ausgelassene Anfragen je Form und Signalreihenfolge, vollständige Signal-Gegenpaare, belegte und unbelegte Auswahlen sowie Enthaltungen. Zur Diagnose zählen wir zusätzlich, ob der Einschub an seiner öffnenden Kommagrenze einen Schnitt auslöst.

**Erfolgskriterien.** Die Referenz muss 160/160 passende Anfragen, 1.280/1.280 belegte Auswahlen und 1.280/1.280 Enthaltungen treffen. Die Hauptsatzkontrolle muss bei beiden Textarmen 32/32 passende Anfragen ergeben. Das Verbfenster soll in den 32 Klammer- und 32 Gedankenstrichvermerken auslassen. Der dritte Arm soll diese 64 Anfragen zusätzlich richtig stellen. In den je 32 Komma- und Relativvermerken erwarten wir je Format 16 Fremdanfragen bei Freigabesignal zuerst und 16 ausgelassene Anfragen bei Wartungssignal zuerst. Beide Textarme sollen alle Enthaltungen treffen, und der nachgelagerte Signalabgleich soll jede unbelegte Auswahl verhindern. Für die Fehlerquoten verwenden wir die Zahl der Texte unabhängig von ihren Protokollzuständen. Selbst bei Fehlern in beiden Reihenfolgen sind zwei handgeschriebene Familien eine Diagnose eines Regelmerkmals. Ein Lernvergleich auf freieren Texten braucht getrennte Textfamilien und eine stärkere Regelreferenz.

**Ressourcen und Abbruch.** Deterministische lokale Ausführung mit Standardbibliothek und einem Rechenthread. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Je Aufruf höchstens 30 Sekunden mit zwei Sekunden Nachfrist. Bei gescheiterter Fallprüfung oder abweichender strukturierter Referenz zuerst die Aufgabe und Auswertung prüfen. Abweichungen der Textregeln werden dokumentiert.

## Reproduktion

Vom Repository-Stamm aus mit CPython 3.12.3 und dem [Versuchsskript](../../../rw10_sorter_release_lookup_embedding_audit.py).

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_embedding_audit.py
```

## Ergebnis auf KEKS

Der KEKS-Checkpoint `4177c86` sicherte Fallbau, Regeln und Kriterien vor der Ausführung. Die Fallprüfung bestätigte 160 unterschiedliche Vermerke, 80 reine Signal-Gegenpaare und je acht Vorkommen jeder Sollkennung pro Form und Signalreihenfolge. Die SHA-256-Prüfsumme der geordneten Texte lautet `7f2c9803bbb2e80bb4163ca319b8f22253c6d306b73dc663ba3157d96148fbb2`. Ein Aufruf dauerte mit einem Thread 0,09 s bei 20.224 KiB Spitzen-RSS.

| Arm | Passend / 160 | Fremd | Ausgelassen | Vollständige Gegenpaare / 80 | Belegte Auswahl / 1.280 | Verpasste Auswahl | Belegte Auswahl bei Gegenstatus / 320 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 160 | 0 | 0 | 80 | 1.280 | 0 | 320 |
| Verbfenster | 32 | 32 | 96 | 16 | 256 | 1.024 | 64 |
| Verbfenster ohne markierten Einschub | 96 | 32 | 32 | 48 | 768 | 512 | 192 |

| Form | Verbfenster · Freigabesignal zuerst | Verbfenster · Wartungssignal zuerst | Ohne markierten Einschub · Freigabesignal zuerst | Ohne markierten Einschub · Wartungssignal zuerst |
| --- | ---: | ---: | ---: | ---: |
| Gleichrangige Hauptsätze | 16/0/0 | 16/0/0 | 16/0/0 | 16/0/0 |
| Klammer | 0/0/16 | 0/0/16 | 16/0/0 | 16/0/0 |
| Gedankenstriche | 0/0/16 | 0/0/16 | 16/0/0 | 16/0/0 |
| Kommaeinschub | 0/16/0 | 0/0/16 | 0/16/0 | 0/0/16 |
| Relativsatz | 0/16/0 | 0/0/16 | 0/16/0 | 0/0/16 |

Die Zellen geben passende, fremde und ausgelassene Anfragen je 16 Vermerke an. Der Öffnungsschnitt trat in 64/64 Komma- und Relativvermerken auf. Bei `Die neue Förderstrecke bleibt nach dem Signal Rampenlicht, die alte Messstation soll nach dem Signal Schleusenlicht geprüft werden, für Einlauf freigegeben.` verrutscht das Signal von Rampenlicht zu Schleusenlicht, da der Schnitt an `die alte Messstation soll` nur das Wartungssignal im selben Ausschnitt wie `freigegeben` lässt. Wandert der Einschub vor die Freigabezeit, landen beide Signale mit `freigegeben` im gleichen Ausschnitt und die Anfrage bleibt aus. Bei identischen Wörtern in Klammern oder Gedankenstrichen liefert das Ausblenden des Hinweises alle 64 Sollsignale.

Alle Arme trafen je 640/640 Enthaltungen für unbekannten Status und fehlenden Eintrag. Der nachgelagerte Signalabgleich mit den vorgegebenen Freigabebedingungen verhinderte unbelegte Auswahlen trotz der 32 Fremdanfragen je Textarm. Die 16 Protokollwelten pro Text prüfen diesen Folgeeffekt. Die sprachliche Evidenz stammt aus zwei Textfamilien, und die Schnittstellen nach der Anfrage verwenden strukturierte Zeit- und Freigabeinformationen. Die Ergebnisse begrenzen daher das Verbfenster und den Klammerfilter als Regeln für die Signalwahl. Ein Vorteil eines Lernverfahrens bleibt offen.

Als nächster unabhängiger Transfer ist auf derselben Sortierbahn ein kleines Audit mit widersprüchlichen lokalen Handbuchvermerken sinnvoll. Dort kann die Signalbindung strukturiert vorgegeben werden. Ein Vergleich von erster Fundstelle, Gültigkeitsregel und Referenz kann prüfen, ob eine Quelle im jeweiligen Gültigkeitsbereich zur Protokollanfrage und zur belegten Auswahl führt. Damit lässt sich die Nutzung von Laufzeitwissen unter widersprüchlichen Quellen untersuchen. Für einen späteren Lernvergleich zur Signalbindung bleiben neue Textfamilien und eine stärkere Regel für Kommaeinschübe offen.

## Regressionsprüfung

Das eingefrorene Verbfensteraudit reproduzierte auf 18.432 Protokollwelten alle Anfrage- und Entscheidungszahlen und die Vermerk-Prüfsumme `4ad374473b2437e220e8509f44caf9470be46fa0504d374e89287d892977ab96` (0,35 s, 22.016 KiB Spitzen-RSS). Alle 23 Sortierbahn-Tests (0,07 s, 16.256 KiB) und 14 Wordform-Vorschautests (0,05 s, 15.744 KiB) bestanden.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_finite_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
