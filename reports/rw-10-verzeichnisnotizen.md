# RW‑10 · Quellenbindung aus Verzeichnisnotizen

Kann das System anhand eines lokalen Quellenverzeichnisses erkennen, ob eine Verzeichnisnotiz einen Namen bestätigt, eine Bedingung formuliert, nur zitiert oder den Namen verneint?

## Bisheriger Befund

Eine eindeutig strukturierte Zerlegung löste alle 192 Festlegungs- und 1.216 Enthaltungspaare im geprüften Verzeichnis. Bei freien Notizen gewann die strenge Enthaltung gegenüber der Längenregel 512 belegte Endauswahlen ohne unbelegte. Der anschließende Klassifikator mit 672 Parametern gewann gegenüber der strengen Regel 1.024 belegte Endauswahlen und erzeugte zugleich 192 unbelegte Bindungen und 768 unbelegte Endauswahlen. Bei beiden Negationspaaren bildete er Bestätigung und Verneinung auf denselben Merkmalsvektor ab. Der Modellpilot verfehlte damit das vorab gesetzte Kriterium.

## Offene Frage und Weiterarbeit

Kontrastpaare mit identischen Zitaten sollen prüfen, ob ein Negationsmerkmal innerhalb der Zuschreibung Bestätigung und Verneinung trennt. Eine lexikalische Regel dient als Kontrolle. Negation außerhalb der Zuschreibung, bloße Zitate, Vorschläge und gemischte Bedingungen sind Gegenfälle. Trainingsdaten und Schwellen werden vor dem Test auf neuen Satzrahmen und Szenarien eingefroren. Der Vergleich misst zusätzliche belegte Auswahlen gegenüber der strengen Regel bei null unbelegten Bindungen und Auswahlen.

## Versuche

Die verlinkten Detailberichte enthalten die Vorabfestlegung, Auswertung und
Reproduktionsbedingungen. Die Spalte „Erste Fassung“ verweist auf den
jeweiligen Git-Stand bei Anlage des Einzelberichts.

| Versuch | Befund und Grenze | Erste Fassung |
| --- | --- | --- |
| [Neutrale Einschübe](archive/rw-10/2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.md) · [Daten](2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.json) | Die enge Regel löst 6/8 Minimalpaare. Pauschales Überspringen liest sechs Bedingungen fälschlich als Festlegungen. | 64a12ed |
| [Gleich lange Quellenangaben](archive/rw-10/2027-01-01-rw-10-sortierbahn-quelleneinschuebe.md) · [Daten](2027-01-01-rw-10-sortierbahn-quelleneinschuebe.json) | Die Merkmalsregel erkennt 4/4 bekannte und 0/4 anders formulierte Bedingungen. | 9c1853a |
| [Grenze der Quellenphrase](archive/rw-10/2027-01-01-rw-10-sortierbahn-quellenphrase.md) · [Daten](2027-01-01-rw-10-sortierbahn-quellenphrase.json) | Handannotierte Grenzen gewinnen 512 belegte Endauswahlen. Neutrale Zusätze vor der Phrase kosten 256 belegbare Entscheidungen. | 016080c |
| [Strukturiertes Verzeichnis](archive/rw-10/2027-01-01-rw-10-sortierbahn-quellenverzeichnis.md) · [Daten](2027-01-01-rw-10-sortierbahn-quellenverzeichnis.json) | Eindeutige Zerlegung löst alle geprüften Paare. Ein bloßer Namenstreffer akzeptiert vier widersprüchliche Verzeichnisse. | 3e74ade |
| [Freie Notizen](archive/rw-10/2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.md) · [Daten](2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.json) | Strenge Enthaltung fängt gemischte Widersprüche ab und lässt 1.024 belegbare Endauswahlen gegenüber der Referenz offen. | c288bbf |
| [Lernpilot](archive/rw-10/2027-01-01-rw-10-sortierbahn-notizenpilot.md) · [Daten](2027-01-01-rw-10-sortierbahn-notizenpilot.json) | Der Gewinn bei belegten Auswahlen geht mit 768 unbelegten einher. Zitatanzahl alleine verbessert die strenge Regel nicht. | d6ad659 |
