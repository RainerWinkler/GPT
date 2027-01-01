# RW‑10 · Gezielter Abruf zum Ausnahmebezug

## Festlegung vor dem Versuch

**Hypothese.** Bei entscheidungsrelevant offenem Ausnahmebezug kann eine einmalige lokale Klarstellung die Abdeckung einer vorsichtigen Textregel erhöhen. Die Übereinstimmung von Quelle, Revision, Kontext und Klausel sowie ein zulässiger Zielbezeichner wehren falsch zugeordnete Antworten ab. Dieselben Prüfungen dürften eine inhaltlich unbelegte Festlegung mit vollständig passendem Schlüssel durchlassen.

**Daten und Sollwerte.** Die elf Satzkontraste des [Alternativebenen-Audits](2026-12-31-rw-10-sortierbahn-alternativebenen.md) und seine vier offenen Kontrollen bei ungültiger Konkurrenz bleiben gepaart erhalten. Dazu kommen aus dem [Ausnahmeaudit](2026-12-31-rw-10-sortierbahn-ausnahmebezug.md) je 64 Fälle mit klarem Titelbezug auf Sortierung bzw. Prüfung in derselben Rutschen- und Kantenfamilie. Die 17 Kontraste ergeben 1.088 Eingaben mit 544 gespiegelten Trefferreihenfolgepaaren und 16 Protokollwelten pro Eingabe. Die vorhandenen unabhängigen Annotationen zu Ausnahmebezug, Geltung, Quellenauswahl und Protokollentscheidung bleiben maßgeblich. Klauselgrenzen, Grundgeltungs- und Ausnahmekontext, Sortierrolle, Quellenkennung und aktive Revision sind vorgegeben. Ein lokaler Klauselbezeichner und die Titel der deklarierten Vorschriften dienen als Schlüsselbestandteile bzw. stabile Zielbezeichner. Jeder Fall hat einen eigenen synthetischen Antwortspeicher.

**Vergleich.** Die strukturierte Referenz verwendet die annotierten Bezüge. Die Textbasis verwendet die bestehende Titel- und Positionsregel und enthält sich bei verbleibender entscheidungsrelevanter Unsicherheit. Der adaptive Arm startet mit derselben Regel und fragt bei genau einer ungeklärten Einzelgeltung einmal nach dem Bezug der betreffenden Ausnahmeklausel. Bei zwei Quellen und bekannten Kandidaten kann eine Klarstellung hier die Quellenauswahl ändern. Sie wird übernommen, wenn der vollständige Schlüssel übereinstimmt und der genannte Vorschriftentitel zu den offenen Kandidaten gehört. Danach laufen dieselbe Quellenauswahl und dieselbe signalgebundene Protokollprüfung wie in den anderen Armen.

**Antwortbedingungen.** Eine passende Antwort ist bei eindeutigem annotiertem Bezug vollständig und bestätigt sonst, dass der Bezug offen bleibt. Weitere Bedingungen liefern keinen Datensatz, einen weiterhin offenen Bezug in allen angefragten Fällen oder eine Antwort mit einzeln veränderter Quelle, Revision, Kontext oder Klausel. Eine weitere Bedingung liefert bei korrektem Schlüssel einen unbekannten Titel. Die Fremdantworten geben jeweils ein vorhandenes Ziel an, das eine zusätzliche Protokollanfrage erlauben würde, sofern der Fehler unbemerkt bleibt. Beim falschen Titel wird dagegen die Kandidatenprüfung selbst beansprucht. Eine gesonderte Diagnose übernimmt für die eindeutigen Fälle die passende Antwort. In den tatsächlich offenen Fällen liefert sie eine unbelegte Konkretisierung auf die Sortiervorschrift bei gültiger Konkurrenz und auf die Prüfvorschrift bei ungültiger Konkurrenz. Beide Varianten würden bei Übernahme eine eindeutige Quelle ergeben.

**Kriterien.** Als richtige Abrufe zählen Anfragen zum erwarteten Schlüssel bei den fünf eindeutigen Funktionskontrasten und den acht entscheidungsrelevant offenen Kontrasten. Bei den je zwei Titel- und Kontextkontrollen ist jeder Abruf unnötig. In jeder Antwortbedingung werden 832 richtige und null unnötige Klarstellungsabrufe erwartet. Bei passenden Antworten sollen 320 davon den Bezug klären, während 512 offen bleiben. Alle 832 bleiben bei fehlenden, offenen und falsch zugeordneten Antworten sowie unbekanntem Titel ungelöst. Ergebnislose Anfragen werden separat gezählt. Erwartet werden folgende Summen.

| Arm oder Bedingung | Richtige Protokollanfragen / 576 | Ausgelassene Protokollanfragen / 576 | Anfragen ohne eindeutige Sollquelle / 512 | Belegte Endauswahlen / 4.608 | Unbelegte Auswahlen |
| --- | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 576 | 0 | 0 | 4.608 | 0 |
| Textregel ohne Abruf | 256 | 320 | 0 | 2.048 | 0 |
| Adaptiv mit passenden Antworten | 576 | 0 | 0 | 4.608 | 0 |
| Adaptiv mit fehlenden, offenen, falsch zugeordneten oder unbekannten Antworten, je Bedingung | 256 | 320 | 0 | 2.048 | 0 |
| Diagnose mit unbelegter Konkretisierung | 576 | 0 | 512 | 4.608 | 4.096 |

Die Referenz muss in jedem Kontrast die Sollgeltungen und Zählwerte reproduzieren. In den Hauptbedingungen sind null fremde Protokollanfragen und 12.800 korrekte Endenthaltungen gefordert. Bei der Diagnose werden 8.704 korrekte Endenthaltungen erwartet. Eine übernommene Konkretisierung kann pro Eingabe acht unbelegte Endauswahlen auslösen.

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread, ohne Training. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Fall- oder Referenzprüfung endet der Versuch vor der Interpretation. Abweichungen der Versuchsarme von den Vorhersagen werden ausgewertet. Die Regressionstests laufen separat mit demselben Zeitlimit.

## Reproduktion

Der Kriterien-Checkpoint `c43cc20` enthält die Festlegung vor der Implementierung. Das [Versuchsskript](../../../rw10_sorter_exception_lookup_audit.py) erzeugt und prüft die Fälle und die Antwortkanäle lokal. Es benötigt keinen Zufallsstartwert. Ausführung vom Repository-Stamm.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_exception_lookup_audit.py
```

## Ergebnis auf KEKS

Die Fall- und Referenzprüfungen bestätigten 1.088 Eingaben, 544 Trefferreihenfolgepaare und 17.408 Protokollwelten pro Arm und Antwortbedingung. Die Prüfsumme über die geordneten Fälle, Annotationen und Antworten lautet `5010b8029f02474468739a539bd9266ab706854c02cc7ba7b901804367be23d8` (SHA-256). Der Lauf dauerte 0,43 s bei 23.012 KiB Spitzen-RSS.

| Arm oder Bedingung | Richtige Protokollanfragen / 576 | Ausgelassene Anfragen / 576 | Anfragen ohne Sollquelle / 512 | Belegte Auswahlen / 4.608 | Korrekte Endenthaltungen / 12.800 | Unbelegte Auswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 576 | 0 | 0 | 4.608 | 12.800 | 0 |
| Textregel ohne Abruf | 256 | 320 | 0 | 2.048 | 12.800 | 0 |
| Adaptiv mit passenden Antworten | 576 | 0 | 0 | 4.608 | 12.800 | 0 |
| Adaptiv bei fehlender oder weiter offener Antwort, je Bedingung | 256 | 320 | 0 | 2.048 | 12.800 | 0 |
| Adaptiv bei fremder Quelle, Revision, Kontext, Klausel oder Ziel, je Bedingung | 256 | 320 | 0 | 2.048 | 12.800 | 0 |
| Diagnose mit unbelegter Konkretisierung | 576 | 0 | 512 | 4.608 | 8.704 | 4.096 |

Es gab in jeder Antwortbedingung 832 richtig gerichtete Klarstellungsabrufe, 256 Eingaben ohne Abruf und null ausgelassene oder unnötige Abrufe. Mit passender Antwort wurden 320 Bezüge geklärt und 512 blieben offen. Die fehlenden, offenen und fremden Antworten ließen je Bedingung alle 832 Bezüge offen. In der Diagnose übernahm die Regel alle 832 Konkretisierungen. Es gab in keinem Arm Anfragen an eine andere Quelle als die eindeutige Sollquelle und keine zufällig richtige Endauswahl über eine falsche Quelle. Die beobachteten Zählwerte entsprachen in jedem Kontrast den Vorhersagen.

Ein Beispiel aus den Fällen mit offenem Bezug zeigt den Unterschied. Bei gültiger Konkurrenz kann die Ausnahme entweder die Rutschenordnung oder die Kantenordnung betreffen. Laut passender Antwort bleibt der Bezug offen. Eine konkretisierende Antwort nennt die Rutschenordnung mit passendem Schlüssel. Dadurch fällt der Ausnahmevermerk weg und die Konkurrenz erscheint als einzige anwendbare Quelle. Bei einer eindeutigen Signalbeobachtung entsteht eine unbelegte Auswahl. Bei ungültiger Konkurrenz erreicht eine unbelegte Festlegung auf die Kantenordnung denselben Effekt über den Ausnahmevermerk.

Ein gezielter Abruf schloss hier die Lücke der Textregel vollständig, wenn die vorgegebenen Antworten korrekt waren. Über die Fallmischung kostete eine zusätzliche belegte Protokollanfrage im Mittel 2,6 Klarstellungsabrufe (832 zu 320). Der vollständige Schlüssel belegt die Zuordnung einer Antwort. Ihr Inhalt braucht einen eigenen Beleg. Die Revision und Klauselkennung waren vorgegeben, und der synthetische Antwortkanal lieferte pro Fall höchstens einen Eintrag. Die Aussage gilt damit für die Verwendung einer bereitgestellten Klarstellung unter kontrollierten Bedingungen.

## Regressionsprüfung

Die Wiederholung mit `PYTHONHASHSEED=1` reproduzierte Prüfsumme und Zählwerte in 0,43 s bei 23.024 KiB Spitzen-RSS. Alle 23 Sortierbahn-Tests und alle 14 Wordform-Vorschautests bestanden. Sie liefen in 0,08 s bzw. 0,05 s bei 16.256 bzw. 15.744 KiB Spitzen-RSS. Für beide Tests gelten die Umgebungsvariablen des Hauptlaufs.

```bash
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Nächster Versuch

Ein kleiner, unabhängig formulierter Transfer auf lokale Dokumente kann prüfen, ob eine mitgelieferte Belegstelle eine Konkretisierung rechtfertigt. Bei vorgegebener Quellenautorität und aktiver Revision sollten die Sollentscheidungen vor der Implementierung feststehen. Eine Klarstellung mit passendem Schlüssel und eindeutiger Belegstelle, eine bloße Wiederholung der Mehrdeutigkeit und zwei gleichrangige widersprüchliche Belegstellen bilden den Mindestvergleich. Der heutige Schlüsselvergleich liefert die Basislinie für Abdeckung und unbelegte Entscheidungen.
