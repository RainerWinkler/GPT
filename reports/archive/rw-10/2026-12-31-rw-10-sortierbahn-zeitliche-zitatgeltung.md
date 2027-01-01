# RW‑10 · Zeitliche Geltung von Zitaten

## Festlegung vor dem Versuch

**Hypothese.** Eine konservative Regel für den gesamten Zitatrahmen kann frühere Fragen und aufgehobene Festlegungen von aktuell bindenden Entscheidungen trennen. Sie gewinnt auf neuen Dokumentfamilien vollständige Paare gegenüber der eingefrorenen Satzregel. Sie übernimmt bei weiterhin offenen Fragen und aufgehobenen Festlegungen keinen Titel als Beleg.

**Entwicklung und Transfer.** Das Freigabeblatt aus dem [Zitatrahmenversuch](2026-12-31-rw-10-sortierbahn-zitatrahmen.md) ist der einzige Entwicklungsfall. Die Regel wird vor dem neuen Transferkorpus festgelegt. Drei neue Familien enthalten jeweils vier unabhängig annotierte Rahmensätze oder Satzfolgen. Die Funktionen sind aktuelle Festlegung, Wiedergabe einer früheren Frage, weiterhin offene Frage und aufgehobene Festlegung. Pro Familie gibt es fünf Paarprofile. Die aktuelle Festlegung steht jeweils einer der drei anderen Funktionen gegenüber. In zwei Kontrollprofilen stehen eine weiterhin offene Frage oder eine aufgehobene Festlegung jeweils der wiedergegebenen früheren Frage gegenüber. Bei diesen Kontrollen bleibt der Bezug in beiden Fassungen offen. Ein Paar vertauscht die beiden Rahmen zwischen ansonsten gleichen Titeln. Quellschlüssel, Revision und ausfertigende Stelle bleiben gleich. Geplant sind 32 Paare pro Profil durch dieselben fünf binären Achsen wie im Zitatrahmenversuch. Die 16 Signalwelten pro Eingabe bleiben erhalten.

**Vergleich.** Die strukturierte Referenz mit Titelprüfung übernimmt einen annotierten aktiven Titel nur bei Übereinstimmung mit dem Antwortvorschlag. Die eingefrorene Satzregel übernimmt wie bisher nur bei genau einem übernehmenden und einem berichtenden Rahmen. Die neue Regel untersucht pro Zitatblock jeden Satz außerhalb des Zitats. Sie erkennt explizite historische Fragen, offene Fragen und Widerrufe vor den allgemeinen Übernahmesignalen. Sie übernimmt genau eine aktuelle Festlegung, wenn alle Sätze beider Rahmen erkannt werden. Der Titel muss zum Antwortvorschlag passen. Beide Textregeln verwenden denselben Abruf. Alle drei Arme verwenden dieselbe Bewertung. Die strukturierte Referenz erhält ihre Passage bereits annotiert und berechnet aus ihr direkt den titelgeprüften Sollwert.

**Auswertung.** Ein Festlegungspaar zählt als vollständig entschieden, wenn die Regel in beiden Fassungen die titelgeprüfte Referenzentscheidung trifft. Dabei gehört eine richtige Enthaltung bei abweichendem behaupteten Titel zur Referenz. Kontrollen ohne Festlegung werden getrennt gezählt und dürfen durch Enthaltung den Gewinn bei Festlegungspaaren nicht erhöhen. Primärer Erfolg ist ein Gewinn bei den vollständig entschiedenen Transferpaaren mit Festlegung und null unbelegte Endauswahlen über alle Transferfälle. Zusätzlich zählen richtige und unbelegte Bindungen, belegte und ausgelassene belegbare Endauswahlen, richtige Enthaltungen sowie Abrufe. Ein Abstand zur Referenz wird nach Familie und Profil berichtet. Vor dem Vergleich werden die Wortgleichheit, Paarinvarianten und die strukturierten Sollwerte geprüft. Eine unerkannte Funktion soll im betroffenen Zitatblock sichtbar bleiben und zur Enthaltung führen.

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread und ohne Training, voraussichtlich unter fünf Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Eine fehlerhafte Paar- oder Referenzprüfung beendet den Vergleich. Falsche oder ausgelassene Entscheidungen der Regeln werden ausgewertet. Wiederholung mit zweitem Hash-Seed und Regressionstests unter demselben Limit.

## Entwicklung und eingefrorene Regel

Das [Versuchsskript](../../../rw10_sorter_quote_validity_audit.py) wertet jeden Satz außerhalb des Zitats aus. `ob` mit `offen` oder `ungeklärt` signalisiert eine Frage. Ein zusätzliches historisches Stichwort stuft diese als frühere Frage ein. Ein Satz mit der ausfertigenden Stelle und einem Widerrufswort kann eine vorherige Übernahme im selben Rahmen aufheben. Unklare Sätze oder mehrdeutige Abfolgen führen zur Enthaltung. Die neue Regel und der Auswerter werden vor dem Anlegen der Transfertexte gesichert.

Auf dem Freigabeblatt löste die neue Regel 32/32 Paare mit 128 belegten und null unbelegten Endauswahlen. Die Satzregel löste 0/32 Paare und traf keine Endauswahl. Beide riefen 64 passende Belegpassagen ab. Laufzeit 0,12 s bei 22.644 KiB Spitzen-RSS.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_quote_validity_audit.py --development-only
```

## Transferkorpus vor dem Hauptlauf

Regel und Auswerter liegen im Checkpoint `78f04c3`. Die [drei danach erstellten Textfamilien](../../2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.json) variieren Formulierung, Stelle, Titel und Klauselschlüssel. Bandakte und Verlademappe verwenden explizite Frage- und Widerrufsformen. Die Umlaufchronik drückt die offene Frage als ausstehende Entscheidung und die Aufhebung als „vom Tisch“ aus. Die offene Frage und der Widerruf verändern jeweils den Status desselben Zitats. Insbesondere liest sich der erste Satz im Widerrufsrahmen als ausdrückliche Übernahme. Die nachfolgende Aufhebung ändert seine Geltung.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_quote_validity_audit.py
```

## Hauptlauf auf KEKS

Der Hauptlauf prüfte 480 Transferpaare, 960 Eingaben und 15.360 Signalwelten pro Arm in 0,28 s bei 23.680 KiB Spitzen-RSS. SHA-256 des Transferkorpus ist `ae4f444fcdac58397ba0c7ea2e45132b76e7a5c46e306721569d64035687df49`. Wortgleichheit, Paarinvarianten und die strukturierten Sollwerte waren für alle Profile erfüllt. Bei festem behauptetem Titel und fester Konkurrenzgeltung waren die Zählwerte invariant gegenüber Zitatreihenfolge, Rahmenposition und Quellreihenfolge. Beide Textregeln führten je 960 passende Klarstellungsabrufe aus. Es gab keine unnötigen oder ausgelassenen Abrufe.

| Arm | Festlegungspaare / 288 | Kontrollpaare / 192 | Richtige / unbelegte Bindungen | Belegte / unbelegte Endauswahlen | Ausgelassene Auswahlen gegenüber titelgeprüfter Referenz |
| --- | ---: | ---: | ---: | ---: | ---: |
| Titelgeprüfte Referenz | 288 | 192 | 288 / 0 | 1.152 / 0 | 0 |
| Satzregel | 64 | 96 | 64 / 96 | 256 / 384 | 896 |
| Geltungsregel | 224 | 192 | 224 / 0 | 896 / 0 | 256 |

Das primäre Kriterium ist erfüllt. Die Geltungsregel gewann 160 vollständige Festlegungspaare und 640 belegte Endauswahlen. Auf den 384 Kontrollfassungen ließ die Geltungsregel den Bezug immer offen. Das entspricht 6.144 richtigen Enthaltungen auf Ebene der Signalwelten. Die Satzregel ließ den Bezug in 288 Kontrollfassungen offen und erzeugte 5.760 richtige Enthaltungen. Alle 384 unbelegten Endauswahlen entfielen auf Kontrollfälle mit offenem Sollbezug. Die Titelprüfung schließt in allen Armen zusätzlich 1.152 Auswahlen aus, bei denen der gültige Titel dem Antwortvorschlag widerspricht.

Vollständige Entscheidungen je Paarprofil. Jeder Tabelleneintrag zeigt Satzregel und Geltungsregel von je 32 Paaren. Die titelgeprüfte Referenz entscheidet in allen Zellen 32 Paare vollständig.

| Familie | Festlegung + frühere Frage | Festlegung + offene Frage | Festlegung + Widerruf | Kontrolle offene Frage | Kontrolle Widerruf |
| --- | ---: | ---: | ---: | ---: | ---: |
| Bandakte | 32 / 32 | 0 / 32 | 0 / 32 | 0 / 32 | 0 / 32 |
| Verlademappe | 0 / 32 | 0 / 32 | 0 / 32 | 32 / 32 | 32 / 32 |
| Umlaufchronik | 32 / 32 | 0 / 0 | 0 / 0 | 32 / 32 | 0 / 32 |

Die Satzregel übernahm in der Bandakte sowohl das „übernimmt“ innerhalb der weiterhin offenen Frage als auch die Übernahme vor dem Widerruf. In der Umlaufchronik übernahm sie ebenfalls die später aufgehobene Festlegung. Auf jedes dieser drei Kontrollprofile entfielen 128 unbelegte Endauswahlen. Die Geltungsregel erkannte in der Umlaufchronik die beiden indirekten Formen als unklar und ließ in beiden Profilen mit Festlegung insgesamt 256 titelgeprüft belegbare Auswahlen aus. Bei den Kontrollprofilen führte dieselbe Enthaltung zur richtigen Entscheidung. Die Geltungsregel ordnete 128/192 Kontrollpaare auch semantisch vollständig zu. Die übrigen 64 Paare entfallen auf die beiden indirekten Kontrollprofile der Umlaufchronik.

Die Transferfamilien wurden für einen kontrollierten Vergleich konstruiert. Jede Zelle variiert dasselbe Rahmenpaar in 32 Permutationen. Der Abstand zur Referenz beruht auf zwei Rahmenformen in einer Familie. Die Zahlen erlauben keine Aussage zur Häufigkeit solcher Formen in echten Dokumenten. Die gemeinsame Titelprüfung und die vorgegebene Quellenautorität begrenzen die Aussage auf Zitatgeltung.

## Wiederholung und Regressionen

Der Hauptlauf mit `PYTHONHASHSEED=1` ergab dieselbe Standardausgabe wie mit `PYTHONHASHSEED=0`. Er benötigte 0,28 s bei 23.808 KiB Spitzen-RSS.

Das vorherige Zitatrahmen-Audit bestand in 0,19 s bei 22.400 KiB Spitzen-RSS. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden in 0,07 s bei 16.256 KiB bzw. 0,04 s bei 15.744 KiB Spitzen-RSS.

```bash
timeout -k 2s 30s .venv/bin/python -B rw10_sorter_quote_scope_audit.py
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Folgerung für den nächsten Versuch

Für explizite Frage- und Widerrufsformen reicht diese Regel im Versuch aus. Prüfe für die indirekten Formen, ob ein kleiner lokaler Klassifikator mehr vollständige Paare mit Festlegung löst, ohne unbelegte Auswahlen zuzulassen. Trainiere und prüfe auf getrennten Textfamilien. Die Umlaufchronik dient dabei als Fehlerbeispiel für die Entwicklung. Vor dem Modelllauf braucht es mehrere unberührte Familien mit indirekten Fragen oder Widerrufen, explizite Kontrollen sowie ein festes Ausgabeformat für erstes Zitat, zweites Zitat und offenen Bezug. Halte Abruf und Titelprüfung konstant. Eine Wortzählregel mit dem Dokument als Einheit liefert einen Vergleich für die Bedeutung der Zuordnung zu den einzelnen Zitaten. Prüfe zuerst die lokalen Gewichte und die Eingabelängen. Falls ein geeigneter Checkpoint fehlt, kommt ein kurzer lokaler Trainingslauf für den Klassifikator infrage. [Bisheriger lokaler Checkpoint-Befund](2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints)
