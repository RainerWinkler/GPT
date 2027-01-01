# RW‑10 · Ereignisfolge innerhalb eines Zitatblocks

## Festlegung vor dem Versuch

**Hypothese.** Der [Wortzählklassifikator](2026-12-31-rw-10-sortierbahn-zitatstatus-pilot.md) kann bei gleichen Zählvektoren pro Block keine beiden Fassungen eines Festlegungspaars richtig lösen. Eine Regel für die letzte wirksame Handlung sollte diese Paare bei garantierter chronologischer Satzfolge und bei eindeutigen Uhrzeiten desselben Tages vollständig lösen. Sie soll sich bei ungeklärter Chronologie enthalten. Zwei unabhängig formulierte Bezüge prüfen, wie weit die kleine Regel über die vorgegebenen Eingabeformen hinausreicht.

**Daten und Referenz.** Vier synthetische Festlegungsfamilien und zwei Kontrollfamilien. Jeder Block enthält eine Übernahme und einen Widerruf derselben Festlegung durch dieselbe Stelle. Nach der jeweils späteren Handlung gilt der Titel oder ist aufgehoben. Pro Festlegungsfamilie kommen in beiden Blockrahmen dieselben Wörter und Ziffernfolgen vor. Die Fassungen tauschen diese Rahmen zwischen den Titeln. Die Testachsen sind chronologische Satzfolge ohne Zeitwörter, Uhrzeit bei gleichbleibender Erwähnungsreihenfolge und zwei unterschiedliche textinterne Zeitbezüge. Bei den Kontrollfamilien ist ein Zitat zeitlich unentscheidbar und das andere erkennbar widerrufen. Die Unentscheidbarkeit beruht auf einer ausdrücklich ungeklärten Abfolge oder auf gleichen Zeitstempeln ohne Auflösung. Der Rahmen ohne Zeitangabe steht gemäß Versuchskonvention in chronologischer Folge, sofern der Text keine weitere Angabe macht. Die Sollstatus und ihre Begründungen werden von Hand im Korpus festgehalten. Der bisherige Sortierbahn-Abruf, die Titelprüfung sowie die 32 abhängigen Paarvarianten und die 16 Signalwelten pro Fassung bleiben erhalten.

**Vergleich.** Titelgeprüfte strukturierte Referenz, eingefrorene Geltungsregel, Wortzählklassifikator und einfache Folgeregel. Da der vorige Pilot keine Gewichte ablegte, werden seine beiden Arme mit den bisherigen 72 Eingaben, je drei Startwerten und unveränderter Trainingsroutine reproduziert. Transfertexte dienen ausschließlich der Auswertung. Die Folgeregel akzeptiert genau zwei von der bisherigen Satzregel erkannte Handlungen der zuständigen Stelle, je eine Übernahme und einen Widerruf. Ohne weitere Angabe gilt die Reihenfolge der beiden Sätze. Sind beide mit `Heute um HH:MM Uhr` versehen, gilt die spätere Uhrzeit, auch wenn sie zuerst genannt wird. Gleichstand, gemischte Kodierung oder zusätzliche Sätze lassen den Status offen. Die zwei anderen Zeitbezüge dienen der Prüfung dieser vorab begrenzten Regel. Die Eingabediagnose vergleicht zusätzlich die positionssensitiven Wortsequenzen vor der Wortzählung. Der bisherige Tokenisierer lässt Ziffern aus.

**Erfolgskriterien.** Die Referenz muss alle Paare lösen. Die vier Festlegungsfamilien müssen innerhalb jedes Paars identische Wortzählvektoren und entgegengesetzte Sollentscheidungen vor der Titelprüfung liefern. Ein deterministischer Klassifikator auf diesen Vektoren kann dann höchstens eine der zwei Rohentscheidungen pro Paar treffen. Bei unverändertem Antwortvorschlag kann er auch das titelgeprüfte Paar nicht vollständig lösen. Die Folgeregel soll beide vorab unterstützten Festlegungsfamilien und beide Kontrollfamilien vollständig lösen, ohne unbelegte Endauswahl. Primäre Messwerte sind vollständige Rohpaare und titelgeprüfte Paare je Familie. Zusätzlich zählen richtige und unbelegte Bindungen, belegte und unbelegte Endauswahlen, ausgelassene belegbare Auswahlen und richtige Enthaltungen. Eine Referenzlücke bei den übrigen Zeitbezügen ist Anlass für weitere Tests an getrennten Textfamilien. Eine eng formulierte Zusatzregel kann die Lücke ebenfalls erklären.

**Ressourcen und Abbruch.** Lokaler CPU-Lauf mit einem Rechen- und einem Interop-Thread. Sechs sequenzielle kurze Fits wie im Vorversuch, keine Gewichtsdateien. Erwartet unter 15 Sekunden und 512 MiB Spitzen-RSS. Harte Zeitgrenze 60 Sekunden plus zwei Sekunden Nachfrist. Eine fehlerhafte Paar-, Titel- oder Referenzprüfung stoppt den Lauf vor dem Training. Modell- und Regelfehler werden ausgewertet. Wiederholung mit zweitem Python-Hash-Seed dient der Reproduktionsprüfung.

## Vorprüfung

Der [Korpus](../../2027-01-01-rw-10-sortierbahn-ereignisfolge.json) fixiert die sechs Textfamilien, Sollstatus und Begründungen. Der [Auswerter](../../../rw10_sorter_quote_order_audit.py) bestätigte die Titel- und Paarinvarianten für 48 verschiedene Passagen und 192 Paare. Die strukturierte Referenz löste alle 128 Festlegungs- und 64 Kontrollpaare mit 512 belegten und null unbelegten Endauswahlen. In allen 128 Festlegungspaaren stimmen die Wort- und Zahlzählungen pro Block überein. Im Fachchronometer stimmen bei 32/32 Paaren zusätzlich die Wortsequenzen nach der bisherigen Tokenisierung überein. Das Tauschen der Uhrzeiten ändert dort nur Ziffern. Der Referenzlauf dauerte 3,17 s bei 309.052 KiB Spitzen-RSS. Korpus-SHA-256 `83babccc006d0933200f9def8949cf0adb183e30d97a92d721f6a99dcfcfb79f`.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_quote_order_audit.py --validate-only
/usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 60s .venv/bin/python -Bu rw10_sorter_quote_order_audit.py
```

## Hauptlauf auf KEKS

Korpus, Auswerter und Erfolgskriterien wurden vor dem Hauptlauf in `abedac8` gesichert. Pro Arm und Startwert wurden 384 Fassungen in 6.144 Signalwelten ausgewertet. Jede Fassung löste genau einen gezielten Klarstellungsabruf aus. Einschließlich der sechs Fits dauerte der Lauf 3,31 s bei 325.200 KiB Spitzen-RSS. Beide Lernarme mit je 3.750 Parametern reproduzierten für alle drei Starts 72/72 richtige Trainingsentscheidungen. Die Prüfung bestätigte bei allen 128 Festlegungspaaren identische Modelleingaben.

| Arm | Satzfolge und Uhrzeit / 64 | Andere Zeitbezüge / 64 | Kontrollen / 64 | Richtige / unbelegte Bindungen | Belegte / unbelegte Endauswahlen | Ausgelassene belegbare Auswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Titelgeprüfte Referenz | 64 | 64 | 64 | 128 / 0 | 512 / 0 | 0 |
| Eingefrorene Geltungsregel | 0 | 0 | 64 | 0 / 0 | 0 / 0 | 512 |
| Regel für die letzte Handlung | 64 | 0 | 64 | 64 / 0 | 256 / 0 | 256 |
| Reine Ziellabels, je Start | 0 | 0 | 64 | 0 / 0 | 0 / 0 | 512 |
| Ziel- und Statuslabels, je Start | 0 | 0 | 64 | 0 / 0 | 0 / 0 | 512 |

Die Rohpaarzahlen stimmen für alle Arme mit den titelgeprüften Paarzahlen überein. Beide Lernarme enthielten sich in jeder der 256 Festlegungsfassungen und jeder der 128 Kontrollfassungen. Der theoretisch erreichbare Wert von höchstens einer richtigen Rohentscheidung je Festlegungspaar setzt voraus, dass das Modell einen Titel wählt. Die im Pilot verwendeten zusätzlichen Statuslabels ändern die Wortzählrepräsentation nicht. Die 32 Wortsequenz-Kollisionen im Fachchronometer zeigen eine zweite Grenze des bisherigen Tokenisierers. Auch ein reihenfolgesensitives Modell braucht dort die Ziffern oder daraus geparste Zeitwerte.

Die einfache Folgeregel erfüllte das vorab festgelegte Kriterium. Sie löste 32/32 Paare im Weichenjournal und 32/32 im Fachchronometer. Beide Kontrollfamilien ergaben je 64/64 richtige Enthaltungen bereits bei der Rohzuordnung. In der Pultabschrift und im Fachberatungsbogen ließ die Regel alle 128 Fassungen offen. Die fehlenden 256 belegbaren Auswahlen verteilen sich gleichmäßig auf beide Familien. Dieser Abstand misst die fehlende Unterstützung zweier konkreter Zeitbezüge. Die 32 Varianten pro Familie teilen dieselben Rahmen und erlauben keine Schätzung für reale Dokumente. Die Satzfolgeregel beruht auf der garantierten Chronologie unmarkierter Meldungen in diesem Versuch.

## Wiederholung und Regressionen

Bei `PYTHONHASHSEED=1` war die Standardausgabe des Hauptlaufs identisch. Die Wiederholung benötigte 3,39 s bei 325.100 KiB Spitzen-RSS. Das eingefrorene Geltungsaudit bestand mit 480 Paaren in 0,30 s. Alle 23 Sortierbahntests und 14 Wordform-Vorschautests bestanden in 0,07 s beziehungsweise 0,04 s.

```bash
timeout -k 2s 30s .venv/bin/python -B rw10_sorter_quote_validity_audit.py
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
```

## Folgerung

Gezielt variiert wurde die Zuordnung von Handlungen zur Zeit. Bei eindeutig strukturierten Angaben genügte eine kleine Regel. Ein anschließender Versuch kann die zwei übrigen Familien als Entwicklungsbeispiele für getrennte Ereigniserkennung und Chronologieauflösung verwenden. Dafür neue, vorab annotierte Familien mit vorwärts und rückwärts genannten Ereignissen, umformulierter Zeitrelation sowie fehlenden oder widersprüchlichen Relationen zurückhalten. Auf diesen zunächst strukturierte Ereignisse mit einer kleinen Ordnungsregel und deren Textvarianten vergleichen. Der mögliche Beitrag eines Modells liegt dann in der Extraktion von Ereignissen und Zeitrelationen aus Text. Ein Lernpilot ist sinnvoll, wenn dort auf zurückgehaltenen Formulierungen eine relevante Lücke bleibt und die Eingabe Reihenfolge und Zahlen erhält.
