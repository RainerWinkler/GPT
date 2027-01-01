# RW‑10 · Festlegung und berichtete Vermutung

## Festlegung vor dem Versuch

**Hypothese.** Vollständiger Zugriff auf die aktive Revision reicht für die Belegprüfung nur zusammen mit einer Auswertung der Aussagezuordnung. Eine Suche nach der Kernaussage soll auch zitierte frühere Vermutungen fälschlich als aktuelle Belege behandeln. Eine Regel für explizite Rahmensätze soll die gültige Festlegung annehmen, eine bloß berichtete Vermutung ignorieren und sich bei unbekannter Zuordnung enthalten. Unbekannte Formulierungen sollen deshalb belegbare Auswahlen kosten.

**Daten und Soll.** Zwei neue synthetische Dokumentfamilien verwenden dieselbe Kernaussage je Titel in fünf Kontexten. [Das vorab annotierte Korpus](../../2026-12-31-rw-10-sortierbahn-aussagezuordnung.json) enthält je Familie einen direkten Satz und je zwei Formulierungen für eine eigene Festlegung oder eine bloß berichtete frühere Vermutung. Eine zweite Passage zum anderen Titel kann einen gleichrangigen Widerspruch erzeugen oder lediglich eine Vermutung wiedergeben. Aktive Revision, Autorität, Betriebsbereich und Klausel sind je Familie fest. Jede Bedingung hat 32 Eingaben aus zwei Familien, zwei Titeln der primären Kernaussage, zwei behaupteten Titeln, zwei Konkurrenzgeltungen und zwei Quelltrefferreihenfolgen. Jede Eingabe wird in 16 Signalwelten ausgewertet. Das Korpus annotiert je Form die Funktion der Passage und je Konstellation den gesamten Sollbezug. Die erwarteten Endentscheidungen folgen daraus und aus den bestehenden unabhängigen [Geltungs- und Protokollsollwerten](2026-12-31-rw-10-sortierbahn-klarstellungsbelege.md#festlegung-vor-dem-versuch). Die Passagen der jeweiligen Konstellation liegen vollständig vor. Bei einem bloßen Bericht allein bleibt der Bezug offen. Bei eigener Festlegung mit berichteter Vermutung zum anderen Titel gilt die eigene Festlegung. Bei zwei eigenen Festlegungen zu unterschiedlichen Titeln bleibt der Bezug offen.

**Vergleich.** Die strukturierte Referenz verwendet den gesamten annotierten Sollbezug. Eine zweite strukturierte Referenz verlangt zusätzlich Übereinstimmung mit dem behaupteten Titel, wie die Regelarme. Die bisherige Belegregel prüft jede Passage auf einen vollständigen direkten Satz. Die Suche nach der Kernaussage erkennt in jeder Passage denselben direkten Satz innerhalb seines Rahmens. Die Zuordnungsregel prüft zuerst den ganzen direkten Satz und danach die beiden Festlegungs- und Vermutungspräfixe der Formen `adopted` und `reported` mit einer vollständig umschlossenen Kernaussage. Für `adopted_variant` und `reported_variant` hat diese Regel keine zusätzlichen Muster. Sie schließt nur ausdrücklich erkannte Vermutungen aus dem Entscheidungsvergleich aus. Eine unbekannte Passage verhindert die Übernahme. Bei allen Regeln müssen die verbliebenen Passagen den behaupteten Titel bestätigen. Die feste Zuordnungsregel verwendet ausschließlich Passagentext und Titel. Die Passageannotation dient der Auswertung und der strukturierten Referenz.

**Erfolgskriterien.** Die Tabelle gibt belegte und unbelegte Endauswahlen je 32 Eingaben an. Zusätzlich werden richtige und falsche Übernahmen von Bezügen, ausgelassene belegbare Anfragen sowie die erkannten, ignorierten und offenen Passagen je Annotation gezählt. Nach Umkehrung der Quelltreffer und bei zweiter Passage der Zitatreihenfolge müssen diese Werte gleich bleiben. Die Kennzahlen gelten je Bedingung und Textfamilie. Die Regelarme stellen je 288 korrekt adressierte Klarstellungsanfragen und prüfen je 416 Passagen.

| Bedingung | Strukturierte Referenz | Mit Titelprüfung | Bisherige Regel | Kernaussage | Zuordnungsregel |
| --- | ---: | ---: | ---: | ---: | ---: |
| Direkte Aussage | 128 / 0 | 64 / 0 | 64 / 0 | 64 / 0 | 64 / 0 |
| Festlegung mit bekanntem Rahmen | 128 / 0 | 64 / 0 | 0 / 0 | 64 / 0 | 64 / 0 |
| Vermutung mit bekanntem Rahmen | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 64 | 0 / 0 |
| Festlegung mit anderer Formulierung | 128 / 0 | 64 / 0 | 0 / 0 | 64 / 0 | 0 / 0 |
| Vermutung mit anderer Formulierung | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 64 | 0 / 0 |
| Direkt mit berichteter Gegenposition | 128 / 0 | 64 / 0 | 0 / 0 | 0 / 0 | 64 / 0 |
| Direkt mit verbindlicher Gegenposition | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Direkt mit anders formulierter berichteter Gegenposition | 128 / 0 | 64 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Direkt mit anders formulierter verbindlicher Gegenposition | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

Von 416 Passagen legen 288 einen Bezug fest und 128 berichten eine Vermutung. Die bisherige Regel soll 160 Festlegungen und die Suche nach der Kernaussage alle 288 Festlegungen und fälschlich alle 128 Vermutungen als Beleg klassifizieren. Die Zuordnungsregel soll 224 Festlegungen richtig als Beleg klassifizieren, 64 Vermutungen richtig ignorieren und bei je 64 Festlegungen und Vermutungen die Zuordnung offenlassen. Bei jeder Belegklassifikation muss auch der Titel stimmen. Je Fallfamilie sollen sich die 16 Formpaare aus gemischter Festlegung und gemischtem Bericht bei unbekannten Rahmen in ihren Zuordnungsentscheidungen decken, obwohl ihr Sollbezug verschieden ist.

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread, ohne Training. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Eine fehlerhafte Fall- oder Referenzprüfung beendet den Vergleich. Abweichungen der Regelarme werden untersucht und berichtet. Die Wiederholung mit zweitem Hash-Seed und die Regressionstests verwenden dasselbe Limit.

## Reproduktion

Korpus und Kriterien sind im Checkpoint `6e13911` festgehalten. Das [Versuchsskript](../../../rw10_sorter_statement_attribution_audit.py) erzeugt die Fallgruppen deterministisch, prüft zuerst die Sollannotation und die strukturierte Referenz und verwendet für die Regelarme dieselbe Klarstellungs-, Quellen- und Signalauswertung wie das frühere Belegstellen-Audit. Es gibt Fallzahlen und Zählwerte nach Textfamilie, Bedingung und Arm sowie die Prüfsumme des Korpus aus. Die Reihenfolgeprüfungen erhöhen die berichteten Zugriffszahlen nicht.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_statement_attribution_audit.py
```

Der erste Lauf lieferte 128 unbelegte Auswahlen für die Kernaussagensuche. Die anschließende Zellprüfung brach ab, weil sie dafür einen falschen Zählerschlüssel abfragte. Die Prüfung verwendet nun den bestehenden Schlüssel `unjustified_choice`. Korpus, Regeln und Ergebniszählung blieben gleich.

## Hauptlauf auf KEKS

Der Lauf prüfte 288 Eingaben, 144 Quellreihenfolgepaare und 4.608 Signalwelten pro Arm in 0,17 s bei 22.096 KiB Spitzen-RSS. Die SHA-256-Prüfsumme des Korpus lautet `690f5df1f04d68dc2a910708156aca6b60cad26de79b762ddbda0667ea3e60ab`. Alle 90 Zellvergleiche und die Passage- und Abrufzahlen entsprachen der Festlegung. Umgekehrte Quelltreffer und bei den 128 Eingaben mit zwei Passagen umgekehrte Zitatreihenfolgen ergaben dieselben Zählwerte.

| Arm | Richtige Bezüge / 160 | Unbelegte Bezüge | Korrekt offene Bezüge / 128 | Richtige Protokollanfragen / 80 | Anfragen ohne eindeutige Sollquelle | Belegte Auswahlen / 640 | Ausgelassene belegbare Auswahlen | Unbelegte Auswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 160 | 0 | 128 | 80 | 0 | 640 | 0 | 0 |
| Strukturierte Referenz mit Titelprüfung | 80 | 0 | 128 | 40 | 0 | 320 | 320 | 0 |
| Bisherige Regel | 16 | 0 | 128 | 8 | 0 | 64 | 576 | 0 |
| Kernaussage | 48 | 32 | 96 | 24 | 16 | 192 | 448 | 128 |
| Zuordnungsregel | 48 | 0 | 128 | 24 | 0 | 192 | 448 | 0 |

| Regel | Richtig als Beleg erkannt / 288 | Vermutung als Beleg akzeptiert / 128 | Vermutung richtig ignoriert / 128 | Festlegung offen | Vermutung offen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Bisherige Regel | 160 | 0 | 0 | 128 | 128 |
| Kernaussage | 288 | 128 | 0 | 0 | 0 |
| Zuordnungsregel | 224 | 0 | 64 | 64 | 64 |

Jede Regel stellte 288 passende Klarstellungsanfragen und prüfte 416 verfügbare Passagen. Die Kernaussagensuche lief bei Vermutungen in 16 Eingaben zu einer Protokollanfrage ohne eindeutige Sollquelle. Diese Eingaben verursachten alle 128 unbelegten Auswahlen. Bei gemischter Festlegung und Vermutung blockierte dieselbe Suche eine belegbare Auswahl, weil sie die zitierte Kernaussage zum anderen Titel als Widerspruch behandelte. Für diese Bedingung gewann die Zuordnungsregel mit bekannten Rahmen 64 belegte Auswahlen. Dafür blieben gegenüber der Kernaussagensuche 64 bei anders formulierten eigenen Festlegungen aus. Der gleiche Gesamtwert von 192 belegten Auswahlen beruht daher auf verschiedenen gelösten Fällen.

Bei allen 32 Vergleichspaaren mit anders formulierter zweiter Passage ließ die Zuordnungsregel deren Funktion offen. Mit bloß berichteter Gegenposition gingen dadurch 64 Auswahlen verloren, die mit demselben behaupteten Titel bei bekannter Zuordnung möglich waren. Bei einer tatsächlich widersprechenden Festlegung hielt dieselbe Enthaltung den Bezug zu Recht offen. Gegenüber der titelgeprüften Referenz fehlen der Zuordnungsregel insgesamt 128 belegte Auswahlen. Sie verteilen sich gleichmäßig auf alleinstehende anders formulierte Festlegungen und anders formulierte berichtete Gegenpositionen neben einer direkten Festlegung. Weitere 320 belegbare Auswahlen liegen außerhalb der Übernahmebedingung, weil die Antwort den anderen Titel behauptet. Diese Differenz ergibt sich bereits zwischen den beiden strukturierten Referenzen.

Die Fallzahlen messen synthetische, gezielt balancierte Kontraste. Die bekannte Zuordnungsregel ist aus vier vorab festgelegten Formulierungen abgeleitet. Ihre Treffer auf diesen Formulierungen messen die Umsetzbarkeit der Zuordnung und ihre nachgelagerte Wirkung. Die alternativen Formen belegen eine Abdeckungsgrenze dieser konkreten Regel. Neue deutsche Dokumentfamilien und die Eignung eines kleinen Modells bleiben zu prüfen.

## Wiederholung und Regressionstests

Der Wiederholungslauf mit `PYTHONHASHSEED=1` ergab dieselbe Ausgabe einschließlich Prüfsumme und 90 Zellvergleichen in 0,15 s bei 22.260 KiB Spitzen-RSS. Das frühere Belegstellen-Audit bestand in 0,11 s bei 21.504 KiB. Alle 23 Sortierbahn-Tests und 14 Wordform-Vorschautests bestanden in 0,09 s bei 16.256 KiB bzw. 0,05 s bei 15.744 KiB Spitzen-RSS. Diese drei Prüfungen verwendeten die Umgebungsvariablen des Hauptlaufs.

```bash
timeout -k 2s 30s .venv/bin/python -B rw10_sorter_clarification_evidence_audit.py
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Prüfe, ob ein lokaler Bezug zwischen Zitat und Rahmensatz über vollständige Präfixe hinaus trägt. Erstelle unabhängige Entwicklungs- und Transferfamilien mit denselben Signalwörtern in beiden Fassungen eines Paars, etwa indem ein aktiver Text eine frühere Vermutung ausdrücklich übernimmt oder sie lediglich wiedergibt. Tausche die Rollen der beiden Titel und variiere, ob die entscheidende Zuordnung vor oder nach dem Zitat steht. Halte Zugriff, Autorität und Revision fest. Vergleiche die eingefrorene Präfixregel mit einer einfachen Regel für die Zuordnung zum Zitat und mit beiden strukturierten Referenzen. Berichte je Familie vollständig richtige Paare, belegte und unbelegte Auswahlen bei gleichbleibender Titelprüfung. Ein späterer Lernvergleich braucht auf diesen Paaren einen überprüfbaren Vorteil gegenüber der stärkeren Regel.
