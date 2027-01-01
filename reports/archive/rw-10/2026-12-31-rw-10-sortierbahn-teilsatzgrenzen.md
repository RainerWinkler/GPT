# RW‑10 · Teilsatzgrenzen beim Signalabruf

## Festlegung vor dem Versuch

Bei der [Signalbindung](2026-12-31-rw-10-sortierbahn-signalbindung.md#ergebnis-auf-keks) ließ die Satzregel alle 512 Anfragen aus, sobald Wartung und Freigabe im selben Satz standen. Der folgende Versuch prüft, welche Information über die Teilsatzgrenze genügt, um ein passendes Signal anzufragen.

**Hypothese.** Eine Suche nach Komma oder `und` trennt zwei selbstständige Aussagen, zerlegt aber auch Aufzählungen zwischen Signal und Freigabeprädikat. Der Blick auf den folgenden Satzanfang sollte vor diesen Fehlschnitten schützen. Eine Regel für einen festen Subjekt-Verb-Anfang sollte die Grenze übersehen, sobald der zweite Teilsatz mit der Zeitangabe beginnt.

**Fälle.** Drei echte Grenzen (`, und`, `und`, Komma allein), vier Aufzählungsformen im Inneren beider Teilsätze (Einzelangabe, Komma, `und`, beides), zwei Reihenfolgen von Freigabe und Wartung im ersten Kennungsabschnitt, zwei Anfänge des jeweils zweiten Teilsatzes (Subjekt oder Zeitangabe), zwei Reihenfolgen der komplementären Zeitbedingungen und zwei Reihenfolgen der Kennungen ergeben 192 Konfigurationen. Im zweiten Kennungsabschnitt sind Freigabe und Wartung umgekehrt angeordnet. Beide Aussagen nennen innerhalb eines Kennungsabschnitts dieselbe Zeitrichtung. Für jede Konfiguration werden die frischen Signalnamen Rampenlicht und Schleusenlicht vertauscht. So entstehen 384 Vermerke in 192 Gegenpaaren. Ergänzungen wie `für Einlauf und Auslauf` stehen zwischen Zeitangabe und Schlussprädikat und ändern die Freigabebedingung im Versuch nicht. Alle Fallgruppen sind nach Sollkennung ausgeglichen. Der Generator legt die Sollkennungen für eingetreten und ausgeblieben fest. Bei unbekanntem Status und fehlendem Eintrag ist Enthaltung vorgegeben.

**Vergleich.** Alle Textregeln sehen denselben ersten Kennungsabschnitt und wählen höchstens eine Anfrage vor der Einsicht ins Protokoll. Die strukturierte Referenz erhält den Signalnamen. Die Positionsregel nimmt die erste zeitliche Signalerwähnung. Die Satzregel sucht eine eindeutige zeitliche Erwähnung im Satz mit `freigegeben`. Die einfache Teilsatzregel verwendet dasselbe Kriterium nach einer zusätzlichen Teilung an Komma oder `und`. Die Teilsatzregel mit Subjektmuster teilt an diesen Markern nur vor `der Betrieb ist` oder `das Prüfgerät muss`. Keine Regel erhält die im Generator gesetzte Grenze. Jeder Vermerk wird mit allen 16 Kombinationen aus eingetreten, ausgeblieben, unbekannt und fehlend gekreuzt. Nach dem Abruf verwenden alle Arme dieselbe strukturierte Freigabebedingung und denselben Signalabgleich. Die Auswertung trennt passende, fremde und ausgelassene Anfragen, vollständige Gegenpaare, Auswahlen und Enthaltungen.

**Erfolgskriterien.** Die strukturierte Referenz muss jede Anfrage und Entscheidung treffen. Die vorab erwarteten Trefferzahlen sind nachfolgend aufgeführt. Die einfache Teilsatzregel soll bei Einzelangaben unabhängig von der echten Grenze und vom Anfang des zweiten Teilsatzes treffen. Mit jedem internen Aufzählungsmarker soll sie die Anfrage auslassen. Die Teilsatzregel mit Subjektmuster soll alle drei echten Grenzen vor dem Subjekt erkennen und bei vorangestellter Zeitangabe die Anfrage auslassen. Dies wird nach Grenzmarker, internem Marker, Reihenfolge und Teilsatzanfang ausgewertet.

| Arm | Passend / 6.144 | Fremd | Ausgelassen | Vollständige Gegenpaare / 192 | Belegte Auswahl / 3.072 | Belegte Auswahl bei Gegenstatus / 768 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 6.144 | 0 | 0 | 192 | 3.072 | 768 |
| Erste zeitliche Erwähnung | 3.072 | 3.072 | 0 | 96 | 1.536 | 384 |
| Satzregel | 0 | 0 | 6.144 | 0 | 0 | 0 |
| Teilsatzregel | 1.536 | 0 | 4.608 | 48 | 768 | 192 |
| Teilsatzregel mit Subjektmuster | 3.072 | 0 | 3.072 | 96 | 1.536 | 384 |

Alle Arme sollten 1.536/1.536 Enthaltungen bei unbekanntem Status und ebenso viele bei fehlendem Eintrag erreichen. Für einen späteren Modellvergleich gilt folgende Schwelle. Auf frischen Formfamilien mit vollständiger strukturierter Referenz muss die stärkste vorab eingefrorene einfache Regel in beiden Aussageanordnungen jeweils mindestens ein Viertel der Vermerke mit Kombinationen von Innenmarker und abweichendem Teilsatzanfang verfehlen. Einseitige Positionsfehler und anhand der gerade geprüften Templates erkennbare Lücken reichen als Begründung nicht aus.

**Ressourcen und Abbruch.** Lokale synthetische Daten, Standardbibliothek, ein Rechenthread. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Zeitgrenze 30 Sekunden mit 2 Sekunden Nachfrist. Bei fehlerhafter Fallprüfung oder abweichender strukturierter Referenz zuerst die Aufgaben und die Auswertung prüfen. Abweichungen der Textregeln werden dokumentiert.

## Reproduktion

Fallgenerator, Auswertung und Kriterien stehen im Checkpoint `849c268`. Der Generator ist deterministisch und benötigt keinen Zufallsstartwert. Lauf aus dem GPT-Verzeichnis mit CPython 3.12.3.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_clause_audit.py
```

## Ergebnis auf KEKS

Die Fallprüfung bestätigte 384 unterschiedliche Vermerke, 192 Signal-Gegenpaare und je vier Vorkommen jeder Sollkennung pro Formgruppe. Die SHA-256-Prüfsumme der geordneten Vermerke lautet `35b5f1fea434d070fe394073057b54f8d7df035c9aa2761e69ebf15ec356cd82`. Der Lauf dauerte 0,12 s bei 20.348 KiB Spitzen-RSS. Alle vorab erwarteten Trefferzahlen wurden erreicht.

| Arm | Passend / 6.144 | Fremd | Ausgelassen | Vollständige Gegenpaare / 192 | Belegte Auswahl / 3.072 | Verpasste Auswahl | Belegte Auswahl bei Gegenstatus / 768 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 6.144 | 0 | 0 | 192 | 3.072 | 0 | 768 |
| Erste zeitliche Erwähnung | 3.072 | 3.072 | 0 | 96 | 1.536 | 1.536 | 384 |
| Satzregel | 0 | 0 | 6.144 | 0 | 0 | 3.072 | 0 |
| Teilsatzregel | 1.536 | 0 | 4.608 | 48 | 768 | 2.304 | 192 |
| Teilsatzregel mit Subjektmuster | 3.072 | 0 | 3.072 | 96 | 1.536 | 1.536 | 384 |

Alle Arme trafen je 1.536/1.536 Enthaltungen bei unbekanntem Status und fehlendem Eintrag. Es gab keine falschen Kennungen und keine unbelegten Auswahlen. Der gemeinsame Signalabgleich unterdrückt Entscheidungen aufgrund von Fremdanfragen. Die 6.144 Welten decken die Protokollzustände ab. Die sprachliche Stichprobe besteht aus 384 Vermerken.

| Marker innerhalb beider Teilsätze | Beginn des zweiten Teilsatzes | Teilsatzregel · passende Anfragen pro 48 Vermerke | Teilsatzregel mit Subjektmuster · passende Anfragen pro 48 Vermerke |
| --- | --- | ---: | ---: |
| Einzelangabe | Subjekt | 48 | 48 |
| Einzelangabe | Zeitangabe | 48 | 0 |
| Komma | Subjekt | 0 | 48 |
| Komma | Zeitangabe | 0 | 0 |
| `und` | Subjekt | 0 | 48 |
| `und` | Zeitangabe | 0 | 0 |
| Komma und `und` | Subjekt | 0 | 48 |
| Komma und `und` | Zeitangabe | 0 | 0 |

Die Werte folgen demselben Muster bei allen drei Grenzmarkern und in beiden Aussagefolgen. Die Subjektregel gewinnt 144 Vermerke mit Aufzählung und nachfolgendem Subjekt, verliert aber 48 Vermerke ohne Aufzählung mit vorangestellter Zeitangabe. Bei der Kombination beider Schwierigkeiten lassen beide Teilsatzregeln alle 144 Anfragen aus. Die Positionsregel stellt dort 72 passende und 72 fremde Anfragen, jeweils bestimmt durch die Aussagefolge.

Im Vermerk `Kennung A: Das Prüfgerät muss vor dem Signal Schleusenlicht für Einlauf und Auslauf bereitstehen, und vor dem Signal Rampenlicht ist der Betrieb für Einlauf und Auslauf freigegeben.` trennt die einfache Regel die Freigabe am zweiten `und` zwischen Aufzählungsgliedern. Damit bleibt `freigegeben` ohne zeitliche Erwähnung. Die Subjektregel erkennt die tatsächliche Grenze vor `vor dem Signal` nicht und findet beide Signale im selben Ausschnitt. Sobald der zweite Teilsatz mit `der Betrieb ist` beginnt, bindet sie Rampenlicht korrekt.

Der Vergleich misst gezielte Oberflächenvariationen bei festen Prädikaten. Eine nächste Regel kann die Teilsatzgrenze über eine finite Verbform nach dem Subjekt oder nach der vorangestellten Zeitangabe prüfen. Dafür sind frische Formfamilien mit anderen Subjekten, Prädikaten und Innenmarkern nötig. Die Schwelle für einen Modellversuch bleibt auf diesen Transfer ausgerichtet. Plausible Grenzen mit koordinierten Prädikaten und gemeinsamem Subjekt sind hier offen geblieben.

## Regressionsprüfung

Das Vorgängeraudit reproduzierte über 1.536 Welten die Vermerk-Prüfsumme `14539cc9393044b60898a4cec1a39a69a75422ff9ccaf2026753176e4ab0e333` und die Anfrage- und Entscheidungszahlen aller vier Arme (0,08 s, 19.840 KiB Spitzen-RSS). Alle 23 Sortierbahn-Tests (0,06 s, 16.256 KiB) und 14 Wordform-Vorschautests (0,04 s, 15.744 KiB) bestanden.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_binding_audit.py
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
