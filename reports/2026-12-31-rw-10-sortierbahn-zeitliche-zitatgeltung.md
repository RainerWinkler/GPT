# RW‑10 · Zeitliche Geltung von Zitaten

## Festlegung vor dem Versuch

**Hypothese.** Eine konservative Regel für den gesamten Zitatrahmen kann frühere Fragen und aufgehobene Festlegungen von aktuell bindenden Entscheidungen trennen. Sie gewinnt auf neuen Dokumentfamilien vollständige Paare gegenüber der eingefrorenen Satzregel. Sie übernimmt bei weiterhin offenen Fragen und aufgehobenen Festlegungen keinen Titel als Beleg.

**Entwicklung und Transfer.** Das Freigabeblatt aus dem [Zitatrahmenversuch](2026-12-31-rw-10-sortierbahn-zitatrahmen.md) ist der einzige Entwicklungsfall. Die Regel wird vor dem neuen Transferkorpus festgelegt. Drei neue Familien enthalten jeweils vier unabhängig annotierte Rahmensätze oder Satzfolgen. Die Funktionen sind aktuelle Festlegung, Wiedergabe einer früheren Frage, weiterhin offene Frage und aufgehobene Festlegung. Pro Familie gibt es fünf Paarprofile. Die aktuelle Festlegung steht jeweils einer der drei anderen Funktionen gegenüber. In zwei Kontrollprofilen stehen eine weiterhin offene Frage oder eine aufgehobene Festlegung jeweils der wiedergegebenen früheren Frage gegenüber. Bei diesen Kontrollen bleibt der Bezug in beiden Fassungen offen. Ein Paar vertauscht die beiden Rahmen zwischen ansonsten gleichen Titeln. Quellschlüssel, Revision und ausfertigende Stelle bleiben gleich. Geplant sind 32 Paare pro Profil durch dieselben fünf binären Achsen wie im Zitatrahmenversuch. Die 16 Signalwelten pro Eingabe bleiben erhalten.

**Vergleich.** Die strukturierte Referenz mit Titelprüfung übernimmt einen annotierten aktiven Titel nur bei Übereinstimmung mit dem Antwortvorschlag. Die eingefrorene Satzregel übernimmt wie bisher nur bei genau einem übernehmenden und einem berichtenden Rahmen. Die neue Regel untersucht pro Zitatblock jeden Satz außerhalb des Zitats. Sie erkennt explizite historische Fragen, offene Fragen und Widerrufe vor den allgemeinen Übernahmesignalen. Sie übernimmt genau eine aktuelle Festlegung, wenn alle Sätze beider Rahmen erkannt werden und keine offene Teilinterpretation verbleibt. Der Titel muss zum Antwortvorschlag passen. Alle drei Arme verwenden denselben Abruf und dieselbe Bewertung. Nur die strukturierte Referenz sieht die Sollannotation.

**Auswertung.** Ein Festlegungspaar zählt als vollständig entschieden, wenn die Regel in beiden Fassungen die titelgeprüfte Referenzentscheidung trifft. Dabei gehört eine richtige Enthaltung bei abweichendem behaupteten Titel zur Referenz. Kontrollen ohne Festlegung werden getrennt gezählt und dürfen durch Enthaltung den Gewinn bei Festlegungspaaren nicht erhöhen. Primärer Erfolg ist ein Gewinn bei den vollständig entschiedenen Transferpaaren mit Festlegung und null unbelegte Endauswahlen über alle Transferfälle. Zusätzlich zählen richtige und unbelegte Bindungen, belegte und ausgelassene belegbare Endauswahlen, richtige Enthaltungen sowie Abrufe. Ein Abstand zur Referenz wird nach Familie und Profil berichtet. Vor dem Vergleich werden die Wortgleichheit, Paarinvarianten und die strukturierten Sollwerte geprüft. Eine unerkannte Funktion soll im betroffenen Zitatblock sichtbar bleiben und zur Enthaltung führen.

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread und ohne Training, voraussichtlich unter fünf Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Eine fehlerhafte Paar- oder Referenzprüfung beendet den Vergleich. Falsche oder ausgelassene Entscheidungen der Regeln werden ausgewertet. Wiederholung mit zweitem Hash-Seed und Regressionstests unter demselben Limit.

## Entwicklung und eingefrorene Regel

Das [Versuchsskript](../rw10_sorter_quote_validity_audit.py) wertet jeden Satz außerhalb des Zitats aus. `ob` mit `offen` oder `ungeklärt` signalisiert eine Frage. Ein zusätzliches historisches Stichwort stuft diese als frühere Frage ein. Ein Satz mit der ausfertigenden Stelle und einem Widerrufswort kann eine vorherige Übernahme im selben Rahmen aufheben. Unklare Sätze oder mehrdeutige Abfolgen führen zur Enthaltung. Die neue Regel und der Auswerter werden vor dem Anlegen der Transfertexte gesichert.

Auf dem Freigabeblatt löste die neue Regel 32/32 Paare mit 128 belegten und null unbelegten Endauswahlen. Die Satzregel löste 0/32 Paare und traf keine Endauswahl. Beide riefen 64 passende Belegpassagen ab. Laufzeit 0,12 s bei 22.644 KiB Spitzen-RSS.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_quote_validity_audit.py --development-only
```
