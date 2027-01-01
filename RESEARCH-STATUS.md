State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht, wann adaptive Beobachtung und lokaler Belegabruf kleinen Modellen und Regeln bei Entscheidungen helfen. Ein 65‑Parameter-Selektor lernte an binären Sortierbahnproben und traf für strukturierte Dokumentaufgaben bei allen drei Startwerten dieselbe Werkzeugwahl wie die Referenz. Beide lieferten 22 belegte Entscheidungen und 14 richtige Enthaltungen in 36 Prüfpfaden, bei jeweils 24 Abrufen. Die einfache Regel kam auf zwölf belegte Entscheidungen bei 32 Abrufen. Beide CPU-Läufe waren bytegleich und 37 Tests bestanden. Die vollständigen Antwortmuster und die gemeinsame Entscheidungsregel waren vorgegeben. [Ergebnis, Daten und Reproduktion](reports/rw-10-probenwahl.md#ergebnis-des-abruftransfers)

## Offene Frage und nächster Schritt

Der Vergleich zur Abrufreihenfolge ist vorab festgelegt und steht zur Ausführung bereit. Zehn Handfälle prüfen, wann bei höchstens zwei Zugriffen die unabhängige Auflistung oder der direkte Textabruf zuerst erfolgen sollte. Neben zwei festen Erstwahlen, adaptiver Regel und Handreferenz wird als Negativkontrolle eine bloße Vollständigkeitsbehauptung akzeptiert. Als Nächstes die zwei seriellen CPU-Läufe und die lokalen Regressionstests ausführen und die Zahl belegter Entscheidungen, Enthaltungen, Fehlfreigaben und Zugriffe im Quellenabruf-Bericht sichern. [Handtabelle, Auswerter und Reproduktionsbefehl](reports/rw-10-quellenabruf.md#festlegung-vor-dem-reihenfolgevergleich)

Eine menschliche Entscheidung ist aktuell nicht erforderlich.

## Fortgeschriebene Forschungsberichte

- [Probenwahl und Schlussfolgerung](reports/rw-10-probenwahl.md)
- [Handbuchregeln, Freigaben und Signalbindung](reports/rw-10-handbuch-und-signale.md)
- [Quellenabruf, Geltung und Vollständigkeit](reports/rw-10-quellenabruf.md)
- [Zitatgeltung und relative Chronologie](reports/rw-10-zitatgeltung-und-chronologie.md)
- [Quellenbindung aus Verzeichnisnotizen](reports/rw-10-verzeichnisnotizen.md)
