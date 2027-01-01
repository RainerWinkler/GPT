State: ready

# Forschungsstand und Übergabe

Stand 1. Januar 2027 · [Verbindlicher Forschungsauftrag](RESEARCH.md) · [Aktueller Schwerpunkt](RESEARCH-ACTUAL-FOCUS.md)

RW‑10 untersucht an einer lokalen Sortierbahn, ob kleine Modelle fehlende Informationen gezielt beschaffen und als Belege verwenden können. Die Parser-Regel löst vollständige Aufgaben in kontrollierten Eingabeformaten. Die früheren Lernpiloten verfehlten die Kriterien für gezielte Probenwahl. Für den nächsten Vergleich liegen [Versuchsplan und Kriterien](reports/2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.md) sowie [Testdaten](reports/2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.json) vor. Der Versuch prüft die Zuschreibung aus Verzeichnisnotizen und den Umgang mit unverstandenen Notizen. Messwerte stehen aus.

## Letztes Ergebnis

Im [Quellenverzeichnisversuch](reports/2027-01-01-rw-10-sortierbahn-quellenverzeichnis.md) lieferte eine eindeutige Zerlegung des Einschubs 768 belegte Endauswahlen, 512 mehr als die enge Längenregel. Sie löste 192/192 Festlegungs- und 1.216/1.216 Enthaltungspaare ohne unbelegte Bindungen oder Endauswahlen. Der reine Namenstreffer erzielte dieselben 768 belegten Auswahlen und ließ bei Widerspruch zusätzlich 128 unbelegte Bindungen und 512 unbelegte Endauswahlen zu. Zwei synthetische Szenarien, vier wortgleiche Gegenpaare, je 20 simulierte Verzeichnisabrufe pro Verzeichnisarm, fester Dokumentabruf und vorgegebene Zeitrichtung. Zwei Hash-Seeds ergaben bytegleiche Ausgaben, der Hauptlauf dauerte 2,50 s bei 236.556 KiB Spitzen-RSS. Das Vorgängeraudit und alle 37 Regressionstests bestanden.

## Nächster konkreter Schritt

Implementiere den festgelegten Notizenvergleich auf Basis des bestehenden Quellenverzeichnis- und Sortierbahn-Scorers. Prüfe Referenz und identische Sortierbahn-Eingaben über elf Notizstände, dann die Zuschreibungen je Notiz und die Endauswahlen mit zwei Hash-Seeds. Halte insbesondere den Unterschied zwischen einem paraphrasierten Widerspruch und einem zusätzlichen Zitat fest. Eine menschliche Entscheidung ist dafür nicht erforderlich.

## Vergleichsgrundlage und offene Fragen

- Die handannotierte [Quellengrenze](reports/2027-01-01-rw-10-sortierbahn-quellenphrase.md) gewann 512 belegte Endauswahlen gegenüber der engen Längenregel bei null unbelegten Bindungen und Auswahlen. Neutrale Zusätze außerhalb der Quellenphrase kosteten 256 belegbare Endauswahlen. Bei [gleich langen Quellenangaben](reports/2027-01-01-rw-10-sortierbahn-quelleneinschuebe.md) erkannte die Merkmalsregel 4/4 bekannte und 0/4 anders formulierte Bedingungen.
- In der [Chronologiereihe](reports/2027-01-01-rw-10-sortierbahn-relative-chronologie.md) half die Handannotation dort, wo die Textextraktion an neuen Formen scheiterte. Die [Positionsregel](reports/2027-01-01-rw-10-sortierbahn-aussage-und-richtung.md) traf 24/24 lesbare Zeitrichtungen. Der [Ereignisfolgeversuch](reports/2027-01-01-rw-10-sortierbahn-ereignisfolge.md) dokumentiert Kollisionen bei Wortzählvektoren und beim Wegfall von Ziffern. Im [Zitatstatuspilot](reports/2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.md) erreichten reine Ziellabels 288/288 Festlegungspaare und ließen damit keinen Spielraum für die zusätzlichen Statuslabels.
- Bei gemeinsamer Lücke in Index und ID-Verzeichnis ließ die Revisionsprüfung 64 unbelegte Auswahlen zu und kostete 128 belegbare. Die vollständige direkte Auflistung mit gezieltem Textnachabruf erreichte 384 belegte und null unbelegte Auswahlen. Die Vollständigkeit realer Ablagen, sinngemäße Belege, unterschiedliche Autoritäten und aktive Revisionen bleiben offen. [Verzeichnisrevision](reports/2026-12-31-rw-10-sortierbahn-verzeichnisrevision.md) · [RW‑10-Versuchsplan](research_plans/2026-12-30-rw-10-lokale-kognition.md)
- Die Lernpiloten zur Probenwahl erreichten je Dev-Fassung 4/6 richtige Probenwahlen und 16/24 belegte Lösungen. Signalvertauschung änderte 0/216 Klassenausgaben. Die Kalibrierungsfamilie bleibt separat reserviert. [Rohtextpilot](reports/2026-12-31-rw-10-sortierbahn-cpu-pilot.md) · [Gleichheitssignal](reports/2026-12-31-rw-10-sortierbahn-gleichheitssignal.md) · [Kalibrierung](reports/2026-12-31-rw-10-sortierbahn-kalibrierung.md)
- Der lokale RW‑7-Checkpoint enthält rund 11,29 Mio. Modellparameter. Das Laden des Gewichtecontainers auf der CPU wurde geprüft. Für einen separaten eingefrorenen Modellarm stehen Modellaufbau, Tokenizer-Eingabelängen und Ausgabeformat aus. [RW‑7](reports/2026-12-25-world-v1-gpt-training-rw-7.md) · [Checkpoint-Nachtrag](reports/2026-12-31-rw-10-sortierbahn-inferenzprotokoll.md#lokale-checkpoints)
