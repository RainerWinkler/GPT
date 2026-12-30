# RW‑10 · Forschungsstand zum Methodenlernen

30. Dezember 2026 · [Versuchsplan zur lokalen Kognition](../research_plans/2026-12-30-rw-10-lokale-kognition.md) · [Notebook 10](../Test-GPT-RW-10.ipynb)

## Die These

Ein kleines Modell kann einen großen Teil der Fakten und der exakten Berechnung an lokale Datenspeicher und Werkzeuge abgeben. Seine eigene Lernaufgabe ist dann, ein Ziel in überprüfbare Schritte zu übersetzen, die geeignete Quelle zu finden, die Werkzeuge sinnvoll zu kombinieren und seine Entscheidung an neue Beobachtungen anzupassen. Der Versuch soll zeigen, ob diese Fähigkeiten auf neue Aufgaben übertragen werden können. Im laufenden Betrieb sollen Modell, Speicher und Werkzeuge lokal verfügbar sein. Eine stärkere KI kann im Training als Partner beteiligt sein.

**Die Literatur stützt diese Aufteilung. Sie garantiert jedoch nicht, dass ein Modell dadurch vor allem Methoden lernt.** LLM+P koppelt die Sprachinterpretation an einen klassischen Planer. DreamCoder lernt wiederverwendbare Prozeduren und speichert sie als Programme. Eine BabyLM-Arbeit untersucht, wie eine feste Such- und Kopieroperation das Lernen in einem Modell von rund zwölf Millionen Parametern verändert. Zusammen begründen diese Arbeiten die Idee, wiederkehrende Arbeit auf Algorithmen und überprüfbare Speicher auszulagern. Ob ein kleiner Schüler tatsächlich die richtigen Verfahren auswählt, hängt vom Training und von den Vergleichstests ab. [LLM+P](https://arxiv.org/abs/2304.11477), [DreamCoder](https://arxiv.org/abs/2006.08381), [Hard-Wiring the Induction Head](https://aclanthology.org/2026.babylm-main.3/)

## Was aus RW‑7 bis RW‑10 folgt

- RW‑7 trainierte ein GPT mit **11,29 Mio. Parametern und 256 Positionen** für einfache Fragen über beobachtete Welten. Eine Kopplung von Kontextstil und Fragetyp bot einen möglichen Kurzschluss. Genau solche Kopplungen müssen wir bei Methodenaufgaben vermeiden. [RW‑7-Bericht](2026-12-25-world-v1-gpt-training-rw-7.md)
- RW‑9 verwendete für den Bereichsfilter eine kleinere Architektur. Das verlängerte Modell verarbeitete **8.192 Tokens** und traf zwei enge Entscheidungen über Grenzen. Die Eingabelänge allein zeigt wenig über mehrstufiges Schlussfolgern. Die genaue Zuordnung zwischen Aufgabe, Modell und Vergleichsregel ist deshalb Teil des nächsten Versuchs. [RW‑9-Bericht](2026-12-30-rw-9-typescript-repair.md)
- RW‑10 hat einen kleinen Generator, der Beobachtungen und Sätze aus einem gemeinsamen simulierten Weltzustand erzeugt. Er prüft die Konsistenz in einer engen Aufgabenfamilie. Die aktuelle Forschungsfrage geht weiter. Ein Modell soll selbst bestimmen können, welche Beobachtung noch fehlt und wie es sie beschafft. [Bisheriger RW‑10-Stand](../research_plans/2026-12-30-rw-10-erfahrungswelt.md)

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
