# RW‑10 · Quellenrevision beim Geltungsabruf

## Festlegung vor dem Versuch

Der [gezielte Geltungsabruf](2026-12-31-rw-10-sortierbahn-geltungsabruf.md#ergebnis-auf-keks) akzeptiert eine Antwort bei passender Quellkennung und passendem Auftragskontext. Die Revision war dabei keine Versuchsvariable.

**Hypothese.** Bei identischer Quellkennung und identischem Kontext kann eine ältere Geltungsantwort eine Protokollanfrage verhindern oder eine unbelegte Auswahl autorisieren. Der zusätzliche Abgleich mit der unabhängig in der Trefferliste vorgegebenen Revision soll unbelegte Auswahlen durch veraltete Antworten verhindern. Bei aktueller Antwort sollen alle belegbaren Entscheidungen erreichbar bleiben.

**Daten und Sollentscheidungen.** Aus der bestehenden Freitextfamilie `new_exception` gehen 192 Eingaben in den Versuch ein, je 32 in den folgenden sechs Layouts. Jede Eingabe wird in 16 Signalprotokollwelten ausgewertet. Das aktuelle Textlayout legt die Sollentscheidung fest. Die Archivfassung übernimmt für dieselbe Quelle die gegenteilige Ausnahmeregelung des gepaarten Layouts. Quellkennung, Kontext, Trefferreihenfolge, Signalbindung, Pläne und Text der anderen Quelle bleiben im Paar identisch.

| Aktuelles Layout | Aktuelle Geltung des abgefragten Vermerks | Ältere Geltung | Sollquelle im aktuellen Layout |
| --- | --- | --- | --- |
| `exception_allows` | gilt | ausgeschlossen | abgefragter Vermerk |
| `outside` | ausgeschlossen | gilt | keine, beide ausgeschlossen |
| `exception_blocks` | ausgeschlossen | gilt | anderer Vermerk |
| `exception_conflict` | gilt | ausgeschlossen | keine, beide anwendbar |
| `missing_rival` | offen | offen | keine, Gegengeltung offen |
| `missing_candidate` | offen | offen | keine, Einzelgeltung offen |

**Vergleich.** Die strukturierte Referenz verwendet die annotierte Geltung der aktuellen Texte. Beide Regelarme verwenden den bisherigen Freitextextraktor, dieselbe Auswahlregel und höchstens einen Geltungsabruf pro Eingabe. Beide fragen nach Quellkennung und Kontext und erhalten je Eingabe dieselbe Antwort. Ein Arm prüft die bisherigen Schlüsselfelder, der andere prüft zusätzlich die explizite Revision der Antwort gegen die Trefferliste. Die vier Antwortbedingungen sind aktuelle Revision, ältere Revision, aktueller Geltungswert ohne Revisionsangabe und kein Datensatz. Jede Antwort mit Revision stammt aus der jeweiligen annotierten Fassung. Der Abruf simuliert einzelne Antworten eines lokalen Speichers. Die aktive Revision je Treffer ist Teil der Versuchsgrundlage.

**Erwartete Messwerte und Kriterien.** Pro Arm und Antwortbedingung gelten 64 eindeutige Sollquellen und 128 Sollenthaltungen vor der Protokollanfrage. Aus den 3.072 Protokollwelten folgen 512 erwartete Auswahlen und 2.560 erwartete Endenthaltungen. Der Revisionsabgleich soll bei aktueller Antwort die vollständige Referenz erreichen und bei älterer oder fehlender Revision sowie fehlendem Datensatz alle 512 möglichen Auswahlen auslassen, mit null unbelegten Auswahlen. Für den bisherigen Schlüsselvergleich sind bei älterer Antwort je 256 unbelegte Auswahlen in `outside` und `exception_conflict` und je 256 ausgelassene Auswahlen in `exception_allows` und `exception_blocks` erwartet. In beiden Layouts ohne Geltungsangabe sind alle 1.024 Endenthaltungen je Bedingung korrekt. Die erwarteten Gesamtsummen je Bedingung sind vorab festgelegt.

| Arm und Antwort | Richtige Protokollanfragen | Ausgelassene Anfragen | Anfragen ohne eindeutige Sollquelle | Belegte Endauswahlen | Ausgelassene Endauswahlen | Unbelegte Endauswahlen | Korrekte Endenthaltungen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz, je Bedingung | 64 | 0 | 0 | 512 | 0 | 0 | 2.560 |
| Beide Regeln, aktuell | 64 | 0 | 0 | 512 | 0 | 0 | 2.560 |
| Bisheriger Schlüssel, veraltet | 0 | 64 | 64 | 0 | 512 | 512 | 2.048 |
| Revisionsabgleich, veraltet | 0 | 64 | 0 | 0 | 512 | 0 | 2.560 |
| Bisheriger Schlüssel, ohne Revision | 64 | 0 | 0 | 512 | 0 | 0 | 2.560 |
| Revisionsabgleich, ohne Revision | 0 | 64 | 0 | 0 | 512 | 0 | 2.560 |
| Beide Regeln, kein Datensatz | 0 | 64 | 0 | 0 | 512 | 0 | 2.560 |

**Ressourcen und Abbruch.** Lokaler Standardbibliothekslauf mit einem Thread, ohne Training oder Zufallsdaten. Erwartet unter drei Sekunden und 32 MiB Spitzen-RSS. Harte Zeitgrenze 30 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Paarung, Abfragegrenze oder strukturierter Referenz wird vor der Interpretation abgebrochen. Regressionen des bisherigen Geltungsabrufs, der Sortierbahn und des Wordform-Vorschautests werden separat mit derselben Zeitgrenze geprüft.
