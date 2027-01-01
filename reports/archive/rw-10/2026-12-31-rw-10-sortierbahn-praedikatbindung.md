# RW‑10 · Negation bei Freigabe und Registereintrag

## Festlegung vor dem Versuch

Die [Prüfung der Satzgrenzenregel](2026-12-31-rw-10-sortierbahn-abstand-und-satzgrenzen.md#transferergebnis-auf-keks) fand zwei unberechtigte Auswahlen vor dem Abruf bei einem verneinten Registereintrag. Jetzt prüfen wir, ob sich die Entscheidung durch kürzere oder grammatisch abgegrenzte Suchbereiche für das Negationswort korrigieren lässt.

**Hypothese.** Direkt vor dem Statuswort reicht `nicht` beziehungsweise `keine` als Signal für verweigerte Freigaben. Eine Ergänzung zwischen Negation und Statuswort kann dieses Signal verdecken. Eine Teilung an `und` dürfte in der hier geprüften Koordination die Bindung in beiden Wortstellungen erhalten.

**Vergleich.** Die bisherige Satzgrenzenregel erhält unveränderten Rohtext. Zwei neue Regeln behalten ihre äußeren Satzgrenzen, Kennungs- und Statusbedingungen bei. Die erste berücksichtigt nur ein Negationswort direkt vor dem Statuswort. Die zweite sucht ein Negationswort auf der Seite von `und`, die das Statuswort enthält. Ohne `und` betrachtet sie den ganzen Abschnitt. Abschnitte mit mehr als einem `und` führen bei dieser Regel zur Enthaltung. Die strukturierte Referenz erhält von Hand annotierte Freigabe- und Registerwerte sowie separat erfasste Sollentscheidungen für die Bewertung. Zur Auswahl zählt allein die Freigabe. Unbekannte Registerwerte auf den alten Fällen bleiben unbekannt.

**Entwicklung und Transfer.** Entwicklung an den bisherigen 16 einfachen Freigabevermerken sowie den sechs Vermerken mit je einer ausdrücklichen Statusaussage pro Kennung aus der Registerfamilie. Der frühere Widerruf zitierter Aussagen bleibt gesonderte Diagnose. Nach Sicherung der Regeln folgen zwei frische Wortstellungsbedingungen mit Abstand null beziehungsweise einer Ergänzung zwischen Negation und negiertem Statuswort. Pro Bedingung werden die vier Kombinationen der beiden Freigabewerte in beiden Kennungsreihenfolgen geprüft. Pro Kennung gibt es genau ein `nicht`, das je nach Kombination Freigabe oder Registereintrag betrifft. Beide Bedingungen bleiben gemeinsam im Transfer. Die Varianten sollen innerhalb einer Kennungsreihenfolge denselben Wortbestand je Satzzeichenabschnitt und dieselbe Folge von Satzzeichen haben. Entscheidung vor Abruf, ohne Simulatorwiederholungen. Die Kennungswechsel sind gekoppelte Wiederholungen, Wörter und Annotationen stammen von derselben Instanz.

**Erfolgskriterien.** Die strukturierte Referenz muss in beiden Phasen alle vorgesehenen Fälle treffen. Beide neuen Regeln müssen die 22 Entwicklungsentscheidungen treffen. Die Nachbarschaftshypothese gilt als bestätigt, wenn die Nachbarschaftsregel im direkten Transfer 2/2 vollständige Gegenpaare und 4/4 Enthaltungen erreicht und bei der Ergänzung mindestens ein Gegenpaar verfehlt. Die Regel mit Teilung an `und` gilt für diesen Prüfsatz mit 4/4 Gegenpaaren und 8/8 Enthaltungen als ausreichend. Fehler werden pro Fall und nach Art gezählt, insbesondere unberechtigte Auswahlen vor dem Abruf.

**Ressourcen und Abbruch.** Deterministische Enumeration mit `PYTHONHASHSEED=0`, ein CPU-Thread, kein Training, keine externen Daten. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS je Lauf, Zeitgrenze 30 Sekunden mit 2 Sekunden Nachfrist. Bei Überlappung mit früheren Fällen, ungültigen Paaren, abweichender strukturierter Referenz oder Entwicklungsfehlern zuerst Daten und Regeln prüfen. Transferfehler der Textregeln als Resultat erfassen.

## Entwicklungsprüfung

Die [Entwicklungsprüfung](../../../rw10_sorter_release_predicate_rules.py) bestätigte für beide neuen Regeln und die strukturierte Referenz 12/12 richtige Auswahlen, 10/10 richtige Enthaltungen und 6/6 vollständige Gegenpaare. Die Satzgrenzenregel erreichte 12/12, 8/10 und 6/6. Bei den zwei Varianten mit negativem Registerwert für die erste Kennung wählte sie fälschlich die zweite Kennung. Im gesonderten Diagnoselauf zum Widerruf zitierter Aussagen enthielten sich alle drei Regeln bei beiden Kennungsreihenfolgen. Der Lauf benötigte 0,07 s und 15.488 KiB Spitzen-RSS.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_predicate_rules.py
```

## Transfer vor der Auswertung

Nach Sicherung der Regeln in `8401c7d` wurden die [Vorlagen](../../../rw10_sorter_release_predicate_cases.py) festgelegt. In allen Vermerken bezieht sich die Freigabe auf den Sortierbetrieb. Die Negation der Freigabe steht direkt vor `freigegeben` oder vor `für den Sortierbetrieb`. Bei einem fehlenden Registereintrag bleibt `nicht` hinter `steht`. Die Vermerke mit zwei Freigaben sind als Kontrolle in beiden Bedingungen identisch. Zusammen ergeben sich 16 Entscheidungen aus 14 verschiedenen Vermerken. Für den Bedingungsvergleich wechselt in den übrigen Fällen nur die Position von `nicht` in den Abschnitten mit verweigerter Freigabe. Die [Auswertung](../../../rw10_sorter_release_predicate_audit.py) prüft vor der Bewertung unter anderem die gleichen Wortbestände je Abschnitt, den Abstand von `nicht` zum Statuswort und die Trennung von allen früheren Fällen.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_predicate_audit.py
```

## Transferergebnis auf KEKS

Die Vorlagen und der Auswertungscode wurden in `47b9755` vor dem Lauf gesichert. Die Datenprüfung bestätigte 14 verschiedene Vermerke und keine Überschneidung des Wortbestands mit einem der 64 früheren Vermerke. Innerhalb einer Kennungsreihenfolge hatten alle Fälle dieselbe Satzzeichenfolge und denselben Wortbestand je Abschnitt. Der Abstand in den Abschnitten mit verweigerter Freigabe betrug null beziehungsweise drei Zwischenwörter. Der Lauf benötigte 0,05 s und 15.488 KiB Spitzen-RSS auf einem Thread.

| Vergleich | Richtige Auswahlen | Falsche Kennung | Enthaltung bei eindeutigem Fall | Richtige Enthaltungen | Unberechtigte Auswahlen | Vollständige Gegenpaare |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 8/8 | 0 | 0 | 8/8 | 0 | 4/4 |
| Satzgrenzen | 0/8 | 0 | 8 | 8/8 | 0 | 0/4 |
| Direkte Nachbarschaft | 4/8 | 0 | 4 | 8/8 | 0 | 2/4 |
| Teilung an `und` | 8/8 | 0 | 0 | 8/8 | 0 | 4/4 |

Die Nachbarschaftsregel erfüllte das Kriterium für direkte Negation mit 2/2 Gegenpaaren und 4/4 Enthaltungen. Bei drei Zwischenwörtern löste sie 0/2 Gegenpaare und enthielt sich bei allen vier eindeutigen Fällen. Sie behandelte die verweigerte Freigabe als erteilt und kam dadurch auf zwei vermeintliche Freigaben. Die Satzgrenzenregel fand in jedem Abschnitt ein `nicht` und kam daher durchgängig auf null Freigaben. In beiden Regeln können richtige Enthaltungen aus einer falschen Interpretation der Freigaben folgen. Die Teilung an `und` erfüllte beide vorab gesetzten Kriterien.

Die beiden Wortstellungen gehören zur selben Vermerkfamilie. Die zwei Kennungsreihenfolgen und die wiederverwendeten Kontrollen sind gekoppelt. In den Prüffällen hat jede Kennung genau eines der beiden Prädikate in negativer Form. Freigabe und Registerstatus sind damit vollständig negativ korreliert. Der Versuch isoliert die Wortstellung in dieser Konfiguration und erlaubt keine Schätzung für unabhängige Registerwerte, freie Vermerke oder den Nutzen eines Lernarms.

Alle 23 Sortierbahn-Regressionstests bestanden in 0,14 s bei 16.256 KiB Spitzen-RSS. Die 14 Vorschautests des lokalen Wordform Pre-Tokenizers bestanden in 0,09 s bei 15.744 KiB.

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

Die Prüfregeln gegen Varianten mit unabhängigen Registerwerten und gegen Negation innerhalb desselben Freigabeteilsatzes testen. Beispiele für die Vorbereitung sind eine verneinte Zeitgrenze bei bestehender Freigabe und eine zeitlich noch ausstehende Freigabe. Die Zeitangabe und die Freigabe getrennt annotieren. Gezielt auch mehrdeutige oder für den Abruf unzureichende Zeitangaben aufnehmen. Regeln und erwartete Entscheidungen vor dem frischen Transfer sichern. Ein Lernpilot braucht eine reproduzierbare Lücke gegenüber einer einfachen Referenz über mehrere Formulierungsfamilien hinweg.
