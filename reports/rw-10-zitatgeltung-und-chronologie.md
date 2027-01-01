# RW‑10 · Zitatgeltung und relative Chronologie

Kann das System eine aktuelle Festlegung von einer berichteten, offenen oder widerrufenen Aussage unterscheiden und die geltende Ereignisfolge aus dem Text bestimmen?

## Bisheriger Befund

Das erste Modell für Ereignisfolgen konnte die 128 Kontrastpaare anhand seiner Wortzählvektoren nicht unterscheiden. Bei Uhrzeiten verwarf der Tokenisierer außerdem Ziffern. Mit vorgegebener Relation löste die Ordnungsregel alle 128 Festlegungs- und 64 Kontrollpaare des nächsten Versuchs. Die Positionsregel las später 24/24 Richtungen richtig. Die übrigen Fehler lagen vor allem darin, ob eine Bedingung, Frage oder Vermutung auf die Zeitangabe selbst zutraf. Satzgliedgrenzen und die gezielte Erkennung von Relativsätzen verbesserten die Abdeckung unter festem Abruf.

## Offene Frage und Weiterarbeit

Ergebnisse aus den bisher verwendeten synthetischen Textfamilien brauchen neuen Sprachtransfer. Zahlen, Ereignisreihenfolge und Geltungsbereich müssen in der Eingabedarstellung getrennt prüfbar sein. Neutrale Quelleneinschübe und ihre Auflösung werden im Bericht zur Quellenbindung weiterverfolgt. [Quellenbindung](rw-10-verzeichnisnotizen.md)

## Versuche

Die verlinkten Detailberichte enthalten die Vorabfestlegung, Auswertung und
Reproduktionsbedingungen. Die Spalte „Erste Fassung“ verweist auf den
jeweiligen Git-Stand bei Anlage des Einzelberichts.

| Versuch | Befund und Grenze | Erste Fassung |
| --- | --- | --- |
| [Festlegung oder Vermutung](archive/rw-10/2026-12-31-rw-10-sortierbahn-aussagezuordnung.md) · [Daten](2026-12-31-rw-10-sortierbahn-aussagezuordnung.json) | Die Zuordnungsregel liefert 192 belegte und null unbelegte Auswahlen. Die bloße Kernaussage liefert zusätzlich 128 unbelegte. | 6e13911 |
| [Zitatrahmen](archive/rw-10/2026-12-31-rw-10-sortierbahn-zitatrahmen.md) · [Daten](2026-12-31-rw-10-sortierbahn-zitatrahmen.json) | Mit gleichem Wortbestand löst die Satzregel 32/64 Transferpaare. Eine Frage mit mehreren Sprechakten bleibt offen. | d83f2df |
| [Zeitliche Geltung](archive/rw-10/2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.md) · [Daten](2026-12-31-rw-10-sortierbahn-zeitliche-zitatgeltung.json) | Die eingefrorene Geltungsregel löst 224/288 statt 64/288 Festlegungspaaren. Indirekte Frage und indirekter Widerruf fehlen. | 78f04c3 |
| [Training mit Statuslabels](archive/rw-10/2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.md) · [Daten](2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.json) | Reine Ziellabels lösen bereits 288/288 Festlegungspaare. Zusätzliche Statuslabels verbessern keinen der drei Starts. | f5ead25 |
| [Ereignisfolge](archive/rw-10/2027-01-01-rw-10-sortierbahn-ereignisfolge.md) · [Daten](2027-01-01-rw-10-sortierbahn-ereignisfolge.json) | Beide Modellarme lösen bei kollidierenden Wortzählvektoren 0/128 Festlegungspaare. | abedac8 |
| [Ordnungsregel](archive/rw-10/2027-01-01-rw-10-sortierbahn-relative-chronologie.md) · [Daten](2027-01-01-rw-10-sortierbahn-relative-chronologie.json) | Handannotation löst alle 128 Festlegungspaare. Der Textarm löst mit neuen Formulierungen 0/64. | fbc6438 |
| [Relationsextraktion](archive/rw-10/2027-01-01-rw-10-sortierbahn-relationsextraktion.md) · [Daten](2027-01-01-rw-10-sortierbahn-relationsextraktion.json) | Die flexibleren Extraktoren lesen eine Frage als Festlegung. Die Nachbarschaftsregel vertauscht beide Richtungen bei vorangestelltem nach. | 7e94962 |
| [Aussageform und Richtung](archive/rw-10/2027-01-01-rw-10-sortierbahn-aussage-und-richtung.md) · [Daten](2027-01-01-rw-10-sortierbahn-aussage-und-richtung.json) | Die Positionsregel trifft 24/24 Richtungen. Ein satzweiter Textfilter verliert gültige Festlegungen und Kontrollen. | 923cc17 |
| [Geltungsbereich](archive/rw-10/2027-01-01-rw-10-sortierbahn-geltungsbereich.md) · [Daten](2027-01-01-rw-10-sortierbahn-geltungsbereich.json) | Die Teilsatzregel erreicht 256/384 Festlegungs- und 448/448 Kontrollpaare bei null unbelegten Endauswahlen. | 0d6cbb4 |
| [Zeitkoordination](archive/rw-10/2027-01-01-rw-10-sortierbahn-zeitkoordination.md) · [Daten](2027-01-01-rw-10-sortierbahn-zeitkoordination.json) | Die konservative Satzbeginnregel gewinnt 1.024 belegte Endauswahlen. Teilung bei und erzeugt unbelegte Auswahlen. | be71e62 |
| [Satzgliedgrenzen](archive/rw-10/2027-01-01-rw-10-sortierbahn-satzgliedgrenze.md) · [Daten](2027-01-01-rw-10-sortierbahn-satzgliedgrenze.json) | Vorgegebene Grenzen lösen die langen Formen. Die Hilfsverbsuche verwechselt Relativsatz und Zeitangabe. | 0ed0978 |
| [Relativsatzgrenzen](archive/rw-10/2027-01-01-rw-10-sortierbahn-relativsatzgrenze.md) · [Daten](2027-01-01-rw-10-sortierbahn-relativsatzgrenze.json) | Die automatisierte Regel löst 4/6 Minimalpaare ohne unbelegte Auswahlen. Selbstständige Einschübe bleiben offen. | 58f8ae1 |
