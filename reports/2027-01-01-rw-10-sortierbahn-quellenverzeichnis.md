# RW‑10 · Quellenname und Zeitbedingung im lokalen Verzeichnis

## Festlegung vor dem Versuch

**Hypothese.** Bei identischer Zeitangabe kann ein lokales Verzeichnis zwischen einem langen Quellennamen und einer kürzeren Quelle mit unbestätigter Zeitbedingung unterscheiden. Ein exakter Namenstreffer allein kann bei widersprüchlichen Einträgen eine unbelegte Zuordnung auslösen. Eine konsistente, vollständige Zerlegung des Einschubs soll zusätzliche belegte Auswahlen ohne unbelegte Bindungen oder Auswahlen ermöglichen.

**Daten und Soll.** Zwei neue synthetische Sortierbahnszenarien mit je zwei mehrdeutigen Einschüben. Je Szenario enthält einer bloßes `bei`, der andere eine bekannte Einschränkungsform. Für jeden Einschub bleibt der vollständige Eingabetext über fünf getrennte Verzeichnisstände gleich. Die Sortierbahn-Eingabe, das Zitat und seine Dokumentreferenz bleiben ebenfalls gleich. Die Zustände sind vollständiger Quellenname, kürzerer Quellenname mit expliziter Zeitbedingung, fehlender Eintrag, widersprüchliche Einträge für beide Lesarten und ein Eintrag mit bloßem Namenspräfix. Nur beim vollständigen Namen ist die Zeitangabe in der Feststellungsform operativ als belegt annotiert. In drei unzureichend belegten Zuständen bleibt die tatsächliche Bedeutung unbestimmt. Zu jedem Zustand gibt es eine Kontrollfassung mit nachgestelltem Hilfsverb. Weitere Kontrollen je Szenario sind eine Aussage ohne Einschub, eine direkte Frage und die Feststellung in Gegenrichtung. Die Fallkategorien legen das Soll vorab fest. Die [Testdaten](2027-01-01-rw-10-sortierbahn-quellenverzeichnis.json) enthalten die Texte und beide möglichen Grenzen.

**Vergleich.** Enge Längenregel und Merkmalsregel aus dem [Vorgängerversuch](2027-01-01-rw-10-sortierbahn-quellenphrase.md), Verzeichnisabgleich mit beliebigem vollständigen Namenstreffer, Verzeichnisabgleich mit eindeutiger Zerlegung und Handmarkierung. Die strukturierte Referenz erhält den vorab bestimmten Aussagestatus. Der Schlüssel für den simulierten Abruf besteht aus der vorgegebenen Dokumentreferenz (Quelle, Revision, Klausel) und der normalisierten Einschubwortfolge. Im zurückgegebenen Datensatz sind Quellenname und gegebenenfalls Bedingung getrennt eingetragen. Die Zerlegung muss den Wortlaut vollständig abdecken. Namenspräfixe allein genügen nicht. Widerspruch zwischen den beiden vollständigen Zerlegungen führt zur Enthaltung. Jeder Verzeichnisstand enthält auch einen vollständigen Namen unter einer fremden Klausel. Der Verzeichnisabruf setzt eine syntaktisch zulässige Zeitfestlegung voraus. Zeitrichtung und ursprünglicher Dokumentabruf sind vorgegeben und in allen Armen gleich.

**Erfolgskriterien.** 44 Profile mit je 32 Sortierbahn-Fassungenpaaren. Davon sind 192 Festlegungs- und 1.216 Enthaltungspaare. Referenz und Handmarkierung sollen alle lösen. Der eindeutige Abgleich soll gegenüber der engen Längenregel 512 belegte Endauswahlen hinzugewinnen und bei null unbelegten Bindungen und Endauswahlen bleiben. Alle vier Wortlaut-Gegenpaare `vollständiger Name / Zeitbedingung` sollen gelöst werden. Ein exakter Namenstreffer ohne Konsistenzprüfung soll in allen vier Widerspruchsprofilen falsch positiv sein. Beide Verzeichnisarme sollen je einen Abruf pro zulässiger mehrdeutiger Feststellungsform ausführen, insgesamt je 20 Abrufversuche auf Ebene der Satzrahmen. Die umgekehrte Reihenfolge der Einträge soll keine Entscheidung ändern.

**Ressourcen und Abbruch.** Ein CPU-Thread, kein Training, erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS je Lauf, Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Zwei Hash-Seeds nacheinander. Bei fehlerhafter Fall- oder Referenzprüfung endet der Vergleich. Abweichungen der Regelarme werden berichtet.

## Reproduktion

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_source_directory_audit.py
done
```
