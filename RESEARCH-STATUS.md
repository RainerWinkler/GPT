State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Aktuell geht es um den Geltungsstatus von Zitatübernahmen in konstruierten lokalen Archivdokumenten.

## Letztes Ergebnis

Bei unzureichender Vollfassung gewann die neue Dauerregel gegenüber Enthaltung zwölf belegte Auswahlen aus transitiven Kurznotizen und löste alle 48 Fälle mit explizitem Dauermerkmal. Bei Dauerfragmenten ohne Merkmal erzeugte sie zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe. Das primäre Kriterium scheiterte. Vollständig gelöst waren 208/224 Zustände gegenüber je 192/224 für lokalen Rückfall und Enthaltung. Alle drei nutzten je 192 Vollfassungsabrufe. Zwei CPU-Läufe waren bytegleich, der Vorgängervergleich reproduzierte seine Prüfsumme und 37 Tests bestanden. [Befund und Reproduktion](reports/rw-10-verzeichnisnotizen.md#ergebnis-des-dauervergleichs)

## Offene Frage und nächster Schritt

Der Vergleich eines gezielten zweiten Abrufs gegen Enthaltung ist für 208 Zustände festgelegt. In den neun Kernprofilen bleiben Kurznotiz und Vollfassung identisch. Der Zweitbeleg variiert nach Revision, Eindeutigkeit, Schlüssel und Zitatbindung. Nächster Schritt ist die Implementierung und Ausführung der zwei seriellen CPU-Läufe mit Reihenfolgeprüfung und Vorgängerkontrolle. Eine menschliche Entscheidung ist aktuell nicht erforderlich. [Vorabfestlegung und Reproduktion](reports/rw-10-verzeichnisnotizen.md#festlegung-vor-dem-belegabruf)

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
