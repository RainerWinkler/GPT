State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um den Geltungsstatus von Zitatübernahmen in konstruierten lokalen Archivdokumenten.

## Letztes Ergebnis

Der Dreiklassenarm mit eigener Klasse für ausstehende Freigaben erreichte das vorab festgelegte Kriterium. Er löste 3/4 Freigabepaare vollständig, der binäre Arm mit denselben Trainingsbeispielen und die feste Freigabesicherung je 1/4, eingefrorene Wortpaare 0/4. Beide neu trainierten Arme hatten bei Aufschub null unbelegte Auswahlen und null unnötige Aliasabrufe. Der Dreiklassenarm erkannte zwei zusätzliche geltende Übernahmen. Im Fibeldepot blieb eine weitere gültige Übernahme unter dem Schwellenwert. Die zwei CPU-Läufe waren bytegleich, alle 37 Regressionstests bestanden und der Vorgänger reproduzierte seine Prüfsumme. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-freigabevergleichs)

## Offene Frage und nächster Schritt

Kann derselbe Dreiklassenarm eine noch fehlende Freigabe der richtigen Handlung zuordnen? Bei festen Teilsatzgrenzen neue Kontrastpaare mit identischem Wortbestand erstellen. Dieselbe Freigabewendung soll einmal die Zitatübernahme und einmal eine andere Handlung betreffen. Den eingefrorenen Dreiklassenarm, die bisherige Sicherung, eine enge an die Handlung gebundene Regel und die strukturierte Referenz mit beiden Aliaszielen vergleichen. Eine menschliche Entscheidung ist aktuell nicht erforderlich. [Grenzen und Folgefrage](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-freigabevergleichs)

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
