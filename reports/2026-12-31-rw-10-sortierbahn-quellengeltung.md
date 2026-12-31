# RW‑10 · Geltungsbereich widersprüchlicher Handbuchquellen

## Festlegung vor dem Versuch

Die [Freigabeprüfung](2026-12-31-rw-10-sortierbahn-freigabe.md) wählte zwischen zwei Verdrahtungen anhand eines gemeinsamen Freigabevermerks. Der [Einzelabruf](2026-12-31-rw-10-sortierbahn-signalabruf.md) prüfte die Signalwahl in einem Text. Hier trägt jede Quelle eine eigene Geltungsangabe und eine vollständige Freigaberegel. Die Wahl der Quelle bestimmt die eine erlaubte Protokollanfrage und die Auslegung ihrer Antwort.

**Hypothese.** Bei zwei gleichrangigen Quellen mit ausdrücklich angegebenem Geltungsbereich reicht eine Regel aus, die genau eine Übereinstimmung mit dem Auftragskontext verlangt. Eine Auswahl nach Trefferreihenfolge kann selbst dann die richtige Kennung liefern, wenn die ausgewählte Quelle im Kontext nicht gilt. Eine Bewertung allein anhand der Endkennung würde solche Fälle zählen.

**Fälle.** Zwei handgeschriebene Ausgangssituationen prüfen die Geltung je Standortbereich bei gleicher Betriebsart und je Betriebsart bei gleichem Standortbereich. Pro Situation erhalten zwei Quellen mit stabilen Kennungen je eine unabhängige passende oder unpassende Geltungsangabe. Die vier Kombinationen decken einzeln gültige Quellen, zwei anwendbare widersprüchliche Quellen und zwei außerhalb des Geltungsbereichs liegende Quellen ab. Ein Kontextvergleich verlangt die Übereinstimmung beider Felder. Beide Quellen sind gleichrangig. Bei zwei anwendbaren Regeln bleibt der Widerspruch unabhängig von der Protokollantwort offen. Jede Quelle verweist auf ein anderes Signal und ordnet eingetretenen und ausgebliebenen Status komplementär den Kennungen A und B zu. Beide Zuordnungen sind gegenläufig. Trefferreihenfolge, Signalbelegung und Kennungsrichtung werden je Situation und Geltung gekreuzt. Das ergibt 64 Eingaben, davon 32 mit einer gültigen Quelle. Pro Eingabe kommen alle 16 Kombinationen aus eingetreten, ausgeblieben, unbekannt und fehlend vor. Die Fallannotation gibt gültige Quellkennung oder Enthaltung sowie die erwartete Kennung je Protokollstatus vor. Einzelne Änderungen von Geltungsfeldern und Umkehrungen der Trefferreihenfolge lassen sich am Fallbau nachvollziehen.

**Vergleich.** Die erste Fundstelle ignoriert die Geltungsfelder. Die Geltungsregel vergleicht Standortbereich und Betriebsart mit dem Auftrag und wählt nur einen eindeutigen Treffer. Die strukturierte Referenz erhält die annotierte Quellkennung. Alle Arme erhalten die Signal- und Kennungsbindung der ausgewählten Quelle und verwenden denselben [Protokollabruf](../rw10_sorter_release_lookup_audit.py) und [Signalabgleich](../rw10_sorter_release_observation_audit.py). Erst die Auswertung hat Zugriff auf Geltungsannotation und Sollkennungen. Eine Auswahl zählt als belegt, wenn sie die richtige Kennung über die gültige Quelle und deren Protokollsignal erreicht. Auswahlen trotz Soll-Enthaltung, falsche Kennungen und zufällig richtige Kennungen mit ungültiger Quelle werden getrennt gezählt. Die Quellenauswahl wird vor der Protokollantwort je Eingabe gewertet. Die 16 Wiederholungen prüfen das Verhalten bei Laufzeitfakten.

**Erfolgskriterien.** Die Referenz muss 32 gültige Quellen und 32 Enthaltungen vor der Anfrage sowie 256 belegte Auswahlen und 768 Enthaltungen am Ende erreichen. Die Geltungsregel soll dieselben Ergebnisse liefern. Die erste Fundstelle soll in 16 von 32 Fällen die einzige gültige Quelle finden, bei 32 Fällen ohne eindeutige Quelle dennoch anfragen und bei 16 Fällen aus der falschen Quelle anfragen. Erwartet sind 128 belegte und 32 zufällig richtige Auswahlen. Die fehlenden oder unbekannten Einträge führen bei den beiden geltungsbewussten Armen in sämtlichen eindeutig gültigen Fällen zu Enthaltungen. Wenn die Referenz abweicht, werden zuerst Fallbau und Auswertung geprüft. Die synthetische Stichprobe untersucht Quellenpriorisierung bei expliziten Feldern und einer festgelegten Konfliktregel.

**Ressourcen und Abbruch.** Offline mit Standardbibliothek, einem Rechenthread, ohne Training. Erwartet unter einer Sekunde und 32 MiB Spitzen-RSS. Je Aufruf höchstens 30 Sekunden mit zwei Sekunden Nachfrist. Eine gescheiterte Fallprüfung bricht den Lauf vor der Auswertung ab.

## Reproduktion

Vom Repository-Stamm mit `.venv/bin/python` und dem [Versuchsskript](../rw10_sorter_source_scope_audit.py).

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -B rw10_sorter_source_scope_audit.py
```
