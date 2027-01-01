# RW‑10 · Probenwahl und Schlussfolgerung

Kann ein kleines Modell aus Handbuch, Beobachtungen und Werkzeugverfügbarkeit die informative Probe wählen und ihr Ergebnis richtig verwenden?

## Bisheriger Befund

Die strukturierte Referenz löste alle acht vollständigen Kalibrierungswelten mit adaptiver Folgeprobe. Eine feste Folgeprobe löste vier. Das Inferenzprotokoll trennt diese Lücke von Fehlern bei der Schlussfolgerung. Auf den kontrollierten Methodentexten löste der Parser alle vollständigen Aufgaben. Die Lernpiloten erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Eine Umkehr des bereitgestellten Gleichheitssignals änderte keine der 216 Klassenausgaben.

## Offene Frage und Weiterarbeit

Die Kalibrierungsfamilie bleibt für einen getrennten Transfer reserviert. Der RW‑7-Checkpoint ist lokal vorhanden und sein Gewichtecontainer auf der CPU lesbar. Ein eingefrorener Modellvergleich braucht noch einen geprüften Modellaufbau, passende Eingabelängen und ein Ausgabeformat.

## Versuche

Die verlinkten Detailberichte enthalten die Vorabfestlegung, Auswertung und
Reproduktionsbedingungen. Die Spalte „Erste Fassung“ verweist auf den
jeweiligen Git-Stand bei Anlage des Einzelberichts.

| Versuch | Befund und Grenze | Erste Fassung |
| --- | --- | --- |
| [Methodenlernen](archive/rw-10/2026-12-30-rw-10-methodenlernen.md) | Bestandsaufnahme zu lokalen Trainings- und Laufzeitkosten sowie zu beobachtungsabhängiger Werkzeugnutzung. | e4e8463 |
| [Strukturierte Referenz](archive/rw-10/2026-12-31-rw-10-sortierbahn.md) | Acht Verläufe prüfen zwei informative Proben und Enthaltung bei fehlenden Belegen. | 45a215e |
| [Verzweigte Probenwahl](archive/rw-10/2026-12-31-rw-10-sortierbahn-folge.md) | Die Handtabelle begrenzt eine feste Folge aus zwei Aktionen auf höchstens vier von acht vollständigen Welten. | 258c529 |
| [Kalibrierung](archive/rw-10/2026-12-31-rw-10-sortierbahn-kalibrierung.md) | Die adaptive Referenz löst 8/8 vollständige Welten und enthält sich bei allen vier Ausfällen. | c18e19a |
| [Inferenzprotokoll](archive/rw-10/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md) | Die feste Folgeprobe löst 4/8 Fälle, mit vorgelegter relevanter Beobachtung 8/8. | 04df6c1 |
| [Werkzeugausfall](archive/rw-10/2026-12-31-rw-10-sortierbahn-n-ausfall.md) | Ein vorab bekannter Ausfall von N lässt vier Auflösungen zu. Nach einem verlorenen Aufruf reicht das Budget für keine. | 2d5e24c |
| [Getrennte Methodenfälle](archive/rw-10/2026-12-31-rw-10-sortierbahn-methodenfaelle.md) | Die adaptive Wahl gewinnt gegenüber der besten festen Wahl je Regel 16 Train- und 8 Dev-Lösungen. | f80619d |
| [Kontrollierte Texte](archive/rw-10/2026-12-31-rw-10-sortierbahn-methodentexte.md) | Beide Grammatiken tragen die nötige Information. Auslassungen machen Eingaben mit verschiedenen Sollproben identisch. | 48cee04 |
| [Datenprüfung](archive/rw-10/2026-12-31-rw-10-sortierbahn-lernpilot.md) | Die Lexemfassung passt in 128 Positionen. Dev enthält neue Kombinationen innerhalb derselben Grammatik. | 91164c8 |
| [CPU-Lernpilot](archive/rw-10/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) | Bei 4/6 richtigen Probenwahlen und 16/24 belegten Lösungen je Dev-Fassung bleibt gezielte Probenwahl unbelegt. | 8c77ff2 |
| [Gleichheitssignal](archive/rw-10/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) | Die Signalumkehr ändert 0/216 Klassenausgaben. Der Parser nutzt den Vergleich in den kontrollierten Fällen. | 27fffeb |
