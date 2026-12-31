# RW‑10 · Signalzuordnung bei gleichen Zeitwörtern

## Festlegung vor dem Versuch

Beim [Einzelabruf](2026-12-31-rw-10-sortierbahn-signalabruf.md#ergebnis-auf-keks) verwechselte die Suche im Kennungsabschnitt vorangestellte Klammerangaben mit der Freigabebedingung. In diesem Versuch nennen Wartung und Freigabe innerhalb desselben Kennungsabschnitts je ein Signal mit derselben Zeitformulierung.

**Hypothese.** Das Ausblenden von Klammern genügt für eingeklammerte Wartungsangaben. In getrennten Sätzen erschließt die Bindung an `freigegeben` das Signal auch bei vorangestellter Wartung. Sind beide Aussagen mit `, und` verbunden, liegen beide Signale im selben Satz. Die Satzregel sollte dann die Anfrage auslassen. Der Signalabgleich nach dem Abruf sollte eine Fremdanfrage in eine verpasste Auswahl übersetzen, sofern die Aufgabe entscheidbar ist.

**Daten.** Zwei neue Signalnamen, drei Einbettungen der Wartung (Klammer, eigener Satz und gleichrangiger Teilsatz), je zwei Anordnungen der Aussagen pro Kennungsabschnitt, zwei Reihenfolgen der Zeitbedingungen und zwei Reihenfolgen der Kennungen ergeben 96 verschiedene Vermerke. Die beiden Vermerke jedes der 48 Gegenpaare unterscheiden sich ausschließlich durch den Tausch der Signalnamen. Beide Kennungsabschnitte verwenden jeweils dasselbe Freigabesignal und dasselbe Wartungssignal. In jedem Abschnitt steht entweder zweimal `vor dem Signal` oder zweimal `nach dem Signal`. Die beiden Freigabebedingungen sind komplementär. Der Protokollstatus gilt zum Prüfzeitpunkt. Gleichzeitigkeit und wiederkehrende Ereignisse sind ausgeschlossen.

Jeder Vermerk wird mit allen 16 Kombinationen aus eingetreten, ausgeblieben, ausdrücklich unbekannt und fehlendem Eintrag der beiden Signale gekreuzt. Die Reihenfolge ist deterministisch und benötigt keinen Startwert. Die Sollkennungen für eingetreten und ausgeblieben werden aus den im Generator angegebenen Kennungen festgelegt. Bei unbekanntem Status und fehlendem Eintrag zum Freigabesignal ist Enthaltung vorgegeben. Die Auswertung nutzt die Entscheidungsfunktion und den Protokollabruf der früheren Versuche.

**Vergleich.** Die strukturierte Referenz erhält den Signalnamen. Drei Rohtextregeln sehen den ersten Kennungsabschnitt. Die erste sucht die erste Erwähnung eines Katalogsignals. Die zweite blendet einfache Klammern aus und nimmt die erste zeitliche Signalerwähnung. Die dritte blendet Klammern aus, sucht zeitliche Signalerwähnungen im Satz mit `freigegeben` und fragt nur bei einem eindeutigen Kandidaten an. Alle Arme wählen höchstens eine Anfrage vor Einsicht ins Protokoll. Danach verwenden sie dieselbe strukturierte Freigabebedingung. Gemessen werden passende, fremde und ausgelassene Anfragen, vollständige Gegenpaare und Auswahlfehler. Bekannt gegenläufige Signalzustände sowie unbekannte und fehlende Statuswerte werden gesondert ausgewiesen.

**Erfolgskriterien.** Die strukturierte Referenz muss jede Anfrage und jede Entscheidung treffen. Die Vorhersagen für die Rohtextregeln ergeben sich aus der Anordnung der 96 Vermerke. Bei vorangestellter Wartung in einem eigenen Satz sollte die Satzregel 256 passende Anfragen hinzugewinnen. Bei nachgestellter Wartung im selben Satz sollte sie 256 passende Anfragen verlieren. Beide Vergleiche beziehen sich auf die erste zeitliche Erwähnung nach Klammerausblendung.

| Arm | Passende Anfragen / 1.536 | Fremde Anfragen | Ausgelassene Anfragen | Vollständige Gegenpaare / 48 | Belegte Auswahlen / 768 | Richtige Auswahlen bei Gegenstatus / 192 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Zuordnung | 1.536 | 0 | 0 | 48 | 768 | 192 |
| Erste Erwähnung | 768 | 768 | 0 | 24 | 384 | 96 |
| Erste Zeitangabe ohne Klammertext | 1.024 | 512 | 0 | 32 | 512 | 128 |
| Bindung an Freigabesatz | 1.024 | 0 | 512 | 32 | 512 | 128 |

Alle Arme sollten 768 richtige Enthaltungen sowie null falsche Kennungen und null unbelegte Auswahlen erreichen. Die Anzahl verpasster Auswahlen entspricht je Arm der Differenz zu 768 belegten Auswahlen. Die Prognosen betreffen die kontrollierten Satzformen. Die 16 Protokollwelten pro Vermerk vergrößern die Anzahl der geprüften Statuskombinationen bei unveränderter sprachlicher Vielfalt.

**Ressourcen und Abbruch.** Lokale synthetische Daten, Standardbibliothek, ein Rechenthread, kein Training. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Zeitgrenze 30 Sekunden mit 2 Sekunden Nachfrist. Bei fehlerhafter Fallprüfung oder abweichender strukturierter Referenz zuerst die Aufgaben und die Auswertung prüfen. Abweichungen der Suchregeln werden dokumentiert.

## Reproduktion

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_release_lookup_binding_audit.py
```
