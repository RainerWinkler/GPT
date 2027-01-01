# RW‑10 · Negationsbezug in Freigabevermerken

## Festlegung vor dem Versuch

Die [isolierte Freigabeprüfung](2026-12-31-rw-10-sortierbahn-freigabe.md#ergebnis-der-frischen-prüfung) ließ beide eindeutigen Vermerke mit verneinter Freigabe offen. Die folgende Datenprüfung bereitet einen späteren Vergleich vor, der die Zuordnung des Freigabestatus zu einer Kennung misst.

**Hypothese.** Der Wechsel des Bezugs der Negation lässt sich in mehreren Formulierungsfamilien bei unverändertem Wortbestand testen. Dann kann eine deterministische Wortzählung pro Gegenpaar höchstens eine Seite richtig entscheiden. Die bisherige Markerregel dürfte bei den eindeutigen Fällen überwiegend offen bleiben. Die strukturierte Auswahl soll die Annotation vollständig abbilden.

**Methode.** Zwei Entwicklungs- und drei zurückgehaltene Formulierungsfamilien mit je vier separat annotierten Vorlagen. Je Familie gibt es zwei eindeutige Freigaben mit verschiedenem Bezug und zwei offene Fälle ohne oder mit doppelter Freigabe. Jede Vorlage wird mit beiden Reihenfolgen der Kennungen realisiert. Innerhalb jeder Reihenfolge bilden die eindeutigen Fälle ein Gegenpaar. Untersucht wird die Entscheidung vor dem Abruf. Die bestehende Freigabeprüfung hat Kanalauswahl und Belegbewertung für beide Verdrahtungen bereits getrennt geprüft.

**Vergleich.** Eingefrorene Markerregel, erste und letzte Kennung im Vermerk, deterministische Wortzählung mit Mehrheitsauswahl je beobachtetem Wortbestand und Enthaltung bei Gleichstand oder unbekanntem Bestand. Die Wortzählung verwendet kleingeschriebene Wörter ohne Satzzeichen und zählt ihre Häufigkeit. Eine zusätzlich auf den Sollwerten berechnete Obergrenze für diese Repräsentation hängt nicht vom Verfahren zur Mehrheitsauswahl ab. Die strukturierte Referenz erhält die von Hand annotierten Freigabestatus beider Kennungen und wählt nur bei genau einem positiven Status. Die Sollauswahl wird gesondert annotiert.

**Kriterien.** Acht verschiedene Vermerke pro Familie, genau zwei je Ausgangstyp (A, B, beide, keiner). Jede Variante enthält beide Kennungen einmal in der vorgesehenen Reihenfolge. Die beiden eindeutigen Texte jeder Reihenfolge müssen denselben Wortbestand, aber verschiedene Sollkennungen besitzen. Kein Text und keine Formulierungsfamilie darf in beiden Splits liegen. Die strukturierte Referenz muss jede Entscheidung und beide Seiten jedes Gegenpaars treffen. Feste Positionen müssen je Familie die Hälfte der eindeutigen und keinen offenen Fall treffen. Gezählt werden richtige eindeutige Auswahlen, falsche Auswahlen, verfehlte Auswahlen, offene Fälle ohne Abruf und vollständig gelöste Gegenpaare. Die ersten zwölf Vermerke des früheren Freigabetransfers sind Entwicklungsbelege für die Konstruktion. Der neue Prüfsatz soll vor der ersten Anwendung der Vergleichsarme im Repository gesichert werden.

**Ressourcen und Abbruch.** Enumeration von 40 Vermerken auf einem Thread, ohne Stichprobenstartwert, Training oder externe Daten. Maximal 30 Sekunden je Lauf mit 2 Sekunden Nachfrist, erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Bei fehlerhafter Balance, Kollision zwischen Splits oder Abweichung der strukturierten Referenz wird der Vergleich gestoppt und zunächst die Datengrundlage geprüft.

## Festgelegter Bestand

Die [20 Vorlagen und Annotationen](../../../rw10_sorter_release_scope_cases.py) wurden aus dem Wortlaut von einer Instanz festgelegt und in `24fd7f89` vor Implementierung und Ausführung der Auswertung gesichert. Die Entwicklungsfamilien verwenden Satznegation und nominale Verneinung. Die Prüffamilien verwenden Objektvoranstellung im zweiten Satz, elliptische Ja-Nein-Antworten und ein gemeinsames Prädikat. Jede Vorlage erhält getrennte Annotationen für beide Statuswerte und die Sollauswahl. Beide Kennungsreihenfolgen entstehen durch Umbenennung. Damit sind verwandte Texte im selben Split, aber innerhalb einer Familie abhängig. Die Prüfung deckt fünf gezielt gewählte Formulierungsmuster ab. Sie schätzt keine Häufigkeiten in natürlichen Betriebsdokumenten.

## Reproduktion

Der [Prüflauf](../../../rw10_sorter_release_scope_audit.py) prüft zuerst den Bestand und wertet danach die Vergleichsarme aus. Er verwendet die unveränderte Markerregel aus der vorherigen Freigabeprüfung. Die Wortzählungs-Referenz bildet ihre Mehrheitsentscheidung ausschließlich aus dem Entwicklungssplit. Die Obergrenze summiert für jede Wortzählung die Häufigkeit der jeweils stärksten Sollklasse im ausgewerteten Split. Für die Obergrenze auf eindeutigen Fällen werden offene Fälle vorher ausgefiltert.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_scope_audit.py
```

## Ergebnis auf KEKS

Die Datenprüfung bestätigte 40 verschiedene Vermerke, die Trennung der Familien, die Klassenbalance und alle zehn Wortzählungs-Gegenpaare. Je Familie gibt es vier eindeutige Freigaben und je zwei offene Fälle mit keiner oder mit doppelter Freigabe. Die Kennungsreihenfolge ist in allen vier Typen ausgeglichen. Kein Wortbestand tritt in beiden Splits auf. Der Lauf dauerte 0,05 s bei 15.612 KiB Spitzen-RSS.

| Vergleich | Richtige Auswahlen, Entwicklung / Prüfung | Korrekte Enthaltungen, Entwicklung / Prüfung | Beide Seiten gelöst, Entwicklung / Prüfung |
| --- | ---: | ---: | ---: |
| Strukturierte Referenz | 8/8 · 12/12 | 8/8 · 12/12 | 4/4 · 6/6 |
| Erste Kennung | 4/8 · 6/12 | 0/8 · 0/12 | 0/4 · 0/6 |
| Letzte Kennung | 4/8 · 6/12 | 0/8 · 0/12 | 0/4 · 0/6 |
| Eingefrorene Markerregel | 0/8 · 0/12 | 8/8 · 12/12 | 0/4 · 0/6 |
| Wortzählung mit Entwicklungsmehrheit | 0/8 · 0/12 | 8/8 · 12/12 | 0/4 · 0/6 |

Jede Positionsregel wählte in der Prüfung bei sechs eindeutigen Fällen die falsche Kennung und bei zwölf offenen Fällen unberechtigt eine Kennung. Markerregel und Wortzählung verfehlten alle zwölf eindeutigen Fälle durch Enthaltung. Die Wortzählung enthielt sich dort wegen unbekannter Wortbestände und bei eindeutigen Entwicklungsfällen wegen Gleichstand. Die korrekten Enthaltungen beider Arme lassen sich als generelles Ablehnen der Prüfeingaben erklären. Die strukturierte Referenz prüft die Konsistenz zwischen Status- und Sollannotation. Beide Annotationen stammen von derselben Instanz.

Selbst bei Kenntnis der Sollausgänge pro Wortbestand erreicht eine deterministische Wortzählung höchstens 4/8 bzw. 6/12 richtige eindeutige Auswahlen und 12/16 bzw. 18/24 richtige Entscheidungen insgesamt. Vollständig gelöste Gegenpaare sind mit dieser Eingaberepräsentation unmöglich. Die Prüfung umfasst drei zurückgehaltene Formulierungsfamilien mit je zwei durch Umbenennung verbundenen Prüfpaaren. Sie trennt Wortzählung von Verfahren, die Wortreihenfolge oder andere Struktur nutzen. Eine richtige Auswahl allein unterscheidet weiterhin keine lokalen Positionsheuristiken von einer übertragbaren Zuordnung des Freigabestatus. Die offenen Kontrollen kollidieren hier im Wortbestand nicht mit eindeutigen Fällen und können deshalb leichter erkennbar sein.

Alle 23 bestehenden Sortierbahn-Regressionstests bestanden in 0,12 s bei 16.384 KiB Spitzen-RSS. Die 14 Vorschautests des lokalen Wordform Pre-Tokenizers bestanden in 0,05 s bei 15.744 KiB. Der Versuch selbst verwendet reguläre Ausdrücke für die Wortzählung.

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

Vor einem Lernarm eine einfache positionsabhängige Regel und eine Regel mit Satz- oder Teilsatzgrenzen auf Grundlage der zwei Entwicklungsfamilien festlegen. Diese 40 Vermerke dienen ab jetzt als öffentlich einsehbare Diagnose. Für die Transferaussage den nächsten Prüfsatz nach Festlegung der Regeln getrennt sichern. Die neuen Gegenpaare sollen globale Kennungsposition, Abstand der Negationsmarke und Zugehörigkeit zur Aussage über eine Kennung gegeneinander ausspielen. Offene Kontrollen sollen dieselben Statuswörter wie eindeutige Fälle enthalten, soweit der Wortlaut eine klare Sollentscheidung erlaubt. Beide Seiten der Gegenpaare und Enthaltung vor einem Abruf bleiben die Erfolgskriterien. Erst eine verbleibende, klar beschriebene Lücke rechtfertigt einen kleinen Lernarm.
