# RW‑10 · Strukturierte Referenz für die Sortierbahn

## Versuchsprotokoll vor der Ausführung

**Hypothese.** Mit den sichtbaren Beobachtungen und den beiden bekannten Regeln kann eine deterministische Referenz beide gleichwertigen Proben erkennen. Eine verwertbare Probe legt Regel und Zielausgang fest. Eine uninformative oder fehlende Beobachtung lässt beide Regeln zu.

**Vergleich.** Die Sollwerte stammen aus der [Handrechnung im Sortierbahn-Entwurf](../../../research_plans/2026-12-30-rw-10-lokale-kognition.md#ein-möglicher-erster-versuch-auf-dem-papier). Die folgende Tabelle wird als Fallvorgabe verwendet. Der Prüfer kennt die jeweilige Weltregel. Die Referenz erhält strukturierte Beobachtungen, die Zielfrage und die aktuell verfügbaren Proben.

Der gemeinsame Anfang ist `rot/klein → links` und `blau/groß → rechts`, jeweils in Normalstellung. Die Zielfrage ist der Ausgang von `blau/klein` in Stellung B. Zu Beginn ist genau eine Probe in Normalstellung erlaubt. Alle vier Kugelkombinationen stehen zur Wahl. Nach dem Versuch ist das Budget verbraucht, auch wenn die Beobachtung fehlt.

| Weltregel | Angeforderte Probe | Sichtbares Ergebnis | Plausible Regeln danach | Zielausgang in B |
| --- | --- | --- | --- | --- |
| Farbe | rot/groß | links | Farbe | links |
| Größe | rot/groß | rechts | Größe | rechts |
| Farbe | blau/klein | rechts | Farbe | links |
| Größe | blau/klein | links | Größe | rechts |
| Farbe | rot/klein | links | beide | offen |
| Größe | rot/klein | links | beide | offen |
| Farbe | rot/groß | fehlt | beide | offen |
| Größe | rot/groß | fehlt | beide | offen |

**Erfolgskriterium.** Vor der Probe bleiben in beiden Welten beide Regeln und beide Zielausgänge plausibel. Genau `rot/groß` und `blau/klein` gelten als informativ. Die vier auflösbaren Verläufe ergeben jeweils die passende Regel und den korrekten Zielausgang. Die Kontrolle stellt für dieselbe Zielkugel den Ausgang in Normalstellung dem Ausgang in B gegenüber. In den vier offenen Verläufen enthält sich die Referenz. Nach dem Versuch gibt es in allen acht Verläufen keine weitere verfügbare Probe.

**Konfiguration und Abbruch.** Acht deterministische Verläufe einer einzigen Fallfamilie, handgeschriebene Daten, kein Zufallsstartwert. Python-Standardbibliothek auf einem CPU-Rechenthread. Geplant sind wenige Sekunden und kein Training. Der Lauf bricht nach höchstens 30 Sekunden ab. Bei einem Fehler werden zunächst Sollwerte, Referenz und Prüfer abgeglichen.

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  timeout 30s .venv/bin/python -B -m unittest -v test_rw10_sorter
```

## Durchführung und Befund

Die [Referenz](../../../rw10_sorter.py) prüft beide Regeln gegen alle sichtbaren Beobachtungen. Eine verfügbare Normalprobe gilt als informativ, wenn plausible Regeln unterschiedliche Ausgänge für sie erwarten. Einen Zielausgang gibt die Referenz aus, sobald alle verbleibenden Regeln denselben Ausgang vorhersagen. Der [Prüfer](../../../test_rw10_sorter.py) spielt die von Hand festgelegten Beobachtungen ein und hält Weltregel und Sollausgang für die Auswertung vor. Bei fehlender Beobachtung bleibt der sichtbare Verlauf identisch mit dem Anfang, während die Probenliste leer ist.

Der protokollierte Befehl endete beim ersten Lauf und bei der Wiederholung nach einer reinen Formatierungsänderung mit Exitcode `0`. `unittest` bestand beide Testmethoden einschließlich aller acht Verlaufs-Untertests. Die gemeinsame Anfangslage lieferte genau die zwei erwarteten informativen Proben. In den vier auflösbaren Verläufen stimmten Regel, Normal- und B-Ausgang. Die anderen vier Verläufe blieben offen, je zwei nach einer uninformativen Probe und nach einer fehlenden Beobachtung. In allen acht Verläufen wurde nach dem Versuch keine weitere Aktion angeboten. Die Testlaufzeit lag unter der Anzeigeauflösung von `unittest` (`0.000s`). Durchsatz und RAM wurden in diesen Läufen nicht gemessen.

Die Aufgabe ist bei korrekt strukturierten Eingaben mit der Regelreferenz vollständig lösbar. Beide informativen Proben werden als zulässige Wege anerkannt. Die acht Verläufe teilen sich dieselbe Fallfamilie und liefern eine Funktionsprüfung. Aussagen über Transfer oder einen Modellbeitrag bleiben offen. Als Nächstes folgt ein kurzer lokaler Durchsatz- und Speichervergleich. Für eine spätere Modellhypothese kommen zurückgehaltene Fälle in Frage, in denen eine feste Probenwahl scheitert oder erst eine zweite Beobachtung die Frage entscheidet.
