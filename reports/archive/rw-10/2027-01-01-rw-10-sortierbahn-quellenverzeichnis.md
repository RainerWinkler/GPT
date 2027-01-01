# RW‑10 · Quellenname und Zeitbedingung im lokalen Verzeichnis

## Festlegung vor dem Versuch

**Hypothese.** Bei identischer Zeitangabe kann ein lokales Verzeichnis zwischen einem langen Quellennamen und einer kürzeren Quelle mit unbestätigter Zeitbedingung unterscheiden. Ein exakter Namenstreffer allein kann bei widersprüchlichen Einträgen eine unbelegte Zuordnung auslösen. Eine konsistente, vollständige Zerlegung des Einschubs soll zusätzliche belegte Auswahlen ohne unbelegte Bindungen oder Auswahlen ermöglichen.

**Daten und Soll.** Zwei neue synthetische Sortierbahnszenarien mit je zwei mehrdeutigen Einschüben. Je Szenario enthält einer bloßes `bei`, der andere eine bekannte Einschränkungsform. Für jeden Einschub bleibt der vollständige Eingabetext über fünf getrennte Verzeichnisstände gleich. Die Sortierbahn-Eingabe, das Zitat und seine Dokumentreferenz bleiben ebenfalls gleich. Die Zustände sind vollständiger Quellenname, kürzerer Quellenname mit expliziter Zeitbedingung, fehlender Eintrag, widersprüchliche Einträge für beide Lesarten und ein Eintrag mit bloßem Namenspräfix. Nur beim vollständigen Namen ist die Zeitangabe in der Feststellungsform operativ als belegt annotiert. In drei unzureichend belegten Zuständen bleibt die tatsächliche Bedeutung unbestimmt. Zu jedem Zustand gibt es eine Kontrollfassung mit nachgestelltem Hilfsverb. Weitere Kontrollen je Szenario sind eine Aussage ohne Einschub, eine direkte Frage und die Feststellung in Gegenrichtung. Die Fallkategorien legen das Soll vorab fest. Die [Testdaten](../../2027-01-01-rw-10-sortierbahn-quellenverzeichnis.json) enthalten die Texte und beide möglichen Grenzen.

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

## Prüfung der Auswertung

Der erste Lauf am Kriterien-Checkpoint `3e74ade` bestätigte die identischen Eingaben und brach nach 1,70 s bei der Referenzprüfung ab. Die gemeinsame Text-zu-Entscheidung-Tabelle des Vorgängers verlangt je Profil acht neue Zitattexte. Hier haben identische Zitate je nach Verzeichniszustand verschiedene Sollwerte. Die Auswertung baut deshalb je Profil eine eigene Entscheidungstabelle auf und verwendet den vorhandenen Sortierbahn-Scorer unverändert. Daten, Sollwerte und Kriterien gelten für den Wiederholungslauf weiter.

## Hauptlauf auf KEKS

Alle 44 Referenzprofile bestanden. Für acht Satzrahmen (vier Einschübe mit zwei Hilfsverbpositionen) prüfte der [Auswerter](../../../rw10_sorter_source_directory_audit.py) jeweils 64 identische Sortierbahn-Eingaben über alle fünf Verzeichniszustände. Die Bewertungen umfassen 88 Satzrahmen und 2.816 Sortierbahnfassungen je Arm.

| Arm | Festlegungspaare / 192 | Enthaltungspaare / 1.216 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Entgangene belegbare Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 192 | 1.216 | 768 | 0 | 0 | 0 |
| Enge Längenregel | 64 | 1.216 | 256 | 0 | 0 | 512 |
| Merkmalsregel | 128 | 960 | 512 | 256 | 1.024 | 256 |
| Vollständiger Namenstreffer | 192 | 1.088 | 768 | 128 | 512 | 0 |
| Eindeutige Zerlegung | 192 | 1.216 | 768 | 0 | 0 | 0 |
| Handmarkierung | 192 | 1.216 | 768 | 0 | 0 | 0 |

Die eindeutige Zerlegung löste alle vier Gegenpaare aus vollständigem Namen und bestätigter Zeitbedingung. Die Merkmalsregel entschied bei bloßem `bei` unabhängig vom Verzeichniszustand und enthielt sich bei `nur bei` und `ausschließlich bei`. Bei einem exakten Namenstreffer reichte schon je ein vollständiger Namenseintrag in den vier Widerspruchsprofilen für 128 unbelegte Bindungen und 512 unbelegte Endauswahlen. Die eindeutige Zerlegung ließ diese Profile sowie fehlende Belege und bloße Namenspräfixe offen. Auch die 20 Fassungen mit nachgestelltem Hilfsverb und die beiden direkten Fragen blieben offen.

Beide Verzeichnisarme stellten je 20 zusätzliche Abrufversuche auf Ebene der Satzrahmen. Vier Abrufe bestätigten den vollständigen Namen, vier enthielten eine explizite Zeitbedingung, vier lieferten beide Lesarten, vier nur das Namenspräfix und vier keinen Eintrag. Der Namenseintrag unter der fremden Klausel blieb in allen Zuständen unberücksichtigt. Die Kontrollläufe mit umgekehrter Eintragsreihenfolge änderten weder Entscheidungen noch Zugriffszahlen. Der vorgelagerte Dokumentabruf wurde in jeder der 2.816 Sortierbahnfassungen je Arm gezielt ausgeführt. Die zusätzlichen Verzeichniszugriffe wurden einmal je relevantem Satzrahmen simuliert und auf dessen Sortierbahnfassungen angewendet.

Der Befund gilt für einen vollständigen, korrekt zugeordneten Abruf mit gesonderten Feldern für Name und Bedingung, vorgegebener Zeitrichtung und zwei synthetischen Szenarien. Die Verzeichnisdaten enthalten bereits die nötige sprachliche Unterscheidung. Wie zuverlässig sich diese Unterscheidung aus natürlich formulierten Verzeichnisbelegen gewinnen lässt, und welchen zusätzlichen Beitrag dabei ein Lernmodell leistet, bleibt offen.

## Reproduzierbarkeit

| `PYTHONHASHSEED` | Laufzeit in s | Spitzen-RSS in KiB |
| --- | ---: | ---: |
| 0 | 2,50 | 236.556 |
| 1 | 2,65 | 236.624 |

Beide Standardausgaben waren bytegleich. SHA-256 der Ausgabe `4cf9af76a283eac81945f73858bd85c5da259cb61416c1ba797365b6061ac76c`. SHA-256 des Transferkorpus `e9fbd9c3817d7a98808b0cb514762d0b36876e36c459929174dd0af2312d25bd`. SHA-256 des Vorgängerkorpus `57d3f72af505b634493f5e9202f602485e9046e8d03e7de9e9588aa9f8eb9caa`. Der Auswerter gibt die Fehler je Satzrahmen und die Zähler pro Profil aus.

Das Vorgängeraudit reproduzierte den dokumentierten Ausgabewert `b094bce6f0b8cb0002b9b709bec5b5a766e587be5928cf85645264124dc17b97`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_source_span_audit.py | sha256sum
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```
