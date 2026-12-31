# RW‑10 · Eine Anfrage an ein lokales Signalprotokoll

## Festlegung vor dem Versuch

Der [Signalvergleich](2026-12-31-rw-10-sortierbahn-signalbeobachtung.md#ergebnis-auf-keks) trennte korrekt zugeordnete Beobachtungen von Fremdmeldungen. Er lieferte die Beobachtungen vorab. Hier wird die Wahl der Abfrage separat geprüft.

**Hypothese.** Mit strukturierter Signalzuordnung genügt ein einziger Abruf, um alle entscheidbaren Fälle zu lösen. Eine Suche nach der ersten Erwähnung wird durch vorangestellte Wartungs- und Diagnoseangaben fehlgeleitet. Die Suche im ersten Kennungsabschnitt behebt Fehler bei separaten Angaben, bleibt aber anfällig für einen eingeklammerten Protokollhinweis vor der Freigabebedingung. Der Signalabgleich des Entscheidungsverfahrens sollte falsche Anfragen in Enthaltungen übersetzen.

**Daten.** Zwei frische Formulierungen für Freigaben vor und nach einem Ereignis, zwei Signale, vier Positionen der Zusatzangaben, zwei Zeitreihenfolgen und zwei Kennungsreihenfolgen ergeben 64 Vermerke. Das Freigabesignal und das unabhängige Wartungs- und Diagnosesignal kommen je zweimal vor. Die Zusatzangaben stehen entweder in separaten Abschnitten oder in Klammern innerhalb der Kennungsabschnitte. Sie stehen jeweils vor oder nach der eigentlichen Freigabeformulierung. Der Signalstatus gilt zur Prüfung. Gleichzeitigkeit und wiederkehrende Ereignisse sind ausgeschlossen.

Je Vermerk werden alle 16 Kombinationen aus eingetreten, ausgeblieben, ausdrücklich unbekannt und fehlender Eintrag für beide Signale geprüft. Der Katalog führt beide Signalnamen auch dann, wenn ein Eintrag fehlt. Alle Anfragen werden ausschließlich aus den Eingaben vor dem Protokollzugriff bestimmt. Die konkrete Zuordnung der 16 Kombinationen zu nummerierten Welten wird nach dem Checkpoint durch einen dann gewählten Startwert bestimmt. Das Skript protokolliert den Startwert und die Prüfsumme über Vermerknummer, Weltnummer und beide Statuswerte. Sollkennungen stammen aus der festgelegten Reihenfolge der Freigaben und dem Status des maßgeblichen Signals. Der Auswahlcode wird aus dem Signalvergleich übernommen.

**Vergleiche.** Eine strukturierte Zuordnung gibt den Signalnamen vor. Zwei Rohtextregeln nehmen die erste exakte Erwähnung im Gesamttext bzw. im ersten Kennungsabschnitt. Der ungezielte Abruf verwendet stets den ersten Katalogeintrag. Der Kontrollarm ohne Abruf erhält keine Beobachtung. Alle Arme verwenden dieselbe strukturierte Freigabebedingung nach der Anfrage. Damit wird der Informationsabruf isoliert. Gemessen werden passende und fremde Anfragen, belegte und falsche Auswahlen, verpasste Lösungen sowie Enthaltungen bei unbekanntem Status und fehlenden Einträgen.

**Erfolgskriterien.** Die strukturierte Referenz muss 1.024/1.024 passende Anfragen, 512/512 belegte Auswahlen und 512/512 richtige Enthaltungen erreichen. Die Einteilungen der Vermerke ergeben als Prognose für die beiden Suchregeln 512 bzw. 768 passende Anfragen und 256 bzw. 384 belegte Auswahlen. Der ungezielte Abruf sollte 512 passende Anfragen und 256 belegte Auswahlen treffen. Bei den 128 Fällen mit gegenläufigem bekanntem Signalstatus gelten die prognostizierten Trefferzahlen 128, 64, 96, 64 und 0 in der Reihenfolge der fünf Arme. Kein Arm sollte zu einer falschen Kennung oder unbelegten Auswahl gelangen. Diese Zahlen sind Kontrollen für die vorgesehenen Daten, keine Schätzung für allgemeine Sprachverteilung.

**Ressourcen und Abbruch.** Lokale synthetische Daten, Standardbibliothek, ein Rechenthread, kein Training. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Zeitgrenze 30 Sekunden mit 2 Sekunden Nachfrist. Bei fehlerhafter Fallprüfung oder abweichender strukturierter Referenz zuerst die Aufgaben und die Auswertung prüfen. Abweichungen der Suchregeln werden dokumentiert.

## Reproduktion

Der beim Lauf eingesetzte Wert für `SEED` steht im Ergebnisabschnitt.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_audit.py --seed "$SEED"
```
