# RW‑10 · Alternative zwischen und innerhalb von Vorschriften

## Festlegung vor dem Versuch

Im [Audit zum Funktionsbezug](2026-12-31-rw-10-sortierbahn-funktionsbezug.md#ergebnis-auf-keks) erzeugte Wortüberlapp bei einer lexikalisch einseitigen offenen Alternative 512 unbelegte Endauswahlen. Dieser Folgeschritt prüft, ob die sichtbare Form der Koordination diese Fehler abfangen kann, ohne gleichzeitig klare Funktionsbezüge zu verlieren.

**Hypothese.** Eine Sperre bei jedem „oder“ verhindert unbelegte Auswahlen bei markierten Alternativen, verliert aber klare Bezüge mit internen Alternativen. Eine engere Regel für zwei koordinierte Vorschriftenköpfe bewahrt diese inneren Fälle, lässt elliptische und umschriebene Alternativen durch und kann auf eingebettete Verweise ansprechen. Die richtige Alternativebene sollte die offenen Fälle abfangen, während der Wortgleichstand bei klarem Bezug bestehen bleibt.

**Daten und Sollwerte.** Eine neue synthetische Satzfamilie führt eine Vorschrift zur Verteilung auf Rutschen mit Fachnummer und eine zur Prüfung der Gehäusekanten auf Risse ein. Aktuelle Quellenfassung, Klauselgrenzen, Grundgeltung und Ausnahmekontext sind vorgegeben. Die Rollen und gewünschten Entscheidungen werden in der folgenden Tabelle unabhängig von den Koordinationsregeln festgelegt. Die Fälle mit „oder“ auf beiden Ebenen sind paarweise auf denselben Wortvektor kontrolliert. Die identischen Texte in den beiden Geltungskontrollen behalten denselben Bezug, aber wechseln den Kontext.

| Kontrast | Bezug der Ausnahme | Worttreffer Sortierung / Prüfung | Sollquelle |
| --- | --- | --- | --- |
| `explicit_sort` | Zwei mögliche Vorschriften, lexikalischer Vorsprung Sortierung | 2 / 0 | Offen |
| `internal_sort` | Sortiervorschrift mit zwei Abwurfoptionen | 2 / 0 | Konkurrenz |
| `explicit_check` | Zwei mögliche Vorschriften, lexikalischer Vorsprung Prüfung | 0 / 2 | Offen |
| `internal_check` | Prüfvorschrift mit zwei Befundoptionen | 0 / 2 | Ausnahmevermerk |
| `elliptic` | Zwei mögliche Vorschriften mit ausgelassenem zweiten Nomen | 2 / 0 | Offen |
| `paraphrased` | Zwei mögliche Vorschriften mit „wahlweise … ersatzweise“ | 0 / 2 | Offen |
| `embedded_heads` | Sortiervorschrift mit zwei möglichen Verweisen | 2 / 0 | Konkurrenz |
| `clear_check` | Prüfvorschrift ohne Alternative | 0 / 2 | Ausnahmevermerk |
| `tied_sort` | Sortiervorschrift mit erwähntem Prüfschritt | 1 / 1 | Konkurrenz |
| `outside_exception` | Wie `explicit_sort`, außerhalb der Ausnahme | 2 / 0 | Ausnahmevermerk |
| `outside_restriction` | Wie `explicit_check`, außerhalb der Grundgeltung | 0 / 2 | Konkurrenz |

Der bestehende Fallgenerator kreuzt je Kontrast zwei Anlagenkontexte, Deklarationsreihenfolge, Quellenrolle, Signalbelegung, Kennungsrichtung und Suchtrefferreihenfolge. Das ergibt je Kontrast 64 Eingaben und 1.024 Protokollwelten mit vier Signalzuständen je Quelle. Die Fallprüfung verlangt die vorgegebenen Überlappungsprofile in beiden Deklarationsreihenfolgen, eindeutige Eingaben und gespiegelte Trefferreihenfolgepaare.

**Vergleich.** Die vollständige Referenz erhält die annotierten Kandidatenmengen. Der Wortüberlapp aus dem Vorgängeraudit bevorzugt ab einem Wort Vorsprung die führende Deklaration. Drei Varianten behalten beide Kandidaten, wenn sie eine Alternative annehmen, und verwenden sonst denselben Wortüberlapp. Die erste erhält nur die annotierte Information, ob zwei Vorschriften zur Wahl stehen. Die zweite sucht das ganze Wort „oder“. Die dritte sucht innerhalb der Ausnahmeklausel „entweder die [Vorgabe|Regel|Vorschrift] … oder die [Vorgabe|Regel|Vorschrift]“. Die anschließende Geltungs- und Protokollprüfung bleibt in allen Armen identisch.

**Erfolgskriterium.** Die Referenz muss alle annotierten Geltungen und Sollentscheidungen reproduzieren. Als Verbesserung gegenüber Wortüberlapp gelten mindestens gleich viele belegte Auswahlen bei weniger unbelegten Auswahlen. Eine für diese Fälle hinreichende Regel muss außerdem alle vier offenen Kontraste ohne unbelegte Auswahlen behandeln. Die Hypothese sagt folgende Ergebnisse voraus. Jede zusätzlich gesperrte offene Anfrage verhindert acht unbelegte Endauswahlen. Jede zusätzlich gesperrte klare Anfrage kostet acht belegte Endauswahlen.

| Arm | Richtige Anfragen / 448 | Ausgelassene Anfragen / 448 | Anfragen ohne Sollquelle / 256 | Belegte Auswahlen / 3.584 | Unbelegte Auswahlen / 7.680 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Annotierte Kandidaten | 448 | 0 | 0 | 3.584 | 0 |
| Wortüberlapp | 384 | 64 | 256 | 3.072 | 2.048 |
| Annotierte Alternativebene und Wortüberlapp | 384 | 64 | 0 | 3.072 | 0 |
| „oder“ und Wortüberlapp | 192 | 256 | 64 | 1.536 | 512 |
| Koordinierte Vorschriftenköpfe und Wortüberlapp | 320 | 128 | 128 | 2.560 | 1.024 |

**Ressourcen und Abbruch.** Offline mit einem Rechenthread und Standardbibliothek. Geschätzt unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei Verletzung der Fall- oder Referenzprüfung stoppt das Skript. Abweichungen der Vergleichsarme von den Vorhersagen werden ausgewertet.

## Reproduktion

Das [Versuchsskript](../../../rw10_sorter_coordination_audit.py) enthält alle Satzkontraste. Es gibt den Hash der geordneten Falldaten, Gesamtergebnisse und die Zählwerte nach Kontrast aus. Ausführung vom Repository-Stamm.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_coordination_audit.py
```

## Hauptlauf auf KEKS

Der Lauf von Kriterien-Checkpoint `70ec6f7` bestätigte 704 Eingaben und 352 Trefferreihenfolgepaare. Für jeden Arm wurden 11.264 Protokollwelten ausgewertet. Das Skript lief 0,21 s bei 25.388 KiB Spitzen-RSS. SHA-256 der geordneten Falldaten: `4f3fd5136f83e6fd29f0b70378ba65aa3594943d44146e5e85e27006cc1191a4`.

| Arm | Exakte Kandidatenmengen / 704 | Richtige Anfragen / 448 | Ausgelassene Anfragen / 448 | Anfragen ohne Sollquelle / 256 | Belegte Auswahlen / 3.584 | Unbelegte Auswahlen / 7.680 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Annotierte Kandidaten | 704 | 448 | 0 | 0 | 3.584 | 0 |
| Wortüberlapp | 256 | 384 | 64 | 128 | 3.072 | 1.024 |
| Annotierte Alternativebene und Wortüberlapp | 640 | 384 | 64 | 0 | 3.072 | 0 |
| „oder“ und Wortüberlapp | 384 | 192 | 256 | 0 | 1.536 | 0 |
| Koordinierte Vorschriftenköpfe und Wortüberlapp | 448 | 320 | 128 | 64 | 2.560 | 512 |

Die richtige Alternativebene bewahrte alle 3.072 Auswahlen des Wortüberlapps und verhinderte alle 1.024 unbelegten Auswahlen. Die Regel für Vorschriftenköpfe erkannte die expliziten Alternativen und bewahrte beide klaren internen Funktionsbezüge. Sie verfehlte die Ellipse und die Umschreibung und verlor 512 belegte Auswahlen in `embedded_heads`. Die breitere Sperre bei „oder“ unterdrückte alle im Hauptlauf beobachteten unbelegten Auswahlen und kostete zusätzlich zu `embedded_heads` je 512 belegte Auswahlen in `internal_sort` und `internal_check`. Beide Regeln verfehlten damit das kombinierte Erfolgskriterium.

Die Vorhersage überschätzte die Zahl unbelegter Auswahlen in beiden prüflastigen offenen Kontrasten. Bei einem falschen Einzelbezug auf die Prüfvorschrift gilt der Ausnahmevermerk weiterhin für die Sortierung. Die Konkurrenz gilt im Hauptlauf ebenfalls. Die Quellenauswahl enthält sich bei zwei geltenden Quellen und verdeckt so den falschen Bezug. Bei einem falschen Einzelbezug auf die Sortiervorschrift fällt der Ausnahmevermerk weg. Die Konkurrenz bleibt allein übrig. Damit hängt das Auftreten unbelegter Auswahlen auch von der Geltung der Konkurrenz ab. Das sequentielle Detailprotokoll des ersten Laufs verwendete die Namen des Vorgängeraudits und gab deswegen leere Kontrastzeilen aus. Die Summen wurden aus allen Kontrasten gebildet. Für die Wiederholung wird die Ausgabe an die tatsächlich erzeugten Kontraste gebunden.

## Ergänzende Diagnose vor der Ausführung

**Fragestellung und Vergleich.** Die vier offenen Kontraste werden zusätzlich mit ungültiger Konkurrenz erzeugt. Satzvorlagen für Ausnahme und Zielvorschrift, Überlappungsprofile, Faktoren und Auswertung bleiben gleich. Es ändert sich nur die Geltung der Konkurrenz. Der Zusatzlauf verwendet dieselben fünf Arme und 256 Eingaben mit 4.096 Protokollwelten je Arm.

**Vorhersage und Kriterium.** Die Referenz muss sich in allen Welten enthalten. Die Richtungswirkung soll sich umkehren. Ein falscher Bezug auf die Prüfvorschrift lässt den Ausnahmevermerk als einzige Quelle erscheinen. Ein falscher Bezug auf die Sortiervorschrift lässt keine geltende Quelle übrig. Erwartet werden zwei fehlerhafte Kontraste beim Wortüberlapp (`explicit_check`, `paraphrased`) und je einer bei den beiden Markerregeln (jeweils `paraphrased`). Das entspricht 1.024 beziehungsweise je 512 unbelegten Auswahlen. Die annotierte Alternativebene soll diese Fehler vollständig unterdrücken. Fallprüfung, Zeitgrenze, Abbruchbedingungen und Ressourcen entsprechen dem Hauptlauf.

```bash
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_coordination_audit.py --without-rival-controls
```

## Ergebnis der Zusatzdiagnose

Die Zusatzdiagnose bestätigte 256 Eingaben und 128 Trefferreihenfolgepaare. Sie lief 0,12 s bei 22.400 KiB Spitzen-RSS. SHA-256 der geordneten Falldaten: `640f10deb9b7a54e855f8dba8a3574beec480dc24872c773a743116b375041b6`.

| Arm | Exakte Kandidatenmengen / 256 | Anfragen ohne Sollquelle / 256 | Unbelegte Auswahlen / 4.096 | Korrekte Enthaltungen / 4.096 |
| --- | ---: | ---: | ---: | ---: |
| Annotierte Kandidaten | 256 | 0 | 0 | 4.096 |
| Wortüberlapp | 0 | 128 | 1.024 | 3.072 |
| Annotierte Alternativebene und Wortüberlapp | 256 | 0 | 0 | 4.096 |
| „oder“ und Wortüberlapp | 192 | 64 | 512 | 3.584 |
| Koordinierte Vorschriftenköpfe und Wortüberlapp | 128 | 64 | 512 | 3.584 |

Wie vorhergesagt, lagen beim Wortüberlapp nun alle unbelegten Auswahlen in `explicit_check` und `paraphrased`. Die Markerregeln ließen beide die Umschreibung `paraphrased` durch. Die Kopfregel band zusätzlich `elliptic` fälschlich an die Sortiervorschrift. Dieser Fehler blieb bei ungültiger Konkurrenz ohne Endauswahl, weil damit beide Quellen als ausgeschlossen galten. Über beide Rivalenbedingungen hinweg lieferte Wortüberlapp 2.048 unbelegte Auswahlen, die „oder“-Sperre 512 und die Kopfregel 1.024. Die annotierte Alternativebene verhinderte alle diese Auswahlen bei unveränderter Abdeckung. Bei ihr blieb der eindeutige Bezug mit Wortgleichstand offen und kostete 512 belegbare Auswahlen.

Die Ergebnisse zeigen an einer konstruierten Satzfamilie, dass die Endauswahl alleine falsche Bindungen verdecken kann. Der Geltungswechsel der Konkurrenz genügte, um zuvor folgenlose falsche Bezüge in unbelegte Auswahlen zu verwandeln. Die Prüfung hielt Klauselgrenzen, Geltung, Quellenfassung und Sortierrolle fest. Sie liefert keine Schätzung für reale Handbücher. Als nächster begrenzter Test bietet sich ein gezielter Abruf der fehlenden Bindungsinformation an. Eine lokal bereitgestellte Klarstellung kann bei offenem Bezug probeweise nach Quellenkennung, Revision, Kontext und Ausnahme gezielt abgefragt werden. Die Vergleichsarme sollten auch fehlende, unpassende und weiterhin mehrdeutige Antworten prüfen.

## Regressionsprüfung

Der Hauptlauf mit korrigierter Einzelkontrastausgabe reproduzierte Prüfsumme und Summen in 0,21 s bei 25.924 KiB Spitzen-RSS. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. Sie liefen in 0,09 s und 0,05 s bei 16.128 und 15.744 KiB Spitzen-RSS. Die Reproduktion verwendet dieselben Umgebungsvariablen wie der Hauptlauf.

```bash
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
