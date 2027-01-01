State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um die Auswahl und Geltung konkurrierender Verweise in konstruierten lokalen Archivdokumenten.

## Letztes Ergebnis

Bei festem Geltungsfeld lösten Wortregel, zusätzliche Wortpaare, Zeilenbezug und annotiertes Thema 80, 112, 160 und 192 von 224 Zuständen vollständig. Die Regel mit Zeilenbezug löste alle 48 einfachen Ablenkungsfälle. Ein Zeilenhinweis in einem separaten Satz verursachte jedoch 16 Fehlabrufe und zwölf unbelegte Auswahlen. Damit scheiterte das fehlerfreie Gesamtkriterium. Die Themenannotation löste die neuen Umschreibungen und den Gegenfall mit separatem Zeilenhinweis. 32 Zustände mit identischen sichtbaren Verweisen blieben auch dort offen. Zwei CPU-Läufe waren bytegleich, der Vorgänger reproduzierte seine Prüfsumme und 37 Tests bestanden. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-relevanzvergleichs)

## Offene Frage und nächster Schritt

Auf neuen Kontrastpaaren prüfen, ob eine satzlokale Regel das Thema zuverlässiger an die aktuelle Zeile bindet. Ablenkungen innerhalb desselben Satzes und gültige satzübergreifende Rückbezüge prüfen. Geltungsfeld, Themenannotation und Abrufbudget beibehalten. Eine menschliche Entscheidung ist aktuell nicht erforderlich.

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
