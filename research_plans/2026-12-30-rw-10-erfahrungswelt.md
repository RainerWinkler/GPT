# RW‑10 · Trainingsdaten aus einer kleinen Erfahrungswelt

30. Dezember 2026 · [Notebook 10](../Test-GPT-RW-10.ipynb) · [Generator](../rw10_experiences.py)

## Die neue Richtung

Die Trainingsdaten beginnen mit einem Ereignis, das ein Kind im Alltag erleben könnte. Ein Ball wird weggeräumt, ein Tuch verdeckt einen Gegenstand oder eine Schachtel klopft beim Schütteln. Der Simulator bestimmt, was geschieht. Daraus entstehen zeitlich zusammengehörige Beobachtungen und Sätze. So lässt sich dieselbe Szene als Text, als Bildfolge oder als Kombination abbilden und auf Widersprüche prüfen.

Der [World-v1-Versuch](../reports/2026-12-25-dataset-generation-world-v1.md) erzeugte Wahrnehmungstexte bereits lokal. Fragen und Antworten kamen aus einem externen Sprachmodell. In RW‑10 sollen auch die Kerndaten für Fragen, Antworten und passende Gegenbeispiele direkt aus der Welt stammen. Für den ersten Versuch genügt eine diskrete Simulation mit Zuständen und Ereignissen.

## Wie die Kanäle zusammenhängen

- **Sehen.** Die Position des Kindes, die Blickrichtung und Verdeckungen bestimmen die sichtbaren Dinge. Textbeschreibung und optionales Bild kommen aus demselben Ausschnitt.
- **Sprache.** Bezugspersonen können etwas benennen, eine Handlung ankündigen, auf ein Ergebnis hinweisen oder nachfragen. Die Textengine wählt zum Ereignis und zum Wissen der Figur passende Satzmuster. Wörter und Satzbau lassen sich getrennt variieren, damit eine Formulierung keine Lösung verrät.
- **Geräusch und Tastsinn.** Ein Gegenstand in einer geschüttelten Schachtel kann im Modell der Welt klopfen und einen fühlbaren Stoß verursachen. Stille ist eine Beobachtung, wenn das Kind tatsächlich schüttelt. Wegschauen oder Weghören lässt einen Kanal zu diesem Zeitpunkt fehlen.
- **Empfinden.** Körperliche Empfindungen wie warm oder kalt können aus Kontakt und Material folgen. Gefühle wie Überraschung gehören später in den Zustand der Figur. Sie können durch unzutreffende Erwartungen entstehen, während dasselbe Ereignis für eine andere Figur erwartbar ist.

Der Textgenerator kombiniert Ereignisse, Wortschatz und grammatische Satzmuster. Das macht viele kontrollierte Varianten ohne API-Aufruf möglich. Sprachliche Breite entsteht erst mit weiteren Situationen, Gesprächszielen und unabhängig geschriebenen Formulierungen. Der Pilot arbeitet mit wenigen kurzen Sätzen.

## Der erste Versuch

Der Simulator legt einen Ball in eine von zwei feststehenden Schachteln und schließt beide Deckel. Der Pilot erzeugt dazu Textpaare als JSONL. Notebook 10 rendert die Momente mit sichtbarem Szenenzustand als RGB-Bilder. Wenn das Kind beim Einräumen wegschaut, entfällt das Bild für diesen Moment.

### Vier Bilder aus Notebook 10

Die Bilder stammen aus demselben Renderer wie die Notebook-Ausgabe. Jedes Original hat 128 × 80 Pixel und ist hier auf 256 × 160 Pixel vergrößert.

![Vor dem Einräumen liegt der rote Ball zwischen den beiden offenen Schachteln.](images/rw10-ball-mitte.png)

*Vor dem Einräumen liegt der Ball zwischen den beiden offenen Schachteln.*

![Der rote Ball ist in der linken offenen Schachtel sichtbar.](images/rw10-ball-links.png) ![Der rote Ball ist in der rechten offenen Schachtel sichtbar.](images/rw10-ball-rechts.png)

*Der Ball wird in einem Verlauf links und im anderen rechts eingelegt.*

![Zwei geschlossene Schachteln. Der rote Ball ist verdeckt.](images/rw10-schachteln-geschlossen.png)

*Nach dem Schließen ist das RGB-Bild in beiden Verläufen pixelgleich.*

### Beobachtungen und Sollantwort

In allen vier Bedingungen variiert der Generator Ballfarbe, Stimme und Frage. Beide tatsächlichen Ablageorte kommen vor. Das Schütteln ist eine vorgegebene Handlung. Geräusch und Tastsinn erscheinen als Textmeldungen.

| Bedingung | Verfügbarer Hinweis auf den Ort | Unterschiedliche Textpaare |
| --- | --- | ---: |
| Sehen | Der Ball ist beim Einräumen in einer offenen Schachtel sichtbar. | 36 |
| Sprache | Das Kind schaut beim Einräumen weg und hört, welche Schachtel die Bezugsperson nennt. | 36 |
| Schütteln | Klopfen und ein fühlbarer Stoß zeigen an, dass der Ball in der geschüttelten Schachtel liegt. Stille ohne Stoß weist nach der Simulatorregel auf die andere Schachtel. | 72 |
| Kein Ortshinweis | Das Kind schaut beim Einräumen weg und hört nur, dass der Ball weggeräumt wird. Beide Ablageorte bleiben möglich. | 18 |

In der Standarddemo von Notebook 10 liegt der rote Ball rechts und das Kind schüttelt links. Die Textmeldungen lauten „Es bleibt still“ und „Ich spüre keinen Stoß von innen“. Bei geschlossenem Deckel liefert also der Verlauf den Hinweis auf die rechte Schachtel.

Für die Sollantwort vergleicht der Generator den vollständigen beobachtbaren Verlauf mit beiden möglichen Welten. Passt genau eine, nennt er den Ablageort. Passen beide, lautet die Antwort „Das kann ich noch nicht sicher sagen“. Insgesamt entstehen 162 unterschiedliche JSONL-Paare, davon 72 mit „links“, 72 mit „rechts“ und 18 mit offener Antwort. Ein trainiertes Sprach- oder Bildmodell ist ein eigener Versuch.

Als erste Lernfrage bietet sich an, ob ein kleines GPT **den Ort aus wechselnden Beobachtungen erschließt und bei fehlender Information offenlässt**. Ein Test verwendet separat formulierte Fragen und zurückgehaltene Szenenvarianten. Alle Fassungen eines Verlaufs gehören beim Aufteilen zusammen. Besonders aussagekräftig sind Fälle mit gleichem Endbild und geändertem Verlauf sowie Gegenproben, bei denen nur der informative Kanal fehlt. Eine nächste Situation könnte den Ball unter einem Tuch verbergen oder zwei Schachteln nach dem Einräumen vertauschen. Beides erweitert die zeitlichen Zusammenhänge, die das Modell lernen kann.

## Ideen für spätere Versuche

| Idee | Aufgabe für das Modell |
| --- | --- |
| Unbekannte Maschine | Mit wenigen selbst gewählten Eingaben zwischen plausiblen Regeln unterscheiden. |
| Zeitstempel-Rätsel | Aus Protokollen mit verschieden gehenden Uhren einen Ablauf rekonstruieren und fehlende Belege anfordern. |
| Programm aus Beispielen | Textoperationen kombinieren und ein Beispiel wählen, das zwei mögliche Programme unterscheidet. |
| Gegenbeispiel bauen | Eine kleine Karte oder Liste konstruieren, die eine behauptete Regel widerlegt. |
| Roboter in einer Textwelt | Hindernisse untersuchen, Schalter betätigen und die Auswirkungen eigener Handlungen verfolgen. |
| Waage | Aus Bildern Gewichte vergleichen und eine Wägung wählen, die eine offene Frage klärt. |
| Inselatlas | Aus einer gezeichneten Karte vorhersagen, wohin Wasser fließt. |
| Täuschendes Diagramm | Eine Behauptung anhand von Achsen, Einheiten und Werten überprüfen. |
| Falsche Musterlösung | Den ersten ungültigen Rechenschritt finden und einen passenden Hinweis geben. |
| Lichtweg | Den Strahlverlauf nach einer Änderung an einer Spiegelanordnung vorhersagen und im Simulator prüfen. |
| Schulbuch als Korpus | Lehrtexte, Aufgaben mit Lösungen und eine Mischung daraus bei gleichem Trainingsbudget vergleichen. |
| Ablaufplanung | Abhängigkeiten, parallele Schritte und eine neue Verzögerung in einen revidierten Plan einarbeiten. |
| Datenimport | Prüfungen gezielt anfordern und einen fehlerhaften Import diagnostizieren. |
| Lagerzuteilung | Bestand und Ersatzartikel mehreren Bestellungen unter Beachtung gegenseitiger Einschränkungen zuordnen. |
| Listenabgleich | Abweichungen zwischen Listen auflösen und bei mehrdeutigen Positionen nachfragen. |
| Freigaberegeln | Regeln und Ausnahmen anwenden und für eine Entscheidung fehlende Fakten benennen. |
