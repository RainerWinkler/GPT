# RW‑10 · Belegstellen für Klarstellungen

## Festlegung vor dem Versuch

**Hypothese.** Bei passendem Antwortschlüssel kann die Prüfung lokaler Belegstellen unbelegte Klarstellungen zurückweisen und explizit belegte übernehmen. Wer unerkannte Passagen überspringt, kann einen gleichrangigen, umschriebenen Widerspruch übersehen. Eine Prüfung, die jede Passage verlangt, dürfte dafür auch eindeutige Umschreibungen zurückweisen.

**Daten.** Zwei neue synthetische Dokumentfamilien (Schichtmappe und Ablagehinweis) liefern jeweils einen offenen Ausnahmevermerk mit zwei möglichen Zielen. Die [lokalen Dokumentauszüge](2026-12-31-rw-10-sortierbahn-klarstellungsbelege.json) enthalten direkte Aussagen, sinngemäße Aussagen, eine Wiederholung der Mehrdeutigkeit und eine beiläufige Titelnennung. Bereich, Betriebsart, aktive Revision, Zuordnung der Passagen zur Klausel und gleiche Autorität der zitierten Einträge sind vorgegeben. Geprüft wird die jeweils vollständige mitgelieferte Zitatliste. Der Versuch variiert auf identischem Ausgangstext behauptetes Ziel (Sortierung oder Prüfung), Geltung der Konkurrenz und Suchtrefferreihenfolge. Das ergibt je Belegbedingung 16 Eingaben und 16 Signalprotokollwelten pro Eingabe. Sortierung und Prüfung sind wie bisher verschiedene Vorschriften. Trifft die Ausnahme die Sortierung, scheidet der Ausgangsvermerk aus. Trifft sie die Prüfung, gilt der Ausgangsvermerk weiter. Alle Antworten haben den richtigen Schlüssel und ein zulässiges Ziel.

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
