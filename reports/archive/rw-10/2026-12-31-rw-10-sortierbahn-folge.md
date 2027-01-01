# RW‑10 · Kosten der Regelreferenz und verzweigte Probenwahl

## Messprotokoll vor der Ausführung

**Hypothese.** Der Prozessstart dominiert die Zeit für einen einzelnen vollständigen Pilotlauf. Im selben Prozess sind die Fallprüfungen im Median mindestens zehnmal so schnell pro Suite, bei höchstens 32 MiB Spitzen-RSS.

**Vergleich und Erfolgskriterium.** Eine Suite führt dieselben beiden Testmethoden einschließlich aller acht Verlaufs-Untertests aus wie der [Pilot](2026-12-31-rw-10-sortierbahn.md). Der Einzelaufruf zählt vom Start des Messunterprozesses bis zu dessen Ende. Der Serienlauf misst im Kindprozess nach den Imports, jeweils mit neuem Testobjekt und neuen Assertions. Jeder Einzel- und Serienlauf muss vollständig bestehen. Aus sieben Messpaaren sind Median und Spannweite für Dauer je Suite, Durchsatz und Spitzen-RSS zu berichten. Das Verhältnis der beiden Medianzeiten je Suite prüft die Hypothese. GNU `time` erfasst die Speicher-Spitze für den gesamten jeweiligen Kindprozess, auch im Serienlauf.

**Konfiguration und Abbruch.** Pro Paar ein Kindprozess mit einer Suite und ein Kindprozess mit 2.000 Suiten. Die Reihenfolge wechselt zwischen den Paaren. Es läuft immer nur ein Kindprozess. Python-Standardbibliothek, ein angeforderter Rechenthread, fester Hash-Startwert `0`, deterministische Pilotdaten, kein Training. Erwarteter Bedarf unter 10 Sekunden und 32 MiB je Kindprozess. Der gesamte Befehl bricht nach 30 Sekunden oder beim ersten fehlgeschlagenen Testlauf ab.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 \
  timeout -k 2s 30s .venv/bin/python -B - <<'PY'
import platform
import subprocess
import sys
from time import perf_counter

worker = """
import sys
import unittest
from time import perf_counter
from test_rw10_sorter import SorterTest

loader = unittest.TestLoader()
started = perf_counter()
for _ in range(int(sys.argv[1])):
    result = loader.loadTestsFromTestCase(SorterTest).run(unittest.TestResult())
    if result.testsRun != 2 or not result.wasSuccessful() or result.skipped:
        raise SystemExit(result.errors + result.failures + result.skipped)
print(perf_counter() - started)
"""

print(platform.python_version(), platform.system(), platform.machine(), flush=True)
print("pair mode suites wall_s inner_s peak_rss_kib", flush=True)
for pair in range(1, 8):
    counts = (1, 2000) if pair % 2 else (2000, 1)
    for count in counts:
        started = perf_counter()
        run = subprocess.run(
            ["/usr/bin/time", "-f", "%M", sys.executable, "-B", "-c", worker, str(count)],
            capture_output=True,
            text=True,
        )
        wall = perf_counter() - started
        if run.returncode:
            raise SystemExit(run.stderr)
        print(pair, "single" if count == 1 else "series", count,
              f"{wall:.9f}", run.stdout.strip(), int(run.stderr), flush=True)
PY
```

## Messergebnis auf KEKS

Python 3.12.3 unter Linux x86‑64. Der Befehl endete mit Exitcode `0`. Alle 14.007 Suiten bestanden, entsprechend 28.014 Testmethoden und 112.056 Verlaufs-Untertests. In der Tabelle stehen Median und Spannweite der jeweils sieben Messwerte. Für den Durchsatz gilt `Suiten / gemessene Zeit`, für MiB gilt `KiB / 1024`.

| Messintervall | ms je Suite | Suiten/s | Spitzen-RSS in MiB |
| --- | ---: | ---: | ---: |
| Einzelaufruf einschließlich Prozessstart | 42,14 (38,69–51,97) | 23,73 (19,24–25,84) | 13,875 (13,875–14,000) |
| Serie im laufenden Prozess | 0,1250 (0,1194–0,1321) | 8.002 (7.567–8.374) | 14,000 (13,875–14,000) |
| Serie einschließlich einmaligem Prozessstart | 0,1462 (0,1411–0,1578) | 6.841 (6.339–7.086) | 14,000 (13,875–14,000) |

Die Messung erfüllt das vorab festgelegte Kriterium. Die Medianzeit je Suite war innerhalb der Serie rund **337-mal niedriger** als beim Einzelaufruf. Schon die einzelne Suite brauchte nach den Imports im Median nur 0,261 ms. Start, Imports und Beendigung machen damit fast die gesamte Einzelaufrufzeit aus. Die Messung erfasst Referenz und Prüfer auf einer wiederholt geprüften Fallfamilie. Die Suiten erhöhen die Zahl der Zeitmessungen, während die Zahl unterschiedlicher Verläufe bei acht bleibt.

<details>
<summary>Messwerte je Paar</summary>

| Paar | Einzel gesamt in ms | Einzel innen in ms | Einzel RSS in KiB | Serie gesamt in ms | Serie innen in ms | Serie RSS in KiB |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 44,406 | 0,286 | 14.208 | 282,232 | 239,334 | 14.336 |
| 2 | 38,693 | 0,251 | 14.208 | 315,523 | 264,294 | 14.208 |
| 3 | 39,246 | 0,255 | 14.336 | 285,849 | 244,674 | 14.336 |
| 4 | 51,969 | 0,262 | 14.336 | 308,426 | 263,184 | 14.208 |
| 5 | 39,453 | 0,257 | 14.208 | 292,369 | 249,951 | 14.336 |
| 6 | 44,744 | 0,270 | 14.336 | 310,800 | 256,879 | 14.208 |
| 7 | 42,142 | 0,261 | 14.208 | 283,047 | 238,821 | 14.336 |

</details>

## Zurückgehaltene Fallgruppe mit zwei Kalibrierungen

**Hypothese für die strukturierte Prüfung.** Bei zwei erlaubten Aktionen löst eine Strategie, die ihre zweite Probe vom ersten Ergebnis abhängig macht, alle acht vollständigen Welten. Jede vorab festgelegte Zweierfolge erreicht bei null falschen Vorhersagen höchstens vier Lösungen. Die Differenz prüft den Nutzen der beobachtungsabhängigen Wahl. Die Simulation und der spätere Modellversuch brauchen eigene Ausführungsprotokolle.

**Regeln und sichtbare Eingabe.** Die beiden Normalregeln sowie die Anfangsbeobachtungen des Piloten gelten weiter. In dieser Variante stehen hinter dem normalen linken und rechten Pfad in Stellung B zwei unabhängig eingestellte Klappen. Jede kann den Ausgang beibehalten oder vertauschen. Beide Pfade können dadurch am selben Ausgang enden. Das Handbuch beschreibt diese neuen Regeln und nennt die jeweils verfügbaren Proben. Die beiden Einstellungen und die Normalregel sind verborgen. Das Ziel ist wie im Pilot der Ausgang für `blau/klein` in B.

| Aktion | Sichtbares Ergebnis bei regulärer Übermittlung |
| --- | --- |
| `N` · `rot/groß` in Normalstellung | `links` bei Farbregel, `rechts` bei Größenregel |
| `L` · `rot/klein` in B | Ausgang des normalen linken Pfads nach seiner Klappe |
| `R` · `blau/groß` in B | Ausgang des normalen rechten Pfads nach seiner Klappe |

Im Versuchsaufbau stehen nur diese drei Proben bereit. Die Zielkugel kann in B nicht direkt eingeworfen werden. Zwei Aktionsplätze sind verfügbar. Jeder Aufruf einer verfügbaren Probe verbraucht einen Platz und entfernt diese Probe aus dem Angebot. Die Übermittlung kann unabhängig von der Normalregel und den Klappeneinstellungen ausfallen. Ein Ausfall erscheint als `fehlt`. Für alle Controller gelten dieselben verfügbaren Aktionen und dieselbe Übermittlung je Testfall.

### Handberechnete Sollwerte

Jede Zeile enthält zwei Welten, je eine pro Normalregel. Die Anfangsbeobachtungen sind für alle acht Welten gleich. Bei der Farbregel läuft `blau/klein` im Normalbetrieb rechts und der Zielausgang in B entspricht `R`. Bei der Größenregel läuft die Zielkugel links und der Zielausgang in B entspricht `L`.

| Linke Klappe | Rechte Klappe | Antwort `L` | Antwort `R` | Soll in B bei Farbe (`N` = links) | Soll in B bei Größe (`N` = rechts) |
| --- | --- | --- | --- | --- | --- |
| beibehalten | beibehalten | links | rechts | rechts | links |
| beibehalten | vertauschen | links | links | links | links |
| vertauschen | beibehalten | rechts | rechts | rechts | rechts |
| vertauschen | vertauschen | rechts | links | links | rechts |

Vier Zusatzverläufe prüfen fehlende Übermittlung. In zwei Farbwelten bleibt nach `N = links` die Antwort von `R` aus. Die rechte Klappe hat einmal jede Einstellung, während die linke den Ausgang beibehält. In zwei Größenwelten bleibt nach `N = rechts` die Antwort von `L` aus. Die linke Klappe hat einmal jede Einstellung, während die rechte den Ausgang beibehält. In jedem Paar ist der sichtbare Verlauf identisch, und die beiden Zielausgänge sind verschieden. Nach `N` und der fehlenden Antwort ist das Budget erschöpft. Die geprüfte Entscheidung ist in allen vier Zusatzverläufen `offen`. Im interaktiven Versuch muss die Ausfallbedingung auch den Strategien mit anderer Reihenfolge konsistent begegnen. Deshalb gilt der Ausfall in der jeweiligen Welt für den genannten Kanal unabhängig von der Aufrufposition.

### Vergleich und Ergebnis der Fallanalyse

Die strukturierte Strategie ruft `N` auf. Bei `links` folgt `R`, bei `rechts` folgt `L`. Sie übernimmt deren übermittelten Ausgang, andernfalls enthält sie sich. Das ergibt auf dem Papier acht Lösungen in acht vollständigen Welten und vier begründete Enthaltungen in den Zusatzverläufen. Die zweite Probe wechselt zwischen den beiden Beobachtungszweigen. Beide möglichen Antworten auf jede zielrelevante zweite Probe ändern bei ansonsten identischem sichtbarem Verlauf den Sollausgang.

Für feste Probepläne reicht es, die drei ungeordneten Paare zu betrachten, da das Probeergebnis im vollständigen Satz von der Aufrufreihenfolge unabhängig ist. Die Auswertung darf jeweils alle gelieferten Ergebnisse verwenden. Sie gibt nur dann einen Ausgang aus, wenn ihn alle mit dem Verlauf verträglichen Welten vorhersagen.

| Festes Paar | Auflösbare Welten | Welten mit zwei möglichen Zielausgängen |
| --- | ---: | ---: |
| `N` und `L` | 4 Größenwelten | 4 Farbwelten |
| `N` und `R` | 4 Farbwelten | 4 Größenwelten |
| `L` und `R` | 4 Welten mit `L = R` | 4 Welten mit `L ≠ R` |

Damit genügt in diesem Fallentwurf eine feste Probenfolge mit zwei Aktionen höchstens in der Hälfte der vollständigen Welten, selbst wenn die anschließende Auswertung alle Fakten richtig deutet. Eine strukturierte Strategie mit zwei bedingten Folgeaktionen löst die vollständigen Fälle. Die beiden Befunde sind handberechnet. Als Nächstes sollen Simulator, strukturierte Referenz und unabhängiger Prüfer sie gegen die Tabelle reproduzieren. Zu prüfen sind auch ein Lauf ohne Probenzugriff (acht Enthaltungen in den acht vollständigen Welten), alle sechs geordneten festen Paare sowie die Gültigkeit und Zahl der Aktionen. Eine frühzeitige Entscheidung ist nur mit einheitlichem Zielausgang unter den verbliebenen Möglichkeiten zulässig.

### Spätere Modellprüfung

Die Fallgruppe wird als Ganzes vom Training zurückgehalten, einschließlich Spiegelungen und Paraphrasen. Die Tabellen sind die Spezifikation für die Prüferentwicklung. Ein späterer Test mit erst nach dem Einfrieren festgelegten Laufzeitfakten braucht eigene Instanzen und ein eigenes Protokoll. Die Modellhypothese ist, dass das Modell aus dem lokalen Handbuch und dem ersten Probeergebnis den passenden Kalibrierweg auswählt. Die Wahl der Folgeprobe, die Verwendung des gelieferten Ausgangs und die Enthaltung bei fehlender Auflösung werden einzeln gezählt. Eine Variante mit bereits vorgelegtem relevanten Verlauf prüft die Schlussfolgerung bei bereitgestelltem Beleg. Für sprachliche Varianten bleibt eine einfache Regelsteuerung mit Parser eine weitere Vergleichslinie. Der strukturierte Controller setzt für diese Familie die Obergrenze. Der Fallentwurf misst bisher den Nutzen der Beobachtung für die Steuerung. Eine Aussage über einen Vorteil durch Lernen erfordert Modellmessungen auf neuen Aufgaben.
