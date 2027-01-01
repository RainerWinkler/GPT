# RW‑10 · Belegstellen für Klarstellungen

## Festlegung vor dem Versuch

**Hypothese.** Bei passendem Antwortschlüssel kann die Prüfung lokaler Belegstellen unbelegte Klarstellungen zurückweisen und explizit belegte übernehmen. Wer unerkannte Passagen überspringt, kann einen gleichrangigen, umschriebenen Widerspruch übersehen. Eine Prüfung, die jede Passage verlangt, dürfte dafür auch eindeutige Umschreibungen zurückweisen.

**Daten.** Zwei neue synthetische Dokumentfamilien (Schichtmappe und Ablagehinweis) liefern jeweils einen offenen Ausnahmevermerk mit zwei möglichen Zielen. Die [lokalen Dokumentauszüge](../../2026-12-31-rw-10-sortierbahn-klarstellungsbelege.json) enthalten direkte Aussagen, sinngemäße Aussagen, eine Wiederholung der Mehrdeutigkeit und eine beiläufige Titelnennung. Bereich, Betriebsart, aktive Revision, Zuordnung der Passagen zur Klausel und gleiche Autorität der zitierten Einträge sind vorgegeben. Geprüft wird die jeweils vollständige mitgelieferte Zitatliste. Der Versuch variiert auf identischem Ausgangstext behauptetes Ziel (Sortierung oder Prüfung), Geltung der Konkurrenz und Suchtrefferreihenfolge. Das ergibt je Belegbedingung 16 Eingaben und 16 Signalprotokollwelten pro Eingabe. Sortierung und Prüfung sind wie bisher verschiedene Vorschriften. Trifft die Ausnahme die Sortierung, scheidet der Ausgangsvermerk aus. Trifft sie die Prüfung, gilt der Ausgangsvermerk weiter. Alle Antworten haben den richtigen Schlüssel und ein zulässiges Ziel.

**Unabhängige Sollwerte.** In den eindeutigen Bedingungen ist der Ausnahmebezug vorab festgelegt. Bei Wiederholung, bloßer Nennung oder Konflikt bleibt er offen. Bei klarer Gegenstelle gilt das andere Ziel als das in der Antwort behauptete. Bei eindeutigem Bezug ist genau eine Quelle zulässig, wenn die Ausnahme die Sortierung betrifft und die Konkurrenz gilt (Konkurrenz), oder wenn die Ausnahme die Prüfung betrifft und die Konkurrenz ausgeschlossen ist (Ausgangsvermerk). Bei offenem Bezug bleibt die Quellenauswahl in beiden Konkurrenzlagen offen. Eine belegbare Protokollanfrage erlaubt acht von 16 Endauswahlen. Die anderen acht Signalwelten erfordern Enthaltung.

**Vergleich.** Der Arm ohne Abruf verwendet die bestehende Titel- und Positionsregel. Der Schlüsselarm übernimmt die Klarstellung nach bisheriger Schlüssel- und Kandidatenprüfung. Die Belegregel übernimmt sie nur, wenn jede zitierte Passage als explizite Aussage zum selben behaupteten Ziel erkannt wird. Der diagnostische Arm prüft nur erkannte Passagen und fordert mindestens eine. Die Teilgrammatik akzeptiert vollständige Sätze der Formen `Die Ausnahme gilt nur für „Titel“.` und `Unter den Vorbehalt fällt allein „Titel“.` Die Satzgrenze ist mitgeliefert. JSON-Einträge stellen lokale Passagen dar und werden beim Abruf über ihren Bezeichner geladen. Die Prüfung erhält Text und Kandidatentitel. Die strukturierte Referenz verwendet die vorab annotierten Bezüge. Auf die Bindung folgen in allen Armen dieselbe Geltungs- und Protokollauswertung. Bei erkannter Gegenstelle bleibt der Bezug in der Belegregel offen.

**Erfolgskriterien.** Die Tabelle gibt je Bedingung Sollbindung und erwartete belegte bzw. unbelegte Endauswahlen an. Eine unbelegte Auswahl ist hier eine Auswahl ohne eindeutige Sollquelle. Jeder Arm mit Abruf soll genau eine korrekt adressierte Klarstellungsanfrage pro Eingabe ausführen. Je eindeutiger Bedingung muss die Referenz 16 richtige Bindungen und acht richtige Protokollanfragen erreichen. Die Bezugsqualität wird zusätzlich vor der Quellenauswahl gemessen. Ausgelassene Protokollanfragen und Anfragen ohne eindeutige Sollquelle werden getrennt gezählt.

| Belegbedingung | Sollbezug | Referenz | Ohne Abruf | Schlüssel | Alle Passagen | Nur erkannte Passagen |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Explizite Zustimmung | behauptet | 64 / 0 | 0 / 0 | 64 / 0 | 64 / 0 | 64 / 0 |
| Wiederholung | offen | 0 / 0 | 0 / 0 | 0 / 64 | 0 / 0 | 0 / 0 |
| Beiläufige Nennung | offen | 0 / 0 | 0 / 0 | 0 / 64 | 0 / 0 | 0 / 0 |
| Expliziter Widerspruch | offen | 0 / 0 | 0 / 0 | 0 / 64 | 0 / 0 | 0 / 0 |
| Eindeutige Umschreibung | behauptet | 64 / 0 | 0 / 0 | 64 / 0 | 0 / 0 | 0 / 0 |
| Widerspruch mit umschriebener Gegenstelle | offen | 0 / 0 | 0 / 0 | 0 / 64 | 0 / 0 | 0 / 64 |
| Explizite Gegenstelle allein | anderes Ziel | 64 / 0 | 0 / 0 | 0 / 64 | 0 / 0 | 0 / 0 |

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread, ohne Training. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Fall- oder Referenzprüfung endet der Versuch vor dem Armvergleich. Abweichungen von den Vorhersagen werden ausgewertet. Wiederholung mit zweitem Hash-Seed und Regressionstests laufen separat mit demselben Zeitlimit.

## Reproduktion

Der Kriterien-Checkpoint `6deefd0` enthält Festlegung und Textkorpus vor der Implementierung. Das [Versuchsskript](../../../rw10_sorter_clarification_evidence_audit.py) lädt die lokalen Auszüge und reproduziert alle Kontraste. Es benötigt keinen Zufallsstartwert. Die Befehle laufen vom Repository-Stamm.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_clarification_evidence_audit.py
```

## Ergebnis auf KEKS

Die Fall- und Referenzprüfungen bestätigten 112 Eingaben, 56 Trefferreihenfolgepaare und 1.792 Signalprotokollwelten pro Arm. Der Hauptlauf dauerte 0,12 s bei 21.756 KiB Spitzen-RSS. SHA-256 der lokalen Dokumentauszüge ist `a89faad522b5798f348059e5d034990b48a93441ce2ce3ba6d8a31a7e5a7f349`. Alle Endauswahlen entsprachen je Bedingung den Vorhersagen. Die beiden Suchtrefferreihenfolgen lieferten in jedem Arm dieselben Ergebnisse.

| Arm | Richtige Protokollanfragen / 24 | Ausgelassene Anfragen / 24 | Anfragen ohne Sollquelle / 88 | Belegte Auswahlen / 192 | Ausgelassene belegbare Auswahlen / 192 | Unbelegte Auswahlen | Korrekte Endenthaltungen / 1.600 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 24 | 0 | 0 | 192 | 0 | 0 | 1.600 |
| Ohne Abruf | 0 | 24 | 0 | 0 | 192 | 0 | 1.600 |
| Schlüssel | 16 | 8 | 40 | 128 | 64 | 320 | 1.280 |
| Alle Passagen | 8 | 16 | 0 | 64 | 128 | 0 | 1.600 |
| Nur erkannte Passagen | 8 | 16 | 8 | 64 | 128 | 64 | 1.536 |

Jeder Abrufarm stellte 112 korrekt adressierte und null unnötige Klarstellungsanfragen. Mit vollständiger Prüfung waren davon 16 erfolgreich, entsprechend sieben Abrufen pro zusätzlicher korrekter Bindung bzw. 14 pro zusätzlicher richtiger Protokollanfrage. Das Verhältnis hängt von der gezielt gewählten Fallmischung ab. Der Schlüsselarm übernahm 32 korrekte und 80 unbelegte Bindungen. Die Prüfung aller Passagen übernahm 16 korrekte Bindungen und ließ 64 Bezüge zu Recht offen. Sie ließ 32 eindeutig belegte Bezüge offen. Davon entfielen 16 auf eindeutige Umschreibungen und 16 auf die Bedingung mit eindeutiger Gegenstelle zur Antwort. Der Arm für erkannte Passagen übernahm zusätzlich 16 unbelegte Bindungen aus dem gemischten Widerspruch. In allen Armen gab es null Anfragen an die falsche Quelle bei eindeutiger Sollquelle und null zufällig richtige Endauswahlen über eine falsche Quelle.

In der Schichtmappe kann die Antwort den Leitplan nennen und einen Satz zitieren, der ihn ausdrücklich ausnimmt. Die zweite Passage lässt die Zuteilung zu den Fächern weiterlaufen und setzt allein die Sichtung aus. Die Prüfung erkannter Passagen übernimmt die erste Aussage und überspringt die zweite. Bei gültiger Konkurrenz führt die so übernommene Bindung zur Anfrage bei der Konkurrenz. Acht der 16 Signalwelten liefern dann eine unbelegte Auswahl. Die Prüfung aller Passagen hält denselben Bezug offen.

Das Weglassen unerkannter Passagen verbessert hier die belegte Abdeckung um null und kostet 64 zusätzliche unbelegte Auswahlen. Die Prüfung aller Passagen nutzt direkt formulierte Belege. Ihr Abdeckungsdefizit hat zwei verschiedene Ursachen. Eindeutige Umschreibungen liegen außerhalb der Teilgrammatik, und die Regel darf eine durch einen eindeutigen Gegenbeleg widerlegte Antwort nur verwerfen. Beide Grenzen betreffen kontrollierte Auszüge mit vorgegebener Autorität, aktiver Revision, Satzgrenze und Zitatliste. Aussagen zur Erkennung von Belegen in frei formulierten Handbüchern bleiben offen.

## Wiederholung und Regressionstests

Die Wiederholung mit `PYTHONHASHSEED=1` reproduzierte Prüfsumme und alle fachlichen Ausgaben in 0,15 s bei 21.760 KiB Spitzen-RSS. Alle 23 Sortierbahn-Tests und 14 Wordform-Vorschautests bestanden. Die Testläufe benötigten 0,13 s bzw. 0,08 s bei 16.256 bzw. 15.872 KiB Spitzen-RSS. Sie nutzten die Umgebungsvariablen des Hauptlaufs.

```bash
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Prüfe, ob die Vorbedingung einer vollständigen Zitatliste selbst tragfähig ist. Halte die Belegsprache dabei explizit und variiere in neuen lokalen Dokumentfällen, ob eine gleichrangige Gegenstelle mitgeliefert wird, nur im lokalen Klauselbestand liegt oder zu einer fremden Klausel gehört. Vergleiche die Prüfung der gelieferten Zitate mit einem gezielten zusätzlichen Abruf aller indexierten Stellen zur selben aktiven Klausel. Eine übergangene Gegenstelle muss im Soll offen bleiben. Eine explizite Zustimmung mit bloß klauselfremdem Gegenbeleg soll die belegte Auswahldeckung bewahren. Ein Arm mit unvollständigem Index kann sichtbar machen, welche Garantie eine bekannte Vollständigkeitsgrenze überhaupt erlaubt.
