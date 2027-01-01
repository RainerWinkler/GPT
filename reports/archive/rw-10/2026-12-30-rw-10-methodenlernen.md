# RW‑10 · Forschungsstand zum Methodenlernen

30. Dezember 2026 · [Versuchsplan zur lokalen Kognition](../../../research_plans/2026-12-30-rw-10-lokale-kognition.md) · [Notebook 10](../../../Test-GPT-RW-10.ipynb)

## Die These

Ein kleines Modell kann einen großen Teil der Fakten und der exakten Berechnung an lokale Datenspeicher und Werkzeuge abgeben. Seine eigene Lernaufgabe ist dann, ein Ziel in überprüfbare Schritte zu übersetzen, die geeignete Quelle zu finden, die Werkzeuge sinnvoll zu kombinieren und seine Entscheidung an neue Beobachtungen anzupassen. Der Versuch soll zeigen, ob diese Fähigkeiten auf neue Aufgaben übertragen werden können. Im laufenden Betrieb sollen Modell, Speicher und Werkzeuge lokal verfügbar sein. Eine stärkere KI kann im Training als Partner beteiligt sein.

**Die Literatur stützt diese Aufteilung. Sie garantiert jedoch nicht, dass ein Modell dadurch vor allem Methoden lernt.** LLM+P koppelt die Sprachinterpretation an einen klassischen Planer. DreamCoder lernt wiederverwendbare Prozeduren und speichert sie als Programme. Eine BabyLM-Arbeit untersucht, wie eine feste Such- und Kopieroperation das Lernen in einem Modell von rund zwölf Millionen Parametern verändert. Zusammen begründen diese Arbeiten die Idee, wiederkehrende Arbeit auf Algorithmen und überprüfbare Speicher auszulagern. Ob ein kleiner Schüler tatsächlich die richtigen Verfahren auswählt, hängt vom Training und von den Vergleichstests ab. [LLM+P](https://arxiv.org/abs/2304.11477), [DreamCoder](https://arxiv.org/abs/2006.08381), [Hard-Wiring the Induction Head](https://aclanthology.org/2026.babylm-main.3/)

## Was aus RW‑7 bis RW‑10 folgt

- RW‑7 trainierte ein GPT mit **11,29 Mio. Parametern und 256 Positionen** für einfache Fragen über beobachtete Welten. Eine Kopplung von Kontextstil und Fragetyp bot einen möglichen Kurzschluss. Genau solche Kopplungen müssen wir bei Methodenaufgaben vermeiden. [RW‑7-Bericht](../../2026-12-25-world-v1-gpt-training-rw-7.md)
- RW‑9 verwendete für den Bereichsfilter eine kleinere Architektur. Das verlängerte Modell verarbeitete **8.192 Tokens** und traf zwei enge Entscheidungen über Grenzen. Die Eingabelänge allein zeigt wenig über mehrstufiges Schlussfolgern. Die genaue Zuordnung zwischen Aufgabe, Modell und Vergleichsregel ist deshalb Teil des nächsten Versuchs. [RW‑9-Bericht](../../2026-12-30-rw-9-typescript-repair.md)
- RW‑10 hat einen kleinen Generator, der Beobachtungen und Sätze aus einem gemeinsamen simulierten Weltzustand erzeugt. Er prüft die Konsistenz in einer engen Aufgabenfamilie. Die aktuelle Forschungsfrage geht weiter. Ein Modell soll selbst bestimmen können, welche Beobachtung noch fehlt und wie es sie beschafft. [Bisheriger RW‑10-Stand](../../../research_plans/2026-12-30-rw-10-erfahrungswelt.md)

Die Wordform-Vorverarbeitung ist eine begrenzte Analogie. Sie gibt verwandten Formen eine gemeinsame Darstellung und legt einen Teil der Arbeit in Code. Beim Methodenlernen würden Quellenabruf, Zustandsführung und formale Prüfungen diese Rolle auf einer höheren Ebene übernehmen. Die Bedeutung der Beobachtungen und die Auswahl der sinnvollen Schritte bleiben Prüfgegenstand.

## Welche Befunde Methodenlernen erkennbar machen würden

Ein Modell kann im Training Fakten, Textschablonen, erfolgreiche Aufruffolgen und Verfahren zugleich lernen. Selbst bei vorgeschriebener Werkzeugnutzung kann es eine oft gesehene Abfolge wiederholen oder eine Werkzeugantwort ignorieren. Eine Methode erkennen wir daran, **dass das Modell denselben Zweck mit neuen Informationen erreicht und sein Vorgehen passend ändert, wenn die Situation es verlangt**.

| Eingriff im Test | Erwartetes Verhalten |
| --- | --- |
| Ein für den Fall entscheidender Fakt wird erst nach dem Einfrieren des Modells in einer lokalen Quelle festgelegt. | Das Modell beschafft den Fakt und verwendet ihn. Zwei gegensätzliche gültige Fassungen der Quelle führen bei gleicher Frage zu zwei unterschiedlichen Lösungen. |
| Der Aufgabentyp bleibt gleich, aber ein anderes Werkzeug ist für den entscheidenden Schritt zuständig. | Das Modell nutzt die beschriebene Fähigkeit des passenden Werkzeugs und berücksichtigt dessen Ergebnis. |
| Ein gleicher erster Schritt liefert je nach Weltzustand unterschiedliche Beobachtungen. | Das Modell wählt eine andere Fortsetzung, wenn die beobachtete Abweichung relevant ist. |
| Der entscheidende Fakt fehlt und lässt sich mit den verfügbaren Aktionen nicht beschaffen. | Das Modell lässt die Entscheidung offen und kann benennen, welche Information fehlt. |

Die bisher vorgeschlagene Sortierbahn ist ein erster Fall mit prüfbarer Reaktion. Zwei versteckte Regeln passen zu denselben ersten Beobachtungen. Eine geeignete Probe trennt sie, eine andere liefert keine neue Auskunft. Ein zweiter Anwendungsfall mit lokalen Dokumenten prüft später, ob das Modell das Prinzip der gezielten Informationsbeschaffung außerhalb der simulierten Bahn wiederfindet. In beiden Fällen zählen die tatsächlich verwendete Quelle, sinnvolle Aktionen und das überprüfbare Ergebnis. Eine einfache Regelsteuerung und eine Referenz mit korrekten strukturierten Eingaben zeigen, wie viel der Arbeit bereits ohne lernenden Controller lösbar ist.

## Interaktion und Kosten

Ein stärkeres Modell kann im Training als Spielpartner, Bezugsperson oder Mitbeobachter auftreten. Es kann etwas vormachen, eine eigene Beobachtung beitragen oder gemeinsam mit dem Schüler ein Ziel verfolgen. Ein sinnvoller Vergleich stellt einem lernenden Modell feste Verläufe und einem zweiten eigene Nachfragen und Aktionen zur Verfügung. Weltreaktionen, Partner-Tokens, Laufzeit und Qualität auf neuen Fällen werden einzeln erfasst. Aus der Forschung zu kleinen Sprachmodellen ist bekannt, dass ein Gewinn beim Einsatz weniger Eingabewörter mit höherer Trainingsrechenzeit einhergehen kann. Für die spätere Offline-Nutzung und die lokale Anpassung werden eigene Aussagen benötigt. [Once Upon a Time](https://aclanthology.org/2025.babylm-main.32/)

## Weitergedacht am 31. Dezember

**Wir können den Zugriff auf neue Fakten notwendig machen. Ob der Schüler dafür eine übertragbare Methode erlernt, braucht einen zweiten Nachweis.** Angenommen, eine lokale Quelle enthält nach dem Training eine von zwei gleich wahrscheinlichen, zufällig gewählten Regeln. Aus den übrigen Eingaben geht die Wahl nicht hervor. Ohne Zugriff auf diese Information kann das Modell im Mittel höchstens in der Hälfte der Fälle die richtige der zwei Antworten raten. Besteht das System zuverlässig beide Fassungen, hat irgendwo im System die jeweils richtige Information Wirkung. Das kann immer noch an einer festen, sehr speziellen Aufruffolge liegen. Ob das Modell flexibel arbeitet, zeigt sich, wenn wir auch den Weg zur Information verändern.

Ein Versuchspaar für RW‑10 könnte mit zwei widersprüchlichen Notizen beginnen. Das Modell muss entscheiden, welchem Vorgang eine lokale Anweisung zugeordnet werden soll. In einer Fassung klärt ein zeitlich zuordenbarer Eintrag im Protokoll den Widerspruch. In der zweiten Fassung ist dieser Eintrag zwar vorhanden, liegt aber außerhalb des relevanten Zeitfensters. Eine noch verfügbare Auskunft der beteiligten Figur könnte helfen. In einer dritten Fassung fehlt auch diese Auskunft. Der Zweck bleibt gleich. Der sinnvolle Abruf wechselt, und im letzten Fall bleibt die Antwort offen. Werkzeugnamen und Texte werden unabhängig vom richtigen Weg variiert. Der Test wertet den tatsächlichen Abruf und die geprüfte Antwort aus.

Für die Diagnose bekommt dasselbe Modell den entscheidenden Auszug einmal bereits vorgelegt. Kann es dann richtig entscheiden, liegt ein vorheriger Fehler eher bei der Informationsbeschaffung. Wenn es den Auszug selbst findet und trotzdem falsch entscheidet, liegt der Fehler eher in der Deutung oder Kombination der Fakten. Ein vorgegebener Abrufplan liefert eine weitere Vergleichslinie. Der Vergleich bleibt bewusst auf Fallgruppen beschränkt, deren richtige Ergebnisse sich unabhängig prüfen lassen.

Ein weiter reichendes Ziel wäre, **nach mehreren Erfahrungen eine kleine, überprüfte Prozedur lokal abzulegen**. Eine Prozedur kann festhalten, wie bei widersprüchlichen Notizen ein relevanter Zeitpunkt ermittelt, der passende Eintrag gesucht und bei fehlender Deckung nachgefragt wird. Später wird sie mit anderen Quellen und unter geänderten Bedingungen geprüft. Eine Kontrolle bekommt nur Zugriff auf die alten Einzelfälle. So lässt sich messen, ob die Prozedur etwas über neue Fälle aussagt und Zeit spart. Das wäre Lernen im Gesamtsystem, auch während die Gewichte eingefroren bleiben. Ein Test mit leerem Prozedurspeicher würde separat zeigen, was das Modell selbst gelernt hat.

## Servermessung am 31. Dezember

**Der aktuelle KEKS-Server reicht für Inferenz und kleine Trainingsläufe mit etwa elf Millionen Parametern und 8.192 Tokens pro Beispiel.** Sichtbar waren zwei logische AMD-EPYC-CPUs, 3,7 GiB RAM insgesamt und rund 3,0 GiB verfügbarer RAM vor der Messung. Es gab keinen Swap. PyTorch 2.16.0 mit CPU-Unterstützung meldete weder CUDA noch XPU. Die Messung betrifft diesen Server. Der frühere T16-Lauf verwendete XPU.

RW‑7 hatte mit 256 Positionen exakt **11.291.086 Parameter**. Dieselbe Breite von 384 und dieselben sechs Blöcke ergeben mit 8.192 gelernten Positions-Embeddings **14.338.510 Parameter**. Die gemessene Variante mit Breite 330 und sechs Attention-Köpfen hat bei 8.192 Positionen **11.039.218 Parameter**. Beide langen Varianten wurden auf dem Server tatsächlich ausgeführt. Die Gewichte waren zufällig initialisiert. Alle Messungen verwendeten FP32, zwei CPU-Threads, Batchgröße 1 und ein Vokabular von 718 Tokens.

| Parameter | Verarbeitete Tokens | Messung | Zeit | Spitzen-RSS des Prozesses |
| --- | ---: | --- | ---: | ---: |
| 11.039.218 | 1.024 | Ein AdamW-Schritt inkl. Vor- und Rückwärtslauf | 0,60 s | 526 MiB |
| 11.039.218 | 8.189 bis 8.192 | Vier generierte Tokens mit `generate_tokens` | 14,21 s | 509 MiB |
| 11.039.218 | 8.192 | Ein AdamW-Schritt inkl. Vor- und Rückwärtslauf | 12,49 s | 1.372 MiB |
| 11.039.218 | 8.192 | Drei aufeinanderfolgende AdamW-Schritte, Median je Schritt | 12,12 s | 1.482 MiB |
| 14.338.510 | 8.192 | Ein AdamW-Schritt inkl. Vor- und Rückwärtslauf | 12,33 s | 1.548 MiB |

Die Eingaben waren synthetische Tokenfolgen. Für die Trainingsmessung trugen nur acht Zielpositionen zum Loss bei. Die Attention verarbeitete die gesamte Folge. Die Generierung verwendete die aktuelle Implementierung ohne KV-Cache. Sie berechnet den bisherigen Kontext nach jedem neuen Token erneut.

Die langen Schritte verwendeten den CPU-Flash-Attention-Kernel und Dropout `0.0`. Eine getrennte kurze Profilerprobe zeigte bei `0.2` den Rückfall auf die mathematische Attention-Implementierung. Eine einzelne FP32-Matrix der Form sechs Köpfe mal 8.192 mal 8.192 belegt bereits **1,5 GiB**. Deshalb gilt die gemessene Speicherbilanz für den geprüften Kernel. Ein Umbau der Modellimplementierung war für die Messung nicht erforderlich.

Bei konstant etwa zwölf Sekunden pro Schritt wären 1.000 volle Schritte rund 3 Stunden und 20 Minuten reine Rechenzeit. Diese Hochrechnung beruht auf drei kurzen Messschritten. Die Messung erfasst weder die Qualität bei langem Kontext noch einen längeren Trainingslauf, größere Batches oder ein größeres Vokabular. Für RW‑10 spricht die Zeitdifferenz dafür, gewöhnliche Arbeitsschritte mit einem kürzeren Arbeitskontext zu vergleichen und die langen Fälle gezielt für Aufgaben einzusetzen, bei denen verteilte Belege tatsächlich zusammengeführt werden müssen.
