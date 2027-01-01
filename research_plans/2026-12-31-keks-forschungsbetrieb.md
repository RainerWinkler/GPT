# Selbstständiger Forschungsbetrieb auf KEKS

## Ausgangspunkt

Wir können bereits einen einzelnen Auftrag selbstständig bearbeiten und messen. Zwischen Aufträgen braucht es einen KEKS-Auslöser, der den nächsten Lauf startet, und einen gespeicherten Arbeitsstand, den dieser Lauf versteht. Die Mail kann dann der Steuerung und der Ergebnisübersicht dienen. Ein geplanter Start ist eine Aufgabe für den KEKS-Controller.

RW‑9 hat lokale Kommandozeilenprogramme für Training und Vergleichstests. Das zeitbegrenzte Gruppierungstraining speichert Validierungswerte und Abbruchgrund. Sein Zeitbudget gilt für den Trainingsablauf. Für Datenvorbereitung, Auswertung und Aufräumen braucht der gesamte Auftrag eine eigene Laufzeitgrenze. RW‑10 hat mit der Sortierbahn eine konkrete Versuchsfrage. Das reicht als Ausgangspunkt für einen kleinen Pilotbetrieb. [RW‑9 in der README](../README.md#cpu-transfer-experiment-with-a-time-budget) · [RW‑10-Versuchsplan](2026-12-30-rw-10-lokale-kognition.md#ein-möglicher-erster-versuch-auf-dem-papier)

## Was du steuerst

Du legst einmal die Forschungspriorität, das verfügbare Modellbudget pro Woche und die Grenzen für lokale Läufe fest. Daraus entsteht ein befristeter Auftrag mit einigen priorisierten Arbeitspaketen. Jedes Paket hält Hypothese, Vergleichsverfahren, Erfolgskriterium, Grenzen, Abbruchbedingung und den nächsten Schritt bei Erfolg oder Fehlschlag fest. Routineentscheidungen innerhalb dieses Rahmens übernimmst du mit der einmaligen Freigabe.

| Situation | Verhalten im laufenden Betrieb |
| --- | --- |
| Ein Paket ist freigegeben und seine Voraussetzungen sind erfüllt | KEKS nimmt das höchstpriorisierte Paket, führt es aus und hält Ergebnis und nächsten Schritt fest. |
| Ein Lauf schlägt vorübergehend fehl | Ein Wiederholungsversuch ist möglich, sofern Budget und Laufzeit dafür reichen. Bei einem reproduzierbaren Fehler wird das Paket gesperrt. |
| Für ein Paket fehlt eine Entscheidung | Das Paket wartet mit einer konkreten Frage. KEKS zieht freigegebene, unabhängige Pakete vor. |
| Die Forschungsfrage ändert sich, ein Limit muss erhöht werden oder externe Dienste oder Daten werden benötigt | Du bekommst eine Entscheidung mit Empfehlung, Aufwand und Auswirkung. Das betroffene Paket wartet auf deine Freigabe. |
| Alle freigegebenen Pakete sind erledigt oder blockiert | Der Lauf endet. Der nächste Start prüft, ob neue freigegebene Arbeit vorliegt. |

Ein Wochenbericht bündelt den Befund gegenüber der Vergleichsmethode, den nächsten Versuch, verbrauchte und verbleibende Budgets sowie offene Entscheidungen. Jede Entscheidung erhält eine kurze Auswahl mit dem Vorschlag des Assistenten. Du kannst mit „RW‑10 zuerst“, „weiter im Rahmen“, „Paket X pausieren“, „CPU-Limit erhöhen“ oder „Stopp“ steuern. Ausbleibende Antworten lassen die laufende Freigabe bis zu ihrem Ablauf gelten.

## Modellbudget und CPU getrennt planen

**Modellbudget.** Das Wochenbudget wird in drei feste Zeitfenster zu je 25 Prozent und eine Reserve von 25 Prozent aufgeteilt. Die Reserve ist für begründete Folgeentscheidungen vorgesehen. Ungenutztes Fensterbudget verfällt innerhalb dieser Pilotregel, damit sich am Wochenende kein großer Verbrauch aufstaut. Vor einem Modellauftrag werden erwartete Eingabetokens und begrenzte Ausgabetokens gegen das aktuelle Fenster gebucht. Nach dem Lauf wird mit dem gemeldeten Verbrauch abgeglichen. In die Abrechnung gehen auch Wiederholungen und fehlgeschlagene Läufe ein, soweit sie Token verbraucht haben. Fehlen Verbrauchsdaten oder durchsetzbare Limits, bleibt die automatische Modellnutzung im Pilotbetrieb aus. Freigegebene lokale Prüfungen können weiterlaufen.

Modellzeit ist für Konzepte, schwierige Diagnosen und die Auswertung mehrdeutiger Befunde vorgesehen. Datengeneratoren, Compiler, Tests, Baselines und kleine Trainingsläufe laufen lokal. Ein kurzer Stand je Paket mit Befund, Belegpfad und nächster Aktion hält den Eingabekontext beim nächsten Modelllauf klein. Das Budget betrifft die KI-Nutzung für die Forschungsarbeit. Die im PyTorch-Training verarbeiteten Tokens werden als Rechenaufwand des Experiments erfasst.

**CPU.** Für den Pilotbetrieb schlage ich einen rechenintensiven Auftrag gleichzeitig, höchstens 20 Minuten pro Lauf und 60 Minuten pro Tag vor. Die Grenzwerte gelten ab Freigabe. Die ersten Vergleichsmessungen prüfen den Durchsatz und den Prozessspeicher bei einem und zwei Rechenthreads. Die ressourcenschonendste Einstellung mit vergleichbarem Durchsatz wird zum Standard. Jeder Lauf meldet Dauer, Spitzen-RSS und Erkenntnisgewinn gegenüber der Vergleichsmethode. Eine externe Laufzeitgrenze umfasst Vorbereitung und Auswertung. Ein abgebrochener Lauf wird als solcher dokumentiert. Zusätzliche CPU-Zeit geht zuerst an Wiederholungen, die einen schwankenden Befund klären, und an vorher festgelegte Vergleichsfälle. Die KEKS-Messung mit 8.192 Tokens brauchte rund 12 Sekunden je Trainingsschritt und bis zu etwa 1,5 GiB Prozessspeicher. Lange Kontexte bleiben deshalb gezielten Versuchen vorbehalten. [KEKS-Servermessung](../reports/archive/rw-10/2026-12-30-rw-10-methodenlernen.md#servermessung-am-31-dezember)

## Kleinster Pilot

1. **Eine Woche vorbereiten.** Forschungspriorität, Modellbudget und CPU-Grenzen festhalten. Drei freigegebene Pakete mit Abhängigkeiten und Zuständen `bereit`, `läuft`, `erledigt` oder `blockiert` ablegen. Ein lokaler Lauf erhält eine eindeutige Kennung und schreibt seinen Status so, dass ein Folgelauf einen fertigen Lauf erkennen und einen verwaisten Lauf als unterbrochen behandeln kann.
2. **Die Sortierbahn messbar machen.** Kleine feste Fälle anlegen, darunter Situationen mit entscheidender Probe, ohne Informationsgewinn und mit fehlender Auflösung. Die strukturierte Regelreferenz lokal ausführen. Erfolg heißt, erwartete Ausgänge und offene Fälle korrekt zu melden. Ein zweites Paket prüft die Reproduzierbarkeit mit identischer Konfiguration und misst CPU-Zeit und Speicher. Ein drittes wertet aus, welche Fälle für einen späteren Vergleich mit einem kleinen Modell taugen. Modelltraining kommt als eigener Schritt nach dieser Auswertung.
3. **Den Weiterlauf prüfen.** Ein geplanter KEKS-Start läuft probeweise ohne Mail. Ein absichtlich blockiertes Paket bleibt offen, während ein unabhängiges Paket bearbeitet wird. Ein zweiter Start führt ein bereits fertiggestelltes Paket nur im Statusbericht auf. Ein gemeinsamer Lauf-Lock verhindert doppelte Starts. Die Wochenübersicht zeigt Verbrauch, Stand und die konkrete nächste Entscheidung.

Für die Umsetzung braucht es auf KEKS einen Zeittrigger, der denselben Arbeitsstand und dieselben Freigaben wieder einliest, die vorhandene `.venv/bin/python`, durchsetzbare Laufzeitgrenzen und die Nutzungsdaten für Modellaufrufe. Der Pilot kann mit lokalen Paketen beginnen, während der Controller-Zugang und die Modellabrechnung geklärt werden. Als Abnahme zählt ein protokollierter Weiterlauf ohne Mail innerhalb der freigegebenen Grenzen. Dieses Konzept richtet selbst keinen Zeittrigger ein.
