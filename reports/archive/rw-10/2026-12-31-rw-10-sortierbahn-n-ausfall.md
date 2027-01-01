# RW‑10 · Vorab sichtbarer und erst beim Aufruf erkannter Ausfall von `N`

## Protokoll vor der Ausführung

**Hypothese.** Bei zwei Aktionsplätzen löst dieselbe Regel mit Ausweichstrategie vier der acht Welten, wenn der Ausfall von `N` vorab im Angebot sichtbar ist. Ist der Ausfall erst beim Aufruf erkennbar, löst sie keine. Der Vergleich hält die Welt und den ausgefallenen Kanal paarweise fest. Er variiert allein, ob das anfängliche Angebot `N` enthält.

**Unabhängige Herleitung.** Aus der [Handtabelle](2026-12-31-rw-10-sortierbahn-folge.md#handberechnete-sollwerte) folgt bei unbekannter Normalregel, dass der Zielausgang bei Farbe `R` und bei Größe `L` entspricht. Für jedes Beobachtungspaar bleiben beide Normalregeln möglich. Ein einzelnes Ergebnis von `L` oder `R` lässt in jeder Welt beide Zielausgänge zu, da die andere Klappe unabhängig eingestellt ist. `N = fehlt` liefert laut Versuchsspezifikation keinen Weltbeleg.

| `L` | `R` | Soll bei Farbe | Soll bei Größe | Belegte Entscheidung | Welten |
| --- | --- | --- | --- | --- | ---: |
| links | rechts | rechts | links | offen | 2 |
| links | links | links | links | links | 2 |
| rechts | rechts | rechts | rechts | rechts | 2 |
| rechts | links | links | rechts | offen | 2 |

**Methode und Vergleich.** Die vorhandene adaptive Regel bevorzugt `N` und wählt nach einer Antwort die zielrelevante Klappe. Die Ausweichstrategie befolgt diese Wahl, solange sie verfügbar ist, und nimmt sonst den ersten verfügbaren Kanal in der bestehenden Reihenfolge `N`, `L`, `R`. Beim vorab sichtbaren Ausfall wird `N` aus dem Angebot entfernt. Die Meldung kostet daher keinen Aufruf. Beim erst beim Aufruf erkannten Ausfall erscheint für `N` wie bisher `fehlt`, und der Aufruf verbraucht einen Platz. Als Kontrollen dienen dieselbe Ausweichstrategie ohne Ausfall, die bisherige adaptive Regel mit Stopp nach `N = fehlt` und der feste Plan `L → R` bei spät erkennbarem Ausfall. Der unabhängige Prüfer verwendet die acht expliziten Zeilen der Handtabelle. Er prüft für beide Anzeigebedingungen das sichtbare Angebot, die Aufrufreihenfolge, die Ergebnisse und die durch sie belegten Zielausgänge. Die Präfixe bis einschließlich eines beliebigen einzelnen Klappenbelegs prüfen die Schranke nach bereits verbrauchtem `N`-Aufruf.

**Erfolgskriterien.** Acht korrekte Lösungen ohne Ausfall. Je vier korrekte Lösungen und vier begründete Enthaltungen bei vorab sichtbarem Ausfall mit Ausweichstrategie und beim festen Plan trotz spät erkennbarem Ausfall. Je acht begründete Enthaltungen nach spät erkanntem Ausfall mit `N` als erster Aktion, bei zwei Aufrufen mit Ausweichstrategie und einem mit Stopp. In keinem Arm falsche oder unbelegte Vorhersagen beziehungsweise unnötige Enthaltungen. Zähle pro Arm die gesamten Aufrufe, rechtzeitig gelieferte Ergebnisse und fehlgeschlagene Aufrufe. Die vier Lösungen bei vorab sichtbarem Ausfall entsprechen den vier Welten mit übereinstimmenden Klappenausgängen.

**Konfiguration und Abbruch.** Acht deterministische Welten je Arm, fünf Arme, zwei Aktionsplätze je Welt, Python-Standardbibliothek und ein angeforderter Rechenthread. Kein Zufallsstartwert erforderlich. Die ganze Kalibrierungsfamilie einschließlich Varianten bleibt für die Evaluation reserviert. Erwartet werden unter einer Sekunde und 32 MiB RSS für die Sortierbahn-Suite. Ein Lauf mit Stopp beim ersten Testfehler und einer harten Zeitgrenze von 32 Sekunden einschließlich Kill-Frist. Bei einer Abweichung zuerst Angebot, Budget und Sollwerte abgleichen.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol
```

## Umsetzung

Der [Simulator](../../../rw10_sorter_calibration.py) kann vorab gemeldete Ausfälle aus dem verfügbaren Angebot entfernen. Beim üblichen Aufruf ohne diese Option bleibt der Ausfall erst während der Probe sichtbar. Der [Prüfer](../../../test_rw10_sorter_calibration.py) führt alle fünf Arme mit derselben Auswertung aus und kontrolliert Aufrufe, Belege und Entscheidungen gegen die Handtabelle. Die zusätzliche Ausweichstrategie dient diesem Versuch.

## Ergebnis auf KEKS

Unter Python 3.12.3 auf Linux x86‑64 bestand der dokumentierte Befehl alle 15 Tests, einschließlich der zwei neuen Tests zum Ausfall von `N` und der 13 bisherigen Sortierbahn-Tests. `unittest` meldete `0,006 s`, GNU `time` einschließlich Prozessstart `0,06 s` und `16.128 KiB` Spitzen-RSS (15,75 MiB).

| Strategie und Ausfallbedingung | Belegt richtig | Begründet offen | Aufrufe gesamt | Gelieferte Ergebnisse | Fehlgeschlagene Aufrufe |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ausweichstrategie, ohne Ausfall | 8 | 0 | 16 | 16 | 0 |
| Ausweichstrategie, Ausfall vorab sichtbar | 4 | 4 | 16 | 16 | 0 |
| Ausweichstrategie, Ausfall beim Aufruf sichtbar | 0 | 8 | 16 | 8 | 8 |
| Bisherige adaptive Regel mit Stopp, Ausfall beim Aufruf sichtbar | 0 | 8 | 8 | 0 | 8 |
| Fest `L → R`, Ausfall beim Aufruf sichtbar | 4 | 4 | 16 | 16 | 0 |

Jede Zeile umfasst dieselben acht Welten. Falsche oder unbelegte Vorhersagen sowie unnötige Enthaltungen traten in keinem Arm auf. Die vier Lösungen bei vorab sichtbarem Ausfall entfallen auf zwei Welten mit gemeinsamem Ausgang `links` und zwei mit gemeinsamem Ausgang `rechts`. Der feste Plan löst dieselben Welten. Einschließlich der Aufrufe in offen gebliebenen Welten sind das jeweils vier Aufrufe pro belegter Lösung, gegenüber zwei bei funktionierendem `N`. Beim spät entdeckten Ausfall lieferte die Ausweichstrategie acht `L`-Beobachtungen. Jede bestimmte den Ausgang einer Klappe und ließ beide Zielausgänge möglich. Die unabhängige Prüfung bestätigte dieselbe Schranke für `R`. Der frühere Stopp sparte in diesem Arm acht Aufrufe bei gleicher Zahl belegter Lösungen.

## Bedeutung und Fortsetzung

Die vorab sichtbare Verfügbarkeit erhöht für die `N`-bevorzugende Regel den Ertrag von null auf vier Lösungen. Sobald der erste Aufruf an `N` verloren ist, reicht das verbleibende Budget auch bei korrekter Auswertung für keine belegte Vorhersage. Der feste Klappenplan behält bei einem solchen Ausfall vier Lösungen und erreicht bei funktionierendem `N` ebenfalls vier, wie die [strukturierte Kalibrierung](2026-12-31-rw-10-sortierbahn-kalibrierung.md#ergebnis-auf-keks) zeigte. Welche erste Aktion ohne Vorabmeldung vorzuziehen ist, hängt von der Ausfallhäufigkeit und den Aufrufkosten im Einsatz ab. Hier wurden vollständiger Betrieb und der Ausfall nur von `N` über die acht Welten getrennt geprüft. Der Befund misst den Beitrag sichtbarer Werkzeugverfügbarkeit und des Aktionsbudgets zur strukturierten Referenz. Ein Modell wurde nicht eingesetzt.

Als Nächstes eine getrennte Sortierbahn-Fallfamilie für das Lernen des Methodenwechsels entwerfen. Sie soll mit eigener Handtabelle belegen, dass gleiche Handlungsformate bei unterschiedlichen Regeln und Beobachtungen zu unterschiedlichen richtigen Aktionen führen. Die bisherige Kalibrierungsfamilie einschließlich Ausfallvarianten bleibt vollständig der Evaluation vorbehalten.
