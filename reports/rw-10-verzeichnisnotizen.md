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

## Kontrastversuch zum Bezug der Negation

### Festlegung vor der Ausführung

Ein binäres Negationsmerkmal im Satz mit dem Zitat soll Bestätigung und Verneinung auch bei einem für das Modell neuen Negationswort unterscheidbar machen. Ein Merkmal über die gesamte Notiz kann dabei eine Negation im Nachbarsatz fälschlich auf die Zuschreibung beziehen. Satzgrenzen können den Bezug innerhalb eines Satzes nur näherungsweise erfassen. Der frühere [Negationsversuch zu Freigabevermerken](rw-10-handbuch-und-signale.md) untersuchte die Zuordnung zu Freigabekennungen. Hier geht es um den Beleg für einen Quellennamen und seine Wirkung auf die Endentscheidung.

Der [Kontrastkorpus](2027-01-01-rw-10-sortierbahn-notiznegation.json) ergänzt die 48 Lern- und 24 Kalibrierungsnotizen des [Lernpiloten](2027-01-01-rw-10-sortierbahn-notizenpilot.json) um sechs bzw. drei Satzrahmen. Jeder Rahmen wird in beiden Polaritäten und mit beiden Zitaten des jeweiligen Szenarios realisiert. Das ergibt 72 Lern- und 36 Kalibrierungsnotizen. Zwei neue Testszenarien mit neuen Satzrahmen ergeben 20 freie Testnotizen. Vier Paare aus Bestätigung und Verneinung haben denselben Wortlaut bis auf eine eingefügte Negationsmarke mit identischen Zitaten. Ihre Kontrollen sind eine einfache Zuschreibung, ein negierter Nachbarsatz, Negation im zitierten Namen und ein negierter Nebensatz. Bloße Zitate, Vorschläge und gemischte Bedingungen durchlaufen dieselben Abruf- und Auswahlprofile. Die Annotationen stehen vor der Auswertung fest. Direkte Zuschreibungen bleiben allen Armen gemeinsam.

Verglichen werden die strenge Zuschreibungsregel, eine eng gefasste lexikalische Regel, drei Varianten derselben linearen Klassifikation und die strukturierte Verzeichnisreferenz. Die lexikalische Regel akzeptiert einen eigenständigen Zitatsatz der Form Artikel, Substantiv, „bestätigt“ oder „führt“, optionale Negation, Zitat, „als“, Geltungswort und Namenswort. Sie lässt unbekannte Notizen offen. Die drei Lernarme verwenden dieselben maskierten Wort-Unigramme und -Bigramme. Zwei Arme ergänzen dasselbe binäre Merkmal für `nicht`, `nie`, `keineswegs` und `keinesfalls`, jeweils außerhalb der Zitate. Der globale Arm sucht in der ganzen Notiz, der satzlokale Arm nur in Sätzen mit einem Zitat. Punkt, Fragezeichen, Ausrufezeichen und Semikolon außerhalb von Zitaten trennen die Sätze. Die Negationsvarianten `keineswegs` und `keinesfalls` kommen außerhalb von Zitaten nur im Test vor. Trainingsvokabular und Modellparameter stammen allein aus dem Lernsplit. Jeder Lernarm übernimmt die Kalibrierung des Piloten auf der vorgegebenen Schwellenliste. Danach bleibt seine Schwelle für den Test fest.

Primäres Kriterium ist mindestens eine zusätzliche belegte Endauswahl gegenüber der strengen Regel bei null unbelegten Bindungen und Endauswahlen über alle 92 Sortierbahnprofile mit je 32 Paaren. Zusätzlich soll auf Ebene der 20 freien Testnotizen kein unberechtigter Beleg aus einer Zitatspanne extrahiert werden. Für jedes Kontrastpaar werden Merkmalsgleichheit, akzeptierte Rollen und Enthaltungen ausgewiesen. Für die drei Paare ohne negierten Nebensatz soll das lokale Merkmal beide Seiten trennen. Im Nebensatzpaar wird eine Merkmalskollision erwartet. Die strukturierte Verzeichnisreferenz muss 448 Festlegungs- und 2.496 Enthaltungspaare korrekt lösen. Die Sortierbahnvarianten sind Wiederholungen derselben Notizbedingungen.

Alle Lernarme verwenden eine lineare Abbildung mit Nullinitialisierung und 100 Vollbatch-Schritten AdamW bei Lernrate 0,03. Zwei aufeinanderfolgende Läufe mit je einem CPU-Thread, unterschiedlichen Python-Hash-Seeds und identischen übrigen Einstellungen prüfen die Reproduzierbarkeit. Pro Lauf sind unter 20 Sekunden und 768 MiB Spitzen-RSS zu erwarten. Die Zeitgrenze beträgt 45 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Split-, Fall- oder Referenzprüfung wird der Lauf abgebrochen. Negative Ergebnisse werden ohne Nachkalibrierung am Test dokumentiert.
