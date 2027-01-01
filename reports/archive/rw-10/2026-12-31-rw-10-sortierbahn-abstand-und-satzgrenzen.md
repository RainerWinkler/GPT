# RW‑10 · Wortabstand und Satzgrenzen bei Freigaben

## Festlegung vor dem Versuch

Die [Negationsprüfung](2026-12-31-rw-10-sortierbahn-negationsbezug.md#ergebnis-auf-keks) zeigte, dass Wortzählung kein einziges vollständiges Gegenpaar lösen kann. RW‑10 untersucht nun, welche zusätzliche Struktur für eine Freigabeentscheidung vor dem Abruf ausreicht.

**Hypothese.** Satz- und Teilsatzgrenzen erlauben eine zuverlässigere Zuordnung der Verneinung als der Wortabstand, wenn Statusaussagen durch Satzzeichen getrennt sind. Ein Verneinungswort mit anderem Bezug innerhalb einer Statusaussage kann auch die Regel mit Satzgrenzen täuschen.

**Vergleich.** Beide Regeln verwenden ausschließlich die Statuswörter `Freigabe` und `freigegeben` und die Negationswörter `nicht` und `keine` aus den zwei Entwicklungsfamilien. Die Distanzregel verlangt zwei Statuswörter, beide Kennungen je einmal und genau ein Negationswort. Sie verwirft bei Gleichstand und wählt sonst die Kennung, die weiter von der Negation entfernt ist. Maß ist die Differenz der Wortindizes ohne Satzzeichen. Die Satzgrenzenregel verlangt genau zwei nichtleere Abschnitte mit je einem Statuswort und einer Kennung. Als Grenzen zählen Punkt, Fragezeichen, Ausrufezeichen, Semikolon, Doppelpunkt und Komma. Jeder Abschnitt ohne Negationswort zählt als positiv. Eine Freigabe erfordert genau einen positiven Abschnitt. Die alte Markerregel und die strukturierte Referenz dienen als weitere Vergleichsarme. Die Referenz verwendet die von Hand annotierten Statuswerte, die Sollentscheidung ist ein separates Feld.

**Ablauf.** Die Regeln werden mit den beiden Entwicklungsfamilien geprüft und vor der Ausarbeitung frischer Fälle im Repository gesichert. Die früheren drei Prüffamilien sind ab dieser Sitzung nur noch Diagnose. Der frische Bestand soll drei getrennte Familien mit je vier Vorlagen umfassen. Zwei Familien variieren die Position der Negation relativ zur Kennung und zur Satzgrenze in entgegengesetzter Richtung. Beide sollen pro Kennungsreihenfolge ein Gegenpaar mit gleichem Wortbestand und gleicher nächster Kennung zur Negation enthalten. Die dritte Familie prüft zusätzlich einen fremden Negationsbezug innerhalb eines Abschnitts und eine gemeinsame Verneinung. Ihre offenen Kontrollen sollen dieselben Status- und Negationswörter in gleicher Anzahl wie die eindeutigen Fälle enthalten. Zwei Kennungsreihenfolgen je Vorlage ergeben insgesamt 24 Vermerke. Vor dem ersten Vergleichslauf werden Wortlaut und Annotationen gesichert. Die Kennungsvarianten zählen als gekoppelte Wiederholungen.

**Erfolgskriterien.** Beide neuen Regeln müssen alle 16 Entwicklungsfälle richtig entscheiden. Auf dem frischen Bestand muss die strukturierte Referenz alle Entscheidungen, also 6/6 Gegenpaare und 12/12 Enthaltungen, treffen. Die Abstandshypothese gilt für die ersten zwei Familien als bestätigt, wenn die Satzgrenzenregel dort alle 4/4 Gegenpaare und 8/8 Enthaltungen trifft und die Distanzregel weniger vollständige Gegenpaare löst. Für den gesamten Prüfsatz gilt die Satzgrenzenregel erst mit 6/6 Gegenpaaren und 12/12 Enthaltungen als ausreichend. Getrennt zählen richtige Auswahlen, falsche Kennungen und Enthaltungen bei eindeutigen Vermerken sowie korrekte Enthaltungen und unberechtigte Auswahlen bei offenen Vermerken. Bewertung vor dem Abruf, ohne Simulatorwiederholungen.

**Ressourcen und Abbruch.** Deterministische Enumeration, `PYTHONHASHSEED=0`, ein CPU-Thread, kein Training, keine externen Daten. Erwartet jeweils unter einer Sekunde und 32 MiB Spitzen-RSS. Pro Lauf endet der Versuch nach 30 Sekunden mit 2 Sekunden Nachfrist. Bei Überlappung mit früheren Fällen, ungültigen Paaren, abweichender strukturierter Referenz oder einem Fehler in der Entwicklungsprüfung zuerst Datengrundlage und Regeln prüfen. Einen Fehler des Vergleichsarms auf frischen Fällen als Resultat erfassen.

## Entwicklungsprüfung

Der [Regelcode und Diagnoselauf](../../../rw10_sorter_release_scope_rules.py) verwendet die vorhandenen Vorlagen und Bewertungsfunktionen. Beide Regeln und die strukturierte Referenz erreichten 8/8 richtige Auswahlen, 8/8 richtige Enthaltungen und 4/4 vollständige Gegenpaare in der Entwicklung. Die alte Markerregel enthielt sich bei allen 16 Vermerken. Auf den drei früheren Prüffamilien enthielten sich alle drei Textregeln bei allen 24 Vermerken. Den neuen Regeln fehlen dort eine oder beide erforderlichen Statuserwähnungen. So decken sie weder das Verb `genehmigt` noch die elliptischen Ja-Nein-Antworten oder das geteilte Prädikat ab. Die strukturierte Referenz erreichte 12/12 Auswahlen und 12/12 Enthaltungen. 0,05 s und 15.360 KiB Spitzen-RSS.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_scope_rules.py
```

## Frischer Prüfsatz vor der Auswertung

Die Regeln und die Entwicklungsprüfung wurden in `34e8879` gesichert. Danach wurden die [zwölf Transfer-Vorlagen mit Annotationen](../../../rw10_sorter_release_scope_transfer_cases.py) in `297cb69` festgelegt. In der ersten Familie steht die Verneinung nach ihrer Kennung. Der Zusatz „nach Prüfung durch die Leitstelle“ macht im Gegenpaar dieselbe folgende Kennung zur nächstgelegenen. Die zweite Familie kehrt die Richtung um. „Keine Freigabe“ steht vor ihrer Kennung, und im Gegenpaar ist dieselbe frühere Kennung näher. In der dritten Familie ist die Negation einmal auf den Registereintrag bezogen. Ein weiterer Vermerk verwirft ausdrücklich beide zitierten Freigabeaussagen. Alle vier Vorlagen dieser Familie enthalten zwei Vorkommen von `freigegeben` und ein Vorkommen von `nicht`. Die Vorlage mit verneintem Registereintrag hat auch denselben vollständigen Wortbestand wie die beiden eindeutigen Vorlagen.

Die Statuswerte wurden aus dem Wortlaut abgeleitet und die Sollauswahl als eigenes Feld erfasst. Beide Annotationen stammen von derselben Instanz. Der Transfer prüft die eingefrorenen Regeln an gezielt entworfenen Gegenbeispielen.

Der [Transferlauf](../../../rw10_sorter_release_scope_transfer_audit.py) prüft zuerst Balance, Trennung, Distanzprofile und Wortbestände. Die strukturierte Referenz muss in jeder Familie vier Auswahlen und vier Enthaltungen treffen. Danach gibt der Lauf Fehler nach Familie, Vermerk und gewählter Kennung aus.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_scope_transfer_audit.py
```

## Transferergebnis auf KEKS

Der Prüfsatz enthält 24 verschiedene Vermerke und überschneidet sich auch nach Wortzählung mit keinem der 40 früheren Fälle. Die vier Distanzprofile blieben bei Kennungstausch gleich. In der ersten Familie lauten die Distanzen zur ersten und zweiten Kennung `(11, 2)` und `(7, 3)`. In der zweiten sind es `(1, 10)` und `(7, 18)`. Das jeweils nähere Kürzel bleibt in beiden Seiten eines Paars gleich, während die von der Negation betroffene Kennung wechselt. Der Transferlauf benötigte 0,06 s und 15.488 KiB Spitzen-RSS auf einem Thread.

| Vergleich | Richtige Auswahlen | Falsche Kennung | Enthaltung bei eindeutigem Fall | Richtige Enthaltungen | Unberechtigte Auswahlen | Vollständige Gegenpaare |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 12/12 | 0 | 0 | 12/12 | 0 | 6/6 |
| Alte Markerregel | 0/12 | 0 | 12 | 12/12 | 0 | 0/6 |
| Wortabstand | 8/12 | 4 | 0 | 8/12 | 4 | 2/6 |
| Satzgrenzen | 12/12 | 0 | 0 | 10/12 | 2 | 6/6 |

Die Satzgrenzenregel erfüllte das vorab gesetzte Kriterium für die beiden durch Satzzeichen getrennten Statusfamilien mit 4/4 vollständigen Gegenpaaren und 8/8 richtigen Enthaltungen. Die Distanzregel erreichte dort 0/4 vollständige Gegenpaare. Für den gesamten Prüfsatz verfehlte die Satzgrenzenregel das Enthaltungskriterium. In beiden Kennungsreihenfolgen wählte sie bei verneintem Registereintrag die jeweils zweite Kennung, obwohl beide Zuordnungen freigegeben waren. Das sind zwei Fehlentscheidungen aus derselben Vorlage. Der gemeinsame Widerruf beider zitierten Freigaben blieb bei der Satzgrenzenregel offen, weil der Vermerk das geforderte Format mit zwei getrennten Abschnitten verfehlte. Die Distanzregel wählte in allen vier offenen Fällen der dritten Familie eine Kennung.

Die Bewertung vor dem Abruf braucht daher sowohl vollständige Gegenpaare als auch offene Kontrollen. In derselben Familie hat ein offener Vermerk genau den Wortbestand der beiden eindeutig entscheidbaren Vermerke. Schon die Zuordnung der Negation zum Freigabe- oder Registerprädikat entscheidet darüber, ob ein Abruf begründet wäre. Das Ergebnis gilt für drei konstruierte Formulierungsfamilien mit bekannten Statuswörtern. Die Übertragbarkeit auf natürliche Vermerke und der Beitrag eines Lernarms bleiben offen.

Alle 23 bestehenden Sortierbahn-Regressionstests bestanden in 0,12 s bei 16.000 KiB Spitzen-RSS. Die 14 Vorschautests des lokalen Wordform Pre-Tokenizers bestanden in 0,05 s bei 15.744 KiB. Der Versuch selbst verwendet reguläre Ausdrücke.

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

Eine strukturierte Referenz auf Ebene der Prädikate festlegen, die Freigabe und Registereintrag getrennt markiert. Dazu eine einfache Regel mit Bindung der Negation an den Statusausdruck anhand von Entwicklungsfällen festlegen. Dafür dienen die Registervorlage und die zwei Entwicklungsfamilien aus der bisherigen Prüfung. Anschließend frische Wortstellungsvarianten mit gleichem Wortbestand und gleichbleibenden Satzgrenzen sichern. Sie sollen sowohl im selben Teilsatz unterschiedliche Prädikate treffen als auch Fälle enthalten, in denen eine Positionsregel am Statusausdruck scheitert. Ein Lernpilot ist sinnvoll, sobald dieser Vergleich eine konkret messbare Lücke gegenüber der einfachen Regel zeigt.
