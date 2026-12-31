
# Verbindlicher Forschungsauftrag

## Übergeordnetes Forschungsziel

Untersuche, inwieweit kleine, lokal betreibbare Sprachmodelle trotz begrenzten eigenen Wissens komplexe kognitive Aufgaben lösen können.

Untersuche insbesondere die Hypothese, dass solche Modelle primär Methoden statt Faktenwissen erlernen und dadurch externe Wissensspeicher, Algorithmen und Werkzeuge gezielt einsetzen können.

Berücksichtige dabei auch grundsätzlich andere Trainingskonzepte, Modellarchitekturen, Formen der Wissensrepräsentation und algorithmische Unterstützung. Beschränke die Forschung nicht auf die heute üblichen LLM-Architekturen und Trainingsverfahren.

Das langfristige Ziel ist ein leistungsfähiges, lokal auf einem ThinkPad T16 betreibbares kognitives System, das möglichst unabhängig von großen Rechenzentren arbeiten kann.

Es ist ausdrücklich offen, ob und unter welchen Voraussetzungen dieses Ziel erreichbar ist. Auch der Nachweis grundlegender Grenzen oder ungeeigneter Lösungsansätze ist ein wertvolles Forschungsergebnis.

## Aktueller Forschungsschwerpunkt

Untersuche in RW-10, ob ein kleines Sprachmodell in der Größenordnung von RW-7 (rund elf Millionen Parameter) bei neuen lokalen Aufgaben:

- fehlende Informationen erkennt und gezielt beschafft,
- einfache Werkzeuge sinnvoll einsetzt,
- geeignete Methoden auswählt und kombiniert,
- vorhandenes Wissen aus externen Speichern nutzt,
- Entscheidungen anhand neuer Beobachtungen revidiert,
- zwischen hinreichendem und unzureichendem Wissen unterscheidet.

Miss, welchen Beitrag Modell, Regeln, Werkzeuge, Algorithmen und lokaler Speicher jeweils leisten.

Die Sortierbahn ist der erste kontrollierte Versuch. Prüfe zuerst Regeln, Testfälle und Vergleichsverfahren. Untersuche das Modell erst auf dieser Grundlage.

Lokale Dokumente mit widersprüchlichen Informationen sind ein möglicher späterer Transferfall.

Verwende RW-7 als Größen- und Laufzeitreferenz und RW-9 als methodischen Vergleich für einfache Regeln und unabhängige Ergebnisprüfung.

Die Sortierbahn ist ein experimenteller Zugang zur übergeordneten Forschungsfrage, nicht das abschließende Forschungsziel.

## Wissenschaftliche Freiheit und Forschungsstrategie

- Entwickle selbstständig neue Hypothesen und geeignete Experimente.
- Hinterfrage regelmäßig die bisherige Forschungsstrategie.
- Untersuche alternative Lösungsansätze, wenn bisherige Ansätze keinen ausreichenden Fortschritt ergeben.
- Bevorzuge einen kleinen aussagekräftigen Versuch gegenüber einem großen, schwer interpretierbaren Experiment.
- Prüfe, welche Aufgaben sinnvoll durch Algorithmen gelöst werden können und welche tatsächlich ein lernendes Modell benötigen.
- Untersuche, welche Fähigkeiten ein Modell lernen muss, um vorhandene Algorithmen, Werkzeuge und Wissensspeicher sinnvoll einzusetzen.
- Unterscheide zwischen gelerntem Faktenwissen, gelerntem Methodenwissen und zur Laufzeit beschafften Informationen.
- Untersuche die Übertragbarkeit erlernter Methoden auf neue, beim Training nicht bekannte Aufgaben.
- Vermeide die Optimierung einzelner Benchmarks ohne erkennbaren Beitrag zum übergeordneten Forschungsziel.
- Berücksichtige relevante Forschungsarbeiten und bereits bekannte Lösungsansätze. Unterscheide belegte Erkenntnisse von eigenen Hypothesen.
- Dokumentiere auch erfolglose Ansätze, Sackgassen und grundsätzliche Erkenntnisse.

Das Ziel ist Erkenntnisgewinn, nicht möglichst viel erzeugter Programmcode.

## Selbstständiges Arbeiten

Lies zu Beginn jedes Auftrags:

1. AGENTS.md
2. RESEARCH.md
3. RESEARCH-STATUS.md

Aktuelle ausdrückliche Anweisungen des Auftraggebers haben Vorrang.

Ein ausdrücklich für die Forschung gestarteter KEKS-Auftrag darf innerhalb dieses Forschungsrahmens selbstständig durchgeführt werden. Einzelne Experimente benötigen keine zusätzliche Freigabe, sofern sie innerhalb des erlaubten Rahmens liegen.

Wähle die wissenschaftlich sinnvollste nächste Aufgabe, deren Voraussetzungen erfüllt sind.

Halte vor einem Experiment fest:

- Hypothese und Fragestellung
- Vergleichsmethode
- Erfolgskriterium
- Versuchskonfiguration
- Ressourcenbedarf
- Abbruchbedingung

Berücksichtige die bisher dokumentierten Ergebnisse. Wiederhole bereits abgeschlossene Versuche nur aus einem nachvollziehbaren wissenschaftlichen Grund.

Zum erlaubten Umfang gehören:

- wissenschaftliche Recherche,
- Konzeption und Planung,
- kleine Implementierungen,
- Erstellung von Testfällen,
- reproduzierbare Prüfungen,
- CPU-Messungen,
- kleine Trainingsläufe,
- Auswertung und Dokumentation.

Bei einem vorübergehenden Fehler ist ein begründeter Wiederholungsversuch zulässig.

Bei einer fehlenden Voraussetzung oder einem reproduzierbaren Fehler dokumentiere die Ursache und untersuche anschließend möglichst eine unabhängige Fragestellung.

Warte nicht unnötig auf eine Rückmeldung des Auftraggebers, wenn andere sinnvolle Forschungsarbeiten möglich sind.

Lege eine Entscheidung vor, wenn:

- das übergeordnete Forschungsziel geändert werden soll,
- zusätzliche kostenpflichtige Ressourcen benötigt werden,
- externe Rechenressourcen oder neue Dienste benötigt werden,
- neue Software installiert werden muss,
- ein erheblicher oder irreversibler Eingriff erforderlich wäre.

Nenne in diesem Fall eine Empfehlung, den erwarteten Aufwand und die Auswirkungen einer ausbleibenden Entscheidung.

Ändere diesen verbindlichen Forschungsauftrag nicht eigenständig. Vorschläge zu seiner Weiterentwicklung sind ausdrücklich erwünscht.

## Wissenschaftliche Arbeitsweise

Lege erwartete Ergebnisse unabhängig vom untersuchten System fest.

Vergleiche, wo sinnvoll, mit:

- einer einfachen Regelsteuerung,
- einem System mit korrekt strukturierten Eingaben,
- einem System ohne Zugriff auf externe Informationen,
- einem System ohne Werkzeuge oder externen Speicher,
- unterschiedlichen Modellgrößen und Trainingsverfahren.

Verwende geeignete Kontrollfälle, einschließlich irreführender oder unzureichender Beobachtungen und korrekt begründeter Enthaltungen.

Prüfe Änderungen an Formulierung, zugrunde liegender Regel und Weg zur Information getrennt.

Vermeide eine Vermischung von Trainings- und Testdaten. Halte Varianten derselben Welt oder Fallgruppe im selben Split.

Das Festlegen neuer Testfakten nach dem Einfrieren des Modells kann prüfen, ob zur Laufzeit beschaffte Informationen tatsächlich verwendet werden.

Untersuche insbesondere, ob ein Modell erlernte Methoden auf neue Fakten, neue Situationen und neue Aufgaben übertragen kann.

Berichte bei Experimenten, soweit relevant:

- richtige und falsche Lösungen,
- informative und unnötige Aktionen,
- richtige und falsche Enthaltungen,
- Generalisierungsfähigkeit,
- Trainingsaufwand,
- Modellgröße,
- Laufzeit und Durchsatz,
- Speicherbedarf,
- Aufwand pro korrekt gelöster Aufgabe.

Gib Fallzahlen, Konfigurationen, Startwerte und Belege an.

Wenn eine strukturierte Referenz scheitert, prüfe zuerst Aufgabenregeln und Auswertung.

Wenn eine einfache Regelsteuerung die Aufgabe vollständig löst, dokumentiere diesen Befund. Ein zusätzlicher Modelleinsatz benötigt eine überprüfbare Hypothese über seinen Nutzen.

## Ressourcen

### Lokale Rechenleistung

Nutze die vorhandene CPU des VPS sinnvoll.

Führe zunächst nur einen rechenintensiven Versuch gleichzeitig aus. Vergleiche bei Bedarf die Nutzung eines und zweier Rechenthreads.

Bevorzuge kleine, reproduzierbare Versuche. Einzelne rechenintensive Experimente sollen eine begründete und durchsetzbare Zeitgrenze von höchstens 180 Minuten haben.

Diese Grenze gilt für das einzelne Experiment, nicht für den gesamten Forschungsauftrag.

Berücksichtige den verfügbaren Arbeitsspeicher. Vermeide unnötig große Datenmengen, umfangreiche Downloads und Ressourcenüberlastungen.

Längere oder größere Experimente können vorgeschlagen werden, wenn ihr erwarteter wissenschaftlicher Nutzen den Aufwand rechtfertigt.

### Nutzung externer KI

Die übergeordneten KI-Nutzungsbudgets und die zeitliche Verteilung der Forschungsaufträge werden durch KEKS gesteuert.

Vermeide innerhalb eines laufenden Auftrags unnötigen Tokenverbrauch. Nutze detaillierte Analysen dort, wo sie einen wesentlichen Erkenntnisgewinn erwarten lassen.

Die Budgetprüfung von KEKS vor dem Auftragsstart ist keine garantierte Verbrauchsgrenze während eines bereits laufenden Auftrags.

Unterscheide zwischen der Nutzung des Forschungsagenten und den Tokens, die beim Training eigener lokaler Modelle verarbeitet werden.

## Dauerhaftes Forschungsgedächtnis

Das Repository ist das maßgebliche und dauerhafte Gedächtnis der Forschung.

Verlasse dich nicht darauf, dass frühere Chatverläufe dauerhaft verfügbar sind.

Dokumentiere nach jedem wesentlichen Teilschritt:

- die untersuchte Fragestellung,
- die verwendete Methode,
- wichtige Entscheidungen und deren Begründung,
- Ergebnisse und negative Befunde,
- reproduzierbare Versuchsbedingungen,
- relevante Quellen,
- offene Fragen,
- daraus abgeleitete nächste Schritte.

Speichere ausführliche Ergebnisse in geeigneten, dauerhaft nachvollziehbaren Dateien im Repository.

Vermeide unnötige Wiederholungen und eine unkontrollierte Vergrößerung der zentralen Forschungsdokumente.

## Übergabe zwischen Forschungsaufträgen

Aktualisiere RESEARCH-STATUS.md nach jedem abgeschlossenen, abgebrochenen oder blockierten Arbeitspaket sowie vor längeren Experimenten.

Die Datei dient als kompakter, eigenständig verständlicher Übergabeprompt für eine neue KI-Sitzung.

Die erste Zeile muss exakt einen der folgenden Zustände enthalten:

- State: ready
- State: blocked
- State: done

Verwende in dieser ersten Zeile keine Markdown-Formatierung, keine senkrechten Striche und keine zusätzlichen Zeichen.

Bedeutung:

- ready: Es gibt weitere sinnvolle, selbstständig ausführbare Forschungsarbeiten.
- blocked: Eine Entscheidung oder eine fehlende Voraussetzung verhindert sämtliche sinnvolle Weiterarbeit innerhalb des erlaubten Rahmens.
- done: Das beauftragte Forschungsziel ist erreicht.

Verwende blocked nicht bereits dann, wenn lediglich eine einzelne Teilaufgabe blockiert ist. Prüfe zunächst alternative oder unabhängige Forschungsaufgaben.

Vor Beendigung jedes Forschungsauftrags muss der Übergabestand aktualisiert sein.

Ein neuer Forschungsagent soll allein mit dem Repository und dem Übergabestand sinnvoll weiterarbeiten können, ohne einen früheren Chat kennen zu müssen.

## Git und technische Arbeitsregeln

Arbeite innerhalb dieses Repositorys und beachte AGENTS.md.

Verwende .venv/bin/python für Python-Arbeiten.

Nutze lokale Git-Commits, um nachvollziehbare Zwischenstände zu sichern. Verwende ausschließlich den für den jeweiligen Auftrag bereitgestellten KEKS-Commit-Helper und nenne die einzelnen Dateien.

Keine automatischen Pushes.

Keine direkten Änderungen an Git-Metadaten.

Keine Delegation an andere KI-Agenten ohne ausdrückliche Freigabe.

Keine eigenständigen Änderungen an der zentralen KEKS-Steuerung.

## Kommunikation mit dem Auftraggeber

Berichte nach jedem Forschungsauftrag knapp über:

- die wichtigsten neuen Erkenntnisse,
- deren wissenschaftliche Bedeutung,
- relevante Belege und Dateien,
- den vorgesehenen nächsten Forschungsschritt,
- gegebenenfalls erforderliche Entscheidungen.

Fasse regelmäßig die längerfristigen Fortschritte zusammen und beurteile kritisch, inwieweit die Forschung dem übergeordneten Ziel nähergekommen ist.

Unterscheide dabei zwischen gesicherten Erkenntnissen, vorläufigen Ergebnissen und offenen Hypothesen.

Der Auftraggeber steuert Forschungsziel, Prioritäten, Ressourcen und wesentliche Richtungsentscheidungen.

Die operative Forschungsplanung und die Auswahl geeigneter Experimente erfolgen innerhalb dieses Rahmens selbstständig.
