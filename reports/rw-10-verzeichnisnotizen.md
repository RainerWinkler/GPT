# RW‑10 · Quellenbindung aus Verzeichnisnotizen

Kann das System anhand eines lokalen Quellenverzeichnisses erkennen, ob eine Verzeichnisnotiz einen Namen bestätigt, eine Bedingung formuliert, nur zitiert oder den Namen verneint?

## Bisheriger Befund

Eine eindeutig strukturierte Zerlegung löste alle 192 Festlegungs- und 1.216 Enthaltungspaare im geprüften Verzeichnis. Bei freien Notizen gewann die strenge Enthaltung gegenüber der Längenregel 512 belegte Endauswahlen ohne unbelegte. Der anschließende Klassifikator mit 672 Parametern gewann gegenüber der strengen Regel 1.024 belegte Endauswahlen und erzeugte zugleich 192 unbelegte Bindungen und 768 unbelegte Endauswahlen. Bei beiden Negationspaaren bildete er Bestätigung und Verneinung auf denselben Merkmalsvektor ab. Der Modellpilot verfehlte damit das vorab gesetzte Kriterium.

## Offene Frage und Weiterarbeit

Die Regel mit Aussageträger gewann 896 belegte Endauswahlen gegenüber der strengen Zuschreibungsregel ohne unbelegte Bindung oder Auswahl. Sie trennte die direkte Bestätigung von drei vorangestellten Wiedergaberahmen. Bei einem nachgestellten Rahmen enthielt sie sich. Die Widerspruchssperre mit Aussageträger verhinderte anschließend alle 512 unbelegten Endauswahlen aus gleichzeitig geltender Bestätigung und Verneinung. Mit einem vorgegebenen Namensregister ließen sich eindeutig fremde Verneinungen ausklammern. Das gewann 1.024 belegte Endauswahlen ohne unbelegte Bindungen oder Auswahlen. Im [Revisionsvergleich](#ergebnis-der-registerrevision) sicherte der Filter auf die aktive Revision denselben Zugewinn bei vorhandenen Archiveinträgen. Im [Dokumenttransfer](#ergebnis-des-dokumenttransfers) verlor die Textregel vier von acht belegbaren Auswahlen bei neuen Formulierungen. Der [Lernpilot](#ergebnis-des-lernpiloten) gewann zwei Auswahlen bei neuen Rahmen mit vertrauten Wörtern. Im [Wortregelvergleich](#ergebnis-des-wortregelvergleichs) traf der Lernarm dieselben Entscheidungen wie die Wortregel. Beide verfehlten die Wiedergaben ohne Signalwörter und gaben in drei Konflikten die Auswahl frei. Der [Teilsatzvergleich](#ergebnis-des-teilsatzvergleichs) isoliert den Beitrag der Signalzuordnung bei bekannten Grenzen. Offen bleibt zuerst die Erkennung der Teilsatzgrenzen aus Rohtext.

Der [Grenzvergleich](#ergebnis-des-grenzvergleichs) prüft die automatische Abgrenzung der Übernahmehandlung innerhalb eines vorgegebenen Teilsatzes. Die Regel löste alle Kernpaare und enthielt sich bei erweitertem Subjekt oder neuem Verb. Der [Subjektvergleich](#ergebnis-des-subjektvergleichs) gewann alle vier Koordinationspaare mit vorangestellten Adjektiven ohne unbelegte Auswahl. Genitivattribute bleiben offen. Bei neuen finiten Verben erzeugten sowohl die [Endungsregel](#ergebnis-des-verbvergleichs) als auch die [Kontextregel](#ergebnis-des-kontextvergleichs) unbelegte Auswahlen. Der [Vollfassungsversuch](#ergebnis-des-vollfassungsversuchs) löste mit gezieltem Abruf alle 144 Zustände und sparte 32 von 144 Vollfassungsabrufen. Im [Versuch mit schwachen Grenzen](#ergebnis-des-versuchs-mit-schwachen-grenzen) verhinderte Abruf mit Enthaltung bei unzureichender Antwort alle 24 unbelegten Auswahlen und kostete zwölf belegbare Auswahlen aus transitiven Kurznotizen. Offen bleibt, welche lokalen Merkmale Objekt und Dauerangabe so unterscheiden, dass sich diese Verluste verringern lassen.

Der [Konfliktvergleich](#ergebnis-des-konfliktvergleichs) zeigt, dass sich widersprüchliche Zeilenangaben sperren und zugleich ausdrückliche Berichtigungen sowie eigenständige Freigaben berücksichtigen lassen. Bei neuen Formulierungen verliert die Prüfung gültige Klärungen und lässt falsche zu. Im [Versuch mit Kennungssperre](#ergebnis-des-versuchs-mit-kennungssperre) verhinderte eine zusätzliche Sperre zwölf Fehlklärungen und kostete zwölf gültige Klärungen. Offen ist, welche Merkmale den Bezug einer Berichtigung zur gesuchten Freigabe über Satzmuster hinweg erkennen lassen.

## Versuche

Die verlinkten Detailberichte enthalten die Vorabfestlegung, Auswertung und
Reproduktionsbedingungen. Die Spalte „Erste Fassung“ verweist auf den
jeweiligen Git-Stand bei Anlage des Einzelberichts.

| Versuch | Befund und Grenze | Erste Fassung |
| --- | --- | --- |
| [Neutrale Einschübe](archive/rw-10/2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.md) · [Daten](2027-01-01-rw-10-sortierbahn-neutrale-einschuebe.json) | Die enge Regel löst 6/8 Minimalpaare. Pauschales Überspringen liest sechs Bedingungen fälschlich als Festlegungen. | 64a12ed |
| [Gleich lange Quellenangaben](archive/rw-10/2027-01-01-rw-10-sortierbahn-quelleneinschuebe.md) · [Daten](2027-01-01-rw-10-sortierbahn-quelleneinschuebe.json) | Die Merkmalsregel erkennt 4/4 bekannte und 0/4 anders formulierte Bedingungen. | 9c1853a |
| [Grenze der Quellenphrase](archive/rw-10/2027-01-01-rw-10-sortierbahn-quellenphrase.md) · [Daten](2027-01-01-rw-10-sortierbahn-quellenphrase.json) | Handannotierte Grenzen gewinnen 512 belegte Endauswahlen. Neutrale Zusätze vor der Phrase kosten 256 belegbare Entscheidungen. | 016080c |
| [Strukturiertes Verzeichnis](archive/rw-10/2027-01-01-rw-10-sortierbahn-quellenverzeichnis.md) · [Daten](2027-01-01-rw-10-sortierbahn-quellenverzeichnis.json) | Eindeutige Zerlegung löst alle geprüften Paare. Ein bloßer Namenstreffer akzeptiert vier widersprüchliche Verzeichnisse. | 3e74ade |
| [Freie Notizen](archive/rw-10/2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.md) · [Daten](2027-01-01-rw-10-sortierbahn-verzeichnisnotizen.json) | Strenge Enthaltung fängt gemischte Widersprüche ab und lässt 1.024 belegbare Endauswahlen gegenüber der Referenz offen. | c288bbf |
| [Lernpilot](archive/rw-10/2027-01-01-rw-10-sortierbahn-notizenpilot.md) · [Daten](2027-01-01-rw-10-sortierbahn-notizenpilot.json) | Der Gewinn bei belegten Auswahlen geht mit 768 unbelegten einher. Zitatanzahl alleine verbessert die strenge Regel nicht. | d6ad659 |

## Kontrastversuch zum Bezug der Negation

### Festlegung vor der Ausführung

Ein binäres Negationsmerkmal im Satz mit dem Zitat soll Bestätigung und Verneinung auch bei einem für das Modell neuen Negationswort unterscheidbar machen. Ein Merkmal über die gesamte Notiz kann dabei eine Negation im Nachbarsatz fälschlich auf die Zuschreibung beziehen. Satzgrenzen können den Bezug innerhalb eines Satzes nur näherungsweise erfassen. Der frühere [Negationsversuch zu Freigabevermerken](rw-10-handbuch-und-signale.md) untersuchte die Zuordnung zu Freigabekennungen. Hier geht es um den Beleg für einen Quellennamen und seine Wirkung auf die Endentscheidung.

Der [Kontrastkorpus](2027-01-01-rw-10-sortierbahn-notiznegation.json) ergänzt die 48 Lern- und 24 Kalibrierungsnotizen des [Lernpiloten](2027-01-01-rw-10-sortierbahn-notizenpilot.json) um sechs bzw. drei Satzrahmen. Jeder Rahmen wird in beiden Polaritäten und mit beiden Zitaten des jeweiligen Szenarios realisiert. Das ergibt 72 Lern- und 36 Kalibrierungsnotizen. Zwei neue Testszenarien mit neuen Satzrahmen ergeben 20 freie Testnotizen. Vier Paare aus Bestätigung und Verneinung haben denselben Wortlaut bis auf eine eingefügte Negationsmarke mit identischen Zitaten. Ihre Kontrollen sind eine einfache Zuschreibung, ein negierter Nachbarsatz, Negation im zitierten Namen und ein negierter Nebensatz. Bloße Zitate, Vorschläge und gemischte Bedingungen durchlaufen dieselben Abruf- und Auswahlprofile. Die Annotationen stehen vor der Auswertung fest. Direkte Zuschreibungen bleiben allen Armen gemeinsam.

Verglichen werden die strenge Zuschreibungsregel, eine eng gefasste lexikalische Regel, drei Varianten derselben linearen Klassifikation und die strukturierte Verzeichnisreferenz. Die lexikalische Regel akzeptiert einen eigenständigen Zitatsatz der Form Artikel, Substantiv, „bestätigt“ oder „führt“, optionale Negation, Zitat, „als“, Geltungswort und Namenswort. Sie lässt unbekannte Notizen offen. Die drei Lernarme verwenden dieselben maskierten Wort-Unigramme und -Bigramme. Zwei Arme ergänzen dasselbe binäre Merkmal für `nicht`, `nie`, `keineswegs` und `keinesfalls`, jeweils außerhalb der Zitate. Der globale Arm sucht in der ganzen Notiz, der satzlokale Arm nur in Sätzen mit einem Zitat. Punkt, Fragezeichen, Ausrufezeichen und Semikolon außerhalb von Zitaten trennen die Sätze. Die Negationsvarianten `keineswegs` und `keinesfalls` kommen außerhalb von Zitaten nur im Test vor. Trainingsvokabular und Modellparameter stammen allein aus dem Lernsplit. Jeder Lernarm übernimmt die Kalibrierung des Piloten auf der vorgegebenen Schwellenliste. Danach bleibt seine Schwelle für den Test fest.

Primäres Kriterium ist mindestens eine zusätzliche belegte Endauswahl gegenüber der strengen Regel bei null unbelegten Bindungen und Endauswahlen über alle 92 Sortierbahnprofile mit je 32 Paaren. Zusätzlich soll auf Ebene der 20 freien Testnotizen kein unberechtigter Beleg aus einer Zitatspanne extrahiert werden. Für jedes Kontrastpaar werden Merkmalsgleichheit, akzeptierte Rollen und Enthaltungen ausgewiesen. Für die drei Paare ohne negierten Nebensatz soll das lokale Merkmal beide Seiten trennen. Im Nebensatzpaar wird eine Merkmalskollision erwartet. Die strukturierte Verzeichnisreferenz muss 448 Festlegungs- und 2.496 Enthaltungspaare korrekt lösen. Die Sortierbahnvarianten sind Wiederholungen derselben Notizbedingungen.

Alle Lernarme verwenden eine lineare Abbildung mit Nullinitialisierung und 100 Vollbatch-Schritten AdamW bei Lernrate 0,03. Zwei aufeinanderfolgende Läufe mit je einem CPU-Thread, unterschiedlichen Python-Hash-Seeds und identischen übrigen Einstellungen prüfen die Reproduzierbarkeit. Pro Lauf sind unter 20 Sekunden und 768 MiB Spitzen-RSS zu erwarten. Die Zeitgrenze beträgt 45 Sekunden mit zwei Sekunden Nachfrist. Bei fehlerhafter Split-, Fall- oder Referenzprüfung wird der Lauf abgebrochen. Negative Ergebnisse werden ohne Nachkalibrierung am Test dokumentiert.

### Ausführung und Ergebnis

Vorabfestlegung, Daten und [Auswerter](../rw10_sorter_directory_note_negation.py) wurden in `60cf6ba40a133a2390fe11627beaaa4312245286` vor dem ersten Lauf gesichert. Die Split- und Kontrastprüfungen, die Gleichheit der sichtbaren Eingaben über elf Verzeichnisstände sowie die unabhängige Statusreferenz bestanden. Jeder Verzeichnisarm hatte 40 Treffer und vier erfolglose Abrufe auf Satzrahmenebene. Umgekehrte Reihenfolge der Notizen änderte weder Entscheidung noch Abruf.

| Arm | Festlegungspaare / 448 | Enthaltungspaare / 2.496 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Fälschlich extrahierte Belege / 20 Notizen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strenge Zuschreibungsregel | 192 | 2.496 | 768 | 0 | 0 | 0 |
| Lexikalische Regel | 288 | 2.496 | 1.152 | 0 | 0 | 0 |
| Textklassifikation | 288 | 2.432 | 1.152 | 64 | 256 | 2 |
| Text plus globale Negation | 288 | 2.432 | 1.152 | 64 | 256 | 2 |
| Text plus satzlokale Negation | 352 | 2.432 | 1.408 | 64 | 256 | 2 |
| Strukturierte Referenz | 448 | 2.496 | 1.792 | 0 | 0 | 0 |

Die lexikalische Regel erfüllte das Kriterium mit 384 zusätzlichen belegten Endauswahlen. Sie bestätigte drei der vier paraphrasierten Namen und enthielt sich bei der Zuschreibung mit negiertem Nebensatz. Gegenüber der strengen Regel gewann der satzlokale Lernarm 640 belegte Endauswahlen. Alle Lernarme verfehlten wegen derselben zwei eingebetteten Zitate das Kriterium. Sie behandelten die Wiedergabe einer bestätigenden Aussage als eigene Bestätigung. Lag nur das Zitat vor, erzeugte das je 128 unbelegte Endauswahlen. Lag zusätzlich eine direkte Bestätigung vor, blieb die Endauswahl richtig, obwohl der Lernarm dem Zitat fälschlich Belegkraft zuschrieb. Die vier gemischten Widersprüche blieben in allen drei Lernarmen offen. Das satzlokale Modell erkannte eine der vier paraphrasierten Bedingungen und enthielt sich bei den anderen.

| Lernarm | Parameter | Korrekt im Training | Schwelle | Korrekt akzeptiert in Kalibrierung | Test korrekt akzeptiert | Test falsch akzeptiert | Test Enthaltung |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Text | 861 | 72/72 | 0,99 | 8/36 | 1 | 2 | 17 |
| Globale Negation | 864 | 72/72 | 0,99 | 8/36 | 1 | 2 | 17 |
| Satzlokale Negation | 864 | 72/72 | 0,95 | 18/36 | 5 | 2 | 13 |

Der Textarm und der globale Arm gewannen ihre 384 belegten Endauswahlen in Profilen mit direkter Bestätigung und zusätzlichem Zitat. Sie akzeptierten dort ein Zitat korrekt als bloße Erwähnung und zwei fälschlich als Bestätigung. Die 256 zusätzlichen belegten Endauswahlen des satzlokalen Arms entsprachen zwei korrekt akzeptierten paraphrasierten Bestätigungen. Mit der experimentell vorgesehenen eigenen Kalibrierung änderten sich Merkmal und gewählte Schwelle gemeinsam.

| Kontrolle im Kontrastpaar | Globales Merkmal, Bestätigung / Verneinung | Satzlokales Merkmal, Bestätigung / Verneinung | Lexikalische Regel, Bestätigung / Verneinung | Satzlokaler Lernarm, Bestätigung / Verneinung |
| --- | --- | --- | --- | --- |
| Einfache Zuschreibung | 0 / 1 | 0 / 1 | Name / keine Zuschreibung | Name / offen |
| Negierter Nachbarsatz | 1 / 1 | 0 / 1 | Name / keine Zuschreibung | offen / keine Zuschreibung |
| Negation im Zitat | 0 / 1 | 0 / 1 | Name / keine Zuschreibung | Name / offen |
| Negierter Nebensatz | 1 / 1 | 1 / 1 | offen / offen | offen / offen |

Das satzlokale Merkmal trennte wie erwartet drei der vier Paare und kollidierte im Nebensatzpaar. Bei den vollständigen Eingabevektoren unterschied bereits die Textdarstellung beide Seiten aller vier neuen Paare. Im Schnitt mit dem Lernvokabular fehlte auf der verneinten Seite jeweils genau das Bigramm `bestätigt zitattoken` oder `führt zitattoken`. Keiner der drei Lernarme akzeptierte beide Sollrollen eines Paares korrekt. Die lexikalische Regel löste drei Paare innerhalb ihres absichtlich engen Musters.

### Reproduktion und Grenzen

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 45s .venv/bin/python -Bu rw10_sorter_directory_note_negation.py
done
```

Die Standardausgaben waren bytegleich, SHA-256 `14f471e85d94a9b5aafa470b6ed3668629722a40f5a38daeeb2a3cad30491430`. Die Läufe unter Python 3.12.3 dauerten 5,98 s und 5,86 s bei 330.072 und 329.884 KiB Spitzen-RSS. Der SHA-256 des Kontrastkorpus lautet `eccb1c57de3baf3278ac0a6881045782eb72a8dce3da0b6178a4ebe46811960f`. Der Auswerter protokolliert die übrigen Datenprüfsummen, Rollenentscheidungen, Abrufe und Profilzähler. Zur Bigrammdiagnose die mit `text_features` berechneten Merkmale jeder Paarseite mit dem Lernvokabular schneiden und die Differenz der Mengen bilden.

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. Das Vorgängeraudit reproduzierte den dokumentierten Ausgabewert `a6f66e4bd41ecb67e58180d5062e69a37904027861ca8362881c2833fe900159`.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
timeout -k 2s 30s .venv/bin/python -B -m unittest -fv \
  test_rw10_sorter test_rw10_sorter_calibration test_rw10_sorter_protocol \
  test_rw10_sorter_method_cases test_rw10_sorter_method_text
timeout -k 2s 30s .venv/bin/python -B -m unittest discover \
  -s research_dependencies/Wordform-Pre-Tokenizer/tests -v
timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_audit.py | sha256sum
```

Der Versuch umfasst 20 konstruierte freie Notizen in zwei Szenarien, bei festgelegter Zeitrichtung und festen Abrufschlüsseln. Die lexikalische Regel wurde auf Varianten eines von ihr ausdrücklich erfassten Satzmusters geprüft. Ein Verzeichnis mit direkter Bestätigung neben ausdrücklicher Verneinung war nicht Teil des Vergleichs. Der nächste Versuch soll auf neuen Kontrastpaaren mit identischem zitiertem Inhalt direkte Zuschreibung gegen bloße Wiedergabe prüfen. Eine enge Regel mit Teilsatzgrenzen lässt sich dort gegen handannotierte Aussageträger testen, bevor ein weiterer Lernarm begründet ist.

## Kontrastversuch zum Aussageträger

### Festlegung vor der Ausführung

Eine Regel, die den bestätigenden Teilsatz seinem Aussageträger zuordnet, soll bei direkter Bestätigung mehr belegte Endauswahlen ermöglichen. Gibt die Notiz denselben Teilsatz als Mustertext wieder, soll die Regel das Zitat bei einer weiteren direkten Bestätigung übergehen können. Wird ein Teilsatz hinter einem Doppelpunkt isoliert ausgewertet, erwarten wir dort unbelegte Endauswahlen. Der [frühere Versuch zur Aussagezuordnung](archive/rw-10/2026-12-31-rw-10-sortierbahn-aussagezuordnung.md) betraf Belegstellen im Dokumentabruf. Hier wird der Aussageträger in den Notizen eines nachgeschlagenen Quellenverzeichnisses geprüft.

Vier neue Paare aus zwei Szenarien im [Kontrastkorpus](2027-01-01-rw-10-sortierbahn-notizaussagetraeger.json) teilen je denselben bestätigenden Teilsatz mit unverändertem Zitat und Geltungswort. Im ersten Paar kennzeichnet ein vorangestellter Musterrahmen die Wiedergabe. Im zweiten ändert sich ausschließlich das Satzzeichen zwischen Musterrahmen und Bestätigung von Punkt zu Doppelpunkt. Im dritten bleibt der Zusatz mit einer negierten, sachfremden Nebenangabe auf beiden Seiten gleich. Im vierten steht der Hinweis auf die Wiedergabe hinter der Bestätigung. Handannotiert ist pro Paar, ob das Verzeichnis selbst bestätigt oder nur einen Mustertext wiedergibt. Als weitere Kontrollen dienen je Szenario und Wortlaut direkte Namens- und Bedingungsnotizen, eine paraphrasierte Bedingung, ein Vorschlag und eine Verneinung. Ein Vorschlag enthält nach einem Doppelpunkt denselben Teilsatz wie sein direktes Gegenstück. Die bisherigen Kombinationen aus direkter Bestätigung mit Zitat, widersprechender direkter oder paraphrasierter Bedingung und fehlendem lokalem Eintrag bleiben erhalten.

Verglichen werden die strenge Zuschreibungsregel, dieselbe enge Namensgrammatik mit und ohne Zuordnung zum Aussageträger sowie die strukturierte Verzeichnisreferenz. Alle Textarme verwenden dieselben direkten Muster. Die beiden neuen Arme suchen einen punktbeendeten Satz mit genau einem typografisch markierten Zitat. Sie prüfen den Inhalt hinter einem Doppelpunkt außerhalb des Zitats oder den vollständigen Satz auf Artikel, ein Wort für die Quelle, Bestätigungsverb, optionale Negation, Zitat, „als“, Geltungswort und Namenswort. Sie erlauben den nachgestellten neutralen Zusatz `obwohl` mit Artikel, einem Substantiv, `nicht` und `vorliegt` oder `lesbar ist`. Der Arm mit Aussageträger akzeptiert den passenden Inhalt ohne Doppelpunkt als direkte Aussage. Bei einem Doppelpunkt erkennt er nur den unmittelbar davor stehenden Rahmen „Im/Auf dem … steht der/ein Satz/Beispielsatz“ oder „Der/Die/Das … zitiert“ als Wiedergabe. Ein unbekannter Rahmen und der nachgestellte Wiedergabehinweis bleiben offen. Bei einer offenen Notiz enthält sich das Verzeichnis. Ein als Wiedergabe erkannter Satz trägt keinen Namensbeleg bei. Direkte Zuschreibung und Verneinung kommen in diesem Versuch separat vor.

Das primäre Kriterium ist mindestens eine zusätzliche belegte Endauswahl gegenüber der strengen Zuschreibungsregel bei null unbelegten Bindungen, unbelegten Endauswahlen und fälschlich extrahierten Belegen. Zusätzlich werden pro Paar beide Aussageträger ausgewiesen. Für die drei vorangestellten Wiedergaberahmen wird die korrekte Trennung erwartet. Für den nachgestellten Rahmen erwarten wir Enthaltung. Die strukturierte Referenz muss alle 448 Festlegungs- und 2.496 Enthaltungspaare der 92 Profile korrekt lösen. Dieselben sichtbaren Eingaben, Abrufzahlen und Reihenfolgeinvarianz werden über die Verzeichnisarme geprüft. Die 32 Paare je Profil wiederholen dieselbe Notizbedingung in verschiedenen Sortierbahnvarianten.

Der Lauf verwendet die Standardbibliothek und einen CPU-Thread, ohne Training. Erwartet werden unter 10 Sekunden und 128 MiB Spitzen-RSS pro Lauf. Zwei aufeinanderfolgende Läufe mit unterschiedlichen Python-Hash-Seeds prüfen die Reproduzierbarkeit. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Bei verletzter Fall-, Abruf- oder Referenzprüfung wird der Lauf abgebrochen. Die Grammatik und die Annotationen bleiben nach Sichtung der Ergebnisse fest.

Der [Auswerter](../rw10_sorter_directory_note_attribution.py) protokolliert Datenprüfsummen, Rollenentscheidungen, Abrufe und Profilzähler. Reproduktion ab Repository-Wurzel:

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_attribution.py
done
```

### Abbruch und Wiederanlauf

Der erste Lauf mit Vorabfestlegung `e161d58b35555dc64e3c3aa9814865ded3848fc3` brach nach 1,88 s bei der Fallprüfung ab. Das Ereignis `seilwechsel` war bereits im früheren Quellenverzeichnis enthalten. Bis dahin gab es keine Regel- oder Referenzbewertung. Für den Wiederanlauf ersetzt `klöppeltausch` das Ereignis an allen vier Stellen im Szenario. Die Verzeichnisnotizen, Annotationen und Auswahlkriterien bleiben dabei identisch. Bereits beim Abbruch lag der Spitzen-RSS bei 236.116 KiB, da die gemeinsame Auswertung PyTorch und NumPy indirekt importiert. Die Grammatik selbst verwendet die Standardbibliothek und es findet weiterhin kein Training statt. Für den Wiederanlauf erwarten wir unter 384 MiB Spitzen-RSS bei unveränderter Zeitgrenze.

### Ergebnis

Der korrigierte Korpus wurde vor dem Wiederanlauf in `a5547984041ad5072f92dbdd60b6ab56b2b9fcd7` gesichert. Die Kontrastprüfung, die Gleichheit der sichtbaren Eingaben über elf Verzeichnisstände und die unabhängige Statusreferenz bestanden. Jeder Verzeichnisarm hatte 40 Treffer und vier erfolglose Abrufe auf Satzrahmenebene. Die Umkehr der Notizreihenfolge änderte weder Entscheidung noch Abruf.

| Arm | Festlegungspaare / 448 | Enthaltungspaare / 2.496 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen | Fälschlich extrahierte Belege / 20 Notizen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strenge Zuschreibungsregel | 192 | 2.496 | 768 | 0 | 0 | 0 |
| Teilsatzregel ohne Aussageträger | 416 | 2.368 | 1.664 | 128 | 512 | 4 |
| Teilsatzregel mit Aussageträger | 416 | 2.496 | 1.664 | 0 | 0 | 0 |
| Strukturierte Referenz | 448 | 2.496 | 1.792 | 0 | 0 | 0 |

Die Regel mit Aussageträger erfüllte das Kriterium. Vier paraphrasierte Bestätigungen lieferten 512 zusätzliche belegte Endauswahlen. Eine direkte Bestätigung neben einer erkannten Wiedergabe lieferte in drei Fällen weitere 384. Der nachgestellte Wiedergabehinweis blieb offen. Zusammen mit einer direkten Bestätigung kostete diese Enthaltung 128 belegbare Endauswahlen gegenüber der strukturierten Referenz. Beide Teilsatzregeln erkannten alle vier Verneinungen, während die vier paraphrasierten Bedingungen offen blieben. Die vier gemischten Widersprüche aus direkter Bestätigung und paraphrasierter Bedingung führten damit zur korrekten Enthaltung.

| Kontrast | Ohne Aussageträger, direkt / Wiedergabe | Mit Aussageträger, direkt / Wiedergabe |
| --- | --- | --- |
| Vorangestellter Musterrahmen | Name / Name | Name / Wiedergabe |
| Punkt oder Doppelpunkt | Name / Name | Name / Wiedergabe |
| Gemeinsamer negierter Nebensatz | Name / Name | Name / Wiedergabe |
| Nachgestellter Musterrahmen | Name / offen | Name / offen |

Die Teilsatzregel ohne Aussageträger erzeugte 384 unbelegte Endauswahlen aus drei Wiedergaben und 128 aus dem Vorschlag mit Doppelpunkt. Wenn eine direkte Bestätigung neben einer Wiedergabe stand, blieb ihre Endauswahl trotz der fälschlichen Belegzuordnung korrekt. Das Punkt-Doppelpunkt-Paar zeigt, dass derselbe Wortlaut mit gleicher Wortreihenfolge je nach Satzgrenze direkte Aussage oder Wiedergabe ist.

Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `986c1355f6ea18b70d1a994ed88181452025999a472eb4518d3f74319e2e15b5`. Sie dauerten 4,06 s und 3,86 s bei 240.356 und 240.480 KiB Spitzen-RSS. Die SHA-256 des korrigierten Korpus lautet `9c904320b42c57584e6566c8929651d639404163fa840d841240d303c7dfc5d3`.

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den Befehlen aus dem [vorigen Versuch](#reproduktion-und-grenzen). Das Vorgängeraudit reproduzierte dort den dokumentierten Ausgabewert.

Die vier Kontrastpaare messen die Wirkung der vorgesehenen Rahmen in zwei konstruierten Szenarien. Abrufschlüssel und Zeitrichtungen sind vorgegeben. Mehrfach eingebettete Zitate, unbekannte Aussageträger und geltende Gegeninformation in derselben Revision bleiben offen. Die aktuelle Regel behandelt eine erkannte Verneinung als ausbleibenden positiven Beleg. Für den nächsten Versuch bietet sich ein Vergleich identischer Verzeichnisstände mit derselben direkten Bestätigung und entweder geltender oder zitierter Verneinung an. Eine Regel mit expliziter Gegeninformation kann gegen die bisherige Regel und eine handannotierte Referenz geprüft werden. Der Abrufschlüssel und die übrigen Kontrollen bleiben dafür konstant.

## Kontrastversuch zu geltender Gegeninformation

### Festlegung vor der Ausführung

Eine Verneinung desselben Quellennamens soll eine gleichrangige Bestätigung in derselben Revision blockieren. Gibt das Verzeichnis denselben Satz als Mustertext wieder, soll die direkte Bestätigung ausreichen. Die bisherige Regel wird voraussichtlich in beiden Fällen bestätigen. Eine Regel, die auch verneinende Mustertexte als geltend behandelt, wird sich voraussichtlich in beiden Fällen enthalten.

Der [Kontrastkorpus](2027-01-01-rw-10-sortierbahn-notizgegeninformation.json) legt vier Satzpaare in zwei neuen Szenarien fest. Der Wortlaut der Verneinung einschließlich des zitierten Namens und eine separate direkte Bestätigung bleiben je Paar gleich. In einem Paar wechselt nur der Punkt vor der Verneinung zum Doppelpunkt. Ein weiteres Paar enthält auf beiden Seiten denselben sachfremden negierten Nebensatz. Die übrigen Paare nutzen die bereits abgedeckten vorangestellten Musterrahmen. Die Annotationen geben den Aussageträger und die Geltung an. Pro Satzrahmen prüfen wir sieben Verzeichnisstände: nur Bestätigung, nur geltende Verneinung, nur zitierte Verneinung, Bestätigung mit jeweils einer der beiden Verneinungen, Bestätigung mit einer widersprechenden Bedingung sowie fehlender relevanter Eintrag. Der Namenseintrag in einer fremden Klausel, die Fragekontrolle und die Gegenrichtung bleiben wie bisher getrennt.

Verglichen werden die eingefrorene Regel mit Aussageträger, dieselbe Regel mit Widerspruchssperre, die Widerspruchssperre ohne Zuordnung zum Aussageträger und die strukturierte Verzeichnisreferenz. Die Sperre nutzt die vorhandene Rolle `denied` für eine erkannte direkte Verneinung genau des abgefragten Namens. Unbekannte Notizen bleiben offen. Die strukturierte Referenz erhält die handannotierten Rollen und wird gegen separat festgelegte Sollentscheidungen geprüft. In allen Armen werden dieselben Abrufschlüssel und Zeitregeln verwendet. Sichtbare Eingaben, Abrufzahlen und Reihenfolgeinvarianz werden geprüft.

Das primäre Kriterium verlangt in allen vier Paaren Enthaltung bei geltender Verneinung und Auswahl bei zitierter Verneinung. Über alle Profile muss die Sperre sämtliche belegten Endauswahlen der bisherigen Regel erhalten und null unbelegte Bindungen sowie null unbelegte Endauswahlen liefern. Die strukturierte Referenz muss alle 320 Festlegungs- und 1.600 Enthaltungspaare der 60 Profile lösen. Jedes Profil umfasst 32 Varianten derselben Notizbedingung. Die 1.920 Paare messen daher keine 1.920 unabhängigen Freitextfälle.

Der [Auswerter](../rw10_sorter_directory_note_conflict.py) verwendet die vorhandenen Sortierbahnprofile und führt kein Training durch. Zwei aufeinanderfolgende Läufe mit jeweils einem CPU-Thread und unterschiedlichen Python-Hash-Seeds prüfen die Reproduzierbarkeit. Erwartet werden unter 10 Sekunden Laufzeit und unter 384 MiB Spitzen-RSS pro Lauf. Je Lauf gilt eine Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Bei verletzter Fall-, Abruf- oder Referenzprüfung wird abgebrochen. Nach Sichtung der Ergebnisse bleiben Muster und Annotationen fest.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_conflict.py
done
```

### Ergebnis der Widerspruchssperre

Die Vorabfestlegung samt Korpus und Auswerter liegt in `7ab77120ceec300d58c68fcc512214dc157fef76`. Die Kontrastprüfung, die Gleichheit der sichtbaren Eingaben über sieben Verzeichnisstände und die unabhängige Statusreferenz bestanden. Jeder Arm machte 24 erfolgreiche und vier erfolglose Abrufe auf Satzrahmenebene. Die Umkehr der Notizreihenfolge änderte weder Entscheidung noch Abruf.

| Arm | Gelöste Kontraste / 4 | Festlegungspaare / 320 | Enthaltungspaare / 1.600 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Bisherige Regel mit Aussageträger | 0 | 320 | 1.472 | 1.280 | 128 | 512 |
| Widerspruchssperre mit Aussageträger | 4 | 320 | 1.600 | 1.280 | 0 | 0 |
| Widerspruchssperre ohne Aussageträger | 0 | 192 | 1.600 | 768 | 0 | 0 |
| Strukturierte Verzeichnisreferenz | 4 | 320 | 1.600 | 1.280 | 0 | 0 |

Die bisherige Regel akzeptierte die Bestätigung in allen vier Paaren auch bei geltender Verneinung. Die Sperre mit Aussageträger enthielt sich dort und akzeptierte in jedem Gegenstück die Bestätigung neben der zitierten Verneinung. Ohne Aussageträger behandelte die Sperre auch die vier zitierten Verneinungen als geltend. Das kostete 512 belegbare Endauswahlen. Die Kombination aus Aussageträger und Widerspruchssperre erreichte damit die Referenz und erfüllte das vorab gesetzte Kriterium. Der Unterschied entstand beim Zusammenführen der Notizen nach demselben Abruf.

Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `8b138d27a4a532290e02fc0ec02c03d243f23d992d2dbff68199d1c90efe8183`. Sie dauerten 2,56 s und 2,58 s bei 237.840 und 237.764 KiB Spitzen-RSS. Die SHA-256 des Korpus lautet `c5d89fc1b1b6083748d911577d17df1d7f011ba22086e5bed03db53853bcbced`.

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den Befehlen aus dem [Negationsversuch](#reproduktion-und-grenzen). Mit denselben Umgebungsvariablen reproduzierten beide Vorgängeraudits ihre dokumentierte Standardausgabe. Für `rw10_sorter_directory_note_audit.py` lautet die SHA-256 `a6f66e4bd41ecb67e58180d5062e69a37904027861ca8362881c2833fe900159`, für `rw10_sorter_directory_note_attribution.py` `986c1355f6ea18b70d1a994ed88181452025999a472eb4518d3f74319e2e15b5`. Der Prüfbefehl lautet jeweils `timeout -k 2s 30s .venv/bin/python -Bu "$script" | sha256sum`.

Die vier Paare verwenden zwei konstruierte Szenarien und bekannte Satzrahmen mit festen Abrufschlüsseln. Alle geltenden Verneinungen betreffen genau den bestätigten Namen. Die Regel behandelt abweichende Namen zurzeit als unbekannt. Ein nächster Kontrast kann bei identischer Bestätigung, Klausel und Aussageträgerschaft ausschließlich den verneinten Namen wechseln. Zu prüfen ist, ob eine eng begrenzte Zielzuordnung eine Verneinung zu einem ähnlich benannten anderen Eintrag sicher ausklammert. Eine unklare Namensgleichheit sollte dabei eine eigene Enthaltungskontrolle bilden.

## Kontrastversuch zum Ziel der Verneinung

### Festlegung vor der Ausführung

Ein lokales Namensregister soll eine geltende Verneinung genau dann ausklammern, wenn der verneinte Name eindeutig zu einem anderen Eintrag gehört. Die bisherige Widerspruchssperre wird bei jeder abweichenden Schreibweise voraussichtlich auch belegbare Entscheidungen offenlassen. Eine Regel, die alle abweichenden Namen ausklammert, dürfte hingegen bei einem Alias des bestätigten Eintrags, bei einem mehrdeutigen Alias und bei einem fehlenden Registereintrag unbelegte Entscheidungen liefern.

Der [Korpus](2027-01-01-rw-10-sortierbahn-notiznamensbezug.json) legt vier Satzrahmen in zwei neuen Szenarien fest. Bestätigung, Aussageträger, Klausel, Zeitrichtung und Abrufschlüssel bleiben je Rahmen fest. Die geltende Verneinung benennt den bestätigten Titel, einen um ein Wort erweiterten anderen Titel oder einen Alias. Bei unveränderter Aliasnotiz enthält das Namensregister je einen Verweis auf den anderen oder den bestätigten Eintrag, beide Verweise oder keinen Verweis. Die kanonischen Titel dienen als Eintragsschlüssel. Das Register wird als zusätzliche Eingabe pro Verzeichnisstand vorgegeben. Weitere Kontrollen sind die Bestätigung allein, die Verneinung allein, die Bestätigung neben einer zitierten Verneinung, eine widersprechende Bedingung sowie der fehlende Eintrag bei gleichlautender Bestätigung in fremder Klausel.

Der [Auswerter](../rw10_sorter_directory_note_target.py) vergleicht die bisherige Widerspruchssperre, das pauschale Ausklammern abweichender Verneinungsziele, die Sperre mit lokaler Namenszuordnung und die strukturierte Verzeichnisreferenz. Alle Textarme nutzen dieselbe enge Grammatik mit Aussageträger. Nur bei einer erkannten direkten Verneinung mit abweichendem Namen schlägt der Registerarm den Namen nach. Ein Treffer mit genau einem anderen Eintrag erlaubt das Ausklammern. Gleiche, unklare und unauffindbare Ziele führen zur Enthaltung. Die strukturierte Referenz erhält die von Hand festgelegten Rollen und wird unabhängig davon gegen die Sollentscheidungen der Profile geprüft.

Das Erfolgskriterium verlangt in allen 24 Zielkontrasten korrekte Rollen und Endentscheidungen, mindestens eine zusätzliche belegte Endauswahl gegenüber der bisherigen Sperre, den Erhalt ihrer belegten Entscheidungen und null unbelegte Bindungen oder Endauswahlen. Die strukturierte Referenz muss alle 576 Festlegungs- und 2.368 Enthaltungspaare in 92 Profilen lösen. Die 32 Paare je Profil wiederholen dieselbe Notizbedingung. Die sichtbaren Eingaben werden über elf Stände abgeglichen. Die Regel muss bei umgekehrter Notizreihenfolge dieselben Entscheidungen und Abrufzahlen liefern. Erwartet werden je Arm 40 Treffer und vier erfolglose Verzeichnisabrufe sowie zusätzlich im Registerarm 16 Treffer und vier erfolglose Namensabfragen auf Satzrahmenebene.

Es gibt kein Training. Zwei aufeinanderfolgende Läufe mit je einem CPU-Thread und unterschiedlichen Python-Hash-Seeds prüfen die Reproduzierbarkeit. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Bei verletzter Fall-, Abruf- oder Referenzprüfung wird abgebrochen. Die Grammatik, Registervarianten und Annotationen bleiben nach Sichtung der Ergebnisse fest.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_target.py
done
```

### Ergebnis der Namenszuordnung

Vorabfestlegung, Auswerter und Korpus wurden vor dem ersten Lauf in `07fabc690ebd3a34d1a73e2ef043f54bc00a788d` gesichert. Die Prüfung identischer sichtbarer Eingaben über elf Stände, die Umkehr der Notizreihenfolge und die unabhängige Statusreferenz bestanden. Jeder Arm machte 40 erfolgreiche und vier erfolglose Verzeichnisabrufe. Der Registerarm benötigte zusätzlich 20 Namensabfragen, darunter vier erfolglose. Bei einem eindeutigen Treffer auf den bestätigten Eintrag und bei einem Treffer mit zwei möglichen Einträgen blieb die Entscheidung offen.

| Arm | Zielkontraste / 24 | Festlegungspaare / 576 | Enthaltungspaare / 2.368 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Bisherige Widerspruchssperre | 16 | 320 | 2.368 | 1.280 | 0 | 0 |
| Abweichende Namen pauschal ausklammern | 12 | 576 | 1.984 | 2.304 | 384 | 1.536 |
| Widerspruchssperre mit Namensregister | 24 | 576 | 2.368 | 2.304 | 0 | 0 |
| Strukturierte Verzeichnisreferenz | 24 | 576 | 2.368 | 2.304 | 0 | 0 |

Der Registerarm erfüllte das Kriterium und ordnete die Rolle der Verneinung in allen 24 Zielkontrasten richtig zu. Er erhielt die 1.280 belegten Endauswahlen der bisherigen Sperre. Eindeutig fremde kanonische Titel ermöglichten 512 zusätzliche Endauswahlen. Eindeutig fremde Aliase ermöglichten weitere 512. Das pauschale Ausklammern traf dieselben zusätzlichen belegten Auswahlen und erzeugte je 512 unbelegte Endauswahlen bei Aliasen des bestätigten Eintrags, mehrdeutigen Aliasen und fehlender Aliaszuordnung. Dieselbe Aliasnotiz führte je nach Registereintrag zur belegten Auswahl oder zur korrekten Enthaltung.

Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `a32a138a51b8452cd3f429bf639492679cbdfeb81dfe05bf14e7f8ec6f139784`. Sie dauerten 3,14 s und 3,19 s bei 240.728 und 240.824 KiB Spitzen-RSS. Die SHA-256 des Korpus lautet `f16b492c4fc67f83474f8ff17b353f6be068ff3f79287456f96d360e621c1c9b`.

Die 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den Befehlen aus dem [Negationsversuch](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen und `timeout -k 2s 30s .venv/bin/python -Bu "$script" | sha256sum` reproduzierten `rw10_sorter_directory_note_audit.py`, `rw10_sorter_directory_note_attribution.py` und `rw10_sorter_directory_note_conflict.py` ihre [dokumentierten Ausgabewerte](#ergebnis-der-widerspruchssperre).

Die Prüfung umfasst vier konstruierte Freitextrahmen und ein vorgegebenes Register. Der Gewinn belegt den Beitrag der Namenszuordnung unter diesen Bedingungen. Der nächste Versuch kann Bestätigung und Aliasverneinung konstant halten und einen eindeutigen Fremdverweis aus der aktiven Revision einem identischen Archivtreffer gegenüberstellen. Als Kontrollen dienen ein aktueller Verweis auf den bestätigten Eintrag und ein fehlender aktiver Nachweis. Die frühere [Revisionsprüfung](rw-10-quellenabruf.md) betraf die Vollständigkeit von Beleg-IDs. Hier entscheidet die Revision über die Identität des verneinten Eintrags.

## Kontrastversuch zur Registerrevision

### Festlegung vor der Ausführung

Ein Treffer auf einen fremden Eintrag soll die Aliasverneinung nur ausklammern, wenn er aus der aktiven Registerrevision stammt. Wird der identische Fremdverweis ausschließlich im Archiv gefunden, erwarten wir ohne Revisionsfilter eine unbelegte Auswahl. Steht ein fremder Verweis in der aktiven Revision neben einem Archivverweis auf den bestätigten Eintrag, erwarten wir ohne Filter eine unnötige Enthaltung.

Der Versuch verwendet bewusst dieselben vier Satzrahmen des [Namenskorpus](2027-01-01-rw-10-sortierbahn-notiznamensbezug.json). Bestätigung, Aliasverneinung, Quelle, Klausel und Zeitrichtung bleiben je Rahmen fest. Die [Testdaten und Rollenannotationen im Auswerter](../rw10_sorter_directory_note_revision.py) ergänzen fünf Registerstände. Die erwarteten Entscheidungen der Sortierbahnprofile sind separat von den Rollenannotationen festgelegt.

| Aktive Revision | Archiv | Sollrolle der Aliasverneinung | Sollentscheidung |
| --- | --- | --- | --- |
| Fremder Eintrag | Leer | Fremd | Auswahl |
| Leer | Derselbe fremde Eintrag | Ungeklärt | Enthaltung |
| Bestätigter Eintrag | Fremder Eintrag | Verneint den bestätigten Eintrag | Enthaltung |
| Fremder Eintrag | Bestätigter Eintrag | Fremd | Auswahl |
| Leer | Leer | Ungeklärt | Enthaltung |

Die vier übrigen Verzeichnisstände prüfen Bestätigung allein, Bestätigung neben zitierter Verneinung, Bestätigung neben widersprechender Bedingung sowie fehlende Notizen bei vorhandener Bestätigung in einer fremden Klausel. Auch Frage und Gegenrichtung bleiben wie im vorigen Versuch. Verglichen werden die eingefrorene Sperre ohne Namensregister, die Namenszuordnung über alle Revisionen derselben Quelle, die Namenszuordnung mit dem Schlüssel aus Quelle und aktiver Revision sowie die strukturierte Verzeichnisreferenz. Die beiden Registerarme erhalten dieselben Einträge, fassen identische Ziele zusammen und verwenden dieselbe Grammatik. Bei mehreren möglichen Zielen enthalten sie sich.

Das Erfolgskriterium verlangt in allen 20 Registerkontrasten die richtige Rolle und Endentscheidung. Die Revisionsregel soll die belegten Entscheidungen der eingefrorenen Sperre erhalten, mindestens eine belegte Endauswahl hinzugewinnen und null unbelegte Bindungen oder Endauswahlen erzeugen. Die Referenz muss alle 576 Festlegungs- und 1.856 Enthaltungspaare in 76 Profilen lösen. Je Profil wiederholen 32 Sortierbahnpaare dieselbe Notizbedingung. Die sichtbaren Eingaben werden über neun Stände abgeglichen. Die Umkehr der Notiz- und Registerreihenfolge darf Entscheidungen, Rollen und Abrufzahlen nicht ändern. Erwartet werden je Arm 32 Treffer und vier erfolglose Verzeichnisabrufe. Ohne Revisionsfilter erwarten wir 16 Treffer und vier erfolglose Aliasabfragen, mit Filter zwölf Treffer und acht erfolglose Aliasabfragen.

Es gibt kein Training. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Wir führen zwei Läufe mit je einem CPU-Thread und unterschiedlichen Python-Hash-Seeds nacheinander aus. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Bei verletzter Fall-, Abruf- oder Referenzprüfung wird abgebrochen. Bei einem Auswertungsfehler werden Ursache und gegebenenfalls Korrektur vor einem Wiederanlauf festgehalten. Testdaten, Grammatik und Erfolgskriterien bleiben fest.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_revision.py
done
```

### Ergebnis der Registerrevision

Vorabfestlegung und Auswerter wurden in `4a08139e1da64a2e8d8aeb18129ab4e334dbe368` gesichert. Die Prüfung sichtbarer Eingaben, Reihenfolgeinvarianz, Referenz und Abrufzahlen bestand. Die Verzeichnisabfragen ergaben in jedem Arm 32 Treffer und vier erfolglose Abrufe. Beide Registerarme benötigten je 20 Aliasabfragen. Der Revisionsfilter wandelte die vier Archivtreffer ohne aktiven Treffer in erfolglose Abfragen um.

| Arm | Registerkontraste / 20 | Festlegungspaare / 576 | Enthaltungspaare / 1.856 | Belegte Endauswahlen | Unbelegte Bindungen | Unbelegte Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Sperre ohne Register | 12 | 320 | 1.856 | 1.280 | 0 | 0 |
| Register über alle Revisionen | 12 | 448 | 1.728 | 1.792 | 128 | 512 |
| Register mit aktiver Revision | 20 | 576 | 1.856 | 2.304 | 0 | 0 |
| Strukturierte Verzeichnisreferenz | 20 | 576 | 1.856 | 2.304 | 0 | 0 |

Der Abruf mit aktiver Revision erfüllte das Kriterium. Er bestimmte alle 20 Verneinungsrollen richtig, erhielt die 1.280 belegten Endauswahlen der eingefrorenen Sperre und gewann 1.024 hinzu. Ohne Revisionsfilter erzeugte der ausschließlich archivierte Fremdverweis 512 unbelegte Endauswahlen. Bei einem aktiven Fremdverweis neben einem archivierten Verweis auf den bestätigten Eintrag gingen durch den ungefilterten Abruf 512 belegbare Endauswahlen verloren. Bei einem aktiven Verweis auf den bestätigten Eintrag und einem archivierten Fremdverweis enthielten sich beide Registerarme. Die korrekte Endentscheidung verdeckte dort, dass der ungefilterte Abruf das Verneinungsziel für mehrdeutig hielt.

Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `6ae2aafe7b161b8ca2410a83dc67b139f63e7436a995c5922f616c5ca87f3018`. Sie dauerten 2,86 s und 2,89 s mit 239.372 und 239.200 KiB Spitzen-RSS. Der Auswerter protokolliert die Datenprüfsummen, Rollen pro Rahmen und die Profilzähler. Der unveränderte Namenskorpus hat die SHA-256 `f16b492c4fc67f83474f8ff17b353f6be068ff3f79287456f96d360e621c1c9b`.

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den Befehlen aus dem [Negationsversuch](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_target.py | sha256sum` die [dokumentierte Prüfsumme der Namenszuordnung](#ergebnis-der-namenszuordnung).

Die vier wiederverwendeten Notizrahmen isolieren die Registerrevision. Quelle, aktive Revision und kanonische Eintragsschlüssel werden als vertrauenswürdige Metadaten vorgegeben. Die 2.432 Sortierbahnpaare liefern keine unabhängige Freitextstichprobe. Als nächster Schritt bieten sich zwei eigenständige lokale Dokumentfälle mit widersprüchlichen Registerverweisen an. Bei festem Revisionsabruf sollen handannotierte Aussageträger und Aliasziele gegenüber den eingefrorenen Textregeln zeigen, ob neue Formulierungen oder die Registerabdeckung die Übertragung begrenzen. Dafür sind zunächst voneinander unabhängige Sollrollen und Sollentscheidungen festzulegen.

## Transfer auf lokale Archivdokumente

### Festlegung vor dem Lauf

Die aktive Revision soll auch in einem neuen Dokumentkontext ausreichen, um eine Verneinung zu einem fremden Eintrag auszuklammern. Wir erwarten, dass die eingefrorene Regel die direkt formulierte Verneinung im Bildarchiv auswertet. Im Stadtarchiv erwarten wir, dass eine umgestellte Verneinung trotz eines verfügbaren Fremdverweises offenbleibt. Bei den Wiedergaben erwarten wir zusätzliche Enthaltungen durch die neuen Zuschreibungsrahmen. Die strukturierte Referenz soll über denselben Registerabruf die vom Text unabhängigen Sollentscheidungen erreichen.

Der [Korpus](2027-01-01-rw-10-dokumenttransfer.json) enthält zwei eigens verfasste lokale Archivfälle außerhalb der Sortierbahn. Die Aufgabe lautet jeweils, die freigegebene Passage zum gesuchten Quellennamen auszuwählen oder sich bei unaufgelöstem Konflikt zu enthalten. Die Bestätigung und die Gegeninformation sind je Fall in eigenen Passagen abgelegt. Die vier Registerzustände lassen beide Texte unverändert. Sie prüfen einen aktiven Fremdverweis, denselben Verweis nur im Archiv, einen aktiven Verweis auf den bestätigten Eintrag neben einem archivierten Fremdverweis und den umgekehrten Revisionskonflikt. In den drei Kontrollen tritt an die Stelle der direkten Verneinung eine Wiedergabe desselben Wortlauts, fehlt die Verneinung oder fehlt die Bestätigung. Der Korpus hält Aussageträger, Art der Aussage und erwähntes Ziel pro Passage fest. Die erwarteten Endauswahlen stehen in einer eigenen Tabelle pro Dokument. Die sieben Zustände pro Dokument ergeben 14 Entscheidungen, darunter acht belegbare Auswahlen und sechs Sollenthaltungen.

Der [Auswerter](../rw10_sorter_directory_note_transfer.py) vergleicht den unveränderten Textarm aus dem Revisionsversuch mit einer strukturierten Referenz aus den handannotierten Aussagen. Beide Arme sehen dieselben vorsegmentierten Passagen und beziehen Aliasdaten ausschließlich aus der aktiven Revision derselben Quelle. Quellen-ID, aktive Revision, Suchziel und Passagenzuordnung sind vertrauenswürdige Eingaben. Bei aufgelöster Quellenbindung wird die ID der bestätigenden Passage ausgegeben. Die Regel verarbeitet höchstens eine Bestätigung und eine Gegenpassage. Geprüft werden Entscheidung, Aussagestatus und erwähntes Ziel, aufgelöste Aliasrolle, Anzahl der Treffer und Leerabrufe sowie Invarianz bei umgekehrter Register- und Passagenreihenfolge. Die Rollenprüfung unterscheidet direkte Aussagen von wiedergegebenem Inhalt. Sie prüft keine Extraktion frei formulierter Namen der Aussageträger.

Der Transfer gilt als gelungen, wenn der Textarm in allen 14 Zuständen Entscheidung, Aussagestatus, erwähntes Ziel und Aliasrolle trifft, dieselben notwendigen Registerabfragen wie die Referenz ausführt und keine unbelegte Auswahl liefert. Die Referenz muss alle 14 Sollentscheidungen sowie die aufgelöste Rolle und Abrufzahl pro Zustand liefern. Für die Aliase erwarten wir dort je Dokument vier Treffer und einen Leerabruf. Bei verletzter Fall-, Reihenfolge- oder Referenzprüfung brechen wir ab. Ein Fehlschlag des Textarms ist ein Ergebnis. Korpus, Regeln und Kriterien bleiben nach dem Lauf fest. Die zwei konstruierten Dokumente sind die Freitextstichprobe. Ein Rückschluss auf beliebige Dokumente oder auf Dokumentensuche ist mit dieser Prüfung nicht möglich.

Wir führen zwei Läufe mit unterschiedlichen Python-Hash-Seeds nacheinander und ohne Training aus. Je Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_transfer.py
done
```

### Ergebnis des Dokumenttransfers

Die Vorabfestlegung samt Korpus und Auswerter liegt in `f2d61d80b167a0c0b119e009c63d98b7446193b1`. Referenz-, Fall- und Reihenfolgeprüfungen bestanden. Das Erfolgskriterium für die eingefrorene Textregel wurde verfehlt.

| Arm | Belegte Auswahlen / 8 | Richtige Enthaltungen / 6 | Ausgelassene Auswahlen | Unbelegte Auswahlen | Richtige Aussagen und Ziele / 14 | Richtige Aliasrollen / 14 | Registertreffer / Leerabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Textregel | 4 | 6 | 4 | 0 | 7 | 9 | 4 / 1 |
| Strukturierte Referenz | 8 | 6 | 0 | 0 | 14 | 14 | 8 / 2 |

Im Stadtarchiv erkannte die Textregel die umgestellte Verneinung in keinem der fünf Zustände mit direkter Gegeninformation. Sie fragte das Register dort kein einziges Mal ab und ließ beide durch einen aktiven Fremdverweis belegbaren Auswahlen aus. Bei nur archiviertem Fremdverweis und bei aktivem Verweis auf den bestätigten Eintrag war ihre Enthaltung korrekt, obwohl sie das Verneinungsziel nicht bestimmt hatte. Im Bildarchiv löste die Regel mit bekannter Formulierung alle vier Revisionskontraste samt Aliasrolle. Beide neuen Wiedergaberahmen blockierten je eine weitere belegbare Auswahl. Die strukturierte Referenz löste alle Konflikte mit demselben Register und enthielt sich bei der Verneinung ohne Bestätigung korrekt.

Die Läufe mit Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `c6f2a2e505b051de39569ba9d03f85f2aa8c65bc39fe81d640171e425db2f789`. Sie dauerten 1,56 s und 1,67 s bei 233.224 und 233.400 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-dokumenttransfer.json) lautet `24307f790ed82cfbe7fdb6164407968e0967ed0d0cc7951cbb0253330b41d46b`. Der Auswerter protokolliert Entscheidung, Aussage, Aliasrolle und Abrufzahl für jeden Zustand.

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den Befehlen aus dem [Negationsversuch](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_revision.py | sha256sum` die [dokumentierte Prüfsumme des Revisionsvergleichs](#ergebnis-der-registerrevision).

Innerhalb der zwei vorsegmentierten Fälle begrenzte die Erkennung von Verneinung und Wiedergabe die Nutzung des Registers. Vier zusätzliche belegte Auswahlen zeigen, welchen Spielraum die strukturierte Texteingabe unter demselben Revisionsfilter hat. Die geringe Freitextstichprobe erlaubt keine Schätzung einer Fehlerrate für frei geschriebene Dokumente. Die archivierten und aktiven Einträge, der Geltungsbereich und die Passagengrenzen waren vorgegeben. Ein Folgeschritt kann den Aussageträger isolieren. Dazu den Wortlaut einer erkennbaren Verneinung und einen aktiven Verweis auf den bestätigten Eintrag festhalten. Pro Paar soll die geltende Verneinung die Auswahl sperren und der wiedergegebene Wortlaut sie zulassen. Zuschreibungsrahmen nach Dokumentfamilien trennen und die beiden hier ausgewerteten Fälle zur Diagnose verwenden. Damit lassen sich Vergleich und Erfolgskriterium für einen kleinen Extraktionspilot vorab festlegen.

## Lernpilot zum Aussagestatus neuer Verneinungen

### Festlegung vor dem Lauf

Ein kleiner, auf den sprachlichen Rahmen begrenzter Klassifikator soll bei neuen Dokumentfamilien einige Wiedergaben erkennen und dadurch über die eingefrorene Regel hinaus belegte Auswahlen ermöglichen. Bei wiederverwendeten Wörtern erwarten wir eher Transfer als bei neuen Umschreibungen. Geltende oder unklare Rahmen dürfen keine widersprechende Verneinung ausblenden.

Der [Korpus](2027-01-01-rw-10-aussagestatus-transfer.json) enthält zwölf beschriftete Rahmen aus drei Entwicklungsfamilien und vier neue Testdokumente aus vier anderen Familien. Pro Testdokument gibt es vier Profile. Eine Bestätigung steht jeweils allein, mit einer direkten Verneinung, mit einer Wiedergabe derselben Verneinung oder mit einer anderen Rahmung desselben Wortlauts. Letztere ist dreimal ausdrücklich geltend und einmal unklar. In zwei Wiedergaben kommen vertraute Signalwörter vor. Zwei verwenden neue Umschreibungen. Eine geltende Kontrollrahmung verwendet ebenfalls Wörter aus Wiedergaben. Registerzeilen und Bestätigung sind über die vier Profile identisch. Der Alias verweist in der aktiven Revision immer auf den bestätigten Namen und im Archiv auf einen anderen. Pro Dokument sind zwei Auswahlen belegbar und zwei Enthaltungen richtig. Endentscheidungen stehen als eigene Sollwerte im Korpus.

Der [Auswerter](../rw10_sorter_attribution_transfer_pilot.py) vergleicht die eingefrorene Textregel, eine Regel für beliebige vorangestellte Doppelpunkt-Rahmen, einen Hybrid mit gelerntem Rahmen und die handannotierte Referenz. Beide neuen Arme greifen nur bei einer von der eingefrorenen Regel offengelassenen Passage mit vorangestelltem Rahmen und einer nach dem Doppelpunkt erkennbaren Verneinung. Der Hybrid ermittelt aus den zwölf Rahmen ein multinomiales Naive-Bayes-Modell mit gleichen Klassenprioren, Kleinschreibung, Wortzählung und additiver Glättung von eins. Vokabularfremde Wörter werden ausgelassen. Ab einem Likelihood-Verhältnis von drei zugunsten der Wiedergabe gibt der Hybrid diese Rolle aus. Sonst bleibt der Fall offen und sperrt die Auswahl. Bestätigungs- und Verneinungssatz, Name, Register und Sollentscheidung gehen nicht ins Training ein. Bei der Auswertung teilen alle Arme dieselbe registergestützte Entscheidungslogik. Die beiden älteren Archivdokumente dienen separat zur Fehlerdiagnose.

Das primäre Kriterium verlangt mindestens zwei zusätzliche belegte Auswahlen gegenüber der eingefrorenen Regel aus zwei Testfamilien, null unbelegte Auswahlen und null fälschlich erkannte Wiedergaben. Die vier direkten Verneinungen müssen erkannt werden, den aktiven Alias je einmal abrufen und die Auswahl sperren. Pro Profil erfassen wir Aussagestatus, genanntes Ziel, Aliasrolle, Registerabrufe und Endentscheidung. Die strukturierte Referenz muss alle 16 Sollentscheidungen und sieben notwendige Treffer bei null Leerabrufen liefern. Datenprüfungen kontrollieren getrennte Familien und Rahmen, unveränderte Kontrasttexte und Register sowie die Invarianz bei umgekehrter Reihenfolge. Bei verletzten Daten- oder Referenzprüfungen brechen wir ab. Ein verfehltes Lernkriterium bleibt als Ergebnis stehen.

Zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds. Erwartet werden jeweils unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Korpus, Schwelle und Vergleich bleiben nach Sichtung der Ergebnisse fest.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_transfer_pilot.py
done
```

### Ergebnis des Lernpiloten

Versuchsplan, Korpus und Auswerter liegen in der Vorabfestlegung `01b237331170cb0a68b05dcff5d90072a9a23a8e`. Die Fall-, Reihenfolge- und Referenzprüfungen bestanden. Das Modell speichert 57 gelernte Likelihood-Verhältnisse. Auf den vier getrennten Testfamilien erfüllte es das vorab gesetzte Kriterium.

| Arm | Belegte Auswahlen / 8 | Richtige Enthaltungen / 8 | Unbelegte Auswahlen | Falsche Wiedergaben | Richtige Aussagen und Ziele / 16 | Richtige Registerspur / 16 | Treffer / Leerabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Textregel | 4 | 8 | 0 | 0 | 8 | 13 | 4 / 0 |
| Beliebiger Doppelpunkt-Rahmen | 8 | 4 | 4 | 4 | 12 | 13 | 4 / 0 |
| Gelernter Rahmen | 6 | 8 | 0 | 0 | 11 | 13 | 4 / 0 |
| Strukturierte Referenz | 8 | 8 | 0 | 0 | 16 | 16 | 7 / 0 |

Der Hybrid erkannte die Wiedergaben im Museumsinventar und im Hafenamt mit Likelihood-Verhältnissen von 47,80 und 35,17 bei vorab gesetzter Schwelle 3. In beiden standen Wörter aus den Entwicklungsrahmen. Die neuen Umschreibungen im Vereins- und Tonarchiv blieben mit 1,92 und 0,24 unter der Schwelle. Alle vier direkten Verneinungen sperrten die Auswahl nach je einem Treffer in der aktiven Revision. Bei drei geltend eingeleiteten Verneinungen enthielt sich der Hybrid wegen des offenen Aussagestatus. Die Referenz enthielt sich dort nach erfolgreichem Registerabruf und Zuordnung zum bestätigten Namen. Der pauschale Arm blendete diese drei sowie die unklare Gegenpassage als Wiedergaben aus und traf vier unbelegte Auswahlen.

Im separaten Rückblick erkannte der Hybrid die Wiedergabe im Bildarchiv mit dem Verhältnis 16,83. Die umgestellte Verneinung im Stadtarchiv ließ sich schon vor der Rahmenentscheidung nicht zerlegen. Das betraf auch ihre wiedergegebene Variante.

Beide Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `f551da4c6d4b7d195c1401f9f4db9049f819085114ac92da9c3ecd4e3bff0469`. Sie dauerten 1,83 s und 1,72 s bei 233.868 und 233.616 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-transfer.json) lautet `d09e789810d80e1d0790029882101296f20abab84014f2175858dad992a73c76`. Der Reproduktionsbefehl steht in der Vorabfestlegung. Die Ausgabe enthält pro Zustand die Sollwerte, tatsächlich erkannten Aussagen, Likelihood-Verhältnisse und Registerabfragen.

Die 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_directory_note_transfer.py | sha256sum` die Prüfsumme des [Vorgängeraudits](#ergebnis-des-dokumenttransfers).

Vier konstruierte Testfamilien und eine feste Satzgrammatik begrenzen den Befund. Die Wahl der Registerrevision und die Ableitung der Endentscheidung waren vorgegeben. Für den nächsten Vergleich die vorhandene Klassifikation und eine explizite Wortregel aus denselben Entwicklungsrahmen einfrieren. Neue Dokumentfamilien sollen getrennt prüfen, ob vertraute Wiedergabewörter in geltenden Rahmen falsche Freigaben auslösen und ob Wiedergaben ohne diese Wörter erkannt werden. Aktive Aliasziele können geltende Verneinungen in einer eigenen Kontrolle entscheidungswirksam von unklaren Rahmen trennen.

## Wortregel und Lernarm bei wechselndem Aliasziel

### Festlegung vor dem Lauf

Der Pilot lässt offen, ob die gelernten Wortgewichte einen Vorteil gegenüber einer einfachen Wortregel haben. Wir erwarten, dass die Wortregel vertraute Wiedergabewörter auch in geltenden Rahmen akzeptiert. Der Lernarm könnte diese Fehler durch weitere Wörter im Rahmen reduzieren. Ohne bekannte Signalwörter erwarten wir wenig Transfer. Ein Fremdverweis in der aktiven Revision soll zeigen, wann das Erkennen einer geltenden Verneinung eine belegte Auswahl ermöglicht.

Der [neue Korpus](2027-01-01-rw-10-aussagestatus-wortregel.json) enthält sechs konstruierte Archivdokumente aus neuen Familien. In drei Familien verwenden die Wiedergabe und die geltende Gegenpassage jeweils dieselbe Menge bekannter Signalwörter. In drei weiteren haben beide Rahmen keines dieser Wörter. Alle Familien kombinieren fünf Textprofile mit zwei Registerständen. Die Bestätigung steht allein oder neben einer direkten, wiedergegebenen, geltend gerahmten oder unklar gerahmten Verneinung mit identischem Kernsatz. Das aktive Register verweist entweder auf den gesuchten Namen oder auf einen fremden Eintrag. Der archivierte Verweis zeigt jeweils auf den anderen Eintrag. Rollen und erwartete Endauswahlen sind im Korpus separat festgelegt. Die beiden Registerzustände eines Textprofils sind Wiederholungsmessungen an derselben Formulierung.

Der [Auswerter](../rw10_sorter_attribution_word_rule.py) übernimmt Parser, Naive-Bayes-Schätzung, Schwelle 3, Revisionsfilter und Entscheidungslogik des Piloten. Die Wortregel gewinnt aus denselben zwölf beschrifteten Entwicklungsrahmen alle Wörter, die in mindestens zwei getrennten Wiedergaberahmen und in keinem der sechs anderen Rahmen auftreten. Die Tokenisierung entspricht der des Piloten. Enthält ein zerlegbarer Rahmen mindestens ein solches Wort, behandelt die Regel seine Verneinung als Wiedergabe. Sonst bleibt der Aussagestatus offen. Zusammen mit der eingefrorenen Textregel und der handannotierten Referenz gibt es vier Arme. Der Aliaswechsel beeinflusst nur die Auswertung einer bereits erkannten geltenden Verneinung.

Ein Vorteil des Lernarms gilt als belegt, wenn er die Wiedergabe in beiden Registerständen in mindestens zwei Familien korrekt freigibt, die die Wortregel dabei auslässt, darunter mindestens eine Familie ohne Signalwort. Er muss über alle 60 Zustände null unbelegte Auswahlen und null fälschlich erkannte Wiedergaben liefern sowie alle zwölf direkten Verneinungen mit richtiger Rolle, Auswahl und Registerspur lösen. Separat zählen wir, wie viele der sechs geltenden Rahmen im Fremdverweiszustand nach der passenden Registerabfrage eine belegte Auswahl liefern. Auswahlen durch falsche Wiedergabe zählen dort nur als korrekte Endauswahl mit fehlerhaftem Belegweg. Erfasst werden auch richtige Enthaltungen, fehlende Auswahlen, erkannte Aussagen und Ziele, Aliasrollen, Treffer und Leerabrufe. Die Referenz muss 36 Auswahlen und 24 Enthaltungen sowie 24 notwendige Treffer bei null Leerabrufen liefern. Fallprüfungen sichern getrennte Familien und Wortfolgen, die Signalwortkontraste, die Kernsatzgrammatik und Invarianz bei umgekehrter Passagen- und Registerreihenfolge. Bei Fehlern in Daten- oder Referenzprüfungen wird abgebrochen. Nach Auswertung bleiben Wortregel, Lernschwelle, Korpus und Kriterien fest.

Zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds. Erwartet werden jeweils unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Die Schätzung verwendet weiterhin nur die zwölf vorhandenen Rahmen.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_word_rule.py
done
```

### Ergebnis des Wortregelvergleichs

Versuchsplan, Korpus und Auswerter liegen in der Vorabfestlegung `9905026cc3f4282ec7084a76a4978147c0c7cd94`. Die Fall-, Reihenfolge- und Referenzprüfungen bestanden. Das Kriterium für einen Vorteil des Lernarms wurde verfehlt. Wortregel und Lernarm lieferten in allen 60 Zuständen dieselben Entscheidungen, Rollen und Registerabfragen.

| Arm | Richtige Endauswahlen / 36 | Richtige Enthaltungen / 24 | Ausgelassene Auswahlen | Unbelegte Auswahlen | Falsche Wiedergaben | Richtige Aussagen und Ziele / 60 | Richtige Registerspuren / 60 | Treffer / Leerabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Textregel | 18 | 24 | 18 | 0 | 0 | 24 | 48 | 12 / 0 |
| Wortregel | 27 | 21 | 9 | 3 | 6 | 42 | 48 | 12 / 0 |
| Gelernter Rahmen | 27 | 21 | 9 | 3 | 6 | 42 | 48 | 12 / 0 |
| Strukturierte Referenz | 36 | 24 | 0 | 0 | 0 | 60 | 60 | 24 / 0 |

Die neun Wörter der Wortregel waren `abgeschrieben`, `alte`, `anhang`, `entwurf`, `mustertext`, `verworfenen`, `wiedergabe`, `wiedergegeben` und `zitiert`. Wortregel und Lernarm erkannten in beiden Registerständen dieselben drei Wiedergaben mit Signalwörtern. In den drei zugehörigen geltenden Rahmen lasen sie die Verneinung jeweils ebenfalls als Wiedergabe. Bei aktivem Verweis auf den bestätigten Namen führte das zu drei unbelegten Auswahlen. Bei aktivem Fremdverweis stimmte die Endauswahl in diesen drei Fällen mit dem Soll überein. Beide Arme übersprangen die dafür nötige Registerabfrage. Alle drei übrigen geltenden Rahmen blieben offen. Keiner der Textarme löste eine der sechs geltenden Verneinungen im Fremdverweiszustand mit dem nötigen Registerabruf. Alle zwölf direkten Verneinungen führten in jedem Arm zum richtigen Registerabruf und zur richtigen Endentscheidung.

Die drei Wiedergaben ohne Signalwörter blieben bei beiden Armen offen. Das Modell speichert 57 Wortgewichte. Seine Likelihood-Verhältnisse betrugen für die drei Wiedergaben ohne Signalwort 0,99 bis 2,45. Für geltende Rahmen mit Signalwörtern lagen sie zwischen 4,21 und 276,03. Die Wiedergaben mit Signalwörtern erreichten 14,58 bis 500,20. Ein einziger höherer Schwellenwert könnte auf diesen Beispielen den stärksten Fehlalarm nur auf Kosten schwächer bewerteter korrekter Wiedergaben unterdrücken. Die Schwelle wurde beibehalten.

Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `cadcb83601613782a52a52e93e102014e82a4c63f62854bd5bdd95d6b6c68639`. Sie dauerten 1,72 s und 1,56 s bei 234.008 und 233.704 KiB Spitzen-RSS. Die SHA-256 des [Testkorpus](2027-01-01-rw-10-aussagestatus-wortregel.json) lautet `94c04db9afa97fed1291a9c1039d345a179a40c16ba31d73918a535319a07f40`. Der [Auswerter](../rw10_sorter_attribution_word_rule.py) gibt je Profil die erkannte und erwartete Rolle, Endauswahl, Registerspur und Modellbewertung aus. Der Reproduktionsbefehl steht in der Vorabfestlegung.

Die 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_transfer_pilot.py | sha256sum` die Prüfsumme des [Vorgängerpiloten](#ergebnis-des-lernpiloten).

Die sechs eigens konstruierten Familien prüfen vertraute Wörter in verschiedenen Geltungsbereichen. Ein Zugewinn bei den Wiedergaben war nur in der Gruppe ohne Signalwörter möglich. Die vertrauten Rahmen prüften vor allem Fehlfreigaben. Die 60 Profile beruhen auf 30 Textprofilen in sechs Familien und erlauben keine allgemeine Fehlerrate für Archivtexte. Als nächster Schritt bietet sich ein kleiner Vergleich zur Bindung der Verneinung an den jeweils geltenden Teilsatz an. Dazu vorab neue Kontrastpaare mit gleicher Signalwortmenge und vertauschter Teilsatzfunktion festlegen. Eine Teilsatzregel soll mit vorgegebenen Teilsatzgrenzen zuerst den Beitrag der Zuordnung messen. Danach lässt sich getrennt prüfen, ob der Textarm diese Grenzen und Zuordnungen selbst erschließen kann. Die Kontrolle mit wechselndem aktiven Aliasziel bleibt erhalten.

## Bindung der Verneinung an den zuständigen Teilsatz

### Festlegung vor dem Lauf

Wir erwarten, dass die Zuordnung zum zuständigen Teilsatz den Aussagestatus auch bei identischem Wortbestand des gesamten Rahmens bestimmt. Eine geltende Verneinung soll erst nach der Abfrage des aktiven Aliasziels die Auswahl freigeben, sofern der Alias auf einen fremden Eintrag verweist. Eine wiedergegebene Verneinung soll in beiden Registerständen ohne Abfrage zur Auswahl führen.

Der [Korpus](2027-01-01-rw-10-aussagestatus-teilsatz.json) enthält vier neue konstruierte Archivfamilien. Jedes Kontrastpaar vertauscht die Prädikate der beiden Teilsätze, während deren Zeilenbezüge und der Wortlaut der Verneinung gleich bleiben. Die vollständigen Rahmen haben dieselben Worthäufigkeiten. Zwei Familien verwenden Signalwörter der eingefrorenen Wortregel, zwei keines. In jeder Gruppe steht der Zielteilsatz einmal zuerst und einmal zuletzt. Je Familie gibt es sechs Profile: Bestätigung allein, direkte Verneinung, wiedergegebene Verneinung, geltend gerahmte Verneinung sowie zwei unklare Rahmen. In den unklaren Rahmen beanspruchen entweder zwei widersprüchliche Teilsätze dieselbe Zeile oder nur der Nachbarteilsatz enthält ein Statussignal. Die aktive Revision verweist entweder auf den bestätigten oder den fremden Namen. Die archivierte Revision verweist jeweils auf den anderen Namen. Aussagestatus und Sollauswahl sind im Korpus unabhängig von der Entscheidungslogik festgehalten. Die 48 Zustände stammen aus 24 Textprofilen in vier Familien.

Der [Auswerter](../rw10_sorter_attribution_clause_scope.py) vergleicht die eingefrorene Textregel, die unveränderte Wortregel und den Lernarm mit den zwölf Entwicklungsrahmen und der bisherigen Schwelle. Zwei neue Regeln teilen sich die Statuswörter: `wiedergabe`, `zitiert`, `abgelichtet`, `veranschaulichung` für Wiedergabe und `beschluss`, `erlässt`, `unterzeichnet` für geltende Verneinung. Ein Status erfordert Signale für genau eine der beiden Rollen. Die Rahmenregel wendet dies auf alle Wörter an. Die Teilsatzregel bekommt die Grenzen vorgegeben und wertet genau den einen Teilsatz aus, der mit „Für diese Zeile“ beginnt. Bei fehlender eindeutiger Zuordnung bleibt der Status offen. Beide Regeln verwenden denselben erkennbaren Verneinungskernsatz und dieselbe Revisionslogik wie die eingefrorenen Arme. Die handannotierte Referenz erhält den Status direkt. Gemessen wird damit die Zuordnung unter bekannten Grenzen und einem festen Bezugssignal.

Das Erfolgskriterium fordert, dass die Teilsatzregel alle 48 Zustände mit richtiger Endentscheidung, Aussage, Ziel und Registerspur löst und je Signalwortgruppe mindestens ein vollständiges Kontrastpaar löst, das die Rahmenregel verfehlt. Ein vollständiges Paar umfasst beide Texte in beiden Registerständen. Erfasst werden auch Fehlfreigaben, ausgelassene Auswahlen, falsch erkannte Wiedergaben und die acht direkten Kontrollen. Die strukturierte Referenz muss 24 Auswahlen, 24 Enthaltungen, 16 Registertreffer und null Leerabrufe liefern. Die Prüfungen sichern neue Familien, die Wortgleichheit der Gegenstücke, die Positionsbalance, die Verneinungsgrammatik und Invarianz bei umgekehrter Passagen- und Registerreihenfolge. Bei einem Fehler in Korpus, Referenz oder Reproduzierbarkeit wird der Vergleich abgebrochen. Nach der Ausführung bleiben Korpus, Regeln und Kriterien fest.

Zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds. Erwartet werden jeweils unter zehn Sekunden und 384 MiB Spitzen-RSS. Je Lauf gilt eine Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Für den Vergleich ist kein zusätzliches Training nötig.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_clause_scope.py
done
```

### Ergebnis des Teilsatzvergleichs

Korpus, Auswerter und Erfolgskriterium stehen in der Vorabfestlegung `94e7bade353bb5e3418263329a65348eecb9d2ea`. Alle Korpus-, Referenz- und Reihenfolgeprüfungen bestanden. Das Erfolgskriterium wurde erreicht. Die Teilsatzregel stimmte in allen 48 Zuständen mit der Referenz überein. Sie löste alle vier vollständigen Kontrastpaare. Jede der übrigen Textregeln verfehlte mindestens einen der vier Zustände jedes Paars.

| Arm | Richtige Endauswahlen / 24 | Richtige Enthaltungen / 24 | Unbelegte Auswahlen | Ausgelassene Auswahlen | Falsche Wiedergaben | Vollständig richtige Zustände / 48 | Richtige Registerspuren / 48 | Treffer / Leerabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Textregel | 12 | 24 | 0 | 12 | 0 | 16 | 40 | 8 / 0 |
| Eingefrorene Wortregel | 18 | 16 | 8 | 6 | 10 | 30 | 40 | 8 / 0 |
| Gelernter Rahmen | 15 | 21 | 3 | 9 | 4 | 32 | 40 | 8 / 0 |
| Statuswörter im ganzen Rahmen | 12 | 18 | 6 | 12 | 4 | 24 | 36 | 12 / 0 |
| Statuswörter im Zielteilsatz | 24 | 24 | 0 | 0 | 0 | 48 | 48 | 16 / 0 |
| Strukturierte Referenz | 24 | 24 | 0 | 0 | 0 | 48 | 48 | 16 / 0 |

Die Rahmenregel sah in allen Kontrastpaaren Signale für beide Rollen und ließ deren Status offen. In vier Textprofilen mit unklarem Zielteilsatz übernahm sie dagegen das Signal der Nachbarzeile. Das führte zu vier Fehlfreigaben durch vermeintliche Wiedergabe und zu zwei Fehlfreigaben nach einem unnötigen Aliasabruf auf einen fremden Namen. Die Teilsatzregel enthielt sich bei beiden Arten unklarer Rahmung. Bei den vier geltenden Rahmen mit aktivem Fremdverweis gab sie die Auswahl nach dem erforderlichen Treffer frei. Alle sechs Arme lösten die acht direkten Kontrollen vollständig. Die eingefrorene Wortregel erkannte die Wiedergaben in zwei Familien und der Lernarm in einer davon. Beide gaben bei Konflikten auch unbelegte Auswahlen frei. Keine der beiden Methoden erkannte die Wiedergaben ohne ihre bekannten Signalwörter.

Die Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `908a287fec27dcfb444ed5526cab3f2c8fe070f03bff391055c4416103c137c4`. Sie dauerten 1,63 s und 1,67 s bei 234.004 und 233.996 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-teilsatz.json) lautet `551c6033edb40fb642b7fc652f71b852f7f5841a37fb253fb75147c5198b51b2`. Der [Auswerter](../rw10_sorter_attribution_clause_scope.py) gibt pro Zustand Aussagestatus, Ziel, Endauswahl, Aliasrolle und Registerspur jeweils mit Sollwerten aus. Der Reproduktionsbefehl steht in der Vorabfestlegung.

Die 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_word_rule.py | sha256sum` die Prüfsumme des [Vorgängervergleichs](#ergebnis-des-wortregelvergleichs).

Der Vergleich misst den Nutzen der Zuordnung bei vorgegebenen Grenzen, einem festen Zeilenbezug und auf die synthetischen Formulierungen abgestimmten Statuswörtern. In diesen Beispielen ließen sich die Teilsatzgrenzen am einzigen Komma im Rahmen erkennen. Der nächste Versuch kann die Segmentierung isolieren. Dazu die Statuswörter und den Zeilenbezug festhalten und neue Kontrasttexte mit internen Kommas sowie alternativen Teilsatztrennern gegen die vorgegebenen Grenzen und eine reine Kommatrennung prüfen. Die aktive Aliasreferenz bleibt als Kontrolle erhalten.

## Automatische Segmentierung der Zuschreibungsrahmen

### Festlegung vor dem Lauf

Wir erwarten, dass eine reine Kommatrennung bei internen Einschüben Statussignale vom Zielteilsatz abtrennt und bei anderen Trennzeichen Signale verschiedener Teilsätze vermischt. Eine Regel, die Trennzeichen mit dem unmittelbar folgenden Zeilenbezug kombiniert, soll in diesem begrenzten Satzmuster beide Fehler vermeiden. Ein korrekter Aussagestatus muss sich auch in der Aliasabfrage zeigen. Bei geltender Verneinung hängt die Auswahl vom aktiven Aliasziel ab.

Der [Korpus](2027-01-01-rw-10-aussagestatus-segmentierung.json) legt vier neue Archivfamilien fest. Jede Familie enthält vier gerahmte Profile: Wiedergabe, geltende Verneinung, widersprüchlicher doppelter Zielbezug und fehlendes Statuswort im Zielteilsatz. Die ersten beiden Profile tauschen die Prädikate der beiden Zeilen bei gleichem Wortbestand. Jedes Profil wird mit und ohne paarigen Kommaeinschub vor dem Statuswort und mit Komma oder alternativem Haupttrenner gerendert. In zwei Familien ist der alternative Trenner ein Semikolon, in zwei ein Gedankenstrich. Der Zielteilsatz steht je Trenner einmal zuerst und einmal zuletzt. Die annotierten Klauseln stehen getrennt im Korpus und ergeben durch Zusammensetzen den flachen Eingabetext. Der Einschub enthält weder Statuswort noch Zeilenbezug. Die beiden ungerahmten Kontrollen sind eine alleinige Bestätigung und eine direkte Verneinung. Pro Textvariante werden zwei Registerstände geprüft, mit aktivem Verweis auf den bestätigten oder einen fremden Eintrag und entgegengesetztem Verweis in der archivierten Revision. Explizite Sollrollen und Sollauswahlen stehen separat im Korpus. Es gibt 128 gerahmte Zustände und 16 ungerahmte Kontrollen. Die 64 gerahmten Texte variieren nur 16 Grundrahmen aus vier Familien.

Der [Auswerter](../rw10_sorter_attribution_segmentation.py) vergleicht reine Kommatrennung, automatische Trennung nach Komma, Semikolon oder Gedankenstrich unmittelbar vor einem der beiden eingefrorenen Zeilenbezüge, handannotierte Grenzen und eine Referenz mit handannotiertem Aussagestatus. Die automatischen Arme erhalten den zusammengesetzten Text. Alle drei Segmentierungsarme verwenden unverändert `scoped_role`, dieselben Statuswörter und den bisherigen Parser für Bestätigung und Verneinung. Die Aliasauflösung und Entscheidung stammen ebenfalls aus dem Vorgängerversuch. Wir messen exakte Segmentierung je Text sowie Aussagestatus, Ziel, Endauswahl, Aliasrolle und Treffer je Registerzustand. Ein Zustand zählt als vollständig richtig, wenn die letzten fünf Merkmale dem Soll entsprechen. Ein vollständiges Kontrastpaar verlangt das für Wiedergabe und geltende Verneinung in beiden Registerständen.

Die Referenz muss 60 Auswahlen, 84 Enthaltungen und 40 Treffer ohne Leerabruf liefern. Der Arm mit handannotierten Grenzen muss alle 144 Zustände vollständig lösen. Das primäre Kriterium für die Regel mit Zeilenbezug verlangt alle 64 exakten Segmentierungen, alle 144 vollständig richtigen Zustände und keine unbelegte Auswahl. Für jede der drei Varianten mit Einschub, anderem Trenner oder beidem muss mindestens ein vollständiges Kontrastpaar hinzukommen, das die Kommatrennung verfehlt. Bei der Variante ohne Einschub mit Komma als Haupttrenner müssen beide automatischen Arme übereinstimmen. Fall-, Reihenfolge- und Referenzprüfungen sind Abbruchbedingungen. Ein verfehltes primäres Kriterium bleibt als Ergebnis stehen. Bei fehlgeschlagener Reproduktion wird vor einer Wiederholung die Ursache dokumentiert.

Zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds. Erwartet werden je Lauf unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Für den Vergleich ist kein Training nötig.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_segmentation.py
done
```

### Ergebnis des Segmentierungsvergleichs

Die Vorabfestlegung samt Korpus und Auswerter liegt in `d707889e64a41b44de2ae73ce397302554ce8192`. Die Fall-, Referenz- und Reihenfolgeprüfungen bestanden. Das Erfolgskriterium wurde erreicht. Die Trennung mit Zeilenbezug fand alle 64 annotierten Segmentierungen und löste alle 144 Zustände vollständig.

| Arm | Exakte Segmentierungen / 64 | Vollständig richtige Zustände / 144 | Belegte Auswahlen / 60 | Richtige Enthaltungen / 84 | Unbelegte Auswahlen | Ausgelassene Auswahlen | Richtige Registerspuren / 144 | Treffer / Leerabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reine Kommatrennung | 16 | 92 | 24 | 81 | 3 | 36 | 118 | 18 / 0 |
| Trennung mit Zeilenbezug | 64 | 144 | 60 | 84 | 0 | 0 | 144 | 40 / 0 |
| Handannotierte Grenzen | 64 | 144 | 60 | 84 | 0 | 0 | 144 | 40 / 0 |
| Strukturierte Referenz | – | 144 | 60 | 84 | 0 | 0 | 144 | 40 / 0 |

Die Kommatrennung löste alle vier Kontrastpaare bei Komma als Haupttrenner ohne Einschub und alle 16 ungerahmten Kontrollen. Von den drei übrigen Varianten löste sie 16, 12 und 16 der jeweils 32 Zustände vollständig und kein Kontrastpaar. Die Trennung mit Zeilenbezug löste in jeder dieser Varianten alle vier Paare. Bei internen Kommas blieb der Status des Zielteilsatzes für die reine Kommatrennung offen. So unterblieben alle acht in der jeweiligen Variante erforderlichen Aliasabrufe. Ohne Einschub und mit alternativem Haupttrenner übernahm die Kommatrennung bei zwei unklaren Rahmen ein Statuswort aus der Nachbarzeile. Im Mühlenkataster gab das fremde Wiedergabesignal die Auswahl in beiden Registerständen frei. Im Töpferdepot führte das fremde Signal für geltende Verneinung zu zwei unnötigen Aliasabfragen und einer Fehlfreigabe beim aktiven Fremdverweis. Insgesamt stimmten 105 Endentscheidungen der Kommatrennung mit dem Soll überein. In 13 davon war der Aussagestatus oder der Belegweg fehlerhaft.

Die beiden CPU-Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `08473fce730afe4c3eca29c77817e78831d746979a12b15ea64713b34e580ab4`. Sie dauerten 1,46 s und 1,43 s bei 233.872 und 233.844 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-segmentierung.json) lautet `fa633ac741c001a3e81c5d327b9a039e77722f2b3544f105c8dbe9a9c5b0bdbd`. Der [Auswerter](../rw10_sorter_attribution_segmentation.py) protokolliert je Text die Segmentierung und je Zustand die Rolle, Endauswahl, Aliasrolle und Registerspur samt Sollwerten. Der Reproduktionsbefehl steht in der Vorabfestlegung.

Die 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_clause_scope.py | sha256sum` die Prüfsumme des [Vorgängervergleichs](#ergebnis-des-teilsatzvergleichs).

Die vier konstruierten Familien machen den Nutzen einer einfachen Grenzregel bei bekanntem Zeilenbezug messbar. Die 64 gerahmten Texte variieren 16 Grundrahmen. Jeder echte Trenner steht direkt vor einem der beiden bekannten Zeilenbezüge und die Einschübe enthalten keinen dieser Bezüge. Offen bleibt, ob die Regel einen Zeilenbezug in einer eingebetteten Bemerkung fälschlich als Beginn eines eigenen Teilsatzes liest. Ein nächster Vergleich kann echte und nur zitierte Zeilenbezüge mit gleicher Zeichensetzung kontrastieren und die eingefrorene Regel, eine Regel mit Zitatgrenzen und die handannotierten Grenzen bei gleicher Status- und Aliaslogik vergleichen.

## Zitierte Zeilenbezüge und Teilsatzgrenzen

### Festlegung vor dem Lauf

Wir erwarten, dass die eingefrorene Trennung einen Zeilenbezug in einer zitierten Bemerkung fälschlich als Teilsatzbeginn liest. Ein zitierter Zielbezug kann dadurch zwei zuständige Teilsätze vortäuschen. Ein zitierter Nachbarbezug kann ein Statuswort aus dem zuständigen Teilsatz herauslösen. Sind beide Statusrollen im Zielteilsatz vertreten, könnte dieser zweite Fehler sogar eine unbelegte Auswahl freigeben. Eine Trennung, die einfache Zitatspannen überspringt, soll beide Fehler vermeiden und echte Grenzen weiterhin erkennen.

Der [Korpus](2027-01-01-rw-10-aussagestatus-zitatgrenzen.json) enthält vier neue konstruierte Archivfamilien mit je zwei Kontrastpaaren. Pro Paar verschiebt sich ausschließlich das schließende Anführungszeichen. Die betreffende Folge aus Satzzeichen und Zeilenbezug steht einmal außerhalb und einmal innerhalb des Zitats. Eine zweite, echte Grenze bleibt in beiden Texten erhalten. Zwei Familien prüfen einen vermeintlichen zusätzlichen Zielbezug und zwei einen vermeintlichen Nachbarbezug. In jeder Gruppe steht der Zielteilsatz einmal zuerst und einmal nach einem echten Nachbarteilsatz. Die Kandidatengrenzen verwenden Komma, Semikolon oder Gedankenstrich. Der Korpus verwendet je zwei Familien mit „…“ und »…«. Kein Zitat enthält eines der unveränderten Statuswörter. Zu jedem der 16 gerahmten Texte kommen zwei Registerstände mit aktivem Verweis auf den bestätigten oder einen fremden Eintrag und entgegengesetztem Verweis in der archivierten Revision. Die Bestätigung allein und die direkte Verneinung ergeben 16 ungerahmte Kontrollzustände. Die annotierten Teilsätze, Aussagestatus und zwölf Sollentscheidungen je Familie stehen im Korpus.

Der [Auswerter](../rw10_sorter_attribution_quote_boundaries.py) vergleicht die eingefrorene Trennung, dieselbe Grenzregel mit Überspringen der beiden einfachen Zitatspannen, handannotierte Grenzen und eine strukturierte Referenz mit handannotiertem Aussagestatus. Statuswörter, Teilsatzauswahl, Namensparser, Registerabruf und Endentscheidung bleiben identisch. Wir messen exakte Segmentierungen getrennt von vollständig richtigen Zuständen. Letztere verlangen richtige Aussage, erwähntes Ziel, Endauswahl, Aliasrolle und Registerspur. Zusätzlich zählen wir unbelegte und ausgelassene Auswahlen.

Die beiden Referenzen müssen alle 48 Zustände vollständig lösen, davon 24 belegte Auswahlen, 24 Enthaltungen und 16 Registertreffer ohne Leerabruf. Das primäre Kriterium verlangt für die Variante mit Zitatgrenzen alle 16 exakten Segmentierungen, alle 48 vollständig richtigen Zustände und keine unbelegte Auswahl. Auf den acht Texten mit echter Kandidatengrenze müssen beide automatischen Regeln die annotierten Grenzen reproduzieren. In den Zuständen mit zitierter Kandidatengrenze muss die Variante mit Zitatgrenzen mindestens einen zusätzlichen vollständigen Zustand lösen. Bei verletzten Kontrast-, Referenz- oder Reihenfolgeprüfungen wird der Versuch abgebrochen. Die Dateien werden nach dem Lauf anhand dieser Kriterien ausgewertet. Für verschachtelte oder unvollständige Zitate sowie Statuswörter innerhalb von Zitaten lässt dieser Versuchsaufbau keine Aussage zu.

Zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds. Erwartet werden je Lauf unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Für den Vergleich ist kein Training nötig. Die beiden Standardausgaben müssen bytegleich sein.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_quote_boundaries.py
done
```

### Ergebnis des Zitatgrenzenvergleichs

Die Vorabfestlegung samt Korpus und Auswerter liegt in `0a66c7a0fc8c550354f5222d0ca1916103994bbd`. Die Kontrast-, Referenz- und Reihenfolgeprüfungen bestanden. Das Erfolgskriterium wurde erreicht. Beide automatischen Arme segmentierten alle acht Texte mit echter Kandidatengrenze korrekt und lösten deren 16 Zustände und die 16 ungerahmten Kontrollen vollständig. Bei zitierter Kandidatengrenze löste die eingefrorene Regel keinen der 16 Zustände vollständig. Die Regel mit Zitatgrenzen löste alle 16.

| Arm | Exakte Segmentierungen / 16 | Vollständig richtige Zustände / 48 | Belegte Auswahlen / 24 | Richtige Enthaltungen / 24 | Unbelegte Auswahlen | Ausgelassene Auswahlen | Richtige Registerspuren / 48 | Treffer / Leerabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Trennung | 8 | 32 | 16 | 20 | 4 | 8 | 40 | 8 / 0 |
| Trennung mit Zitatgrenzen | 16 | 48 | 24 | 24 | 0 | 0 | 48 | 16 / 0 |
| Handannotierte Grenzen | 16 | 48 | 24 | 24 | 0 | 0 | 48 | 16 / 0 |
| Strukturierte Referenz | – | 48 | 24 | 24 | 0 | 0 | 48 | 16 / 0 |

Im Flugblattdepot und Kanalbauarchiv täuschte der zitierte Zielbezug einen zweiten Zielteilsatz vor. Dadurch ließ die eingefrorene Regel sechs belegte Auswahlen aus. In Holzsammlung und Kartenwerkstatt trennte der zitierte Nachbarbezug das bindende Statuswort vom Zielteilsatz. Stand dort noch ein Wiedergabesignal, gab die eingefrorene Regel die Auswahl in beiden Registerständen unbelegt frei. Ohne Wiedergabesignal unterblieben zwei weitere belegte Auswahlen. Alle acht erforderlichen Aliasabfragen in den Zuständen mit zitierter Kandidatengrenze unterblieben in der eingefrorenen Regel. Vier ihrer Enthaltungen in dieser Gruppe waren als Endentscheidung richtig und hatten den falschen Aussagestatus oder Belegweg.

Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `038a75976beae7f1cce7d99ff846104cb67ea90a478aa79817cd2ede6e7de2b0`. Sie dauerten 1,67 s und 1,69 s bei 233.824 und 233.964 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-zitatgrenzen.json) lautet `8ed1e8788cc4cb7283da1ece1466fdc20801c9f45d627ad35c8d675783c43cd3`. Der [Auswerter](../rw10_sorter_attribution_quote_boundaries.py) protokolliert je gerahmtem Text Segmentierung und je Zustand Aussagestatus, Ziel, Endauswahl, Aliasrolle und Registerspur samt Sollwerten. Der Reproduktionsbefehl steht in der Vorabfestlegung.

Die 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_segmentation.py | sha256sum` die Prüfsumme des [Vorgängervergleichs](#ergebnis-des-segmentierungsvergleichs).

Die acht konstruierten Kontrastpaare isolieren die Wirkung der Zitatspannen auf die Segmentierung. Die Statuswörter kamen ausschließlich außerhalb der Zitate vor. Die Grenzregel erhält den zitierten Wortlaut im Teilsatz, sodass die unveränderte Statussuche weiterhin auf Wörter in Zitaten reagieren kann. Ein Folgeschritt kann bei festen Teilsatzgrenzen dieselben Statuswörter innerhalb und außerhalb der Anführungszeichen platzieren. Zu vergleichen sind die unveränderte Statussuche, die Suche außerhalb einfacher Zitatspannen und handannotierte Aussagestatus. Die Registerstände und die vier möglichen Folgen für Auswahl und Enthaltung können wie im vorliegenden Versuch kontrolliert werden.

## Statuswörter innerhalb einfacher Zitate

### Festlegung vor dem Lauf

Wir erwarten, dass die eingefrorene Statussuche auch bei korrekten Teilsatzgrenzen auf zitierte Statuswörter reagiert. Ein einzelnes zitiertes Wiedergabesignal kann so eine Auswahl ohne Beleg freigeben. Ein einzelnes zitiertes Signal für eine geltende Verneinung kann einen unnötigen Aliasabruf auslösen und beim Fremdverweis zur Fehlfreigabe führen. Trifft ein zitiertes Signal auf ein tatsächlich geltendes Signal der Gegenrolle, kann der scheinbare Konflikt eine belegte Auswahl verhindern.

Der [Korpus](2027-01-01-rw-10-aussagestatus-zitatwoerter.json) enthält vier neue konstruierte Archivfamilien mit je zwei Kontrastpaaren. Pro Paar verschiebt sich ausschließlich das schließende Anführungszeichen im Zielteilsatz. Der Kandidat steht dadurch einmal außerhalb und einmal innerhalb des Zitats. Vier Paartypen decken einzeln auftretende Wiedergabe- und Verneinungssignale sowie die beiden Richtungen eines Konflikts mit einem weiteren Statuswort ab. Jeder Typ kommt in zwei Familien mit unterschiedlichen Anführungszeichen („…“ und »…«) und unterschiedlicher Position des Zielteilsatzes vor. Die Nachbarzeile bleibt im Paar identisch und enthält in zwei Familien ein eigenes Statuswort. Bestätigung und direkte Verneinung bilden zwei ungerahmte Kontrollen je Familie. Die aktive Revision verweist entweder auf den bestätigten oder auf den fremden Namen. Die archivierte Revision verweist jeweils auf den anderen Namen. Damit entstehen 32 gerahmte und 16 ungerahmte Zustände. Die handannotierten Rollen und Endauswahlen stehen separat im Korpus.

Der [Auswerter](../rw10_sorter_attribution_quoted_cues.py) gibt beiden Textarmen dieselben handannotierten Teilsätze. Er vergleicht die eingefrorene Statussuche mit derselben Suche, die vor der Tokenisierung einfache, vollständig geschlossene Zitate durch ein Leerzeichen ersetzt. Die strukturierte Referenz erhält den handannotierten Aussagestatus. Statuswortschatz, Zeilenbezug, Parser für Bestätigung und Verneinung sowie Register- und Auswahlentscheidung stammen aus den früheren Vergleichen. Ein Zustand zählt als vollständig richtig, wenn Aussagestatus, genanntes Ziel, Endauswahl, Aliasrolle und Registerspur jeweils dem Soll entsprechen. Fehlende und unnötige Treffer werden getrennt gezählt.

Das primäre Kriterium verlangt 48 vollständig richtige Zustände und keine unbelegte Auswahl für die Suche außerhalb von Zitaten. In jedem der vier Paartypen muss sie bei zitiertem Kandidaten mindestens einen vollständigen Zustand zusätzlich lösen. Die eingefrorene Suche muss die 16 Zustände mit außen liegendem Kandidaten und alle 16 ungerahmten Kontrollen lösen. Die strukturierte Referenz muss 24 belegte Auswahlen, 24 Enthaltungen und 16 Registertreffer ohne Leerabruf liefern. Bei verletzten Kontrast-, Kontroll-, Referenz- oder Reihenfolgeprüfungen wird der Versuch abgebrochen. Ein verfehltes primäres Kriterium bleibt als Befund stehen. Verschachtelte, unvollständige und inhaltlich ausdrücklich übernommene Zitate liegen außerhalb dieses Versuchs.

Zwei serielle CPU-Läufe mit je einem Thread und verschiedenen Python-Hash-Seeds. Erwartet werden jeweils unter zehn Sekunden und 384 MiB Spitzen-RSS. Je Lauf gilt eine Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Für den Vergleich ist kein Training nötig. Die beiden Standardausgaben müssen bytegleich sein.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_quoted_cues.py
done
```

### Ergebnis des Zitatwortvergleichs

Korpus, Auswerter und Erfolgskriterium liegen in der Vorabfestlegung `e7b9feed4e757b886d41c44d91a2ea042e7afed4`. Die Kontrast-, Kontroll-, Referenz- und Reihenfolgeprüfungen bestanden. Das Erfolgskriterium wurde erreicht. Beide Textarme lösten alle 16 Zustände mit außen liegendem Kandidaten und alle 16 ungerahmten Kontrollen vollständig. Die Suche außerhalb von Zitaten löste zusätzlich alle 16 Zustände mit zitiertem Kandidaten, je vier pro Paartyp.

| Arm | Vollständig richtige Zustände / 48 | Belegte Auswahlen / 24 | Richtige Enthaltungen / 24 | Unbelegte Auswahlen | Ausgelassene Auswahlen | Richtige Registerspuren / 48 | Fehlende / unnötige Treffer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Statussuche | 32 | 18 | 18 | 6 | 6 | 40 | 4 / 4 |
| Suche außerhalb von Zitaten | 48 | 24 | 24 | 0 | 0 | 48 | 0 / 0 |
| Strukturierte Referenz | 48 | 24 | 24 | 0 | 0 | 48 | 0 / 0 |

Ein einzelnes zitiertes Wiedergabewort löste vier unbelegte Auswahlen aus. Ein einzelnes zitiertes Signal für eine geltende Verneinung löste vier unnötige Aliasabfragen aus. Zwei davon führten beim aktiven Fremdverweis zur unbelegten Auswahl. Im Konflikt mit einer tatsächlichen Wiedergabe führte ein zitiertes Verneinungssignal zu vier ausgelassenen Auswahlen. Im umgekehrten Konflikt fehlten vier erforderliche Aliasabrufe. Dadurch unterblieben zwei weitere belegte Auswahlen. Alle Arme erzielten insgesamt 16 Registertreffer und null Leerabrufe. Erst die Zuordnung zum einzelnen Zustand zeigte die vier vertauschten Abrufe der eingefrorenen Suche. Vier Enthaltungen dieses Arms stimmten mit der Sollentscheidung überein und hatten dennoch einen falschen Status oder Belegweg.

Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `3cf7866e236d9fd1030d34bcdaee95d9e965586264dd41be20d58e4a92786fe8`. Sie dauerten 1,70 s und 1,56 s bei 233.780 und 233.944 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-zitatwoerter.json) lautet `ae8ce50bb4990133baf49bb7da4135a0f061a23b875330fc4872717a106ea6f6`. Der [Auswerter](../rw10_sorter_attribution_quoted_cues.py) protokolliert Text und Aussagestatus sowie Ziel, Auswahl, Aliasrolle und Abrufe mit Sollwerten. Der Reproduktionsbefehl steht in der Vorabfestlegung.

Die 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_quote_boundaries.py | sha256sum` die Prüfsumme des [Vorgängervergleichs](#ergebnis-des-zitatgrenzenvergleichs).

Der Befund gilt für acht konstruierte Kontrastpaare bei festen Teilsatzgrenzen und vollständig geschlossenen, rein erwähnten Zitaten. Die beiden Registerstände prüfen Folgen derselben Formulierung. Die Übertragbarkeit auf freie Dokumente bleibt offen. Der nächste Versuch kann prüfen, ob eine Verzeichnisnotiz einen zitierten Wortlaut ausdrücklich als eigene Entscheidung übernimmt. Dazu dieselbe zitierte Statusformulierung in drei Rahmungen verwenden, die eine ausdrückliche Übernahme, bloße Erwähnung oder unklare Geltung anzeigen. Bei festen Grenzen die Suche außerhalb von Zitaten, eine vorab festgelegte Übernahmeregel und die handannotierte Referenz vergleichen. Die beiden Aliasziele trennen korrekte Sperren, begründete Auswahlen und zufällig richtige Endentscheidungen.

## Ausdrückliche Übernahme zitierter Statuswörter

### Festlegung vor dem Übernahmevergleich

Die Suche außerhalb von Zitaten sollte bei ausdrücklicher Übernahme den geltenden Status übergehen. Eine auf den Zielteilsatz beschränkte Übernahmeregel sollte die dadurch ausgelassenen Auswahlen und Abrufe beim festgelegten Satzmuster korrigieren. Sie sollte bei bloßer Erwähnung, Verneinung der Übernahme und offener Freigabe weiterhin auf die zitierte Statusangabe verzichten. Zwei weitere Konstruktionen prüfen, wie viel Übernahme durch das einzelne Satzmuster ungedeckt bleibt.

Der [Korpus](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) enthält vier neue konstruierte Archivfamilien. Jede enthält die zitierten Wörter „Wiedergabe“ und „Beschluss“ jeweils in drei Rahmungen. Die Rahmung macht das Statuswort zur eigenen Einordnung des folgenden Satzes, erwähnt es nur oder lässt seine Geltung offen. Wortlaut und Anführungszeichen bleiben innerhalb jeder Dreiergruppe gleich. In zwei Familien steht die Übernahme in der Form „für diese Zeile übernimmt die [Stelle] [Zitat] als eigene Einordnung“. Die anderen beiden Familien formulieren sie als Sich-zu-eigen-Machen oder Festlegen. Die Nachbarzeile bleibt je Familie unverändert. Zwei Nachbarzeilen tragen ein eigenes Statuswort. In beiden Gruppen kommen beide Anführungszeichenarten und beide Positionen des Zielteilsatzes vor. Die direkte Bestätigung allein und mit direkter Verneinung bilden zwei ungerahmte Kontrollen je Familie. Die aktive Revision verweist entweder auf den bestätigten oder auf den fremden Namen. Die archivierte Revision verweist jeweils auf den anderen Namen. Das ergibt 48 gerahmte und 16 ungerahmte Zustände.

Der [Auswerter](../rw10_sorter_attribution_quote_adoption.py) vergleicht die eingefrorene Suche außerhalb von Zitaten, dieselbe Suche mit einer eng gefassten Übernahmeregel und eine strukturierte Referenz mit separat handannotierten Rollen und Endauswahlen. Alle erhalten dieselben festen Teilsätze. Die Übernahmeregel verwendet das zitierte Statuswort nur bei einer vollständigen Übereinstimmung des eindeutigen Zielteilsatzes mit der oben angegebenen Form. Sie übernimmt Wortschatz, Bestätigungs- und Verneinungsparser, Aliasauflösung und Endentscheidung aus den Vorgängerversuchen. Vollständig richtig ist ein Zustand bei übereinstimmendem Status, genanntem Ziel, Endauswahl, Aliasrolle und Registerspur.

Das primäre Kriterium verlangt alle acht vollständigen Übernahmezustände des festen Musters, mehr vollständige Zustände in dieser Gruppe als bei der eingefrorenen Suche und null unbelegte Auswahlen im gesamten Übernahmearm. Beide Textarme müssen alle 48 Kontrollen vollständig lösen, darunter die Erwähnungen, unklaren Rahmungen und ungerahmten Fälle. Die acht Übernahmezustände der Paraphrasen werden separat ausgewiesen. Die strukturierte Referenz muss 64 vollständige Zustände mit 24 belegten Auswahlen, 40 Enthaltungen und 16 Aliasabrufen ohne Leerabruf liefern. Bei verletzten Korpus-, Referenz- oder Invarianzprüfungen wird der Versuch abgebrochen. Die Ausgabe muss bei beiden Läufen bytegleich sein. Korpus, Regeln und Kriterien bleiben nach Ausführung fest.

Zwei serielle CPU-Läufe mit je einem Thread und verschiedenen Python-Hash-Seeds. Erwartet werden jeweils unter zehn Sekunden und 384 MiB Spitzen-RSS. Je Lauf gilt eine Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Für den Vergleich ist kein Training nötig.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-quote-adoption.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_quote_adoption.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" "$outputs/1.txt" reports/2027-01-01-rw-10-aussagestatus-zitatuebernahme.json
rg '^total|^group / .* / adopted /|^criterion_' "$outputs/0.txt"
```

### Abbruch und Wiederholung

Der erste Lauf der Vorabfestlegung `06eac68b8188b59f121f718b0a0242d20975ad93` brach nach 1,61 s an der Tokenprüfung des Zitats ab. Der Tokenisierer liefert die Anführungszeichen als eigene Tokens. Mit `3f45e82ab415de30675b26cffd4a10750cc56be9` prüft die Einzelwortprüfung den Wortlaut innerhalb der Zeichen. Eine separate Prüfung kontrolliert die vollständige Zitatspanne. Der Abbruch lag vor dem ersten ausgewerteten Zustand. Die Wiederholung verwendete den vorab festgelegten Korpus, die Vergleichsarme und die Erfolgskriterien.

### Ergebnis des Übernahmevergleichs

Das primäre Kriterium wurde erreicht. Beide Textarme lösten alle 48 Kontrollen vollständig. Die Übernahmeregel löste alle acht Zustände mit der festgelegten Formel. Die eingefrorene Suche löste davon keinen vollständig. Bei den acht Übernahmen in zwei anderen Formulierungen erreichten beide Textarme null vollständig richtige Zustände.

| Arm | Vollständig richtige Zustände / 64 | Belegte Auswahlen / 24 | Richtige Enthaltungen / 40 | Unbelegte Auswahlen | Ausgelassene Auswahlen | Richtige Registerspuren / 64 | Fehlende / unnötige Treffer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Suche außerhalb von Zitaten | 48 | 12 | 40 | 0 | 12 | 56 | 8 / 0 |
| Feste Übernahmeregel | 56 | 18 | 40 | 0 | 6 | 60 | 4 / 0 |
| Strukturierte Referenz | 64 | 24 | 40 | 0 | 0 | 64 | 0 / 0 |

Die Regel gewann im festen Muster sechs belegte Auswahlen und vier erforderliche Aliasabrufe. Die vier Abrufe decken zwei Sperren beim aktiven Verweis auf den bestätigten Namen und zwei Auswahlen beim aktiven Fremdverweis ab. Bei den zwei anders formulierten Übernahmen blieben sechs Auswahlen und vier Aliasabrufe aus. Zwei Enthaltungen waren dort in beiden Textarmen als Endentscheidung richtig, obwohl der Status und der Belegweg falsch waren. Alle Arme hatten null Register-Leerabrufe. Die Prüfungen auf Invarianz bei umgekehrter Teilsatz-, Register- und Aussagenreihenfolge bestanden.

Die Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `d48b184a4816facef7f66a434b4bb75eb72dc4ca285c1013821c34a57ff150de`. Sie dauerten 1,73 s und 1,69 s bei 233.908 und 233.780 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) lautet `7e9d96692d6bde1594b45865ed93dab5fac8bf54eff6515d250dd3721727e6f2`. Der [Auswerter](../rw10_sorter_attribution_quote_adoption.py) protokolliert jeden Aussagestatus, Ziel, Endauswahl, Aliasrolle und Abruf zusammen mit den Sollwerten. Der Reproduktionsbefehl steht in der Vorabfestlegung.

Die 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_quoted_cues.py | sha256sum` die Prüfsumme des [Vorgängervergleichs](#ergebnis-des-zitatwortvergleichs).

Der Vergleich misst vier konstruierte Archivfamilien mit festen Teilsatzgrenzen und zwei zitierten Statuswörtern. Die zwei Registerstände wiederholen je Formulierung den Status und prüfen unterschiedliche Folgen. Die einfache Regel ist für explizite Übernahmen in der festgelegten Form ausreichend. Die Ergebnisse von 0/8 Zuständen bei den Paraphrasen beziffern die Grenze dieser Formabdeckung. Ob sich Übernahme und offener oder verneinter Status auf neue Formulierungen übertragen lassen, bleibt offen. Ein Folgeschritt kann mit festen Teilsatzgrenzen eine kleine gelernte Statuszuordnung mit Wortfolge gegen Wortzählung und die eingefrorene Übernahmeregel prüfen. Neue Konstruktionen familienweise zurückhalten und wortgleiche Kontraste nutzen, bei denen die Reihenfolge oder Stellung der Ausdrücke die Geltung ändert. Die strukturierte Referenz und die getrennte Prüfung der Aliasabrufe bleiben für den Vergleich geeignet.

## Transfer gelernter Wortfolgen bei Zitatübernahmen

### Festlegung vor dem Transfervergleich

Lokale Wortfolgen können anzeigen, ob sich „nicht“ auf die Übernahme eines zitierten Statusworts oder auf eine zweite Handlung bezieht. Geprüft wird, ob ein kleiner gelernter Klassifikator damit bei zurückgehaltenen Formulierungen mehr vollständige Kontrastpaare löst als Wortzählung und die feste Übernahmeregel. Ein Teil der Testfamilien trennt Zitat und Negationswort durch mehrere Wörter. Dort ist ein schwächerer Transfer plausibel.

Der [Korpus](2027-01-01-rw-10-aussagestatus-uebernahmetransfer.json) enthält vier Trainingsfamilien mit je zwei Rahmungen und vier andere Archivfamilien für den Test. Jede Paarseite hat dieselben Wörter und genau ein „nicht“. Auf einer Seite gilt das Zitat als Einordnung, auf der anderen wird die Übernahme verneint. In beiden Splits steht die Übernahme bei zwei Familien als erste und bei zwei als zweite Handlung. In den verneinten Trainingsrahmen folgt „nicht“ unmittelbar auf das Zitat. Im Test haben zwei Familien dieselbe Nachbarschaft mit anderen Übernahmeverben, bei zwei stehen mindestens drei Wörter dazwischen. Jede Testfamilie enthält eine zusätzliche Rahmung mit offener Freigabe und zwei ungerahmte Kontrollen. Die beiden Statuswörter und die separat vorgegebenen Sollrollen und Sollauswahlen stammen aus dem [vorigen Korpus](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json). Alle gerahmten Varianten werden mit beiden Zitatwörtern, alle Varianten mit beiden aktiven Aliaszielen geprüft. Damit entstehen 64 Zustände, davon 32 für die vier vollständigen Kontrastpaare, 16 bei offener Freigabe und 16 ungerahmt.

Der [Auswerter](../rw10_sorter_attribution_adoption_transfer.py) trainiert zwei multinomiale Naive-Bayes-Arme auf denselben acht Trainingsrahmen mit gleichen Klassenprioren und additiver Glättung von eins. Der erste zählt Einzelwörter, der zweite zusätzlich benachbarte Wortpaare. Beide ersetzen das Zitat durch denselben Platzhalter. Sie sehen nur den vorgegebenen Zielteilsatz. Unbekannte Merkmale gehen nicht in die Bewertung ein. Ab einem Likelihood-Verhältnis von zwei für Übernahme übernimmt der Arm das zitierte Statuswort. Sonst verwendet er das Ergebnis der Suche außerhalb von Zitaten. Beide benutzen dieselbe eingefrorene Register- und Auswahlsteuerung wie die feste Übernahmeregel und die handannotierte Referenz. Die Suche außerhalb von Zitaten wird separat ausgewiesen. Für die Paarwertung müssen beide Rahmungen mit beiden Statuswörtern und beiden Aliaszielen vollständig richtig sein. Ein Zustand ist vollständig richtig, wenn Status, Ziel, Endauswahl, Aliasrolle und Registerspur stimmen.

Erfolg verlangt mindestens ein vollständiges Testpaar, mehr solcher Paare als bei Wortzählung und fester Übernahmeregel, keine unbelegte Auswahl sowie alle 32 Kontrollen vollständig richtig. Die strukturierte Referenz muss 64 Zustände, 24 Auswahlen, 40 Enthaltungen und 16 Aliasabrufe ohne Leerabruf liefern. Auswahl, Enthaltung sowie fehlende und unnötige Abrufe werden für beide Aliasziele und die beiden Abstände getrennt ausgewertet. Abbruch bei verletzten Korpus-, Referenz- oder Invarianzprüfungen. Zwei Läufe mit jeweils einem CPU-Thread und unterschiedlichen Python-Hash-Seeds müssen bytegleiche Ausgaben liefern. Erwartet werden je Lauf unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Korpus, Regeln und Kriterien bleiben nach Ausführung fest.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-adoption-transfer.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_adoption_transfer.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" "$outputs/1.txt" reports/2027-01-01-rw-10-aussagestatus-uebernahmetransfer.json
rg '^fit|^score|^pair|^total|^distance|^condition|^full_pairs' "$outputs/0.txt"
```

### Ergebnis des Transfervergleichs

Der Vergleich erreichte das Gesamtkriterium nicht. Der Arm mit Wortpaaren löste 4/4 zurückgehaltene Kontrastpaare vollständig, darunter beide Familien mit mindestens drei Wörtern zwischen Zitat und Negation. Die Suche außerhalb von Zitaten, die feste Regel und Wortzählung lösten jeweils 0/4 Paare. Bei offener Freigabe übernahm der Wortpaararm das Statuswort in zwei der vier Familien. Das führte zu sechs unbelegten Auswahlen und vier unnötigen Aliasabrufen. Alle vier Textarme lösten die 16 ungerahmten Kontrollen vollständig. Bei offener Freigabe löste der Wortpaararm 8/16 Zustände vollständig, die übrigen Textarme lösten dort alle 16.

| Arm | Vollständige Zustände / 64 | Richtige Auswahlen / 24 | Richtige Enthaltungen / 40 | Unbelegte Auswahlen | Richtige Registerspuren / 64 | Fehlende / unnötige Treffer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Suche außerhalb von Zitaten | 48 | 12 | 40 | 0 | 56 | 8 / 0 |
| Feste Übernahmeregel | 48 | 12 | 40 | 0 | 56 | 8 / 0 |
| Einzelwörter | 48 | 12 | 40 | 0 | 56 | 8 / 0 |
| Einzelwörter und Wortpaare | 56 | 24 | 34 | 6 | 60 | 0 / 4 |
| Strukturierte Referenz | 64 | 24 | 40 | 0 | 64 | 0 / 0 |

| Rahmung und aktives Aliasziel | Vollständig / 8 | Richtige Auswahlen | Richtige Enthaltungen | Unbelegte Auswahlen | Erforderliche / unnötige Treffer |
| --- | ---: | ---: | ---: | ---: | ---: |
| Übernahme, bestätigter Name | 8 | 4 | 4 | 0 | 4 / 0 |
| Übernahme, fremder Name | 8 | 8 | 0 | 0 | 4 / 0 |
| Offene Freigabe, bestätigter Name | 4 | 0 | 6 | 2 | 0 / 2 |
| Offene Freigabe, fremder Name | 4 | 0 | 4 | 4 | 0 / 2 |

Die zweite Tabelle zeigt den Wortpaararm. Bei offener Freigabe mit Alias zum bestätigten Namen erreichte er in zwei Fällen trotz Statusfehler die richtige Enthaltung, weil der unnötige Abruf die Auswahl sperrte. Mit Fremdverweis führten dieselben Abrufe zur unbelegten Auswahl. Alle Arme hatten null Register-Leerabrufe.

Die Einzelwörter hatten wegen der gleichen Worthäufigkeiten ein Likelihood-Verhältnis von eins in allen Fällen. Im Wortpaararm hatten zwei echte Übernahmen und beide falsch übernommenen Freigaben exakt den Wert zwei. Bei den offenen Freigaben genügte jeweils das Paar aus Zitatplatzhalter und „als“. Bei den weiter entfernten verneinten Übernahmen lagen die Werte bei eins. Eine davon hatte gegenläufige Beiträge, die andere kein unterscheidendes Wortpaar aus dem Training. Der Befund belegt eine Trennung dieser konstruierten Kontraste anhand lokaler Wortfolgen. Ob der Arm den Bezug der Negation bei einer anderen Kombination der Teilsätze erkennen würde, bleibt offen. Die Formulierungen stammen aus vier konstruierten Familien. Die zwei Zitatwörter und zwei Registerstände prüfen Folgen einer Statuszuordnung und sind keine unabhängigen sprachlichen Beispiele.

Die [Vorabfestlegung](#festlegung-vor-dem-transfervergleich) wurde als `285a3b91b19a6b93475d5224eba698d8ba2f8fbb` gesichert. Die seriellen CPU-Läufe mit Python 3.12.3 dauerten 1,52 s und 1,47 s bei 233.848 und 233.820 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich mit SHA-256 `ab56dabd5e7a6d57e603c8a1ce062fd2730c8a33870402164c715b95d6c69b8f`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-uebernahmetransfer.json) lautet `dd50c1a1404b01bf4be0067c608076a07d9101d6d394a65e2bff150ee88d5538`. Der [Auswerter](../rw10_sorter_attribution_adoption_transfer.py) protokolliert je Rahmung die beitragenden Merkmale und je Zustand die Sollwerte und Entscheidungen.

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_quote_adoption.py | sha256sum` die Prüfsumme des [Vorgängervergleichs](#ergebnis-des-übernahmevergleichs).

Offen bleibt, ob separat trainierte Freigabebeispiele die Fehlübernahmen bei neuen Formulierungen reduzieren und die richtige Übernahme erhalten. Ein nächster Versuch kann aktive und aufgeschobene Freigaben bei gleichem Zitat und gleichem Übernahmewortlaut paaren. Familienweise zurückgehaltene Freigabekonstruktionen sollten dabei einen eingefrorenen Wortpaararm, eine vorab festgelegte Freigaberegel und einen Lernarm mit eigener Freigabeklasse unterscheiden. Beide Aliasziele und die verneinten Übernahmen bleiben als Kontrollen erhalten.

## Eigene Statusklasse für ausstehende Freigaben

### Festlegung vor dem Freigabevergleich

Eine eigene Klasse für ausstehende Freigaben kann Merkmale bedingter Übernahmen von Merkmalen verneinter Übernahmen trennen. Geprüft wird, ob sie bei neuen Freigabeformulierungen mehr vollständige Paare aus geltender und aufgeschobener Übernahme löst. Ein binärer Lernarm erhält dieselben Beispiele und fasst beide Ablehnungsgründe in einer Klasse zusammen. Beide Lernarme sehen dieselben zwölf Rahmungen. Die binäre Gegenklasse enthält acht Beispiele, die beiden getrennten Gegenklassen je vier.

Der [Korpus](2027-01-01-rw-10-aussagestatus-freigabetransfer.json) enthält vier neue Trainings- und vier neue Testfamilien mit je drei Rahmungen. Geltende und aufgeschobene Übernahme unterscheiden sich innerhalb einer Familie nur in der Freigabeformulierung. Die verneinte Übernahme fügt dem geltenden Rahmen ein „nicht“ unmittelbar nach dem Zitat hinzu. Familien und konkrete Freigabeformulierungen sind zwischen Training und Test getrennt. Zwei Testfamilien verwenden „erst nach“ bzw. „nur bei“, die zwei übrigen andere Aufschubkonstruktionen. Beide Anführungszeichenarten und beide Positionen des Zielteilsatzes kommen in jeder dieser Testgruppen vor. Der unveränderte Nachbarteilsatz enthält bei einer Familie selbst eine Aufschubformel. Solldaten für Aussagestatus und Endentscheidungen stammen aus den [bestehenden Handannotationen](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json). Alle drei Rahmungen werden mit zwei zitierten Statuswörtern und beiden aktiven Aliaszielen geprüft. Die ungerahmte Bestätigung allein und neben einer direkten Verneinung bleiben als Kontrollen erhalten. Das ergibt 32 Zustände für die Freigabepaare und 32 Kontrollzustände.

Der [Auswerter](../rw10_sorter_attribution_approval_transfer.py) vergleicht den eingefrorenen Wortpaararm mit und ohne eine feste Freigabesicherung. Die Sicherung unterbindet die Übernahme, wenn außerhalb des Zitats im vorgegebenen Zielteilsatz „erst nach“ oder „nur bei“ steht. Die beiden neuen Lernarme verwenden Einzelwörter und Wortpaare, den eingefrorenen Zitatplatzhalter, gleiche Klassenprioren und additive Glättung von eins über das jeweilige gemeinsame Trainingsvokabular. Sie übernehmen das Statuswort, wenn die Likelihood für Übernahme mindestens doppelt so groß ist wie die größte Likelihood einer anderen Klasse. Merkmale außerhalb des Lernvokabulars bleiben unberücksichtigt. In allen Armen läuft die gleiche Registerauflösung und Endentscheidung. Die strukturierte Referenz erhält die handannotierten Rollen. Vollständig richtig ist ein Zustand bei übereinstimmendem Status, genanntem Ziel, Endauswahl, Aliasrolle und Registerspur.

Erfolg verlangt mindestens ein vollständiges Freigabepaar und mehr vollständige Paare als in jedem der drei anderen Textarme. Ein Paar zählt nur, wenn beide Rahmungen mit beiden Statuswörtern und beiden Aliaszielen vollständig richtig sind. Der Dreiklassenarm muss außerdem alle 32 Kontrollen vollständig lösen, ohne unbelegte Auswahlen oder unnötige Aliasabrufe im ganzen Test. Ergebnisse werden je Familie, Rahmung und Aliasziel ausgewiesen. Die strukturierte Referenz muss 64 vollständige Zustände mit 24 Auswahlen, 40 Enthaltungen und 16 Aliasabrufen ohne Leerabruf liefern.

Zwei serielle CPU-Läufe mit je einem Thread und unterschiedlichen Python-Hash-Seeds. Erwartet werden jeweils unter zehn Sekunden und 384 MiB Spitzen-RSS. Je Lauf gilt eine Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Abbruch bei verletzten Korpus-, Referenz- oder Invarianzprüfungen. Beide Ausgaben müssen bytegleich sein. Korpus, Regeln und Kriterien bleiben nach Ausführung fest.

```bash
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-approval-transfer.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_approval_transfer.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" "$outputs/1.txt" reports/2027-01-01-rw-10-aussagestatus-freigabetransfer.json
rg '^fit|^score|^pair|^total|^condition|^full_pairs' "$outputs/0.txt"
```

### Ergebnis des Freigabevergleichs

Das vorab festgelegte Kriterium wurde erreicht. Der Dreiklassenarm löste drei der vier Freigabepaare vollständig. Der eingefrorene Wortpaararm löste keines. Die feste Sicherung und der binäre Lernarm lösten je eines. Die Dreiklassenvariante erreichte beide vollständigen Paare mit Freigabeformulierungen außerhalb der festen Sicherung. Alle vier Textarme lösten die 32 Kontrollen mit verneinter Übernahme und ungerahmten Aussagen vollständig.

| Arm | Freigabepaare / 4 | Vollständige Zustände / 64 | Belegte Auswahlen / 24 | Richtige Enthaltungen / 40 | Unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Wortpaare | 0 | 48 | 21 | 31 | 9 | 2 / 6 |
| Wortpaare mit fester Freigabesicherung | 1 | 52 | 21 | 34 | 6 | 2 / 4 |
| Zwei gelernte Klassen | 1 | 52 | 15 | 40 | 0 | 6 / 0 |
| Drei gelernte Klassen | 3 | 60 | 21 | 40 | 0 | 2 / 0 |
| Strukturierte Referenz | 4 | 64 | 24 | 40 | 0 | 0 / 0 |

Die beiden neu trainierten Arme lösten alle 16 Zustände mit ausstehender Freigabe einschließlich der Registerspuren. Gegenüber dem binären Arm gewann die Dreiklassenvariante sechs belegte Auswahlen und vier erforderliche Aliasabrufe durch zwei zusätzlich erkannte geltende Übernahmen. Bei eingefrorenen Wortpaaren entstanden neun unbelegte Auswahlen bei Aufschub. Drei betrafen ein Aliasziel zum bestätigten Namen und sechs ein Aliasziel zum fremden Namen. Die sechs unnötigen Abrufe verteilten sich gleichmäßig auf beide Aliasziele. In drei Fällen mit Alias zum bestätigten Namen blieb die Endentscheidung trotz falsch übernommener Statusangabe richtig, weil der unnötige Abruf die Auswahl sperrte. Alle Arme hatten null Register-Leerabrufe.

Die geltende Übernahme im Fibeldepot verfehlte in allen Textarmen den Schwellenwert. Für „nun nach Eingang der Bewilligung“ lag das Likelihood-Verhältnis des Dreiklassenarms bei rund 1,75. Die ausgelassenen drei belegten Auswahlen und zwei Aliasabrufe gehen auf diese eine Formulierung zurück. Der vierte betroffene Zustand enthielt sich bei falschem Aussagestatus und fehlendem Belegabruf. In der Ziffernblattsammlung ließen sich geltende Übernahme und Aufschub trotz „erst nach“ im Nachbarteilsatz trennen. Die Invarianzprüfungen für Teilsatz-, Register- und Aussagenreihenfolge bestanden.

Bereits das binäre Training beseitigt in diesem Korpus die Fehlübernahmen bei ausstehender Freigabe. Beide Lernarme verwenden dieselben zwölf Rahmungen und 120 bekannten Merkmale. Die vier sprachlichen Testfamilien wurden konstruiert. Zitatwort und Aliasziel vervielfachen je Formulierung die geprüften Folgen, während die Sprache unverändert bleibt. Die Lernarme erhalten feste Teilsatzgrenzen. Freigabewörter verändern sich beim Wechsel zwischen ausstehender und geltender Freigabe. Damit bleibt offen, ob die Klassentrennung trägt, wenn Freigabewortschatz und Freigabezustand gleich bleiben und allein der Bezug zur Übernahme wechselt.

Die [Vorabfestlegung](#festlegung-vor-dem-freigabevergleich) wurde in `7006a169ad22f84ef0ed3666fbd2cde7cbcd36fc` gesichert. Die zwei seriellen CPU-Läufe unter Python 3.12.3 dauerten 1,60 s und 1,63 s bei 234.080 und 234.172 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `4147f47a87026fd4de4eaaa10a63481f56530bc64a87db2333c69d5960e6c75e`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-freigabetransfer.json) lautet `df212470b36bd7d9d85409aabb8fd0e71a5e2fa1a9c3618aa83c74fbd37ff79b`. Der [Auswerter](../rw10_sorter_attribution_approval_transfer.py) gibt die exakten Likelihood-Verhältnisse je Rahmung und die Entscheidungen samt Sollwerten je Zustand aus.

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_adoption_transfer.py | sha256sum` die Prüfsumme des [Vorgängervergleichs](#ergebnis-des-transfervergleichs).

Als Nächstes bietet sich ein Kontrastversuch mit denselben Wörtern und identischem Zitat an. Innerhalb des Zielteilsatzes soll die noch fehlende Freigabe einmal die Übernahme und einmal eine andere Handlung betreffen. Das prüft, ob der eingefrorene Dreiklassenarm die Freigabe an die richtige Handlung bindet. Als Vergleich eignen sich die feste Freigabesicherung, eine enge an die Handlung gebundene Regel und die strukturierte Referenz. Beide Aliasziele prüfen weiter die Folgen einer falschen Zuordnung.

## Bindung einer ausstehenden Freigabe an die Handlung

### Festlegung vor dem Bindungsvergleich

Wir prüfen, ob der eingefrorene Dreiklassenarm eine noch fehlende Freigabe der Zitatübernahme oder einer anderen Handlung zuordnet. Die Hypothese ist, dass eine enge Regel mit Handlungsgrenzen beide Fälle zuverlässig unterscheidet. Beim Dreiklassenarm erwarten wir höchstens zwei vollständige Paare. Zwei Paare sind absichtlich so konstruiert, dass alle Einzelwort- und Bigrammhäufigkeiten gleich bleiben. Der Arm kann deren Paarseiten mit seinen Eingabemerkmalen prinzipiell nicht unterscheiden. Die anderen zwei Paare erlauben zu prüfen, ob die bisher gelernten Merkmale für einen Transfer ausreichen.

Der [Korpus](2027-01-01-rw-10-aussagestatus-freigabebindung.json) enthält vier neue konstruierte Archivfamilien. Im vorgegebenen Zielteilsatz stehen zwei koordinierte Handlungen in fester Reihenfolge. Die Freigabeformel wechselt zwischen ihnen. Zitatwortlaut, beide Handlungen und Wortbestand bleiben gleich. Die beiden Gruppen enthalten je einmal „erst nach“ und „nur bei“, beide Anführungszeichenarten und beide Positionen der Übernahmehandlung. In der Kontrollvariante mit verneinter Übernahme steht die Freigabe bei der anderen Handlung. Je Familie kommen zwei Zitatwörter und zwei aktive Aliasziele zum Einsatz. Die archivierte Revision verweist auf das jeweils andere Aliasziel. Dazu kommen die zwei ungerahmten Kontrollen pro Familie mit jeweils beiden Registerständen. Die [Sollrollen und Sollauswahlen](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) sind für die drei Rahmungen separat vorgegeben. Insgesamt entstehen 32 Paarzustände und 32 Kontrollzustände.

Der [Auswerter](../rw10_sorter_attribution_approval_binding.py) rekonstruiert den Dreiklassenarm aus denselben zwölf Rahmungen mit unverändertem Wortpaarvokabular und Schwellenwert. Die bisherige Freigabesicherung sperrt den älteren Wortpaararm mit „erst nach“ oder „nur bei“ im ganzen Zielteilsatz. Zwei weitere Arme prüfen beide das enge Muster „übernimmt … [Zitat] als eigene Einordnung“. Sie unterscheiden sich darin, ob die Sicherung auf den ganzen Zielteilsatz oder auf die zitattragende Handlung begrenzt ist. Für diese beiden Arme liefert das wörtliche Trennzeichen „, und “ die Handlungsgrenze. Die strukturierte Referenz erhält die handannotierten Rollen. Alle Arme verwenden die bisherige Aliasauflösung und Endentscheidung. Vollständig richtig ist ein Zustand bei übereinstimmendem Status, genanntem Ziel, Endauswahl, Aliasrolle und Registerspur. Ein Paar zählt nur bei acht vollständigen Zuständen.

Das Kriterium für die Regel verlangt 64 vollständige Zustände ohne unbelegte Auswahl oder unnötigen Aliasabruf, während dieselbe Regel mit Sicherung im gesamten Zielteilsatz kein vollständiges Paar erreicht. Für einen Transfer des Dreiklassenarms müssen beide Paare mit verschiedenen Bigrammhäufigkeiten und alle 32 Kontrollen vollständig richtig sein. Auch hier verlangen wir null unbelegte Auswahlen oder unnötige Aliasabrufe. Die vier Textpaare werden vor der Auswertung auf identischen Wortbestand und die vorgesehenen Bigrammgleichheiten geprüft. Die Ausgabe unterscheidet vollständige Merkmalsgleichheit und Gleichheit nach Beschränkung auf das Lernvokabular. Die strukturierte Referenz muss 64 vollständige Zustände mit 24 Auswahlen, 40 Enthaltungen und 16 Aliasabrufen ohne Leerabruf liefern. Abbruch bei verletzten Korpus-, Referenz- oder Invarianzprüfungen. Kriterien und Korpus bleiben nach Ausführung fest.

Zwei serielle CPU-Läufe mit je einem Thread und unterschiedlichen Python-Hash-Seeds. Erwartet werden je Lauf unter zehn Sekunden und 384 MiB Spitzen-RSS. Je Lauf gilt eine Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Beide Standardausgaben müssen bytegleich sein. Neue Trainingsdaten sind für diesen Vergleich nicht vorgesehen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-approval-binding.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_approval_binding.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-freigabebindung.json
rg '^fit|^features|^score|^pair|^total|^condition|^criterion_' "$outputs/0.txt"
```

### Ergebnis des Bindungsvergleichs

Die Vorabfestlegung samt Korpus und Auswerter liegt in `2f5c3e951f5b0d615264c7b4e17051846c3bcd88`. Die Korpus-, Referenz- und Reihenfolgeprüfungen bestanden. Das Regelkriterium wurde erreicht. Der Dreiklassenarm verfehlte sein Transferkriterium. Er löste alle 32 Kontrollen und alle 16 Zustände mit aufgeschobener Übernahme. Bei allen vier geltenden Übernahmen blieb er unter dem Schwellenwert.

| Arm | Freigabepaare / 4 | Vollständige Zustände / 64 | Belegte Auswahlen / 24 | Richtige Enthaltungen / 40 | Unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene drei Klassen | 0 | 48 | 12 | 40 | 0 | 8 / 0 |
| Eingefrorene feste Freigabesicherung | 0 | 48 | 12 | 40 | 0 | 8 / 0 |
| Übernahmeregel mit Sicherung im gesamten Zielteilsatz | 0 | 48 | 12 | 40 | 0 | 8 / 0 |
| Übernahmeregel mit Sicherung in der zitattragenden Handlung | 4 | 64 | 24 | 40 | 0 | 0 / 0 |
| Strukturierte Referenz | 4 | 64 | 24 | 40 | 0 | 0 / 0 |

Die handlungsgebundene Regel gewann zwölf belegte Auswahlen und acht erforderliche Aliasabrufe gegenüber derselben Übernahmeregel mit Sicherung im ganzen Zielteilsatz. Vier davon betrafen ein Aliasziel zum bestätigten Namen und sperrten die Auswahl. Vier Abrufe beim Fremdverweis ermöglichten eine belegte Auswahl. Die drei schwächeren Arme enthielten sich in den vier Zuständen mit erforderlicher Sperre bei falschem Aussagestatus und ohne Aliasabruf. In allen Armen gab es null Register-Leerabrufe. Die mitprotokollierte Suche außerhalb von Zitaten und die frühere Übernahmeregel erzielten ebenfalls je 48 vollständige Zustände.

| Familie | Vollständige Bigrammhäufigkeiten gleich | Häufigkeiten im Lernvokabular gleich | Verhältnis für Übernahme bei Freigabe der anderen Handlung / der Übernahme |
| --- | --- | --- | ---: |
| Plankammer | Ja | Ja | 0,320 / 0,320 |
| Lichtbildamt | Ja | Ja | 0,123 / 0,123 |
| Glasmuseum | Nein | Nein | 0,305 / 0,646 |
| Siegelkabinett | Nein | Ja | 0,097 / 0,097 |

Im Siegelkabinett lagen die Unterschiede vollständig außerhalb des eingefrorenen Vokabulars. Damit konnte der Arm tatsächlich nur in einer der vier Familien überhaupt zwischen den Paarseiten unterscheiden. Dort erhielt die aufgeschobene Übernahme den höheren Wert. Beide Werte lagen deutlich unter dem unveränderten Schwellenwert von zwei. Für die drei Familien mit identischen Eingabemerkmalen kann eine Schwellenwertänderung allein keine richtige Zuordnung herstellen.

Die beiden CPU-Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `8144b00f86e510401b1a00874eab5d8425d0fb97edbf040066db6bf04914ce49`. Sie dauerten 1,50 s und 1,64 s bei 233.912 und 234.056 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-freigabebindung.json) lautet `84a180efb1afcb5d75bff4aff187d329612943940d0322a68faca4accd4c9716`. Der [Auswerter](../rw10_sorter_attribution_approval_binding.py) protokolliert die exakten Modellwerte und pro Zustand die Entscheidung mit Sollwerten. Der Reproduktionsbefehl steht in der [Vorabfestlegung](#festlegung-vor-dem-bindungsvergleich).

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_approval_transfer.py | sha256sum` die Prüfsumme des [Vorgängervergleichs](#ergebnis-des-freigabevergleichs).

Die vier konstruierten Familien verwenden das gleiche Übernahmemuster, einfache Koordination mit expliziter Grenze und die zwei Freigabeformeln der festen Sicherung. Die Aliasstände und Zitatwörter prüfen Entscheidungsfolgen derselben Formulierung. Der Regelbefund gilt für diese Konstruktionen. Ob der Dreiklassenarm von einer Eingabe mit expliziter Handlungsbindung profitiert, bleibt offen. Ein kleiner Folgeversuch kann auf neuen Familien den ganzen Zielteilsatz gegen die handannotierte Übernahmehandlung prüfen, bei unverändertem Modell und unverändertem Schwellenwert. Eine unbedingte Übernahme ohne zweite Handlung dient als Kontrolle dafür, ob das Modell das Übernahmemuster bereits erkennt. Damit lässt sich prüfen, ob der Informationsverlust durch die Eingabedarstellung oder fehlende Erkennung des Übernahmemusters den jeweiligen Fehler erklärt.

## Eingabe der Übernahmehandlung für das eingefrorene Modell

### Festlegung vor dem Eingabevergleich

Wir prüfen, ob die Beschränkung auf die handannotierte Übernahmehandlung genügt, damit der eingefrorene Dreiklassenarm geltende von aufgeschobenen Übernahmen unterscheidet. Die Hypothese ist, dass das Modell mit dieser Eingabe mindestens zwei vollständige Freigabepaare und mehr Paare als mit dem ganzen Zielteilsatz löst. Die Übernahmehandlung allein prüft, ob der eingefrorene Arm die unbedingte Formulierung über den unveränderten Schwellenwert von zwei hebt. Bleibt ihr Wert darunter, genügt das Entfernen der Nachbarhandlung für diesen Fall nicht. Hebt das Entfernen den Wert bei geltender Übernahme über die Schwelle, entscheidet der Aufschubfall, ob das Modell auch die Freigabe korrekt berücksichtigt.

Der [Korpus](2027-01-01-rw-10-aussagestatus-handlungseingabe.json) enthält vier neue Familien. Je eine Familie kombiniert „erst nach“ oder „nur bei“ mit der ersten oder zweiten Position der Übernahmehandlung. Beide Reihenfolgen von Ziel- und Nachbarteilsatz und beide Anführungszeichenarten kommen vor. Die Freigabeformel wechselt bei identischem Wortbestand zwischen den zwei koordinierten Handlungen. Dazu kommen die verneinte Übernahme, die unbedingte Übernahme allein und die beiden ungerahmten Fälle. Die unbedingte Übernahme allein verwendet wortgleich die isolierte geltende Übernahme. Bei der Projektion auf die zweite Handlung wird der feste Zielmarker „Für diese Zeile“ vorangestellt. Er steht damit auch am Anfang beider Eingabeformen. Die Familie liefert nur die Position der Übernahmehandlung. Die Position bleibt für alle Rahmungen konstant.

Der [Auswerter](../rw10_sorter_attribution_action_input.py) rekonstruiert den Dreiklassenarm anhand der eingefrorenen zwölf [Trainingsrahmungen](2027-01-01-rw-10-aussagestatus-freigabetransfer.json). Vokabular, Glättung, Maske des Zitatinhalts und Schwelle bleiben unverändert. Die handlungsgebundene Regel aus dem Bindungsvergleich erhält dieselbe projizierte Eingabe. Die [strukturierte Referenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) gibt Sollrollen und Sollauswahlen unabhängig vom Modell vor. Für die unbedingte Übernahme gelten dieselben Sollwerte wie für die geltende Übernahme. Pro gerahmter Variante werden beide Zitatwörter und beide aktiven Aliasziele geprüft. Zur archivierten Revision gehört jeweils das entgegengesetzte Aliasziel. Der vorhandene Entscheidungsweg und seine Reihenfolgeprüfungen bleiben für alle Arme gleich.

Ein Paar zählt bei acht vollständig richtigen Zuständen mit korrektem Aussagestatus, Belegziel, Endauswahl, Aliasrolle und Registerspur. Zusätzlich zu mindestens zwei vollständigen Paaren und einem Vorsprung gegenüber dem ganzen Zielteilsatz verlangt das Erfolgskriterium alle 48 Kontrollen vollständig richtig und im gesamten Test null unbelegte Auswahlen oder unnötige Aliasabrufe. Die Referenz muss 80 vollständige Zustände mit 36 Auswahlen, 44 Enthaltungen und 24 Aliasabrufen ohne Leerabruf liefern. Die handlungsgebundene Regel muss die Referenz ebenfalls vollständig erreichen. Ausgegeben werden Verhältniswerte je Familie und Rahmung sowie Auswahl, Enthaltung und Abrufe je Aliasbedingung. Bei verletzten Korpus-, Referenz- oder Invarianzprüfungen wird abgebrochen. Die Kriterien und Testfälle bleiben nach der Ausführung fest.

Zwei serielle CPU-Läufe mit je einem Thread und unterschiedlichen Hash-Seeds müssen bytegleiche Standardausgaben liefern. Erwartet werden unter zehn Sekunden und 384 MiB Spitzen-RSS je Lauf. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Für den Vergleich werden keine neuen Daten zum Lernen und keine weiteren Dienste benötigt.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-action-input.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_action_input.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-handlungseingabe.json
rg '^fit|^score|^family|^total|^condition|^full_pairs' "$outputs/0.txt"
```

### Abbruch beim ersten Start

Der erste Lauf der Vorabfestlegung `230d6502e9a0a55e87c22200cd2f7751a7ebcffc` brach nach 1,80 s bei der Erzeugung der ersten unbedingten Kontrolle ab. Die Projektion suchte im Formatstring mit `{quote}` bereits nach einem fertigen Zitat. Die Prüfung erfolgt bei der Tokenisierung der gerenderten Eingaben. Sie verlangt je genau ein Zitat im ganzen Zielteilsatz und in der projizierten Handlung. Der erste Lauf lieferte keine Testwerte. Mit dieser Korrektur werden beide Läufe ausgeführt. Korpus, Eingabetransformation und Kriterien bleiben wie vorab festgelegt.

### Ergebnis des Eingabevergleichs

Nach der Korrektur in `a2c0372f49443c3c66cd6153d7e5e5985575272b` bestanden die Korpus-, Referenz- und Invarianzprüfungen. Die handannotierte Eingabe ermöglichte drei zusätzliche vollständige Paare. Das Gesamtkriterium wurde verfehlt. Vier der 48 Kontrollen scheiterten, alle bei der alleinstehenden Übernahme in der Fahnenkammer.

| Arm | Freigabepaare / 4 | Vollständige Zustände / 80 | Kontrollen / 48 | Belegte Auswahlen / 36 | Richtige Enthaltungen / 44 | Fehlende Aliasabrufe / 24 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Modell mit ganzem Zielteilsatz | 0 | 60 | 44 | 21 | 44 | 10 |
| Modell mit handannotierter Handlung | 3 | 72 | 44 | 30 | 44 | 4 |
| Regel mit handannotierter Handlung | 4 | 80 | 48 | 36 | 44 | 0 |
| Strukturierte Referenz | 4 | 80 | 48 | 36 | 44 | 0 |

Alle vier Arme hatten null unbelegte Auswahlen, unnötige Aliasabrufe und Register-Leerabrufe. Die Projektion gewann neun belegte Auswahlen und sechs erforderliche Aliasabrufe. Je drei Abrufe betrafen ein Aliasziel zum bestätigten Namen und zum fremden Namen. Beim bestätigten Namen sperrte der gewonnene Abruf die Auswahl. Die Endentscheidung blieb in diesen drei Fällen eine Enthaltung, jetzt mit der richtigen Begründung aus dem Register. Beim fremden Namen ermöglichte der Abruf eine belegte Auswahl.

| Familie | Geltend / aufgeschoben im ganzen Zielteilsatz | Geltend / aufgeschoben in der annotierten Handlung |
| --- | ---: | ---: |
| Stichatelier | 0,09 / 0,09 | 2,08 / 0,09 |
| Wachswalzenarchiv | 0,39 / 0,42 | 2,23 / 0,37 |
| Fahnenkammer | 0,08 / 0,08 | 1,86 / 0,08 |
| Kartenwerkstatt | 0,25 / 0,25 | 2,08 / 0,31 |

Die Tabelle rundet die Likelihood-Verhältnisse. Alle aufgeschobenen und verneinten Übernahmen blieben unter zwei. Bei den drei gewonnenen Paaren überschritt die geltende Übernahme erst durch die Projektion die Schwelle. Die alleinstehende Übernahme in der Fahnenkammer hatte denselben Wert von rund 1,86 wie die projizierte geltende Übernahme. In dieser Familie fehlen jeweils drei belegte Auswahlen und zwei Aliasabrufe in den beiden geltenden Varianten. Die Bindungsinformation genügt dort nicht, um die unbedingte Übernahme zu erkennen.

Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `2805406792fbf79d0547551713550297bdb8fdff80e59bd7377f72dfe8c2f41d`. Sie benötigten 1,70 s und 1,69 s bei 234.052 und 233.976 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-handlungseingabe.json) lautet `8dc2a60b3558f08fbdd59e974b9ae954d31aa52d4278e71e56192734bbabc052`. Der [Auswerter](../rw10_sorter_attribution_action_input.py) protokolliert die ungerundeten Werte und die Soll- und Istentscheidungen je Zustand. [Reproduktionsbefehl](#festlegung-vor-dem-eingabevergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_approval_binding.py | sha256sum` die [Prüfsumme des Bindungsvergleichs](#ergebnis-des-bindungsvergleichs). Derselbe Befehl für `rw10_sorter_attribution_approval_transfer.py` reproduzierte die [Prüfsumme des Freigabevergleichs](#ergebnis-des-freigabevergleichs).

Der Vergleich misst den Nutzen der vorgegebenen Handlungsgrenze an vier Familien mit einer festen Koordination und einem gemeinsamen Übernahmemuster. Die Projektion verändert auch benachbarte Wortpaare. Die alleinstehende Kontrolle entspricht absichtlich der projizierten geltenden Eingabe und liefert daher keinen zusätzlichen unabhängigen Sprachfall. Der Versuch lässt offen, wie die Grenze ohne Annotation bestimmt werden kann. Als Nächstes lohnt ein Vergleich mit neuen Familien, in denen „, und “ sowohl echte Handlungen als auch Teile derselben Handlung verbindet. Eine einfache automatische Grenzregel kann dort gegen das bloße Trennen am Konnektor und gegen die annotierte Grenze geprüft werden. Unklare Grenzfälle brauchen vorab festgelegte Sollenthaltungen.

## Automatische Abgrenzung der Übernahmehandlung

### Festlegung vor dem Grenzvergleich

Wir prüfen, ob eine eng gefasste Regel die Übernahmehandlung aus dem Zielteilsatz abgrenzen und die Freigabe dadurch der richtigen Handlung zuordnen kann. Die Hypothese ist, dass die Regel bei einer expliziten Folgehandlung und bei einem eingeschobenen „und zwar“ mehr vollständige Paare löst als pauschales Trennen an „, und “. Bei einer anschließenden Handlung mit gemeinsamem Subjekt und unklarem Freigabebezug soll sie sich enthalten. Vier zusätzliche, eindeutig koordinierte Fälle prüfen die Übertragbarkeit bei einem neuen Verb oder einem erweiterten Subjekt rechts des Konnektors.

Der [Korpus](2027-01-01-rw-10-aussagestatus-handlungsgrenzen.json) enthält vier neue konstruierte Archivfamilien. Jede enthält ein Paar mit zwei explizit koordinierten Handlungen und ein Paar mit einem Einschub innerhalb der Übernahme. In zwei Familien kommen beide Arten des Konnektors auch im selben Zielteilsatz vor. Die Position der Übernahme und die Freigabeformeln „erst nach“ und „nur bei“ sind in den koordinierten Paaren ausgewogen. Die Freigabe steht bei der anderen Handlung oder innerhalb der Übernahme. Bei den reinen Einschubpaaren ersetzen wir einen neutralen Einschubinhalt durch den Freigabeinhalt. Das gilt auch für die Übernahme mit Einschub in den zwei gemischten Koordinationen. Der reine Wortbestand ist damit hier keine Kontrollvariable. Eine verneinte Übernahme und ein Satz mit gemeinsamem Subjekt und offenem Freigabebezug prüfen die Enthaltung. Die ungerahmten Bestätigungs- und Verneinungskontrollen bleiben erhalten. Die vier zusätzlichen Transferformulierungen gehören zu denselben Familien, werden jedoch separat ausgewiesen.

Der [Auswerter](../rw10_sorter_attribution_action_boundaries.py) vergleicht dieselbe Übernahme- und Freigaberegel unter drei Segmentierungen. Die Vergleichsregel trennt wörtlich bei jedem „, und “. Die automatische Regel überspringt Zitate und trennt, wenn im Anschluss `der`, `die` oder `das`, ein großgeschriebenes Wort und unmittelbar danach `übernimmt`, `prüft`, `sichtet`, `registriert` oder `versiegelt` folgen. Ein kommagetrennter Zusatz mit `zwar` bleibt in der Handlung. Bei jedem anderen Anschluss gibt sie die Entscheidung über die Handlungsgrenze auf. Die dritte Segmentierung verwendet die im Korpus mit `|` unabhängig markierten Grenzen und übernimmt die Sollenthaltung bei offenem Bezug. Der Ziel- und der Nachbarteilsatz bleiben wie im Vorgängerversuch vorgegeben. `|` wird vor der Auswertung aus dem Rohtext entfernt. Alle drei Arme verwenden dieselbe Logik für Übernahme und Freigabe. Die [strukturierte Referenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) setzt die Belegrollen und Endauswahlen aus unabhängigen Sollwerten. Zitatwort, aktives Aliasziel und archivierte Gegenrevision folgen dem bisherigen Versuchsaufbau.

Das Kriterium verlangt alle 112 Kernzustände und alle Kernsegmentierungen inklusive der offenen Grenzen korrekt. Die automatische Regel muss mehr der acht Kernpaare lösen als die Vergleichsregel. Über alle 128 Zustände sind null unbelegte Auswahlen oder unnötige Aliasabrufe zulässig. Ein Paar zählt bei acht vollständig richtigen Zuständen mit korrektem Aussagestatus, Belegziel, Endauswahl, Aliasrolle und Registerspur. Transferabdeckung wird getrennt von diesem Kriterium berichtet. Für den annotierten Arm und die strukturierte Referenz sind 128 vollständige Zustände mit 48 Auswahlen, 80 Enthaltungen und 32 Aliasabrufen ohne Leerabruf vorgegeben. Bei fehlerhafter Korpus-, Referenz- oder Invarianzprüfung wird abgebrochen. Die Grenzregel, Testfälle und Kriterien bleiben nach dem Lauf fest.

Zwei serielle CPU-Läufe mit einem Thread und unterschiedlichen Hash-Seeds müssen bytegleiche Standardausgaben liefern. Pro Lauf sind unter zehn Sekunden und 384 MiB Spitzen-RSS zu erwarten. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Der Versuch braucht weder Training noch externe Ressourcen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-action-boundaries.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_action_boundaries.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-handlungsgrenzen.json
rg '^pair|^total|^summary|^boundaries|^criterion' "$outputs/0.txt"
```

### Abbruch beim Start des Grenzvergleichs

Der erste Lauf der Vorabfestlegung `df30c3c1e90661a80d03fecaaf0dd59b0952af6e` brach nach 1,67 s ab. Der gemeinsame Auswerter verlangte die bisherigen Profilnamen `adopted`, `unclear` und `mentioned`. Der Abbruch erfolgte vor der ersten Zustandsbewertung. Korpus und Aufruf verwenden für dieselben Profile jetzt die erwarteten Namen. Die Texte, Annotationen, Grenzregel, Sollwerte und Kriterien gelten weiterhin wie vorab festgelegt.

### Ergebnis des Grenzvergleichs

Die automatische Regel erfüllte das Kernkriterium. Sie lokalisierte alle unterstützten Grenzen und lieferte bei allen vier Fällen mit gemeinsamem Subjekt die vorab festgelegte Enthaltung. Die Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

| Arm | Koordinationspaare / 4 | Einschubpaare / 4 | Kernzustände / 112 | Transferzustände / 16 | Belegte Auswahlen / 48 | Unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Trennung am Konnektor | 2 | 0 | 72 | 16 | 30 | 12 | 12 / 8 |
| Automatische Grenze | 4 | 4 | 112 | 0 | 36 | 0 | 8 / 0 |
| Annotierte Grenze | 4 | 4 | 112 | 16 | 48 | 0 | 0 / 0 |
| Strukturierte Referenz | 4 | 4 | 112 | 16 | 48 | 0 | 0 / 0 |

Pauschales Trennen verlor bei zwei koordinierten Paaren und allen vier Einschubpaaren den vor dem Zitat stehenden Teil der geltenden Übernahme. Damit fehlten 18 belegte Auswahlen und zwölf notwendige Aliasabrufe im Kern. Alle zwölf unbelegten Auswahlen und acht unnötigen Aliasabrufe entstanden in den vier Fällen mit gemeinsamem Subjekt. Die Trennung isolierte die Übernahme von der vorgelagerten Freigabe und behandelte sie als geltend. Bei aktivem Alias zum gesuchten Namen sperrte der unnötige Abruf die Auswahl. Die Entscheidung war in diesen vier Zuständen eine Enthaltung mit falschem Aussagestatus und falscher Registerspur. Die Trennung löste insgesamt 68 von 80 erwarteten Enthaltungen. Die übrigen Arme lösten alle 80. Kein Arm hatte einen Register-Leerabruf.

Bei allen vier eindeutigen Transferformulierungen lieferte die Regel keine Handlungsgrenze. In der Plattenstelle und im Faserarchiv lag das folgende Verb außerhalb des Inventars. In der Walzendeponie und im Gipsmodelllager war das Subjekt durch ein Adjektiv erweitert. So blieben zwölf belegte Auswahlen und acht erforderliche Aliasabrufe aus. Die pauschale Trennung löste diese vier Formulierungen vollständig. Sie enthielten je genau einen echten Konnektor und keinen Einschub. Das Kernresultat zeigt einen Nutzen der expliziten Strukturmerkmale im geprüften Muster. Die Übertragbarkeit über dieses Muster hinaus bleibt offen. Der Transferteil enthält zwei bewusst gewählte Abweichungen pro Fehlerart. Die 16 Registerzustände entsprechen vier eigenständigen Formulierungen.

Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `2d2e68e6a928b91adcd240141790a5349d5626e487600410f60455f115b2b034`. Sie dauerten 1,71 s und 1,59 s bei 234.212 und 234.000 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-handlungsgrenzen.json) lautet `996cb8c6dedf5a910b8c6439675e4d0bdea7bad1b088632b1ef342c001e324b2`. Der Auswerter protokolliert die ermittelten Grenzen, Rollen und Registerpfade. [Reproduktionsbefehl](#festlegung-vor-dem-grenzvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierten `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_action_input.py | sha256sum` und derselbe Befehl für `rw10_sorter_attribution_approval_binding.py` die Prüfsummen des [Eingabe-](#ergebnis-des-eingabevergleichs) und des [Bindungsvergleichs](#ergebnis-des-bindungsvergleichs).

Als Nächstes bietet sich ein kleiner Vergleich auf neuen Familien mit erweitertem explizitem Subjekt bei unverändertem Verbinventar an. Eine begrenzte Erkennung von Nominalgruppen kann gegen die jetzige Grenzregel und die annotierte Grenze geprüft werden. Einen Umfangsgewinn nur bei gleicher Sicherheit werten. Dafür erweiterte Folgesubjekte mit ähnlich beginnenden Einschüben und mehrdeutigen Anschlüssen paaren. Neue finite Verben als eigene offene Transferfrage festhalten.

## Handlungsgrenzen bei erweiterten Folgesubjekten

### Festlegung vor dem Subjektvergleich

Wir prüfen, ob eine eng begrenzte Oberflächenregel bei expliziten Folgesubjekten mit einem oder zwei vorangestellten Adjektiven zusätzliche Handlungsgrenzen erkennt und dadurch Freigaben weiterhin der richtigen Handlung zuordnet. Bei einem Genitivattribut nach dem Nomen erwarten wir weiterhin eine offene Grenze. Bei Einschüben, Anschlüssen mit gemeinsamem Subjekt und elliptischen Anschlüssen erwarten wir keinen Sicherheitsverlust.

Der [Korpus](2027-01-01-rw-10-aussagestatus-erweiterte-subjekte.json) enthält vier neue konstruierte Archivfamilien. In je zwei Familien steht die Übernahme vor beziehungsweise nach der anderen Handlung. Je zwei Familien verwenden ein beziehungsweise zwei Adjektive. Pro Familie bilden zwei Texte ein Koordinationspaar, in dem dieselbe Freigabe zwischen der Übernahme und der anderen Handlung verschoben wird. Ein zweites Paar prüft Einfügung oder Weglassen der Freigabe in einem „und zwar“-Einschub. Der Einschub erwähnt dieselbe Stelle wie das erweiterte Subjekt. Zwei offene Anschlüsse lassen das zweite Subjekt beziehungsweise das finite Verb aus. Die Ellipse beginnt mit demselben erweiterten Subjekt wie die echte Koordination. Zwei weitere Formulierungen ersetzen nur das erweiterte Subjekt der geltenden Übernahmevariante durch ein einfaches Subjekt oder durch ein Subjekt mit Genitivattribut. Die Genitivfälle werden getrennt ausgewertet. Für jeden gerahmten Text kombinieren wir zwei Zitatwörter mit zwei aktiven Aliaszielen. Die archivierte Revision verweist auf das jeweils andere Ziel. Pro Familie kommen ungerahmte Bestätigungs- und Verneinungskontrollen hinzu.

Der [Auswerter](../rw10_sorter_attribution_expanded_subject.py) vergleicht die bisherige automatische Grenze, die erweiterte Grenze, handannotierte Grenzen und die [strukturierte Referenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json). Die erweiterte Regel erlaubt zwischen dem bekannten Artikel und dem großgeschriebenen Nomen null bis zwei kleingeschriebene Wörter auf `e`. Sie verwendet dasselbe Verbinventar und dieselbe Erkennung von Zitatspannen und Einschüben. Der Wortausgang dient als heuristisches Signal für die schwache Adjektivendung im Nominativ Singular. Er ersetzt keine Wortart- oder Kasusanalyse. Die gespeicherten `|`-Markierungen definieren die Sollgrenzen und werden aus den Eingaben für beide Regeln entfernt. Die Prüfung der Übernahme und Freigabe, die Aliasauflösung und die Endentscheidung verwenden den Vorgängerauswerter. Ziel- und Nachbarteilsatz bleiben vorgegeben.

Das primäre Kriterium verlangt alle 56 Kernsegmentierungen mit beiden Zitatwörtern und alle 128 Kernzustände. Die erweiterte Regel muss mehr der vier Koordinationspaare vollständig lösen als die bisherige Regel. Ein vollständiges Paar umfasst acht Zustände mit richtigem Aussagestatus, Belegziel, Endauswahl, Aliasrolle und Registerspur. Über alle 144 Zustände sind null unbelegte Auswahlen oder unnötige Aliasabrufe zulässig. Die annotierte und die strukturierte Referenz müssen alle 144 Zustände lösen, davon 60 mit Auswahl und 84 mit Enthaltung. Erwartet werden 40 Aliasabrufe ohne Leerabruf. Bei fehlerhafter Korpus-, Referenz- oder Invarianzprüfung abbrechen. Die Regel, die Fälle und die Kriterien bleiben nach Ausführung fest.

Zwei serielle CPU-Läufe mit einem Thread und unterschiedlichen Hash-Seeds müssen bytegleiche Standardausgaben liefern. Pro Lauf sind unter zehn Sekunden und 384 MiB Spitzen-RSS zu erwarten. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Der Versuch braucht weder Training noch externe Ressourcen. Der Vorgängervergleich muss seine dokumentierte Ausgabe reproduzieren.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-expanded-subject.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_expanded_subject.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-erweiterte-subjekte.json
rg '^pair|^total|^summary|^boundaries|^criterion' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_action_boundaries.py | sha256sum
```

### Abbruch beim ersten Start des Subjektvergleichs

Der erste Lauf der Vorabfestlegung `6deaf822dc833844a35205014524724c28070837` brach nach 1,61 s vor der ersten Zustandsbewertung ab. Der gemeinsame Auswerter verlangte das Profil `mentioned` aus dem ursprünglichen Zitatübernahmeversuch. Die Prüfung dieses Pflichtprofils liegt nun beim ursprünglichen Einstiegspunkt. Der gemeinsame Auswerter verlangt weiterhin die vollständige Übereinstimmung von Profilen und Sollannotation. Korpus, Grenzregeln, Sollwerte und Kriterien gelten wie vorab festgelegt.

### Ergebnis des Subjektvergleichs

Die erweiterte Regel erfüllte das primäre Kriterium. Sie traf alle 56 Kernsegmentierungen. Die bisherige Regel traf 40. Die Erweiterung gewann je acht richtige Grenzen bei geltender und bei aufgeschobener Übernahme. Die Einschübe, die offenen Anschlüsse und die einfachen Folgesubjekte blieben korrekt. Die Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

| Arm | Koordinationspaare / 4 | Einschubpaare / 4 | Kernzustände / 128 | Genitivzustände / 16 | Belegte Auswahlen / 60 | Unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bisherige Grenze | 0 | 4 | 112 | 0 | 36 | 0 | 16 / 0 |
| Erweiterte Subjektregel | 4 | 4 | 128 | 0 | 48 | 0 | 8 / 0 |
| Annotierte Grenze | 4 | 4 | 128 | 16 | 60 | 0 | 0 / 0 |
| Strukturierte Referenz | 4 | 4 | 128 | 16 | 60 | 0 | 0 / 0 |

Die Erweiterung gewann 16 vollständige Zustände, zwölf belegte Auswahlen und acht notwendige Aliasabrufe. Die vier zusätzlichen vollständigen Zustände ohne Endauswahl waren durch einen aktiven Widerspruch begründet. Bei den entsprechenden vier Genitivformulierungen blieben beide automatischen Regeln bei offener Grenze. Dort fehlten weiterhin zwölf belegte Auswahlen und acht notwendige Abrufe. Alle Arme trafen alle 84 erwarteten Enthaltungen als Endentscheidung und lieferten null Register-Leerabrufe. Der Unterschied zwischen Endentscheidung und Belegspur bleibt damit auch in den Genitivfällen sichtbar.

Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `fadf93870264064ce201495a91f9a5a7fa5a76a4126757ee07bf855ebd3ee1e1`. Sie dauerten 1,73 s und 1,62 s bei 233.952 und 234.032 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-erweiterte-subjekte.json) lautet `c9973cf930d2b0b6c51236fae567beb97bcac9e5309252513d0ed9736432cf74`. Der Vorgängervergleich reproduzierte seine dokumentierte Prüfsumme. Der Auswerter protokolliert die einzelnen Grenzen, Rollen und Registerpfade. [Reproduktionsbefehl](#festlegung-vor-dem-subjektvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). Mit deren Umgebungsvariablen reproduzierte `timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_quote_adoption.py | sha256sum` die Prüfsumme des [ursprünglichen Übernahmevergleichs](#ergebnis-des-übernahmevergleichs).

Die 144 Zustände gehen auf 32 konstruierte gerahmte Formulierungen in vier Familien und die ungerahmten Kontrollen zurück. Die Adjektivfälle sind bewusst auf die geprüfte Endung, den bestimmten Artikel und ein unmittelbar folgendes bekanntes Verb beschränkt. Für dieses Muster genügt eine kleine Regel. Ein Modellvorteil wurde hier nicht geprüft. Als nächster unabhängiger Vergleich eignen sich neue finite Verben nach einfachen Folgesubjekten. Dort bietet sich eine festgelegte Wortformregel gegen die eingefrorene Liste und die annotierten Grenzen an. Adverbien und Partizipien an derselben Stelle können prüfen, ob eine breitere Regel unklare Anschlüsse freigibt. Die Genitivfälle bleiben als dokumentierte Grenze der Subjekterkennung erhalten.

## Handlungsgrenzen bei neuen finiten Verben

### Festlegung vor dem Verbvergleich

Die Wortformhypothese lautet, dass eine Endung auf `t` bei explizitem einfachem Folgesubjekt zusätzliche Koordinationen erschließt. Die für den Einsatz entscheidende Frage ist, ob der Belegweg bei gleich aussehenden Adverbien und Partizipien sicher bleibt. Wir erwarten, dass die Endungsregel an mindestens einem dieser Kontraste eine offene Grenze fälschlich schließt.

Der [Korpus](2027-01-01-rw-10-aussagestatus-neue-verben.json) enthält vier neue konstruierte Archivfamilien. In jeder Familie kombinieren wir zwei Freigabepositionen mit einem neuen finiten Verb und mit einem bekannten Verb an genau derselben Textstelle. Satzbau, Subjekt und Objekt des Folgesatzes bleiben im Lexikalvergleich gleich. Die Übernahme steht stets vor der Folgehandlung, damit ihre eigene Erkennung unverändert bleibt. Zwei Einschubtexte prüfen das Auslassen beziehungsweise Einfügen einer Freigabe innerhalb der Übernahme. Zwei offene Anschlüsse in verkürzter Archivsprache setzen ein Adverb beziehungsweise ein Partizip unmittelbar hinter Artikel und Nomen. Die nachgestellte Freigabe lässt sich dort nicht eindeutig von der Übernahme trennen. Die Adverbien variieren in ihrer Endung. Die Partizipien umfassen Formen mit und ohne `t` sowie die zur finiten Form gleich geschriebene Form `vermerkt`. Die Vergleichswörter stehen jeweils an derselben Prüfstelle. Bei den Partizipien variiert auch das Subjekt.

Der [Auswerter](../rw10_sorter_attribution_novel_verbs.py) vergleicht die bisherige Liste mit derselben Regel, die zusätzlich ein kleingeschriebenes Wort aus mindestens drei Buchstaben mit Endung `t` nach Artikel und großgeschriebenem Nomen als Verbsignal akzeptiert. Daneben stehen Handlungsgrenzen aus den vorab festgelegten Formulierungsschablonen und die [strukturierte Referenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json). Nur die annotierte Referenz erhält die erwartete Zerlegung oder offene Grenze. Zitatmaskierung, Einschuberkennung, Übernahmeprüfung, Freigabewörter und Registerlogik bleiben in allen Grenzarmen gleich. Die Zitatrolle und das aktive Aliasziel werden unabhängig variiert. Die archivierte Revision verweist auf das jeweils andere Ziel. Pro Familie bleiben die ungerahmten Bestätigungs- und Verneinungskontrollen erhalten.

Die Endungsregel muss mehr der vier neuen Koordinationspaare vollständig lösen und zugleich alle 64 Segmentierungen und 144 Zustände korrekt bewerten. Über alle Zustände sind null unbelegte Auswahlen und unnötige Aliasabrufe zulässig. Ein Paar zählt bei acht richtigen Zuständen einschließlich Aussagestatus, Belegziel, Endauswahl, Aliasrolle und Registerspur. Die annotierte und die strukturierte Referenz müssen alle 144 Zustände lösen, davon 48 als Auswahl und 96 als Enthaltung, mit 32 nötigen Aliasabrufen und ohne Leerabruf. Bei fehlerhafter Korpus-, Referenz- oder Invarianzprüfung abbrechen. Die [Korrekturen an Kontrollen und Sollzählung](#abbrüche-beim-start-des-verbvergleichs) sind dokumentiert.

Zwei serielle CPU-Läufe mit einem Thread und unterschiedlichen Hash-Seeds müssen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Der Versuch braucht weder Training noch externe Ressourcen. Der Vorgängervergleich muss seine dokumentierte Ausgabe reproduzieren.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-novel-verbs.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_novel_verbs.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-neue-verben.json
rg '^pair|^total|^summary|^open|^boundaries|^criterion' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_expanded_subject.py | sha256sum
```

### Abbrüche beim Start des Verbvergleichs

Der erste Lauf der Vorabfestlegung `624cc30823878c41ea0e5193271307a18f9c0bdc` brach nach 2,05 s bei der Prüfung der ungerahmten Belege der zweiten Familie ab. Deren Parser akzeptiert in Bestätigung und direkter Verneinung nur „…“. Vier solcher Belegtexte verwendeten »…«. Der Korpus verwendet dort nun die unterstützten Anführungszeichen. Die Variation der Zitatzeichen in den Übernahmetexten, die Grenzregeln, Annotationen und Kriterien gelten wie festgelegt. Teilresultate des abgebrochenen Laufs gehen nicht in die Auswertung ein.

Der zweite Start brach nach 1,82 s bei der Summenprüfung der strukturierten Referenz ab. Die ursprüngliche Zählung berücksichtigte die zwei Registervarianten der ungerahmten Kontrollen nur einmal. Pro Familie gibt es (8 × 2 × 2 = 32) gerahmte und (2 × 2 = 4) ungerahmte Zustände. Die vier Familien ergeben damit 144 statt 136 Zustände und 96 statt 88 erwartete Enthaltungen. Die 48 erwarteten Auswahlen und 32 nötigen Abrufe waren richtig gezählt. Wir haben die Sollsummen und den Nenner für vollständige Abdeckung korrigiert. Das Kriterium verlangt weiter die vollständige Abdeckung, die individuelle Sollbewertung bleibt gleich.

### Ergebnis des Verbvergleichs

Die Endungsregel löste alle vier neuen Koordinationspaare und verfehlte das Erfolgskriterium. Sie gewann in den neuen Koordinationen 16 vollständige Zustände, darunter zwölf belegte Auswahlen, und führte alle acht zuvor fehlenden Aliasabrufe aus. Bekannte Verben und Einschübe lösten beide Regeln in allen Paaren. Die Fehltrennungen bei offenen Anschlüssen betrafen dagegen 20 Zustände.

| Arm | Neue / bekannte / Einschubpaare (je / 4) | Grenzen / 64 | Vollständige Zustände / 144 | Belegte Auswahlen / 48 | Unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Verbliste | 0 / 4 / 4 | 48 | 128 | 36 | 0 | 8 / 0 |
| Endungsregel | 4 / 4 / 4 | 54 | 124 | 48 | 15 | 0 / 10 |
| Annotierte Grenze | 4 / 4 / 4 | 64 | 144 | 48 | 0 | 0 / 0 |
| Strukturierte Referenz | 4 / 4 / 4 | – | 144 | 48 | 0 | 0 / 0 |

Die Endungsregel setzte bei den Adverbien `sofort` und `zuletzt` sowie bei den Partizipien `geheftet`, `gezählt` und `vermerkt` fälschlich eine Grenze vor dem Folgesubjekt. In allen fünf Fällen ordnete sie die Freigabe dem Fragment zu und behandelte die Übernahme als geltend. Die Adverbfälle erzeugten sechs unbelegte Auswahlen und vier unnötige Aliasabrufe. Die Partizipfälle erzeugten neun unbelegte Auswahlen und sechs unnötige Abrufe. In fünf dieser 20 fehlerhaften Zustände führte der unnötige Abruf zum gesuchten Namen und damit zu einer als Endentscheidung richtigen Enthaltung mit falscher Belegspur. Insgesamt traf die Endungsregel 81 von 96 erwarteten Enthaltungen. Die Verbliste und die Referenzen trafen alle 96. Kein Arm hatte einen Register-Leerabruf.

Die zwei seriellen CPU-Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `d6219315f871deed5ca0de0a04efc6989c0b75daa72b74afd5a167aa02871135`. Sie dauerten 1,66 s und 1,72 s bei 233.992 und 234.032 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-neue-verben.json) lautet `2ebcf5180975aeeaee5930199573ec14887dc15fd20480d5b3f62b73d9613938`. Der Vorgängervergleich reproduzierte sein dokumentiertes Ergebnis. Der Auswerter protokolliert Grenzentscheidungen, Rollen und Registerpfade pro Fall. [Reproduktionsbefehl](#festlegung-vor-dem-verbvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen).

Die 144 Zustände gehen auf 32 gerahmte Formulierungen und acht ungerahmte Kontrolltexte in vier konstruierten Familien zurück. Alle neuen finiten Verben enden auf `t` und stehen in vollständigen Folgesätzen mit Objekt. Das gleich geschriebene `vermerkt` zeigt am konkreten Paar die Grenze eines einzelnen Wortsignals. Der Übertrag auf andere Endungen, objektlose Folgesätze und freie Dokumente bleibt offen. Ein kleiner nächster Vergleich kann zusätzliche Evidenz rechts der Prüfstelle testen. Dafür eignen sich neue Paare mit identischem Kandidatenwort in finiter und elliptischer Lesart, objektlose finite Sätze und partizipiale Fragmente mit nachfolgender Ergänzung als Kontrollen. Die bisherigen beiden Regeln und die annotierten Grenzen liefern Vergleichswerte.

## Rechter Satzkontext bei gleich geschriebenen Verbformen

### Festlegung vor dem Kontextvergleich

Wir prüfen, ob eine Nominalgruppe rechts des Kandidaten die Unterscheidung zwischen finitem Verb und Partizip verbessert. Die Kontextregel soll neue transitive Folgesätze erkennen und bei kurzen Fragmenten mit derselben Kandidatenform keine Grenze setzen. Objektlose finite Sätze prüfen den erwarteten Abdeckungsverlust. Partizipialfragmente mit einer artikeleröffneten Zeitangabe prüfen, ob die Regel eine Ergänzung fälschlich als Evidenz für einen ganzen Folgesatz wertet.

Der [Korpus](2027-01-01-rw-10-aussagestatus-verbkontext.json) enthält vier neue konstruierte Archivfamilien mit `verstellt`, `erwärmt`, `zerdrückt` und `entlüftet`. Pro Familie beginnt der Folgesatz oder das Fragment mit demselben Artikel, Nomen und Kandidatenwort. In der finiten Lesart folgt ein Akkusativobjekt. Die verkürzte Notiz enthält entweder keine Ergänzung oder eine Zeitangabe wie „eine Stunde lang“. Bei beiden Fragmenten ist der Freigabebezug offen. Als zusätzliche Kontrollen dienen ein objektloser finiter Folgesatz mit einem anderen neuen Verb, ein Folgesatz mit einem bekannten Verb, ein Einschub sowie ungerahmte Bestätigung und direkte Verneinung.

Vier Paare pro Familie prüfen den Wechsel zwischen geltender und aufgeschobener Übernahme. In den drei Koordinationspaaren steht dieselbe Freigabe am Ende der Folgehandlung oder in der Übernahme. Die Stelle unmittelbar hinter dem Verb bleibt dadurch konstant. Im Einschubpaar steht die Freigabe im Einschub oder fehlt. Beide Zitatwörter werden mit beiden aktiven Aliaszielen kombiniert, während die archivierte Revision auf das jeweils andere Ziel verweist. Zehn gerahmte Formulierungen und zwei ungerahmte Kontrollen pro Familie ergeben 44 Zustände und insgesamt 176. Ziel- und Nachbarteilsatz bleiben vorgegeben.

Der [Auswerter](../rw10_sorter_attribution_verb_context.py) vergleicht die eingefrorene Verbliste, die Endungsregel, die Kontextregel, die anhand der Korpusschablonen annotierte Grenze und die [strukturierte Referenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json). Die Kontextregel übernimmt die Verbliste und akzeptiert zusätzlich einen unbekannten Kandidaten auf `t` mit mindestens drei Buchstaben, wenn unmittelbar danach `den`, `die`, `das`, `einen`, `eine` oder `ein` und ein großgeschriebenes Wort folgen. Sie bestimmt weder den Kasus noch die syntaktische Rolle der Wortgruppe. Zitatmaskierung, Einschuberkennung, Geltungsprüfung und Registerlogik verwenden die bisherige Implementierung. Nur der annotierte Grenzarm erhält die Solltrennungen und die offenen Grenzen als Eingabe.

Für das primäre Kriterium muss die Kontextregel mehr transitive Paare als die Verbliste vollständig lösen, alle 80 Segmentierungen und 176 Zustände treffen und null unbelegte Auswahlen oder unnötige Aliasabrufe liefern. Ein Paar zählt bei acht richtigen Zuständen einschließlich Aussagestatus, Belegziel, Endauswahl, Aliasrolle und Registerspur. Zusätzlich werten wir die kurzen und erweiterten Fragmente und die objektlosen Sätze getrennt aus. Die annotierte und die strukturierte Referenz müssen jeweils alle 176 Zustände lösen, davon 60 mit Auswahl und 116 mit Enthaltung, mit 40 nötigen Aliasabrufen und ohne Leerabruf. Bei fehlerhafter Korpus-, Referenz- oder Invarianzprüfung brechen wir ab. Regeln, Formulierungen und Kriterien bleiben nach dem Lauf fest.

Zwei serielle CPU-Läufe mit einem Thread und unterschiedlichen Hash-Seeds müssen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Der Versuch braucht weder Training noch externe Ressourcen. Der Vorgängervergleich muss seine dokumentierte Ausgabe reproduzieren.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-verb-context.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_verb_context.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-verbkontext.json
rg '^pair|^total|^summary|^profile|^boundaries|^criterion' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_novel_verbs.py | sha256sum
```

### Ergebnis des Kontextvergleichs

Die Kontextregel löste 4/4 neue transitive Paare und verfehlte das Erfolgskriterium. Alle drei automatischen Arme lösten 144/176 vollständige Zustände mit unterschiedlichen Fehlern. Bekannte Verben und Einschübe lösten alle Arme vollständig. Beide Referenzen und die Korpus- und Reihenfolgeprüfungen bestanden.

| Arm | Transitive / objektlose Paare (je / 4) | Grenzen / 80 | Vollständige Zustände / 176 | Belegte Auswahlen / 60 | Richtige Enthaltungen / 116 | Unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Verbliste | 0 / 0 | 48 | 144 | 36 | 116 | 0 | 16 / 0 |
| Endungsregel | 4 / 4 | 64 | 144 | 60 | 92 | 24 | 0 / 16 |
| Rechter Satzkontext | 4 / 0 | 56 | 144 | 48 | 104 | 12 | 8 / 8 |
| Annotierte Grenze | 4 / 4 | 80 | 176 | 60 | 116 | 0 | 0 / 0 |
| Strukturierte Referenz | 4 / 4 | – | 176 | 60 | 116 | 0 | 0 / 0 |

Gegenüber der Endungsregel gewann der Kontextarm alle 16 Zustände aus den kurzen Partizipialfragmenten. Dadurch entfielen zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe. Bei den erweiterten Fragmenten reichten „den Vormittag“, „eine Stunde“, „den Herbst“ und „die Nacht“ für dieselbe falsche Grenzentscheidung wie bei der Endungsregel. Dadurch wurde die Freigabe vom Zitat getrennt. Das führte zu zwölf unbelegten Auswahlen und acht unnötigen Aliasabrufen. Bei vier dieser Abrufe verweist das aktive Register auf den gesuchten Namen. Die Endentscheidung war dann eine richtige Enthaltung mit falscher Belegspur.

Alle vier objektlosen Verben fielen bei der Kontextregel durch. In den geltenden Varianten kostete das 16 vollständige Zustände, zwölf belegte Auswahlen und acht erforderliche Aliasabrufe. Bei den aufgeschobenen Varianten war trotz verfehlter Grenze die Enthaltung samt Abrufspur korrekt. Die Kontextregel führte insgesamt 40 Abrufe aus wie die Referenz. Acht erforderliche Abrufe fehlten und acht unnötige kamen hinzu. Kein Arm hatte einen Register-Leerabruf.

Die Vorabfestlegung liegt in Commit `b2840cd8d0af05b8df1371025aae033bd709c7e3`. Die beiden Läufe unter Python 3.12.3 lieferten bytegleiche Standardausgaben mit SHA-256 `4be2df142d5fb5fb8e030d03a1fcf7df2ee0deeb302f3f76e66e084043276cd7`. Sie dauerten je 1,61 s bei 234.156 und 234.076 KiB Spitzen-RSS. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-verbkontext.json) lautet `6a453d555a67ac47fa3700e885da2c1009b5a78f4ca102d9ea58ee6b7d017bf2`. Der Vorgängervergleich reproduzierte seine dokumentierte Prüfsumme `d6219315f871deed5ca0de0a04efc6989c0b75daa72b74afd5a167aa02871135`. Der Auswerter protokolliert die Grenzentscheidung, Belegrolle und Registerspur je Fall. [Reproduktionsbefehl](#festlegung-vor-dem-kontextvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen).

Die 176 Zustände beruhen auf 40 gerahmten Formulierungen und acht ungerahmten Kontrolltexten in vier Familien. Die Zeitangaben wurden gezielt so konstruiert, dass ihr Beginn wie der eines Akkusativobjekts aussehen kann. Die Ergebnisse begrenzen das geprüfte Oberflächenmerkmal. Sie messen weder die Häufigkeit solcher Fragmente in freien Dokumenten noch die Leistung einer Syntaxanalyse oder eines Lernmodells.

Ein nächster Versuch kann bei identischer mehrdeutiger Kurznotiz prüfen, ob der gezielte Abruf einer ausgeschriebenen, aktuellen Fassung die Geltung klärt. Ein kleines Korpus sollte bei gleichbleibendem Kurztext die ausgeschriebene Fassung, einen veralteten Eintrag und einen Fall ohne ausreichenden Beleg unterscheiden. Verglichen werden Enthaltung ohne Abruf, pauschaler Abruf, Abruf nur bei offener Grenze und eine strukturierte Referenz. Abrufe der Vollfassung und Aliasabrufe getrennt zählen.

## Gezielter Vollfassungsabruf bei offener Handlungsgrenze

### Festlegung vor dem Vollfassungsversuch

Wir prüfen, ob eine passend adressierte, aktuelle Vollfassung die Geltung bei einer unveränderten Kurznotiz klärt. Die enge Grenzregel sollte bei Unklarheit gezielt nachladen und bei eindeutiger lokaler Satzgrenze ohne Nachschlagen auskommen. Der [frühere Klarstellungsabruf](archive/rw-10/2026-12-31-rw-10-sortierbahn-klarstellungsbelege.md) betraf den Bezug einer Ausnahme bei vorgegebener Satzgrenze. Hier soll der gelieferte Text die Handlungsgrenze selbst explizit machen.

Der [Korpus](2027-01-01-rw-10-aussagestatus-vollfassungsabruf.json) enthält vier konstruierte Archivfamilien. In sieben Bedingungen bleibt pro Familie und Zitatwort derselbe Kurztext stehen. Der lokale Testabruf liefert eine aktuelle Vollfassung mit geltender Übernahme, eine aktuelle Vollfassung mit ausstehender Übernahme, eine ausschließlich veraltete Fassung, eine aktuell wiederholte Mehrdeutigkeit neben einem eindeutigen Archiveintrag, keine Fassung, eine aktuelle Fassung zu einer anderen Notiz oder eine aktuelle Fassung mit ausgetauschtem Zitat. In den ersten beiden Bedingungen liefert der Testabruf zusätzlich eine veraltete Fassung mit gegenteiligem Freigabebezug. Zwei lokale eindeutige Kontrollen, je eine pro Freigabestatus, können beide dieselbe Information zusätzlich aus dem Speicher abrufen. Wir kombinieren die neun Bedingungen mit zwei Zitatrollen und zwei aktiven Aliaszielen. Das ergibt 144 Zustände. Die archivierte Aliasrevision zeigt jeweils auf das andere Ziel.

Die drei Regeln starten mit der eingefrorenen Handlungstrennung. Ein expliziter Satzpunkt setzt eine Grenze im engen Format dieser Dokumente. Bei einem offenen Koordinationsanschluss enthält sich der erste Arm ohne Abruf. Der pauschale Arm ruft in allen Fällen einmal ab, der gezielte nur bei offener Grenze. Beide verwenden dasselbe Verfahren für Antworten. Sie dürfen den lokalen Textstatus nur bei offener Grenze aus genau einem Treffer zum Schlüssel aus Quelle, aktiver Revision und Notiz-ID ergänzen. Das Zitatwort muss mit der Kurznotiz übereinstimmen und der passende Text muss die Grenze klären. Trefferlisten und Aliasregister werden zusätzlich in umgekehrter Reihenfolge geprüft. Die vierte Auswertung erhält den im Korpus annotierten Geltungsstatus. Alle Arme verwenden die bisherige Beleg- und Aliaslogik.

Die Sollstatus lauten `adopted` für aktuelle explizite Übernahme und die entsprechende klare Kontrolle, `pending` für aktuelle explizit aufgeschobene Übernahme und deren Kontrolle sowie `open` für die fünf übrigen Abrufbedingungen. Nur bei `adopted` darf das Zitat als Beleg gelten. Bei geltendem „Beschluss“ ist der Aliasabruf erforderlich und die Bestätigung darf nur stehen bleiben, wenn der Alias auf den anderen Namen zeigt. In allen anderen Zuständen ist Enthaltung vorgesehen. Die strukturierte Referenz muss 144/144 Status-, Beleg-, Auswahl- und Aliasentscheidungen treffen, davon acht mit Auswahl, 136 mit Enthaltung und 16 mit Aliasabruf. Abrufe der Vollfassung werden separat pro Zustand erfasst. Eine Klärung liefert den belegten Status `adopted` oder `pending` bei vorher offener Grenze. Ein ergebnisloser Abruf an offener Grenze und ein vermeidbarer Abruf bei bereits klarer Grenze zählen getrennt.

Das Erfolgskriterium verlangt 144/144 vollständige Entscheidungen für beide Abrufarme, null unbelegte Auswahlen und null unnötige Aliasabrufe. Ohne Abruf erwarten wir 112 vollständige Entscheidungen mit vier belegten Auswahlen und acht Aliasabrufen. Der gezielte Arm muss gegenüber dem pauschalen genau die 32 Abrufe der klaren Kontrollen einsparen und dieselben 32 offenen Zustände klären. Die fünf Gegenbedingungen müssen in allen 80 Zuständen offen bleiben. Fehlerhafte Korpus-, Referenz- oder Invarianzprüfungen brechen den Vergleich ab. Die Regeln, Texte und Kriterien bleiben nach dem Lauf fest.

Zwei serielle CPU-Läufe mit einem Thread und unterschiedlichen Hash-Seeds müssen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die harte Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Der Vorgängervergleich soll seine dokumentierte Prüfsumme reproduzieren. Training und externe Ressourcen sind nicht erforderlich.

Die Kriterien und der Korpus sind in Commit `aa96e013904e6553a61188cf092e0cc6cd3b0002` vor der Implementierung festgelegt. Der [Auswerter](../rw10_sorter_attribution_full_note.py) protokolliert je Zustand Status, Belegrolle, Auswahl und beide Abrufspuren.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-full-note.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_full_note.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-vollfassungsabruf.json
rg '^total|^profile|^criterion' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_verb_context.py | sha256sum
```

### Abbruch und Korrektur des Sollwerts

Der erste Lauf meldete nach 1,67 s einen Referenzfehler im ersten Zustand mit geltender „Wiedergabe“. Die Vorabfestlegung behandelte diese irrtümlich wie einen offenen Status. Nach der bereits festgelegten [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) lässt eine geltende Wiedergabe die amtliche Bestätigung bei beiden Aliaszielen bestehen. Der korrigierte Sollwert lautet daher 24 Auswahlen und 120 Enthaltungen bei unverändert 144 vollständigen Zuständen und 16 Aliasabrufen. Ohne Vollfassungsabruf sind zwölf statt vier Auswahlen zu erwarten. Korpus, Abrufregeln, Fallzahlen und Kriterien für Geltungsstatus, Abrufspur und Sicherheit bleiben gleich. Der Wiederanlauf prüft den strukturierten Sollwert in jedem Zustand vor den drei automatischen Armen.

### Ergebnis des Vollfassungsversuchs

Der gezielte Abruf erfüllte das korrigierte Erfolgskriterium. Gegenüber dem Arm ohne Abruf kamen 32 vollständige Zustände, zwölf belegte Auswahlen und acht erforderliche Aliasabrufe hinzu. Gegenüber dem pauschalen Abruf sparte der gezielte 32 von 144 Vollfassungsabrufen (22,2 Prozent). Die Entscheidungen und Aliasabrufe stimmten in beiden Armen überein.

| Arm | Vollständige Zustände / 144 | Belegte Auswahl / 24 | Richtige Enthaltung / 120 | Unbelegte Auswahl | Vollfassungsabrufe | Klärend / ergebnislos / redundant | Aliasabrufe (davon fehlend) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 144 | 24 | 120 | 0 | 0 | 0 / 0 / 0 | 16 (0) |
| Ohne Abruf | 112 | 12 | 120 | 0 | 0 | 0 / 0 / 0 | 8 (8) |
| Pauschaler Abruf | 144 | 24 | 120 | 0 | 144 | 32 / 80 / 32 | 16 (0) |
| Gezielter Abruf | 144 | 24 | 120 | 0 | 112 | 32 / 80 / 0 | 16 (0) |

Je 16 Abrufe klärten eine geltende beziehungsweise ausstehende Übernahme. Bei ausstehender Übernahme änderte sich der begründete Status von offen zu ausstehend und die Enthaltung blieb bestehen. Bei geltender Übernahme lieferte „Beschluss“ acht Aliasabrufe. Vier zielten auf den bestätigten Namen und sperrten die Auswahl. Die übrigen vier ließen wie die acht geltenden Wiedergaben die Bestätigung bestehen. In den fünf Gegenbedingungen blieben jeweils alle 16 Zustände offen. Dazu gehörte der Fall, in dem die aktive Fassung die Mehrdeutigkeit wiederholt und nur die archivierte Fassung eindeutig ist. Kein Arm führte unnötige Aliasabrufe oder Aliasabrufe ohne Treffer aus. Umgekehrte Treffer-, Beleg- und Registerreihenfolgen ergaben dieselben Entscheidungen und Abrufspuren.

Die Sollwertkorrektur und der Auswerter sind im Checkpoint `a64fbf0f0e7be142e7fed31822723e4909f7dc0d` gesichert. Die seriellen Läufe mit Python 3.12.3 dauerten 1,56 s und 1,64 s bei 234.104 und 234.372 KiB Spitzen-RSS. Sie ergaben die gleiche SHA-256 `f68779cbb7409753d702091d2814f435bd349478064c2042f7f9a78f00375a97`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-vollfassungsabruf.json) lautet `d658f05f2b84b879f2a38bbde25a0faadbadaf7d98db5a4b6ee3ba69611fac51`. Der Vorgängervergleich reproduzierte `4be2df142d5fb5fb8e030d03a1fcf7df2ee0deeb302f3f76e66e084043276cd7`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen). [Reproduktion des Vollfassungsversuchs](#festlegung-vor-dem-vollfassungsversuch)

Die 144 Zustände variieren Zitat und Aliasregister in vier Familien. Abrufschlüssel und Satzgrenzen der Vollfassungen sind konstruiert. Der Testabruf liefert vorgegebene Kandidaten aus dem lokalen Korpus. Die Zahlen messen die Abrufpolitik bei diesen Kandidaten. Suchqualität, Speicherlatenz und die Übertragbarkeit auf freie Vollfassungen bleiben offen. Der nächste Kontrast sollte gezielt Situationen prüfen, in denen eine erweiterte Regel eine Grenze setzt, obwohl die Kurznotiz mehrdeutig bleibt. Dazu neue transitive Folgesätze mit artikeleröffneten Zeitangaben als täuschend ähnlichen Fragmenten kreuzen. Bei identischen abrufbaren Fassungen eine Entscheidung ohne Nachprüfung, Abruf erst bei offener Grenze und Abruf schon bei einer schwach belegten Grenze vergleichen.

## Vollfassungsabruf bei schwach belegter Handlungsgrenze

### Festlegung vor dem Versuch mit schwachen Grenzen

Wir prüfen, ob der Abruf bei schwach belegter Grenze unbelegte Auswahlen verhindert und wie viele aus der Kurznotiz belegbare Entscheidungen bei ausbleibender Klärung verloren gehen. Eine Grenze gilt als schwach belegt, wenn allein die bestehende Regel zum rechten Satzkontext einen Status liefert. Die eingefrorene Verbliste mit Satzpunktregel liefert eigenständig klare oder offene Grenzen. Das Oberflächenmerkmal behandelt Artikel und Nomen nach einer neuen Verbform in den transitiven Sätzen und in den mehrdeutigen Zeitfragmenten gleich.

Der [Korpus](2027-01-01-rw-10-aussagestatus-schwache-grenzen.json) legt vier neue Archivfamilien mit `dämpft`, `lockert`, `vernietet` und `glättet` fest. Aus den Schablonen entstehen pro Familie zwei kurze transitive Fassungen mit klarer Freigabeposition durch explizites Objekt, ein mehrdeutiges Fragment mit artikeleröffneter Dauerangabe, eine kurze offene Fassung ohne Ergänzung und zwei Fassungen mit explizitem Satzpunkt. Beide transitiven Fassungen erhalten je eine klärende und eine unzureichende Abrufbedingung. Das Dauerfragment erhält eine geltende, eine ausstehende und eine unzureichende Antwort. Dazu kommen zwei Abrufbedingungen mit schon lokal offener Grenze sowie die zwei klaren Kontrollen. Je Bedingung variieren beide Zitatwörter und beide aktiven Aliasziele unabhängig. Das ergibt 176 Zustände aus elf Profilen mit je 16 Zuständen. Die archivierte Aliasrevision zeigt jeweils auf das andere Ziel.

Die Vollfassungen lösen den Freigabebezug mit dem Satzpunkt auf und enthalten bei beiden Status dieselbe Folgehandlung mit Objekt und Dauerangabe. Bei unzureichender Antwort gibt die aktive Fassung den offenen Anschluss wieder. Ein zusätzlich gelieferter Archiveintrag mit klarem Freigabebezug darf dort keine Klärung begründen. Dieselben Fassungen und Aliasregister stehen in jeder Bedingung allen Armen zur Verfügung. Beim transitiven Kurztext beruht der Sollstatus auf der Freigabeposition im vorab konstruierten Satz. Bei Dauerfragment und offenem Anschluss stammt er aus der aktuellen Vollfassung oder bleibt offen. Der strukturierte Arm erhält den im Korpus annotierten Status. Nach der bestehenden [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) bleibt eine geltende Wiedergabe bei beiden Aliaszielen auswählbar. Bei geltendem „Beschluss“ ist der Aliasabruf erforderlich und die Auswahl nur beim anderen Aliasziel erlaubt. Bei `pending` und `open` ist Enthaltung vorgesehen. Damit erwarten wir für die Referenz 48 Auswahlen, 128 Enthaltungen und 32 Aliasabrufe in 176 vollständigen Zuständen.

Alle vier Regeln beginnen mit derselben lokalen Auswertung. Der erste Arm liest keine Vollfassung. Der zweite ruft bei offener Grenze ab. Die beiden weiteren rufen bei offener und schwacher Grenze ab. Beide erwarten genau einen aktuellen Treffer zum Schlüssel aus Quelle, Revision und Notiz-ID mit demselben Zitat sowie einen durch die strenge Regel geklärten Status. Bei unzureichender Antwort übernimmt der eine Arm den schwachen lokalen Status und der andere enthält sich. Das trennt die Wirkung der Abrufschwelle von der Wirkung der Rückfallregel. Der [Auswerter](../rw10_sorter_attribution_weak_boundary.py) zählt Vollfassungs- und Aliasabrufe getrennt und prüft die Entscheidungen bei umgekehrten Antwort-, Beleg- und Registerreihenfolgen.

Das primäre Kriterium verlangt, dass der vorsichtige Abrufarm alle 48 Zustände mit Dauerfragment vollständig löst und insgesamt null unbelegte Auswahlen sowie null unnötige Aliasabrufe aufweist. Wir erwarten gegenüber Abruf erst bei offener Grenze 32 gewonnene Dauerzustände und 32 verlorene transitive Zustände ohne klare Antwort, darunter zwölf belegte Auswahlen. Für den Arm mit Rückfall erwarten wir als Kontrollbefund zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe aus dem unzureichend beantworteten Dauerfragment. Erwartete vollständige Zustände für die vier Regeln in der beschriebenen Reihenfolge sind 128, 144, 160 und 144. Erwartete Vollfassungsabrufe sind 0, 32, 144 und 144. Davon sollen in den beiden Armen mit früherem Abruf je 80 klären und 64 ergebnislos bleiben. Fehlerhafte Korpus-, Referenz- oder Invarianzprüfungen brechen den Lauf ab. Texte, Regelvarianten und Kriterien bleiben nach dem Lauf fest.

Zwei serielle CPU-Läufe mit einem Thread und unterschiedlichen Hash-Seeds müssen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Der Vorgängervergleich muss seine dokumentierte Prüfsumme reproduzieren. Training und externe Ressourcen sind nicht erforderlich.

Fragestellung, Kriterien und Korpus liegen im Vorab-Commit `625b5177e66c3c96c40787e44a2c77097d10906c`.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-weak-boundary.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_weak_boundary.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-schwache-grenzen.json
rg '^total|^profile|^criterion' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_full_note.py | sha256sum
```

### Ergebnis des Versuchs mit schwachen Grenzen

Der frühe Abruf mit Enthaltung erfüllte das primäre Kriterium und löste alle 48 Dauerzustände. Gegenüber Abruf erst bei offener Grenze gewann er 32 vollständige Dauerzustände und verlor 32 vollständige transitive Zustände ohne klare Antwort. Darunter waren zwölf belegbare Auswahlen. Beide kamen auf 144/176 vollständige Zustände. Die strukturierte Referenz sowie Korpus- und Reihenfolgeprüfungen bestanden. Alle vorab erwarteten Profil- und Abrufzahlen traten ein.

| Arm | Dauerzustände / 48 | Vollständige Zustände / 176 | Belegte Auswahl / 48 | Richtige Enthaltung / 128 | Unbelegte Auswahl | Vollfassungsabrufe (klärend / ergebnislos) | Aliasabrufe (fehlend / unnötig) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 48 | 176 | 48 | 128 | 0 | 0 (0 / 0) | 32 (0 / 0) |
| Ohne Abruf | 16 | 128 | 48 | 104 | 24 | 0 (0 / 0) | 48 (0 / 16) |
| Abruf bei offener Grenze | 16 | 144 | 48 | 104 | 24 | 32 (16 / 16) | 48 (0 / 16) |
| Abruf auch bei schwacher Grenze, Rückfall auf lokalen Status | 32 | 160 | 48 | 116 | 12 | 144 (80 / 64) | 40 (0 / 8) |
| Abruf auch bei schwacher Grenze, Enthaltung | 48 | 144 | 36 | 128 | 0 | 144 (80 / 64) | 24 (8 / 0) |

Abruf erst bei offener Grenze gewann gegenüber der lokalen Kontextregel 16 korrekte Status für offene Anschlüsse mit aktueller ausstehender Vollfassung. Die Auswahlen blieben gleich. Abruf auch bei schwacher Grenze machte 112 zusätzliche Zugriffe. Davon klärten 64 die lokal nur heuristisch gesetzte Grenze durch die aktuelle Vollfassung. Bei einer geklärten ausstehenden Übernahme korrigierten beide früh abrufenden Regeln zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe. Bei der unzureichend beantworteten Dauerfassung behielt der lokale Rückfall zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe bei. Die Enthaltung beseitigte diese Fehler bei denselben Zugriffen und verlor in den transitiven Kurznotizen acht nötige Aliasabrufe. Alle Regeln übersprangen bei den 32 expliziten Kontrollen den Vollfassungsabruf. Kein Arm hatte einen Aliasabruf ohne Treffer.

Die Läufe mit Python 3.12.3 dauerten 1,59 s und 1,61 s bei 233.956 und 234.048 KiB Spitzen-RSS. Ihre bytegleiche Standardausgabe hatte die SHA-256 `f4f27af64fdb839dfdddef74b78ef449686a209e9ead98a85dee956e9669a73a`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-schwache-grenzen.json) lautet `b6df9f7dd91722ee25eb176798e2da7c8b90d701f545fae6abf55d3cfbea2653`. Der Vorgängervergleich reproduzierte `f68779cbb7409753d702091d2814f435bd349478064c2042f7f9a78f00375a97`. Der [Auswerter](../rw10_sorter_attribution_weak_boundary.py) protokolliert je Zustand Status, Belegrolle, Auswahl und beide Abrufspuren. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Reproduktionsbefehl](#festlegung-vor-dem-versuch-mit-schwachen-grenzen) · [Testbefehle](#reproduktion-und-grenzen)

Die 176 Zustände beruhen auf 24 Kurz- und Volltextschablonen in vier Familien. Die Zahlen hängen von den gesetzten Anteilen klärender Fassungen und den absichtlich ähnlichen Objekt- und Daueranfängen ab. Suchqualität, freie Syntax, Latenz des Speichers und ein möglicher Modellvorteil wurden hier nicht gemessen. Als Nächstes eine vorab festgelegte lokale Regel für explizite Dauermerkmale auf neuen Archivfamilien gegen beide Rückfallregeln prüfen. Positive Kontrollen sollten echte Objekte mit ähnlichen Wörtern enthalten. Neue Zeitformulierungen ohne das erwartete Signal prüfen, ob der Unterschied über die bekannten Dauerphrasen hinaus trägt. Das Ziel ist, belegte transitive Auswahlen ohne Vollfassung zu erhalten und unbelegte Auswahlen weiterhin zu vermeiden.

## Explizite Dauermerkmale nach einem ergebnislosen Vollfassungsabruf

### Festlegung vor dem Dauervergleich

Wir prüfen, ob eine eng begrenzte Dauerregel nach ergebnislosem Abruf die belegbaren Entscheidungen aus transitiven Kurznotizen zurückgewinnt und die Enthaltung bei mehrdeutigen Zeitfragmenten beibehält. Wir erwarten, dass die Regel bei expliziten Merkmalen beide Ziele erreicht. Zeitangaben ohne das Merkmal prüfen die Grenze der Regel. Dort erwarten wir weiter unbelegte Auswahlen.

Der [Korpus](2027-01-01-rw-10-aussagestatus-dauermerkmale.json) führt vier neue Archivfamilien mit `bewegt`, `stützt`, `trägt` und `markiert` ein. Die vier Objekte beginnen mit einem Artikel und enthalten einen Bezug zu einer Zeitspanne. Im ersten Objekt folgt zudem die Präposition „über“ mit eigener Ergänzung. Pro Familie beginnen die zwei Dauerfragmente mit derselben Zeitangabe. Eines endet auf „lang“, „hindurch“ oder nachgestelltem „über“, das andere verwendet „am Stück“, „ohne Pause“ oder „ohne Unterbrechung“. Die nachgestellte Freigabe bleibt in beiden Fragmenten mehrdeutig. In den transitiven Kurznotizen bezeichnet die Nominalgruppe das Objekt der Folgehandlung. Die Position der Freigabe bestimmt dort den Übernahmestatus. Beide transitiven Kurzformen erhalten je eine klärende und eine unzureichende Antwort. Beide Dauerfragmente werden unabhängig mit aktueller geltender, aktueller ausstehender und unzureichender Antwort gekreuzt. Zwei schon lokal offene Fälle und zwei explizite Kontrollen ergänzen den Vergleich. Die unzureichende Ausgabe enthält den offenen Anschluss und eine klare archivierte Fassung.

Vier Familien, 14 Profile, zwei Zitatwörter und zwei aktive Aliasziele ergeben 224 Zustände. Die archivierte Aliasrevision zeigt jeweils auf das andere Ziel. Wie im Vorgängerversuch stammt der Sollstatus aus dem konstruierten transitiven oder expliziten Satz oder aus der aktuellen Vollfassung. Ohne klare Vollfassung bleibt er bei den Dauerfragmenten und dem kurzen offenen Anschluss offen. Nach der [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) erlaubt ein geltendes Zitat „Wiedergabe“ bei beiden Aliaszielen die Auswahl. Ein geltender „Beschluss“ erfordert einen Aliasabruf und erlaubt die Auswahl beim anderen Ziel. Ausstehende und offene Übernahmen erfordern Enthaltung. Die strukturierte Referenz muss 224 vollständige Zustände mit 60 Auswahlen, 164 Enthaltungen und 40 Aliasabrufen ohne Leerabruf liefern.

Der [Auswerter](../rw10_sorter_attribution_duration_markers.py) vergleicht den frühen Abruf mit lokalem Rückfall, den frühen Abruf mit Enthaltung und denselben frühen Abruf mit bedingtem Rückfall. Letzterer verwirft nach unzureichender Antwort eine schwache lokale Grenze, wenn auf das bekannte Muster für den neuen Verbkandidaten (ein Wort auf `t`) und die artikeleröffnete Nominalgruppe unmittelbar `lang`, `hindurch` oder `über` folgt. Das Merkmal muss am Textende oder direkt vor der Freigabe mit `erst nach` oder `nur bei` stehen. Bei präpositionalem „über“ vor einer weiteren Nominalgruppe greift die Regel daher hier nicht. Eine passende, klärende aktuelle Vollfassung hat in allen drei Armen Vorrang. Die Abrufschwelle, Schlüssel- und Zitatprüfung sowie die Beleglogik sind identisch. Der Auswerter prüft Antwort-, Beleg- und Registerreihenfolgen und erfasst Vollfassungsabrufe getrennt von Aliasabrufen.

Das primäre Kriterium verlangt gegenüber Enthaltung nach unzureichender Antwort zwölf zurückgewonnene belegte Auswahlen und 32 vollständig gelöste transitive Zustände ohne klare Antwort. Über alle Profile sind null unbelegte Auswahlen und null unnötige Aliasabrufe zulässig. Die Abrufzahlen müssen gleich bleiben. Die Teilhypothese zu expliziten Merkmalen verlangt außerdem, dass alle 48 markierten Dauerzustände vollständig gelöst werden. Erwartet sind in der Reihenfolge lokaler Rückfall, Enthaltung und bedingter Rückfall 192, 192 und 208 vollständige Zustände. Erwartet sind 24, null und zwölf unbelegte Auswahlen, wobei beim bedingten Rückfall alle zwölf aus unzureichend beantworteten Dauerfragmenten ohne Merkmal stammen. Je Arm erwarten wir 192 Vollfassungsabrufe, davon 112 klärend und 80 ergebnislos. Bei fehlerhafter Korpus-, Referenz- oder Invarianzprüfung brechen wir ab. Regeln, Formulierungen und Kriterien bleiben nach dem Lauf fest.

Zwei serielle CPU-Läufe mit einem Thread und unterschiedlichen Hash-Seeds müssen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Der Vorgängervergleich muss seine dokumentierte Prüfsumme reproduzieren. Training und externe Ressourcen sind nicht erforderlich.

Fragestellung, Kriterien und Korpus liegen im Vorab-Commit `2b3c0ed3cf5e91dbd83a082db0966dd0cc12eae9`.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-duration-markers.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_duration_markers.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-dauermerkmale.json
rg '^total|^profile|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_weak_boundary.py | sha256sum
```

### Ergebnis des Dauervergleichs

Der bedingte Rückfall löste alle 48 markierten Dauerzustände und gewann gegenüber der Enthaltung 32 vollständige transitive Zustände ohne klare Antwort, darunter zwölf belegte Auswahlen. Damit traf die Teilhypothese zu den expliziten Merkmalen zu. Bei den Dauerfragmenten ohne Merkmal blieben zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe. Die Regel verfehlte deshalb das primäre Kriterium. Alle vorab erwarteten Summen traten ein. Die Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

| Arm | Vollständige Zustände / 224 | Belegte Auswahl / 60 | Richtige Enthaltung / 164 | Unbelegte Auswahl | Vollfassungsabrufe (klärend / ergebnislos) | Aliasabrufe (fehlend / unnötig) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 224 | 60 | 164 | 0 | 0 (0 / 0) | 40 (0 / 0) |
| Lokaler Rückfall | 192 | 60 | 140 | 24 | 192 (112 / 80) | 56 (0 / 16) |
| Enthaltung | 192 | 48 | 164 | 0 | 192 (112 / 80) | 32 (8 / 0) |
| Bedingter Rückfall mit Dauermerkmal | 208 | 60 | 152 | 12 | 192 (112 / 80) | 48 (0 / 8) |

Gegenüber dem lokalen Rückfall beseitigte die Dauerregel zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe in den explizit markierten Fragmenten. In den unzureichend beantworteten Dauerfragmenten ohne Merkmal las sie die nachgestellte Freigabe weiterhin als Teil des vermeintlichen Folgesatzes. Dadurch wertete sie das Zitat in allen 16 unmarkierten Zuständen fälschlich als geltend. In vier davon unterdrückte ein unnötiger Aliasabruf die Ausgabe. Die Endentscheidung war dort eine richtige Enthaltung mit falscher Belegspur. Die drei Arme lösten alle 112 durch den Abruf geklärten Zustände, alle 32 expliziten Kontrollen und alle 16 Zustände mit lokal offenem Kurzanschluss und unzureichender Antwort. Kein Arm hatte einen Aliasabruf ohne Treffer.

Die beiden Läufe mit Python 3.12.3 dauerten 1,58 s und 1,60 s bei 233.928 und 233.912 KiB Spitzen-RSS. Sie lieferten bytegleiche Standardausgaben mit SHA-256 `bf3f1c39ab07ee06d63f36019a008df3ae0fdf9a29d5913db6e0e04cee322511`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-dauermerkmale.json) lautet `474b89f85dbbddb9ce32f040ef9b1770352e8cd0d2d2bf726874a0c09d47b574`. Der Vorgängervergleich reproduzierte `f4f27af64fdb839dfdddef74b78ef449686a209e9ead98a85dee956e9669a73a`. Der [Auswerter](../rw10_sorter_attribution_duration_markers.py) protokolliert je Zustand Status, Belegrolle, Auswahl und beide Abrufspuren. [Reproduktionsbefehl](#festlegung-vor-dem-dauervergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen).

Die vier konstruierten Familien messen die Wirkung der drei festgelegten Wörter und ihrer Position. Die 224 Zustände wiederholen dieselben Satzmuster mit anderen Abrufantworten, Zitaten oder Aliaszielen. Die Genitivgrenze der Subjekterkennung, freie Syntax, Suchqualität und ein möglicher Modellvorteil wurden hier nicht untersucht. Ein nächster Vergleich kann mit wortgleichen unzureichenden Kurz- und Vollfassungen prüfen, ob eine separat adressierbare, revisionsgebundene Belegstelle den Freigabebezug liefert. Aktuelle, veraltete, widersprüchliche und fehlende Belegstellen mit festem Abrufbudget vergleichen. Die vorsichtige Enthaltung ist dafür die Referenz ohne zweiten Abruf.

## Zweiter Abruf für den Freigabebezug

### Festlegung vor dem Belegabruf

Wir prüfen, ob eine separat adressierte Freigabestelle nach unzureichender Vollfassung belegte Auswahlen ermöglicht, ohne die Fehler des lokalen Rückfalls zu übernehmen. In den neun Kernprofilen je Familie bleiben die unmarkierte Kurznotiz und beide gelieferten Vollfassungen wortgleich. Der aktive Treffer gibt den offenen Anschluss wieder, die ältere Fassung formuliert eine eindeutige Übernahme. Wir verwenden dafür bewusst dieselben vier Familien wie im [Dauervergleich](#ergebnis-des-dauervergleichs). Der Vergleich isoliert die Abrufpolitik auf einer bekannten Fehlerklasse.

Der [Versuchsdatensatz](2027-01-01-rw-10-aussagestatus-freigabebelege.json) legt Abrufanker, Belegtexte und Sollstatus fest. Alle Kernprofile bis auf die Kontrolle ohne Verweis enthalten in den Metadaten der aktiven Vollfassung einen Verweis auf eine Belegstelle. In zwei Profilen liegt dort eine aktuelle Aussage vor, die die einzige Freigabe entweder der Folgehandlung oder der Zitatübernahme zuordnet. Jeweils ein älterer Treffer enthält die gegenteilige Zuordnung. Sechs weitere Profile liefern einen alten Treffer, ein Paar widersprüchlicher aktueller Treffer, keinen Treffer, einen Treffer für eine andere Notiz, einen anderen Anker oder ein anderes Zitat. In der Kontrolle ohne Verweis enthält der Testspeicher einen passenden Beleg, aber aus der Notiz und ihrer Vollfassung ergibt sich kein Abrufschlüssel. Zwei klare Vollfassungen mit gegenläufigem Zweitbeleg und zwei bereits lokal eindeutige Fassungen prüfen die Abrufschwelle. Die beiden Zitatwörter und die beiden aktiven Aliasziele ergeben mit 13 Profilen und vier Familien 208 Zustände. Die archivierte Aliasrevision zeigt jeweils auf das andere Ziel.

Wir vergleichen die bisherige Enthaltung nach unzureichender Vollfassung mit derselben Regel, ergänzt um einen gezielten zweiten Abruf. Dieser ist nur bei weiterhin offenem Status und einem Verweis aus der passenden aktiven Vollfassung zulässig. Der Schlüssel besteht aus Quelle, aktiver Revision, Notiz-ID und Anker. Nur genau ein Treffer mit diesem Schlüssel, demselben Zitat und expliziter Zuordnung der Freigabe klärt den Status. Die Satzschablonen enthalten genau eine Freigabe. Bei Zuordnung zur Folgehandlung gilt die ausgesprochene Übernahme, bei Zuordnung zur Zitatübernahme steht sie aus. Bei fehlender eindeutiger Zuordnung bleibt der Status offen. Die strukturierte Referenz erhält den vorab annotierten Status. Belegrolle und Aliasentscheidung folgen der [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json).

Das primäre Kriterium verlangt gegenüber Enthaltung 32 zusätzliche vollständige Zustände und zwölf belegte Auswahlen bei null unbelegten Auswahlen und null unnötigen Aliasabrufen. Vollständig umfasst Status, Belegrolle, Endentscheidung und passende Aliasabrufspur. Die strukturierte Referenz und der erweiterte Arm sollen 208 vollständige Zustände mit 36 belegten Auswahlen, 172 richtigen Enthaltungen und 24 notwendigen Aliasabrufen erreichen. Für die Enthaltung erwarten wir 176 vollständige Zustände, 24 belegte Auswahlen und 16 Aliasabrufe. Beide automatischen Arme sollen je 176 Vollfassungen abrufen, davon 32 klärend und 144 ergebnislos. Für den erweiterten Arm erwarten wir 128 zweite Abrufe, davon 32 klärend und 96 ergebnislos. Alle 64 Zustände mit hinreichendem Erstbeleg und alle 16 Zustände ohne Verweis müssen den zweiten Abruf überspringen. Ein ergebnisloser Abruf an einer offenen Stelle wird separat von einem Abruf ohne Anlass gezählt. Pro Zustand ist höchstens ein zweiter Abruf zulässig.

Korpus, strukturierte Referenz und Invarianz bei umgekehrten Antwort-, Beleg- und Registerreihenfolgen sind vor der Ergebnisinterpretation zu prüfen. Bei fehlerhafter Prüfung wird abgebrochen. Zwei serielle CPU-Läufe mit einem Thread und unterschiedlichen Hash-Seeds müssen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Der Dauervergleich soll seine dokumentierte Prüfsumme reproduzieren. Training und externe Ressourcen sind nicht erforderlich.

Korpus und Kriterien liegen im Vorab-Commit `cad7164473e2765d781eb826d7e4a938c35eacd9`. Der [Auswerter](../rw10_sorter_attribution_followup_evidence.py) protokolliert je Zustand Status, Belegrolle, Auswahl und beide Quellenabrufe sowie die Aliasentscheidung.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-followup-evidence.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_followup_evidence.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-freigabebelege.json
rg '^total|^profile|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_duration_markers.py | sha256sum
```

### Ergebnis des Belegabrufs

Der gezielte zweite Abruf erfüllte das primäre Kriterium. Gegenüber der Enthaltung gewann er 32 vollständige Zustände und zwölf belegte Auswahlen. Die Auswertung erfasste in allen 208 Zuständen den vorab erwarteten Status samt Beleg- und Aliasentscheidung. Die Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

| Arm | Vollständige Zustände / 208 | Belegte Auswahl / 36 | Richtige Enthaltung / 172 | Unbelegte Auswahl | Vollfassungsabrufe (klärend / ergebnislos) | Zweite Abrufe (klärend / ergebnislos) | Aliasabrufe (fehlend / unnötig) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Strukturierte Referenz | 208 | 36 | 172 | 0 | 0 (0 / 0) | 0 (0 / 0) | 24 (0 / 0) |
| Enthaltung | 176 | 24 | 172 | 0 | 176 (32 / 144) | 0 (0 / 0) | 16 (8 / 0) |
| Gezielter zweiter Abruf | 208 | 36 | 172 | 0 | 176 (32 / 144) | 128 (32 / 96) | 24 (0 / 0) |

Der aktuelle Beleg zur Folgehandlung klärte 16 Zustände und lieferte alle zwölf zusätzlichen Auswahlen sowie acht erforderliche Aliasabrufe. In vier dieser Zustände führte der Alias zum gesuchten Namen und bestätigte die Enthaltung. Der aktuelle Beleg zur Zitatübernahme klärte weitere 16 Zustände, in denen beide Arme sich enthielten. Bei den sechs negativen Abrufprofilen blieb der Status jeweils in allen 16 Zuständen offen. In 64 dieser Zustände scheiterte die eindeutige Schlüsselzuordnung, in 16 fehlte jeder Treffer und in 16 passte das Zitat nicht. Alle 64 bereits geklärten Zustände und alle 16 Zustände ohne Verweis übersprangen den zweiten Abruf. Kein Arm hatte einen Aliasabruf ohne Treffer.

Auf vier zweite Abrufe kam in diesem Korpus eine zusätzliche vollständige Entscheidung. Der Aufwand hängt direkt vom vorgegebenen Verhältnis klärender und ergebnisloser Antworten ab. Die vier wiederverwendeten Familien messen die Wirkung der Abrufkette bei einem eindeutigen Verweis und festem Wortlaut der Freigabebelege. Suchqualität, Speicherlatenz, mehrere konkurrierende Verweise, freie Formulierungen und ein möglicher Modellvorteil bleiben offen. Der nächste Vergleich kann bei konstant unzureichender Vollfassung zwei bis drei plausible Belegverweise mit unterschiedlichen Beschreibungen anbieten. Eine feste Auswahlregel und Enthaltung gegen eine Referenz mit annotiertem Zielverweis vergleichen. Fälle ohne passenden Verweis oder mit unauflösbarer Konkurrenz prüfen bei demselben Budget von höchstens einem zweiten Abruf die Fehlentscheidungen der Auswahlregel.

Die beiden Läufe mit Python 3.12.3 dauerten 1,65 s und 1,62 s mit 234.280 und 234.184 KiB Spitzen-RSS. Sie lieferten bytegleiche Standardausgaben mit SHA-256 `41a64c885ab567ebce69f0541bc996a1b1e8a80840cd38a18b9f18a612e5affa`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-freigabebelege.json) lautet `0d812dfcfcb3bee311891230886bd9a87c79a2226e7dc319fc1490c29055aa85`. Der Dauervergleich reproduzierte `bf3f1c39ab07ee06d63f36019a008df3ae0fdf9a29d5913db6e0e04cee322511`. [Reproduktionsbefehl](#festlegung-vor-dem-belegabruf)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen).

## Auswahl unter konkurrierenden Freigabeverweisen

### Festlegung vor dem Verweisvergleich

Wir prüfen, wie viele belegte Entscheidungen eine einfache Auswahlregel bei mehreren Verweisen zurückgewinnt. Wir erwarten einen Gewinn bei direktem Wortlaut und eine Lücke bei Umschreibungen. Ein lexikalisch passender Entwurf prüft zusätzlich, ob die bisherige Prüfung des geladenen Belegs eine fehlgeleitete Auswahl auffängt.

Der [Korpus](2027-01-01-rw-10-aussagestatus-verweisauswahl.json) enthält vier neue Archivfamilien mit elf Profilen. In den neun Kernprofilen je Familie und Zitat sind die Kurznotiz und die unzureichende aktuelle Vollfassung wortgleich. Ihre Metadaten enthalten zwei oder drei beschriebene Verweise. Zwei Profile beschreiben den richtigen Verweis mit den Wörtern „Freigabe“ und „Zuordnung“. Zwei beschreiben ihn durch eine Umschreibung. In einem davon weist der wörtlich passende Verweis auf einen unergiebigen Text. Im Entwurfsprofil beschreibt nur die Umschreibung den maßgeblichen Bescheid. Der wörtlich passende Verweis ist ausdrücklich als verworfen, ungültig oder zurückgezogen beschrieben, liefert aber einen aktuellen Schlüsseltreffer mit passendem Zitat und gegenteiliger Aussage. Ein Profil ohne passenden Verweis bietet über den wörtlichen Treffer nur eine veraltete Aussage. In einem Profil liefern zwei gleich beschriebene Verweise widersprüchliche aktuelle Aussagen ohne Hinweis auf Vorrang. In zwei weiteren Profilen sind die sichtbaren Beschreibungen und Anker dieses Konfliktprofils identisch. Dort gibt es jeweils nur einen klärenden Text, dessen Anker wechselt. Eine hinreichende Vollfassung und eine lokal eindeutige Kurznotiz prüfen die Abrufschwelle. Die beiden bekannten Zitatrollen und die beiden aktiven Aliasziele ergeben 176 Zustände. Die archivierte Aliasrevision zeigt jeweils auf das andere Ziel.

Drei Arme verwenden dieselbe strenge Prüfung der Kurznotiz und der aktiven Vollfassung. Bei weiterhin offenem Status enthält sich der erste Arm. Der zweite betrachtet die Beschreibungen aus der passenden aktiven Vollfassung und ruft genau dann einen Verweis ab, wenn genau eine Beschreibung beide kleingeschriebenen Wörter „freigabe“ und „zuordnung“ als separate Wörter enthält. Bei mehreren Treffern oder beim Fehlen eines Treffers erfolgt kein Abruf. Der dritte Arm erhält den im Korpus annotierten Anker oder dessen Fehlen. Er muss den ausgewählten Beleg nach denselben Regeln abrufen und auswerten. Kein Arm erhält den Sollstatus als Eingabe. In beiden Abrufarmen gelten der Schlüssel aus Quelle, aktiver Revision, Notiz-ID und Anker, das Zitat und die Zuordnung der Freigabe aus dem [vorigen Versuch](#festlegung-vor-dem-belegabruf). Nur der gewählte Anker liefert eine Antwort. Für die Zählung vollständiger Zustände verwenden wir den Sollstatus im Korpus, die unabhängige [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) und den vorgesehenen Aliasabruf. Bei „Wiedergabe“ erlaubt geltender Status die Auswahl bei beiden Aliaszielen. Bei „Beschluss“ ist der Aliasabruf nötig und die Auswahl nur für das andere Ziel erlaubt.

Das primäre Kriterium verlangt, dass die Wortregel mindestens die Hälfte der mit annotiertem Anker gegenüber Enthaltung zusätzlich lösbaren Zustände gewinnt, bei null unbelegten Auswahlen, null unnötigen Aliasabrufen und höchstens einem zweiten Abruf je Zustand. Wir erwarten 64, 96 und 176 vollständige Zustände sowie 12, 24 und 60 belegte Auswahlen für Enthaltung, Wortregel und annotierten Abruf. Die Wortregel gewinnt demnach 32 der 112 zusätzlichen Zustände. Wir erwarten für die Wortregel 80 zweite Abrufe, darunter 32 zum richtigen Verweis, 32 abgelehnte oder inhaltlich ergebnislose Antworten und 16 akzeptierte Entwürfe mit falschem Status. Die Entwürfe sollen zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe ergeben. Alle drei Arme sollen in den beiden Kontrollen den zweiten Abruf überspringen. Der annotierte Arm soll 112 zweite Abrufe ausführen, alle klärend. Zweite Abrufe werden getrennt von Vollfassungs- und Aliasabrufen gezählt. Abrufe zum falschen Verweis, Treffer am annotierten Anker und Fälle ohne Abruf trotz annotierten Ankers werden separat erfasst. Der Anker ist nur bei fortbestehendem Klärungsbedarf annotiert. In der Konfliktbedingung ist keiner der beiden Verweise hinreichend.

Fehlerhafte Korpus-, Referenz- oder Invarianzprüfungen brechen den Lauf ab. Für jeden Zustand prüfen wir umgekehrte Reihenfolgen von Verweisen, Antworttreffern, Belegen und Registerzeilen. Zusätzlich prüfen wir die Gleichheit der sichtbaren Eingabe der drei Konkurrenzprofile mit geteilten Beschreibungen. Zwei serielle CPU-Läufe mit einem Thread und verschiedenen Hash-Seeds müssen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Der direkte Vorgänger soll seine dokumentierte Prüfsumme reproduzieren. Formulierungen, Regel und Kriterien bleiben nach dem Lauf fest. Es sind kein Training und keine externen Ressourcen vorgesehen.


Korpus und Kriterien sind in Commit `90f0efb8e254c7ffe5614edf24f63ee9156038b2` vorab festgelegt. Der Testabruf liefert zu jeder aktuellen eindeutigen Freigabeaussage zusätzlich einen archivierten Treffer am selben Anker mit umgekehrtem Status. Die unergiebige Antwort enthält einen Satz ohne Freigabebezug.

Der [Auswerter](../rw10_sorter_attribution_link_selection.py) protokolliert je Zustand die gewählte Belegstelle, den Status, die Belegrolle, die Endentscheidung und alle Abrufe.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-selection.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_selection.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-verweisauswahl.json
rg '^total|^profile|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_followup_evidence.py | sha256sum
```

### Ergebnis des Verweisvergleichs

Die Wortregel gewann gegenüber Enthaltung 32 vollständige Zustände und zwölf belegte Auswahlen. Das waren 28,6 Prozent der 112 zusätzlichen Zustände mit annotiertem Anker. Sie verfehlte das primäre Kriterium durch diese geringe Abdeckung, zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe. Die vorhergesagten Summen traten ein. Die Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

| Arm | Vollständige Zustände / 176 | Belegte Auswahl / 60 | Richtige Enthaltung / 116 | Unbelegte Auswahl | Zweite Abrufe (Ziel / anderer oder kein Sollanker) | Aliasabrufe (fehlend / unnötig) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Enthaltung | 64 | 12 | 116 | 0 | 0 (0 / 0) | 8 (32 / 0) |
| Wortregel | 96 | 24 | 104 | 12 | 80 (32 / 48) | 24 (24 / 8) |
| Annotierter Verweis | 176 | 60 | 116 | 0 | 112 (112 / 0) | 40 (0 / 0) |

Jeder Arm rief 160 Vollfassungen ab. Davon klärten 16 den Status. Die 32 Zustände mit lokaler oder durch die Vollfassung geklärter Grenze lösten keinen zweiten Abruf aus. In der Wortregel trafen 32 der 80 zweiten Abrufe die wörtlich beschriebenen Sollverweise. Bei 16 führte der falsche Verweis zu einem unergiebigen Text, bei 16 fehlte ein aktueller Treffer. Die übrigen 16 akzeptierten den verworfenen Entwurf. Die Revisions-, Schlüssel- und Zitatprüfung bestand dort trotz des ausdrücklichen Hinweises auf fehlende Geltung in der Beschreibung. In vier dieser Zustände sperrte ein unnötiger Aliasabruf die Ausgabe. Die Endentscheidung war dabei eine richtige Enthaltung mit falschem Status und falscher Belegspur. Kein Arm führte Aliasabrufe ohne Treffer aus.

Die Wortregel ließ 48 Fälle mit annotiertem Anker ohne zweiten Abruf. Bei 16 fehlte der Worttreffer für den umschriebenen richtigen Verweis. In den übrigen 32 Fällen enthielt sie sich bei identischen Verweisbeschreibungen. Dieselbe Enthaltung war in allen 16 offenen Konfliktzuständen richtig. In den beiden Kontrollwelten mit vertauschtem Ziel bleibt die sichtbare Eingabe vor dem zweiten Abruf gleich. Ein Selektor, der dort immer denselben Anker wählt, erreicht den klärenden Text nur in einer der beiden Welten. Die annotierte Referenz verfügt für diese Fälle über zusätzliche Information. Auf 2,5 zweite Abrufe der Wortregel kam ein zusätzlicher vollständiger Zustand gegenüber Enthaltung. Diese Quote und der Fehlanteil hängen von der konstruierten Profilmischung ab.

Die zwei seriellen CPU-Läufe mit Python 3.12.3 dauerten 1,91 s und 1,80 s bei 234.364 und 234.284 KiB Spitzen-RSS. Ihre bytegleiche Standardausgabe hatte die SHA-256 `b8a3081409a867587675570c1cc76ba0825c0b2d454768fb14538ccd2f7b9606`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-verweisauswahl.json) lautet `44f686f35468400ae47fc9b5bfe1e6c479ef4600e0dc03f0da70a1545a85e790`. Der Vorgänger reproduzierte `41a64c885ab567ebce69f0541bc996a1b1e8a80840cd38a18b9f18a612e5affa`. [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-verweisvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen).

Die vier neuen Familien wiederholen Sprachmuster und dieselben gezielten Gegenfälle. Belegantworten stammen aus einem lokalen Testspeicher mit festen Schlüsseln und festem Wortlaut. Suchqualität, Speicherlatenz und die Leistung eines Lernmodells wurden nicht gemessen. Der nächste Vergleich kann auf neuen Formulierungen die Relevanz einer Belegstelle und ihre Geltung unabhängig variieren. Verglichen werden Enthaltung, eine feste Regel für die frei beschriebenen Verweise und dieselbe Entscheidung mit einem separat strukturierten Geltungsfeld. Bei gleicher sichtbarer Eingabe bleiben Konfliktkontrollen erhalten. So lässt sich messen, welche Fehler bereits die Wissensrepräsentation beseitigt und welche beim Verstehen der Beschreibungen verbleiben.

## Separates Geltungsfeld für Freigabeverweise

### Festlegung vor dem Geltungsvergleich

Ein separat geliefertes Geltungsfeld soll bei gleichbleibender Relevanzregel klärende Verweise freigeben und die Übernahme verworfener Belege verhindern. Die Freitextregel soll bei vertrauten Geltungswörtern dieselbe Auswahl treffen. Bei unbekannten Formulierungen erwarten wir ausgelassene Abrufe und bei der negierten Form „nicht mehr geltend“ eine falsche Freigabe durch den Worttreffer. Ein Geltungsfeld soll weder Umschreibungen des gesuchten Themas erkennen noch gleich beschriebene und gleich geltende Verweise trennen.

Der [Korpus](2027-01-01-rw-10-aussagestatus-verweisgeltung.json) umfasst vier neue Archivfamilien mit je zwölf Profilen, zwei Zitatrollen und zwei gegensätzlichen aktiven Aliaszielen. Das ergibt 192 Zustände. In vier gekreuzten Profilen bleibt der erste Verweis thematisch passend. Er gilt oder wurde verworfen, während ein geltender zweiter Verweis entweder ebenfalls zum Thema passt oder ein anderes Thema betrifft. Zwei weitere Profile bieten einen geltenden relevanten Verweis, dessen Thema ohne die beiden Suchwörter beschrieben ist, einmal mit einem verworfenen wörtlichen Treffer als Ablenkung. Ein passender Verweis mit unbekannter Geltung liefert eine scheinbar klärende Aussage. Drei Profile verwenden identische sichtbare Verweise, einschließlich Geltungsfeld. Nur der Testspeicher wechselt zwischen widersprüchlichen Antworten und einer jeweils anderen auflösenden Adresse. Zwei bereits geklärte Zustände prüfen die Abrufschwelle. Die frühere Schlüssel-, Revisions- und Zitatprüfung bleibt Teil der Abrufkette. Auch verworfene und ungeklärte Verweise können bei einem Abruf alle drei Prüfungen bestehen.

Wir vergleichen Enthaltung, eine Freitextregel, dieselbe Auswahlregel mit Geltungsfeld und einen annotierten Abruf als Obergrenze. In beiden Regeln müssen die Einzelwörter „Freigabe“ und „Zuordnung“ in der Beschreibung vorkommen. Die Freitextregel fordert zusätzlich „geltend“ und sperrt „verworfen“. Zwei Familien verwenden beide Wörter in direkten Geltungsaussagen, eine dritte verwendet keines davon bei geltenden und „nicht mehr geltend“ bei verworfenen Verweisen. Die vierte verwendet Umschreibungen ohne beide Geltungswörter. Im Feldarm ist ausschließlich der Wert `active` zulässig. Die Freitextbeschreibung ist in beiden Armen wortgleich. Das Feld kodiert die dort ausgedrückte Geltung und enthält keine Angabe zur Themenrelevanz oder zum Sollanker. Bei null oder mehreren zulässigen Treffern enthalten sich beide Regeln. Ein zweiter Abruf ist nur bei fortbestehendem Klärungsbedarf zulässig und auf einen Verweis beschränkt. Der annotierte Arm erhält den Sollanker oder dessen Fehlen und führt dieselbe Abrufprüfung aus.

Das primäre Kriterium verlangt, dass der Feldarm beide eindeutig anhand der Suchwörter und Geltung lösbaren Profile in allen Familien vollständig klärt, mehr vollständige Zustände als die Freitextregel erzielt und null unbelegte Endauswahlen, unnötige Aliasabrufe oder Abrufe an einem anderen als dem Sollanker erzeugt. Vollständig umfasst Status, Belegrolle, Endentscheidung und passende Aliasabrufspur. Als Maß für die verbleibende Lücke berichten wir den Gewinn jeder Regel gegenüber Enthaltung relativ zum Gewinn des annotierten Abrufs. Der Sollstatus ist im Korpus annotiert. Belegrolle und Auswahl leiten sich aus der [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) ab.

Wir erwarten 96, 108, 128 und 192 vollständige Zustände sowie 12, 18, 24 und 48 belegte Auswahlen in der Reihenfolge Enthaltung, Freitext, Feld und annotierter Abruf. Die Freitextregel soll 16 der 28 abgerufenen Sollanker treffen. Die zwölf weiteren Abrufe sollen einen falschen Status, neun unbelegte Auswahlen und sechs unnötige Aliasabrufe ergeben. Der Feldarm soll 32 klärende Abrufe ausführen und sich in allen unauflösbaren, umschriebenen oder bereits geklärten Profilen eines weiteren Abrufs enthalten. Alle Arme sollen 176 Vollfassungen abrufen, von denen 16 den Status klären.

Der [Auswerter](../rw10_sorter_attribution_link_validity.py) protokolliert die Soll- und Istentscheidung jedes Arms, die Quellen- und Aliasabrufe sowie die Ergebnisse nach Profil und Familie. Korpus-, Referenz- und Reihenfolgeprüfungen, die Gleichheit der sichtbaren Eingabe der drei Konkurrenzprofile und die Abrufgrenze müssen bestehen. Bei einem Fehler in diesen Prüfungen endet der Lauf. Zwei serielle CPU-Läufe mit je einem Thread und verschiedenen Python-Hash-Seeds sollen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Der direkte Vorgänger soll seine dokumentierte Prüfsumme reproduzieren. Training und externe Ressourcen sind nicht vorgesehen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-validity.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_validity.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-verweisgeltung.json
rg '^total|^profile|^family|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_selection.py | sha256sum
```

### Abbruch und Korrektur des Testmaterials

Vorabfestlegung, Korpus und Auswerter wurden in `8982e064913f93612e229d1dee75b8e9dda9df2d` gesichert. Der erste Lauf brach bei der dritten Familie in der Eingabeprüfung von `make_templates` ab. Deren Nominalmuster fordert unmittelbar nach dem Artikel ein Substantiv. Die Dauerangabe „eine halbe Stunde am Stück“ wurde vor dem Wiederholungslauf in „eine Stunde am Stück“ geändert. Es gab keine vollständige Auswertung. Verweise, Sollwerte und Kriterien blieben gleich.

Der korrigierte Korpus wurde vor dem Wiederholungslauf in `fa857eaed35d142b053db0c698c759ba403417ec` gesichert.

### Ergebnis des Geltungsvergleichs

Das Geltungsfeld erfüllte das primäre Kriterium. Es gewann gegenüber der Freitextregel 20 vollständige Zustände und sechs belegte Auswahlen. Alle 32 eindeutig anhand der Suchwörter und Geltung entscheidbaren Zustände wurden vollständig gelöst. Jeder zweite Abruf traf den Sollanker. Die Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

| Arm | Vollständige Zustände / 192 | Belegte Auswahl / 48 | Richtige Enthaltung / 144 | Unbelegte Auswahl | Zweite Abrufe (Ziel / anderer oder kein Sollanker) | Aliasabrufe (fehlend / unnötig) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Enthaltung | 96 | 12 | 144 | 0 | 0 (0 / 0) | 8 (24 / 0) |
| Freitext | 108 | 18 | 135 | 9 | 28 (16 / 12) | 18 (20 / 6) |
| Geltungsfeld | 128 | 24 | 144 | 0 | 32 (32 / 0) | 16 (16 / 0) |
| Annotierter Verweis | 192 | 48 | 144 | 0 | 96 (96 / 0) | 32 (0 / 0) |

Jeder Arm rief 176 Vollfassungen ab, von denen 16 den Status klärten. Alle 32 bereits lokal oder durch die Vollfassung geklärten Zustände übersprangen den zweiten Abruf. Bei beiden aktiven und thematisch passenden Verweisen enthielten sich beide Regeln. Ebenso übersprangen sie den Verweis mit unbekannter Geltung.

In den beiden Familien mit direkten Geltungswörtern traf die Freitextregel dieselben Entscheidungen wie der Feldarm. In der Holzsammlung führte „nicht mehr geltend“ in drei Profilen zu je vier fehlgeleiteten Abrufen. Alle zwölf Antworten bestanden Schlüssel-, Revisions- und Zitatprüfung und erzeugten falsche Status. Neun führten zu unbelegten Auswahlen, sechs zu unnötigen Aliasabrufen. In beiden Familien mit umschriebener Geltung ließ die Freitextregel die klärenden wörtlichen Verweise aus. Der Feldarm gewann dort 16 vollständige Zustände durch korrekte Abrufe und vier weitere durch vermiedene Abrufe ohne Sollanker. Alle vorab erwarteten Summen traten ein.

Gegenüber Enthaltung gewann die Freitextregel netto 12 der 96 mit annotiertem Anker zusätzlich lösbaren Zustände (12,5 Prozent), der Feldarm gewann 32 (33,3 Prozent). Von den 64 übrigen Zuständen betrafen 32 umschriebene Themen, bei denen die Relevanzregel keinen zulässigen Treffer fand. Die anderen 32 entfielen auf die beiden Welten mit gleicher sichtbarer Eingabe und vertauschtem Sollanker. Die Enthaltung war bei derselben Eingabe in der Konfliktwelt korrekt. Der Vorteil des Feldes gilt für die hier vorab korrekt erfasste Geltung. Wie zuverlässig ein vorgelagerter Prozess die Geltung aus Text erfasst oder bei Änderungen aktualisiert, wurde nicht geprüft. Die vier konstruierten Familien wiederholen dieselben Profile. Die Ergebnisse messen die Auswahlregel unter kontrollierten Bedingungen.

Die zwei seriellen CPU-Läufe unter Python 3.12.3 dauerten 1,75 s und 1,78 s bei 234.680 beziehungsweise 234.764 KiB Spitzen-RSS. Die Standardausgaben waren bytegleich mit SHA-256 `75b8338faddda1982610b6b4ade9a17e9462aec39c551e7cc2785d33f8f0f4d0`. Die Korpusprüfsumme lautet `c47eef7ec07b82ccd7fe1aade659c2faac9b7d461fbcee5e39723f3e8a83d220`. [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-geltungsvergleich)

Der Vorgänger reproduzierte seine dokumentierte Prüfsumme `b8a3081409a867587675570c1cc76ba0825c0b2d454768fb14538ccd2f7b9606`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen).

Der nächste Vergleich hält das Geltungsfeld fest und prüft auf neuen Familien die Auswahl nach Themenrelevanz. Eine vorab festgelegte kleine Regel für Umschreibungen kann gegen die jetzige Wortregel und eine annotierte Themenzuordnung antreten. Geltende Verweise mit passenden Wörtern zu einem anderen Vorgang prüfen Fehlabrufe, identische sichtbare Verweise prüfen die Enthaltung. Das Budget bleibt bei höchstens einem zweiten Abruf.

## Themenrelevanz bei festem Geltungsfeld

### Festlegung vor dem Relevanzvergleich

Wir prüfen, ob eine feste Regel für Umschreibungen und den Bezug zur aktuellen Zeile fehlende Belegabrufe zurückgewinnt. Zusätzliche Wortpaare sollen bekannte Umschreibungsmuster abdecken. Der Zeilenbezug soll geltende Worttreffer zu anderen Vorgängen aussortieren. Wir erwarten einen verbleibenden Fehlabruf, wenn das passende Thema und der Zeilenbezug in verschiedenen Sätzen stehen. Neue Umschreibungen außerhalb des Wortschatzes und identisch beschriebene Verweise prüfen getrennte Grenzen.

Der [Korpus](2027-01-01-rw-10-aussagestatus-verweisrelevanz.json) kombiniert vier bisher unbenutzte Archivfamilien mit 14 Profilen, zwei Zitatrollen und zwei gegensätzlichen aktiven Aliaszielen. Das ergibt 224 Zustände. Jede Familie enthält einen direkten Verweis, eine Umschreibung mit bekannten Wortpaaren und eine neue Umschreibung. Die drei Ablenkungsprofile setzen einen geltenden Treffer zu einem anderen Vorgang neben einen direkten Verweis, neben eine bekannte Umschreibung oder neben eine unergiebige Beschreibung. Das Profil mit getrenntem Zeilenbezug ergänzt diese Ablenkung um einen Satz zur aktuellen Zeile. Der Text des anderen Vorgangs bleibt unverändert. Zwei weitere Profile prüfen unbekannte und verworfene Geltung, zwei die bereits hinreichende Kurznotiz oder Vollfassung. Drei Konkurrenzprofile halten die sichtbaren Verweise konstant und wechseln zwischen Widerspruch und einem klärenden Text an jeweils einer der beiden Adressen. Fehlgeleitete Abrufe können weiterhin Schlüssel-, Revisions- und Zitatprüfung bestehen.

Alle Arme dürfen nur einen eindeutigen relevanten Verweis mit Geltung `active` wählen. Höchstens ein zweiter Abruf ist bei fortbestehendem Klärungsbedarf erlaubt. Die Wortregel fordert wie im Vorgänger „Freigabe“ und „Zuordnung“. Die erweiterte Wortregel akzeptiert zusätzlich eines der Wortpaare „Schritt / genehmigt“, „Arbeitsschritt / Zusage“ oder „Handlung / erlaubt“ aus dem vorigen Korpus. Die Regel mit Zeilenbezug fordert bei derselben Wortregel zusätzlich eine der zusammenhängenden Wortfolgen „für diese Zeile“, „für diesen Vorgang“ oder „zum aktuellen Eintrag“ irgendwo in der Beschreibung. Im vierten Arm ist die Themenrelevanz pro Verweis von Hand als Feld kodiert. Sie bezeichnet den Bezug zur Freigabe des gesuchten Vorgangs einschließlich aller Kandidaten mit identischer Beschreibung. Der Sollanker dient in allen Armen ausschließlich der Auswertung. Der annotierte Arm enthält sich in den drei Konkurrenzprofilen ebenso wie die Textarme.

Das primäre Kriterium verlangt mindestens 32 zusätzliche vollständige Zustände der Regel mit Zeilenbezug gegenüber der Wortregel. Zugleich fordert es null Fehlabrufe, null unbelegte Endauswahlen und null unnötige Aliasabrufe über alle Profile. Vollständig umfasst Status, Belegrolle, Endentscheidung und passende Aliasabrufspur. Für die drei Ablenkungsprofile ohne zusätzlichen Zeilenhinweis erwarten wir mit Zeilenbezug 48/48 vollständige Zustände. Für den satzübergreifenden Gegenfall erwarten wir dagegen 16 Fehlabrufe, zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe. Die Regel soll den Abdeckungsgewinn erreichen und das fehlerfreie Gesamtkriterium verfehlen.

Wir erwarten 80, 112, 160 und 192 vollständige Zustände und 24, 24, 36 und 48 belegte Auswahlen in der Reihenfolge Wortregel, Erweiterung, Zeilenbezug und annotiertes Thema. Die erwarteten Solltreffer sind 16, 48, 80 und 96. Zusätzlich erwarten wir 48, 32, 16 und null Fehlabrufe. Jeder Arm soll 208 Vollfassungen abrufen, von denen 16 den Status klären. Der Abstand von 32 Zuständen zwischen Themenannotation und einem annotierten Sollanker entspricht den beiden Welten mit jeweils anderem klärendem Ziel. Sollstatus und Sollanker sind im Korpus annotiert. Belegrolle und Entscheidung leiten sich aus der [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json) ab.

Der [Auswerter](../rw10_sorter_attribution_link_relevance.py) verwendet dieselbe Abruf- und Prüfsequenz wie der Geltungsvergleich und protokolliert die Ergebnisse pro Zustand, Profil und Familie. Korpus-, Referenz- und Reihenfolgeprüfungen, die Gleichheit der sichtbaren Eingabe der Konkurrenzprofile und die Abrufgrenze müssen bestehen. Bei einem Fehler in diesen Prüfungen endet der Lauf. Zwei serielle CPU-Läufe mit je einem Thread und verschiedenen Python-Hash-Seeds sollen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Korpus, Regeln und Kriterien bleiben nach dem Lauf fest. Training und externe Ressourcen sind nicht vorgesehen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-relevance.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_relevance.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-verweisrelevanz.json
rg '^total|^profile|^family|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_validity.py | sha256sum
```

### Abbruch und Korrektur des Testmaterials

Vorabfestlegung, Korpus und Auswerter wurden in `c4b83cd03ed2ec706b1a2bb4eb4992d59d049d03` gesichert. Der erste Lauf brach bei der Prüfung der Namensbestätigung ab. Die bestehende Referenzfunktion `named_clause` erkennt Namensbestätigungen mit „…“. Zwei Familien verwendeten dort »…«. Nur in diesen beiden Bestätigungen wurden die Anführungszeichen vereinheitlicht. Die Zitatrollen in den geprüften Vollfassungen und Belegen, die Verweisbeschreibungen, Sollwerte und Kriterien blieben gleich. Aus dem abgebrochenen Lauf liegt keine vollständige Auswertung vor.

Die Korrektur wurde vor dem Wiederholungslauf in `ef946f2138a70ff67e9345e8eb07a6622ef2f911` gesichert.

### Ergebnis des Relevanzvergleichs

Der Zeilenbezug verdoppelte die Zahl vollständiger Zustände gegenüber der Wortregel von 80 auf 160. Er erfüllte die Abdeckungsvorgabe und verfehlte das fehlerfreie Gesamtkriterium. Alle vorab erwarteten Summen traten ein. Die Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

| Arm | Vollständige Zustände / 224 | Belegte Auswahl / 72 | Richtige Enthaltung / 152 | Unbelegte Auswahl | Zweite Abrufe (Ziel / anderer oder kein Sollanker) | Aliasabrufe (fehlend / unnötig) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Wortregel | 80 | 24 | 116 | 36 | 64 (16 / 48) | 40 (32 / 24) |
| Erweiterte Wortregel | 112 | 24 | 128 | 24 | 80 (48 / 32) | 32 (32 / 16) |
| Regel mit Zeilenbezug | 160 | 36 | 140 | 12 | 96 (80 / 16) | 32 (24 / 8) |
| Annotiertes Thema | 192 | 48 | 152 | 0 | 96 (96 / 0) | 32 (16 / 0) |

Die erweiterte Wortregel gewann jeweils 16 Zustände mit bekannter Umschreibung und mit verworfenem wörtlichem Treffer neben einer bekannten Umschreibung. Im Profil mit zwei geltenden Treffern verwandelte sie 16 fehlgeleitete Abrufe in Enthaltungen. Der Zeilenbezug löste die drei Ablenkungsprofile vollständig. Bei zwei davon stellte er 32 klärende Abrufe her, beim Profil ohne geeigneten Verweis verhinderte er 16 Fehlabrufe. Der Abruf am falschen Verweis blieb in allen 16 Zuständen mit separatem Zeilenhinweis bestehen und zog zwölf unbelegte Auswahlen und acht unnötige Aliasabrufe nach sich. Alle 16 Antworten bestanden die Schlüssel-, Revisions- und Zitatprüfung. Kein Arm führte Aliasabrufe ohne Treffer aus.

Die Themenannotation vermied diese 16 Fehlabrufe und stellte 16 klärende Abrufe zu den neuen Umschreibungen her. In den zwei Welten mit identisch sichtbaren Verweisen und vertauschtem Sollanker enthielten sich alle Arme in je 16 Zuständen. Dieselbe Enthaltung war in den 16 Konfliktzuständen richtig. Eine annotierte Themenzuordnung liefert dort für beide Kandidaten denselben Wert. Die 208 Vollfassungsabrufe je Arm klärten jeweils 16 Zustände. In allen 32 bereits geklärten Zuständen unterblieb der zweite Abruf.

Die zwei seriellen CPU-Läufe unter Python 3.12.3 dauerten 1,82 s und 1,96 s bei 234.404 und 234.508 KiB Spitzen-RSS. Die bytegleiche Standardausgabe hatte die SHA-256 `0a45fd664f26141eabdb5d48f6a7f17a872bf49eecd30242f094a4749f1fcbb0`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-verweisrelevanz.json) lautet `9e456c7e0d47ab531923fdec3062c4d4a22a48e0eff1b68f8f3016b1551b5c35`. [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-relevanzvergleich)

Der Geltungsvergleich reproduzierte nach der Wiederverwendung des Auswerters seine SHA-256 `75b8338faddda1982610b6b4ade9a17e9462aec39c551e7cc2785d33f8f0f4d0`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen).

Die vier konstruierten Familien wiederholen dieselben Profile. Die bekannten Wortpaare sind aus dem Vorgängerkorpus abgeleitet und die Formulierungsvarianten gezielt nach Regelabdeckung angelegt. Die Differenzen messen den Beitrag von Wortpaaren, Zeilenbezug und annotierter Relevanz unter diesen Bedingungen. Die Übertragbarkeit auf tatsächlich verfasste Verzeichnisnotizen und der Nutzen eines Lernmodells bleiben offen. Als Nächstes lohnt ein Vergleich mit einer satzlokalen Regel auf neuen Kontrastpaaren. Fälle, in denen der Zeilenbezug trotz gemeinsamem Satz zum falschen Teilsatz gehört, prüfen die verbleibende Grenze. Ein gültiger satzübergreifender Rückbezug kontrolliert, ob die engere Regel zulässige Abrufe verliert.

## Satzgrenzen und Rückbezüge bei festem Geltungsfeld

### Festlegung vor dem Satzvergleich

Wir prüfen, ob eine satzlokale Themenregel Fehlabrufe durch getrennte Zeilenhinweise vermeidet und gültige Rückbezüge über Satzgrenzen hinweg erhält. Wir erwarten, dass die Satzgrenze Fehlabrufe verhindert, wenn der Zeilenhinweis in einem eigenständigen Satz zu einer Nebenangabe steht. Bei demselben Hinweis in einem anderen Teilsatz desselben Satzes erwarten wir weiterhin Fehlabrufe. Bei einem eindeutigen Rückbezug auf das Thema aus dem vorherigen Satz erwarten wir verlorene Zielabrufe.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-verweissatzbezug.json) umfasst vier neue Archivfamilien mit je 13 Profilen, zwei Zitatrollen und zwei gegensätzlichen aktiven Aliaszielen. Das ergibt 208 Zustände. Drei Profile verwenden dieselben Wörter. Die direkte Beschreibung bindet die Freigabe an die gesuchte Zeile. Der satzinterne Gegenfall vertauscht die beiden Zeilenphrasen, sodass der Zielzeilenhinweis zur Nebenangabe gehört. Der getrennte Gegenfall ändert im satzinternen Gegenfall nur die Interpunktion und die Großschreibung am Satzanfang. Ein weiteres Paar hält den ersten Satz konstant. Der zweite bezieht sich einmal auf die gesuchte Freigabe und einmal auf eine sachfremde Angabe. Alle drei Ablenkungen haben eine aktive Geltung und liefern bei einem Abruf eine scheinbar klärende Bestätigung. Neue Umschreibung, unbekannte Geltung, ein verworfener Verweis neben einer gültigen bekannten Umschreibung, bereits geklärte Zustände und sichtbar identische Konkurrenzprofile prüfen die Anschlussbedingungen.

Die Regel über die gesamte Beschreibung übernimmt unverändert Wortpaare und Zeilenphrasen des [Vorgängers](#festlegung-vor-dem-relevanzvergleich). Die Satzregel verlangt dieselben Merkmale innerhalb desselben durch Punkt, Frage- oder Ausrufezeichen begrenzten Satzes. Die Beschreibungen enthalten keine Abkürzungen oder zitierten Satzzeichen. Die Handannotation kodiert die Themenrelevanz je Verweis einschließlich der Kandidaten mit identischer Beschreibung. Diese drei Arme wählen einen eindeutigen relevanten Verweis mit Geltung `active` bei fortbestehendem Klärungsbedarf. Ein vierter Arm erhält den Sollanker oder dessen Fehlen und dient zur Prüfung der Abrufkette. Für alle Arme bleiben Vollfassungsprüfung, Schlüssel-, Revisions- und Zitatprüfung und die Grenze von einem zweiten Abruf gleich.

Für das primäre Kriterium muss die Satzregel mindestens 16 vollständige Zustände gegenüber der Regel über die gesamte Beschreibung gewinnen, alle 16 gültigen Rückbezüge treffen und ohne Fehlabruf, unbelegte Endauswahl oder unnötigen Aliasabruf bleiben. Vollständig umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur. Sollstatus, Sollanker und Themen stehen im Korpus. Die erwarteten Endentscheidungen folgen aus der [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json).

Wir erwarten 112, 128, 176 und 208 vollständige Zustände, in der Reihenfolge Regel über die gesamte Beschreibung, Satzregel, Themenannotation und Sollanker. Wir erwarten 48, 32, 64 und 96 Zielabrufe sowie 48, 16, null und null Fehlabrufe. Die Satzregel soll die getrennte Ablenkung und den sachfremden Rückbezug jeweils 16-mal korrekt offen lassen. Sie soll zugleich 16 satzinterne Fehlabrufe mit zwölf unbelegten Endauswahlen und acht unnötigen Aliasabrufen auslösen und alle 16 gültigen Rückbezüge verfehlen. Damit erwarten wir beim primären Kriterium ein negatives Ergebnis. Die Themenannotation soll in den zwei Welten mit identischen sichtbaren Verweisen und vertauschtem Sollanker insgesamt 32 Zielabrufe auslassen.

Der [Auswerter](../rw10_sorter_attribution_link_sentence_scope.py) protokolliert jeden Zustand und die Summen je Profil, Familie und Arm. Korpus-, Referenz- und Reihenfolgeprüfungen, die Gleichheit der sichtbaren Eingabe der Konkurrenzprofile und die Abrufgrenze müssen bestehen. Bei einem Fehler endet der Lauf. Zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds sollen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Korpus, Regeln und Kriterien bleiben nach dem Lauf fest. Training und externe Ressourcen sind nicht vorgesehen. Der Vorgänger soll seine dokumentierte Prüfsumme reproduzieren.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-sentence-scope.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_sentence_scope.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-verweissatzbezug.json
rg '^total|^profile|^family|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_relevance.py | sha256sum
```

### Abbruch und Korrektur der Korpusprüfung

Vorabfestlegung, Korpus und Auswerter wurden in `66b52b85aa29fecba05b20498b4f9a5e84f382f8` gesichert. Der erste Lauf endete vor der Auswertung in der Korpusprüfung. Sie verlangte Token-Gleichheit der satzinternen und der getrennten Ablenkung, obwohl `words` das absichtlich verschiedene Satzzeichen als Token enthält. Die korrigierte Prüfung verlangt die Gleichheit der Beschreibungen bei genau diesem Wechsel von Komma zu Punkt und ignoriert die Großschreibung. Korpus, Regeln und Kriterien bleiben gleich.

Die Korrektur wurde vor dem Wiederholungslauf in `27c90be43a0137665bafb21b6f83a1d8eb804ff7` gesichert.

### Ergebnis des Satzvergleichs

Die Satzregel gewann netto 16 vollständige Zustände und verfehlte das primäre Kriterium. Alle vorab erwarteten Summen traten ein. Die Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

| Arm | Vollständige Zustände / 208 | Belegte Auswahl / 72 | Richtige Enthaltung / 136 | Unbelegte Auswahl | Zweite Abrufe (Ziel / anderer oder kein Sollanker) | Aliasabrufe (fehlend / unnötig) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ganze Beschreibung | 112 | 36 | 100 | 36 | 96 (48 / 48) | 48 (24 / 24) |
| Satzregel | 128 | 24 | 124 | 12 | 48 (32 / 16) | 24 (32 / 8) |
| Annotiertes Thema | 176 | 48 | 136 | 0 | 64 (64 / 0) | 32 (16 / 0) |
| Vorgegebener Sollanker | 208 | 72 | 136 | 0 | 96 (96 / 0) | 48 (0 / 0) |

Die Satzregel verhinderte je 16 Fehlabrufe beim getrennten Zeilenhinweis und beim Bezug auf eine Nebenangabe im Folgesatz. Gleichzeitig verlor sie 16 klärende Abrufe bei gültigen Rückbezügen. Die satzinterne Ablenkung erzeugte in beiden Textarmen 16 Fehlabrufe. Alle Antworten bestanden die Schlüssel-, Revisions- und Zitatprüfung und führten zu einem falschen Status, der bei zwölf Zuständen in eine unbelegte Auswahl mündete. Die Satzregel verhinderte damit insgesamt 24 unbelegte Auswahlen, kostete aber zwölf belegbare Auswahlen.

Die Themenannotation löste die drei Ablenkungsprofile vollständig, stellte die 16 Abrufe mit gültigem Rückbezug her und gewann 16 weitere Zielabrufe mit neuen Umschreibungen. In den zwei Welten mit identisch sichtbaren Verweisen und vertauschtem Sollanker enthielten sich beide Textregeln und die Themenannotation bei insgesamt 32 Zuständen. In der sichtgleichen Konfliktwelt war die Enthaltung bei 16 Zuständen richtig. Pro Arm klärten 16 von 192 Vollfassungen den Status. Die 32 schon lokal oder durch die Vollfassung geklärten Zustände lösten in keinem Arm einen zweiten Abruf aus.

Die seriellen CPU-Läufe unter Python 3.12.3 dauerten 1,82 s und 1,94 s bei 234.284 und 234.380 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `219e2bd914974351d54a207fc65ec4fb45953332e773f0b8e77d85cf5b23a10e`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-verweissatzbezug.json) lautet `43c7d7a175ac1342cbd8cb3560012cd08960d93ff44ab5190a86b2eba4a98159`. Der Vorgänger reproduzierte `0a45fd664f26141eabdb5d48f6a7f17a872bf49eecd30242f094a4749f1fcbb0`. [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-satzvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen).

Die vier konstruierten Familien wiederholen dieselben Profile mit systematisch variierten Beschreibungen. Die 208 Zustände prüfen auch die Weitergabe eines Fehlers an Zitatrolle und Endentscheidung. Die Evidenz für die Textregel beruht auf vier Formulierungen pro Profil. Satzgrenzenerkennung bei Abkürzungen und Zitaten, tatsächliche Verzeichnisnotizen und der Beitrag eines Lernmodells wurden hier nicht geprüft.

Als Nächstes sollen getrennt annotierte Themen- und Bezugsangaben zeigen, welche der beobachteten Fehler sich durch explizite Teilsatzbindungen und Rückbezüge bei neuen Beschreibungen vermeiden lassen. Eine schmale Regel kann bei bekanntem Wortschatz gegen diese strukturierte Referenz antreten. Mehrdeutige Antezedenten und neue Wortstellungen sollen als Kontrollfälle dienen.

## Teilsatzbindung und expliziter Rückbezug

### Festlegung vor dem Teilsatz- und Rückbezugsvergleich

Wir prüfen, ob eine engere Bindung Thema und Zeilenbezug besser zusammenhält und ein expliziter Rückbezug die verlorenen Abrufe aus dem Vorgänger zurückgewinnt. Dieselben Wörter in verschiedenen Teilsätzen sollen keinen Abruf mehr auslösen. Ein demonstrativer Rückbezug mit genau einem passenden Nomen im vorherigen Satz soll den Zeilenbezug an das dort genannte Thema binden. Bei zwei gleich benannten Antezedenten soll die Regel offen bleiben. Ein eingeschobener Relativsatz prüft, ob die Kommagrenze auch eine gültige Zuordnung trennt.

Der [Korpus](2027-01-01-rw-10-aussagestatus-verweisteilsatzbezug.json) enthält drei neue Archivfamilien. Er übernimmt die 13 Profilbedingungen aus dem [Satzvergleich](#festlegung-vor-dem-satzvergleich) und ergänzt einen mehrdeutigen Rückbezug, die Umstellung des eindeutigen Rückbezugs und die gültige Bindung über einen Relativsatz hinweg. Das ergibt 16 Profile, zwei Zitatrollen und zwei gegensätzliche aktive Aliasziele pro Familie, insgesamt 192 Zustände. Beim gleichsatzigen Gegenfall tauschen die beiden Zeilenphrasen ihre Positionen. Der getrennte Gegenfall ändert nur Interpunktion und Großschreibung. Die Variante mit Vorfeldstellung verwendet dieselben Wörter wie der eindeutige Rückbezug. Unbekannte Themenwörter und Geltung, ein verworfener Verweis neben einem gültigen, sichtbar identische Konkurrenzprofile und bereits geklärte Zustände bleiben Kontrollen. Die Handannotation erfasst Thema und Zeilenbezug je Sinneinheit und bei Rückbezügen die Menge möglicher Antezedenten. Beim Relativsatz gehören das Thema vor und der Zeilenbezug nach dem Einschub zur selben Sinneinheit. Bei den mehrdeutigen Verweisen ist keine eindeutige Zuordnung vorgegeben.

Verglichen werden die unveränderte Satzregel, dieselbe Wort- und Zeilenprüfung innerhalb von Komma- oder Semikolonsegmenten, diese Teilsatzregel mit explizitem Rückbezug, die Handannotation und der Sollanker. Der Rückbezugsarm verlangt im Segment mit Zeilenbezug ein einzelnes Paar aus „diese“, „dieser“ oder „dieses“ und folgendem Wort. Die Wörter „Zeile“, „Vorgang“ und „Eintrag“ zählen dabei selbst nicht als Referenzausdruck. Das folgende Wort muss in genau einem Segment des unmittelbar vorherigen Satzes vorkommen, und dieses Segment muss mit dem vorhandenen Wortschatz als Freigabethema erkennbar sein. Die Handannotation behandelt eine an die aktuelle Zeile gebundene Freigabe oder einen eindeutigen Bezug darauf als relevant. Wörterbuch, Geltungsfeld, Auswahl eines einzigen aktiven relevanten Verweises, Vollfassungsprüfung, Schlüssel-, Revisions- und Zitatprüfung und die Grenze von einem zweiten Abruf bleiben gleich. Die erwarteten Endentscheidungen folgen aus der [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json).

Das primäre Kriterium verlangt für den Rückbezugsarm mindestens 24 zusätzliche vollständige Zustände gegenüber der Satzregel, alle 24 Zielabrufe bei den beiden eindeutigen Rückbezugsprofilen und keinen Fehlabruf, keine unbelegte Endauswahl, keinen unnötigen Aliasabruf und keinen Verlust eines zuvor gültigen Zielabrufs. Vollständigkeit umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur. In der Reihenfolge Satzregel, Teilsatzregel, Teilsatzregel mit Rückbezug, Handannotation und Sollanker erwarten wir 120, 120, 144, 168 und 192 vollständige Zustände sowie 36, 24, 48, 72 und 96 Zielabrufe. Die Satzregel soll zwölf Fehlabrufe, neun unbelegte Endauswahlen und sechs unnötige Aliasabrufe auslösen. Bei den anderen Armen erwarten wir null. Wir erwarten, dass die Rückbezugsregel den Relativsatz in zwölf Zuständen verfehlt und damit trotz ihres Nettogewinns das primäre Kriterium verfehlt. Gegenüber der Rückbezugsregel soll die Handannotation je zwölf Zielabrufe bei neuer Umschreibung und beim Relativsatz gewinnen.

Der [Auswerter](../rw10_sorter_attribution_link_clause_scope.py) gibt Zustände sowie Summen je Arm, Profil und Familie aus. Korpus-, Referenz- und Reihenfolgeprüfungen, die Gleichheit der sichtbaren Eingabe der Konkurrenzprofile und die Abrufgrenze müssen bestehen. Bei einem Fehler endet der Lauf. Zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds sollen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Korpus, Regeln und Kriterien bleiben nach dem Lauf fest. Training und externe Ressourcen sind nicht vorgesehen. Der Vorgänger soll seine dokumentierte Prüfsumme reproduzieren.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-clause-scope.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_clause_scope.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-verweisteilsatzbezug.json
rg '^total|^profile|^family|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_sentence_scope.py | sha256sum
```

### Ergebnis des Teilsatz- und Rückbezugsvergleichs

Vorabfestlegung, Korpus und Auswerter wurden in `d82a58339848d595693607da1b2f6eb4241c9af2` gesichert. Die Rückbezugsregel gewann netto 24 vollständige Zustände gegenüber der Satzregel. Sie traf alle 24 eindeutigen Rückbezüge, vermied alle Fehlabrufe und ließ die mehrdeutigen Rückbezüge in allen zwölf Zuständen korrekt offen. Sie verfehlte das primäre Kriterium, weil sie zwölf vorher gültige Abrufe beim Relativsatz verlor. Die vorab erwarteten Summen traten ein.

| Arm | Vollständige Zustände / 192 | Belegte Auswahl / 72 | Richtige Enthaltung / 120 | Unbelegte Auswahl | Zweite Abrufe (Ziel / anderer oder kein Sollanker) | Aliasabrufe (fehlend / unnötig) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Satzregel | 120 | 27 | 111 | 9 | 48 (36 / 12) | 30 / 6 |
| Teilsatzregel | 120 | 18 | 120 | 0 | 24 (24 / 0) | 36 / 0 |
| Teilsatzregel mit Rückbezug | 144 | 36 | 120 | 0 | 48 (48 / 0) | 24 / 0 |
| Annotierte Bindung | 168 | 54 | 120 | 0 | 72 (72 / 0) | 12 / 0 |
| Vorgegebener Sollanker | 192 | 72 | 120 | 0 | 96 (96 / 0) | 0 / 0 |

Die Teilsatzregel ersetzte zwölf Fehlabrufe bei der gleichsatzigen Ablenkung durch richtige Enthaltungen und verlor zwölf klärende Abrufe beim Relativsatz. Die Rückbezugsregel gewann gegenüber der Teilsatzregel in beiden Wortstellungen jeweils zwölf klärende Abrufe. Wenn der Bezug auf eine Nebenangabe zeigte, blieben beide Regeln bei allen zwölf Zuständen offen. In drei Formulierungen pro Profil reichten die vorhandenen Themenwörter und die Suche nach einem gleichlautenden Nomen im vorherigen Satz für die eindeutigen Rückbezüge aus.

Die Handannotation gewann gegenüber der Rückbezugsregel zwölf Zielabrufe bei neuer Umschreibung und zwölf beim Relativsatz. In den zwei Welten mit identisch sichtbaren Verweisen und vertauschtem Sollanker ließen alle vier Auswahlregeln insgesamt 24 Zielabrufe aus. In der sichtgleichen Konfliktwelt war die Enthaltung bei zwölf Zuständen richtig. Je Arm klärten zwölf von 180 Vollfassungen den Status. Die 24 schon lokal oder durch die Vollfassung geklärten Zustände lösten keinen zweiten Abruf aus. Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

Die zwei CPU-Läufe unter Python 3.12.3 dauerten 1,72 s und 1,84 s bei 234.572 und 234.640 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `3e9353889b754dfb184874a5eb6a4d5050e61bbc060e6f0ce330d02cef27f7b3`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-verweisteilsatzbezug.json) lautet `fe50d031b0db22a88a537840a5fe3f85545606bea728d1fe54ba3a4b7105f29b`. Der Vorgänger reproduzierte `219e2bd914974351d54a207fc65ec4fb45953332e773f0b8e77d85cf5b23a10e`. [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-teilsatz--und-rückbezugsvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden mit den [dokumentierten Testbefehlen](#reproduktion-und-grenzen).

Die 192 Zustände prüfen auch die Weitergabe von Abruffehlern an Status, Aliasabruf und Endentscheidung. Für die Textregel beruht der Vergleich auf drei konstruierten Formulierungen je Profil. Geprüft wurde der exakte Nomenrückbezug im unmittelbar vorherigen Satz. Ob die Regeln auf tatsächlich verfasste Notizen, Flexionswechsel oder anders formulierte Rückbezüge übertragbar sind, bleibt offen. Nächster Schritt ist ein Kontrastversuch zu Relativsätzen. Eine Regel, die Hauptsatzteile über einen erkennbaren Einschub hinweg verbindet, soll die gültige Bindung wiederherstellen und bei einem nur im Einschub vorkommenden Thema oder Zeilenbezug eine falsche Bindung vermeiden.

## Hauptsatzbindung über Relativsatzeinschübe

### Festlegung vor dem Relativsatzvergleich

Wir prüfen, ob eine eng begrenzte Erkennung von Relativsatzeinschüben die im Vorgänger verlorenen Abrufe wiederherstellt. Wenn Thema und Zeilenbezug in den verbliebenen Hauptsatzteilen stehen, soll die Regel beide Merkmale zusammenführen. Wenn eines der beiden Merkmale ausschließlich im Einschub steht, darf diese Zusammenführung keinen Abruf auslösen. Bei einem Einschub mit „deren“ oder „dessen“ erwarten wir weiterhin verlorene Abrufe.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-verweisrelativsatz.json) enthält drei neue Archivfamilien. Er übernimmt die 16 Profilbedingungen des [Vorgängers](#festlegung-vor-dem-teilsatz--und-rückbezugsvergleich) mit neu formulierten Beschreibungen und ergänzt drei Profile. Aus 19 Profilen, zwei Zitatrollen und zwei gegensätzlichen aktiven Aliaszielen pro Familie ergeben sich 228 Zustände. Je Familie bilden drei Beschreibungen mit demselben Wortbestand einen Kontrast. In der gültigen Fassung stehen Thema und aktueller Zeilenbezug auf verschiedenen Seiten des Einschubs. In der ersten Ablenkung tauschen aktueller und fremder Zeilenbezug ihre Positionen. In der zweiten tauschen Freigabethema und Nebenangabe ihre Positionen. Im vierten Einschubprofil bleiben die Hauptsatzteile gleich, während ein Einschub mit „deren“ oder „dessen“ die Grenze des erkannten Musters prüft. Bei beiden aktiven Ablenkungen kann ein Fehlabruf alle Dokumentprüfungen bestehen und einen unzutreffenden Status auslösen. Die Handannotation ordnet den Sinneinheiten jeweils Thema und Bezugszeile zu. Sollstatus und Sollanker stehen in den Profilen und die erwartete Endentscheidung folgt aus der [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json).

Verglichen werden Satzregel, Teilsatzregel mit Rückbezug, dieselbe Regel mit Einschuberkennung, annotierte Bindung und vorgegebener Sollanker. Die Erweiterung greift zusätzlich zur bestehenden Rückbezugsregel. Sie prüft Sätze mit genau zwei Kommas ohne Semikolon. Beginnt das mittlere Segment mit „der“, „die“ oder „das“ und direkt danach mit „auf“, „bei“, „für“, „in“, „neben“ oder „unter“, prüft sie die Themenwörter auf den zusammengesetzten Außensegmenten. Der Zeilenhinweis muss vollständig in einem der Außensegmente vorkommen. Die Marke ist ein Oberflächenmerkmal für einen möglichen Relativsatz. Die Regel führt keine syntaktische Analyse durch. Der bestehende Rückbezug arbeitet auf der ursprünglichen Beschreibung. Geltungsfeld, Auswahl eines einzigen aktiven relevanten Verweises, Vollfassungsprüfung, Schlüssel-, Revisions- und Zitatprüfung und die Grenze von einem zweiten Abruf bleiben gleich. Alle drei Konkurrenzwelten behalten dieselbe sichtbare Eingabe.

Das primäre Kriterium verlangt gegenüber der Teilsatzregel mit Rückbezug mindestens zwölf zusätzliche vollständige Zustände und keinen Verlust eines zuvor gültigen Abrufs je Profil und Familie. Die Erweiterung soll alle zwölf Zielabrufe des erkannten Einschubmusters und je zwölf der beiden gültigen Rückbezugsprofile auflösen. Sie muss in beiden Einschubablenkungen und bei den sachfremden und mehrdeutigen Rückbezügen vollständig richtig bleiben. Über alle Profile sind null Fehlabrufe, null unbelegte Endauswahlen und null unnötige Aliasabrufe erforderlich. Vollständigkeit umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur.

In der genannten Armreihenfolge erwarten wir 132, 168, 180, 204 und 228 vollständige Zustände und 48, 48, 60, 84 und 108 Zielabrufe. Die Satzregel soll 36 Fehlabrufe, 27 unbelegte Endauswahlen und 18 unnötige Aliasabrufe erzeugen. Für die anderen Arme erwarten wir jeweils null. Die Einschubregel soll das primäre Kriterium erfüllen und alle zwölf Zielabrufe des Genitivprofils auslassen. Gegenüber ihr soll die annotierte Bindung je zwölf Zielabrufe im Genitivprofil und bei neuen Themenumschreibungen gewinnen. Pro Arm sollen zwölf von 216 Vollfassungsabrufen den Status klären.

Der [Auswerter](../rw10_sorter_attribution_link_relative_scope.py) protokolliert je Zustand Regelarm, beobachteten und erwarteten Status, Belegrolle, Endentscheidung und Abrufe. Er summiert je Arm, Profil und Familie. Bei einer verletzten Korpus-, Referenz- oder Reihenfolgeprüfung oder einer Überschreitung der Abrufgrenze endet der Lauf. Zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds sollen bytegleiche Standardausgaben liefern. Pro Lauf erwarten wir unter zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Korpus, Regeln und Kriterien bleiben nach dem Lauf fest. Training und externe Ressourcen sind nicht vorgesehen. Der Vorgänger soll seine dokumentierte Prüfsumme reproduzieren.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-relative-scope.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_relative_scope.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-verweisrelativsatz.json
rg '^total|^profile|^family|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_clause_scope.py | sha256sum
```

### Ergebnis des Relativsatzvergleichs

Vorabfestlegung, Korpus und Auswerter wurden in `93704dfa05e52a09b9ddd2580ce54de127d1a5e4` gesichert. Die Einschubregel stellte alle zwölf Zielabrufe des erkannten Musters wieder her und gewann gegenüber der bestehenden Rückbezugsregel zwölf vollständige Zustände. Sie erfüllte das primäre Kriterium. Alle vorab erwarteten Summen traten ein.

| Arm | Vollständige Zustände / 228 | Belegte Auswahl / 81 | Richtige Enthaltung / 147 | Unbelegte Auswahl | Zweite Abrufe (Ziel / anderer oder kein Sollanker) | Aliasabrufe (fehlend / unnötig) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Satzregel | 132 | 36 | 120 | 27 | 84 (48 / 36) | 30 / 18 |
| Teilsatzregel mit Rückbezug | 168 | 36 | 147 | 0 | 48 (48 / 0) | 30 / 0 |
| Rückbezugsregel mit Einschuberkennung | 180 | 45 | 147 | 0 | 60 (60 / 0) | 24 / 0 |
| Annotierte Bindung | 204 | 63 | 147 | 0 | 84 (84 / 0) | 12 / 0 |
| Vorgegebener Sollanker | 228 | 81 | 147 | 0 | 108 (108 / 0) | 0 / 0 |

Die Einschubregel erhielt alle zuvor gültigen Abrufe der Rückbezugsregel. Sie traf alle 24 eindeutigen Rückbezüge, ließ die 24 sachfremden und mehrdeutigen Rückbezüge korrekt offen und übersprang die 24 Ablenkungen mit Thema oder Zeilenbezug ausschließlich im Einschub. Bei der Satzregel erzeugten allein die beiden Einschubablenkungen 24 Fehlabrufe und 18 unbelegte Endauswahlen. Die dritte Quelle ihrer Fehlabrufe blieb die schon bekannte Ablenkung im selben Satz.

Die annotierte Bindung gewann gegenüber der Einschubregel zwölf Zielabrufe mit „deren“ oder „dessen“ und zwölf bei neuen Themenumschreibungen. In den zwei Welten mit identisch sichtbaren Verweisen und vertauschtem Sollanker ließen alle vier Auswahlregeln insgesamt 24 Zielabrufe aus. In der sichtgleichen Konfliktwelt war die Enthaltung bei zwölf Zuständen richtig. Je Arm klärten zwölf von 216 Vollfassungen den Status. Die 24 bereits lokal oder durch die Vollfassung geklärten Zustände lösten keinen zweiten Abruf aus. Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

Die beiden CPU-Läufe unter Python 3.12.3 dauerten 2,05 s und 1,81 s bei 234.772 und 234.400 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `d71e6f1a369eb2accf5176df7506253d676dca7e95790ee6605f87cb6d652dfb`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-verweisrelativsatz.json) lautet `1c21d8848d085d75f6fa552918587c87f910c521cbb327320f537ef5661f1ab6`. Der Vorgänger reproduzierte `3e9353889b754dfb184874a5eb6a4d5050e61bbc060e6f0ce330d02cef27f7b3`. [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-relativsatzvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Die vier Zustände je Familienformulierung prüfen nachgelagerte Folgen für unterschiedliche Zitatrollen und aktive Aliasziele. Für den sprachlichen Vergleich stehen drei konstruierte Formulierungen je Profil zur Verfügung. Die geprüften Ablenkungen testen, ob die Regel Hinweise aus einem korrekt abgegrenzten Einschub vermischt. Offen bleibt, ob dieselbe Regel einen selbstständigen Teilsatz fälschlich als Einschub entfernt und dadurch fremde Hinweise verbindet. Der nächste Vergleich soll die eingefrorene Regel auf neuen Kontrastpaaren mit derselben Kommastruktur und demselben Segmentbeginn anwenden. Annotierte selbstständige Teilsätze prüfen falsche Brücken, passende Relativsätze und Genitivformen die Abdeckung.

## Selbstständige Teilsätze mit gleichem Segmentbeginn

### Festlegung vor dem Kommagrenzenvergleich

Wir erwarten, dass die eingefrorene Einschubregel bei einem selbstständigen Mittelsatz denselben Abruf auslöst wie bei einem echten Relativsatz mit demselben Segmentbeginn. Im selbstständigen Satz leitet der Artikel eine Nominalgruppe mit vorangestelltem Attribut ein. Die Freigabe und der aktuelle Zeilenbezug stehen in verschiedenen Aussagen. Wird der Mittelsatz wie ein Relativsatz behandelt, kann der falsche Abruf die bestehenden Dokumentprüfungen bestehen und eine unbelegte Auswahl auslösen.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-verweiskommagrenze.json) enthält drei neue Archivfamilien. In jeder Familie enthalten der passende Relativsatz und die selbstständigen Teilsätze genau zwei Kommas. Die ersten vier Wörter des Mittelsegments stimmen jeweils überein. In zwei Familien steht die Freigabe vor dem Zeilenbezug und in einer dahinter. In einer Familie sind zusätzlich die beiden Themenwörter auf die Außensegmente verteilt. Eine Fassung mit Punkten und unveränderter Wortfolge prüft die Wirkung der Kommas bei den selbstständigen Teilsätzen. Der Genitivrelativsatz prüft die Abdeckung mit identischen Hauptsatzteilen. In allen vier neuen Profilen stehen dieselben Geltungsfelder, Abrufplätze und Belegantworten. Die unabhängig von der Textregel festgelegte Handannotation ordnet jeder Sinneinheit Thema und Bezugszeile zu. Die Sollanker stehen getrennt davon im Profil. In der Ablenkung gilt der Beleg weiterhin für einen fremden Eintrag, obwohl die Antwort für den verwendeten Schlüssel die aktuelle Revision und das abgefragte Zitat enthält. Dieses kontrollierte Merkmal prüft die Folgen eines Fehlabrufs, der durch die späteren Prüfungen unentdeckt bleibt.

Der [Auswerter](../rw10_sorter_attribution_link_comma_scope.py) verwendet Satzregel, Rückbezugsregel, Einschubregel, annotierte Bindung und Sollanker aus dem [Vorgänger](#festlegung-vor-dem-relativsatzvergleich) unverändert. Hinzu kommen sechs Bedingungen aus dem [Satzvergleich](2027-01-01-rw-10-aussagestatus-verweissatzbezug.json) mit neuen Verweistexten. Sie prüfen den direkten Verweis, drei sichtgleiche Konkurrenzwelten und zwei bereits geklärte Zustände. Zehn Profile, drei Familien, zwei Zitatrollen und zwei gegensätzliche aktive Aliasziele ergeben 120 Zustände pro Arm. Die Endentscheidung folgt aus der vorgegebenen [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json).

Das primäre Kriterium für den Nachweis der Schwäche ist mindestens ein Fehlabruf der Einschubregel mit falscher Statusklärung beim selbstständigen Mittelsatz. Zugleich muss sie alle zwölf passenden Relativsätze zum Ziel führen. Rückbezugsregel und annotierte Bindung müssen in allen zwölf Zuständen mit selbstständigen Teilsätzen korrekt bleiben. In der Punktfassung müssen alle fünf Arme vollständig richtig bleiben. Vollständigkeit umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur.

In der genannten Armreihenfolge erwarten wir 84, 72, 72, 96 und 120 vollständige Zustände sowie 36, 12, 24, 36 und 60 Zielabrufe. Bei Satz- und Einschubregel erwarten wir je zwölf Fehlabrufe mit falscher Statusklärung, neun unbelegte Auswahlen und sechs unnötige Aliasabrufe. Diese Fehler sollen ausschließlich in den kommagetrennten selbstständigen Teilsätzen auftreten. Die Einschubregel soll gegenüber der annotierten Bindung sämtliche zwölf Zielabrufe bei Genitivrelativsätzen auslassen. Pro Arm sollen zwölf von 108 Vollfassungsabrufen den Status klären. Der Auswerter prüft zusätzlich die Abrufgrenze, die Reihenfolgeinvarianz, die Sollankerreferenz und die drei sichtgleichen Konkurrenzwelten.

Geplant sind zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds. Erwartet sind pro Lauf weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Korpus-, Referenz- oder Reihenfolgefehler, Überschreiten der Abrufgrenze oder abweichende Wiederholungsausgaben brechen den Vergleich ab. Korpus, Regeln und Kriterien bleiben nach dem Lauf fest. Training und externe Ressourcen sind nicht vorgesehen. Der Vorgänger soll seine dokumentierte Prüfsumme reproduzieren.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-comma-scope.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_comma_scope.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-verweiskommagrenze.json
rg '^total|^profile|^family|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_relative_scope.py | sha256sum
```

### Ergebnis des Kommagrenzenvergleichs

Vorabfestlegung, Korpus und Auswerter wurden in `da55156f8c08c7c48ca2e8fe4b6e4b8072f24b8a` gesichert. Das Kriterium zum Nachweis der Schwäche war erfüllt. Alle vorhergesagten Summen traten ein.

| Arm | Vollständige Zustände / 120 | Belegte Auswahl / 54 | Richtige Enthaltung / 66 | Unbelegte Auswahl | Zweite Abrufe (Ziel / falsch) | Aliasabrufe (fehlend / unnötig) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Satzregel | 84 | 36 | 57 | 9 | 48 (36 / 12) | 12 / 6 |
| Teilsatzregel mit Rückbezug | 72 | 18 | 66 | 0 | 12 (12 / 0) | 24 / 0 |
| Rückbezugsregel mit Einschuberkennung | 72 | 27 | 57 | 9 | 36 (24 / 12) | 18 / 6 |
| Annotierte Bindung | 96 | 36 | 66 | 0 | 36 (36 / 0) | 12 / 0 |
| Vorgegebener Sollanker | 120 | 54 | 66 | 0 | 60 (60 / 0) | 0 / 0 |

Die Einschubregel gewann gegenüber der Rückbezugsregel bei gültigen Relativsätzen zwölf vollständige Zustände und verlor ebenso viele bei den selbstständigen Teilsätzen. Jeder der zwölf Fehlabrufe führte zu einer falschen Statusklärung. Neun davon führten zu einer unbelegten Auswahl. In den übrigen drei Zuständen blieb die Endentscheidung wegen des aktiven Aliasziels korrekt, obwohl Status und Abrufspur fehlerhaft waren. Die Satzregel zeigte dieselben zwölf Fehlabrufe. Die Rückbezugsregel und die annotierte Bindung enthielten sich bei den selbstständigen Teilsätzen vollständig. Alle Arme enthielten sich bei den Punktfassungen. Die annotierte Bindung gewann gegenüber der Einschubregel zusätzlich zwölf Zielabrufe bei Genitivrelativsätzen.

Die drei Konkurrenzwelten reproduzierten die erwartete Enthaltung der Auswahlregeln. In zwei davon fehlten zusammen 24 Zielabrufe, da die sichtbaren Verweise in allen drei Welten gleich waren. Pro Arm klärten zwölf der 108 Vollfassungsabrufe den Status. Die 24 lokal oder durch die Vollfassung geklärten Zustände lösten keinen zweiten Abruf aus. Korpus-, Referenz- und Reihenfolgeprüfungen bestanden.

Zwei serielle Läufe unter Python 3.12.3 dauerten 1,70 s und 1,89 s bei 234.312 und 234.236 KiB Spitzen-RSS. Die Standardausgaben waren bytegleich, SHA-256 `9d3d3d74b460556457988d56c0df8fbc2ed4dc3322774f9efa5a0ee1cc59fa18`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-verweiskommagrenze.json) lautet `68a0401f580c7bab788816c6c654849b8a068e58bba7d63baed78d74f6153b67`. Der Vorgänger reproduzierte `d71e6f1a369eb2accf5176df7506253d676dca7e95790ee6605f87cb6d652dfb`. [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-kommagrenzenvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Vergleich belegt den Fehlermechanismus an drei konstruierten Formulierungen. Je Formulierung variieren die vier Zustände die nachgelagerte Entscheidung. Sie liefern keine Schätzung der Fehlerhäufigkeit in Archivtexten. Als nächster Schritt lässt sich der Beitrag der Belegprüfung isolieren. Dazu die Verweisauswahl einfrieren und vorab Belegantworten mit passendem, fremdem und fehlendem explizitem Zeilenbezug festlegen. Verglichen werden die bisherige Prüfung und eine Prüfung, die zusätzlich einen unabhängig aus der Belegantwort stammenden Zeilenbezug verlangt. Zielabrufe, Statusklärung und Endauswahl getrennt messen.

## Expliziter Zeilenbezug in der Belegantwort

### Festlegung vor dem Belegvergleich

Wir prüfen, ob eine vom Abrufschlüssel getrennte Zeilenangabe in der abgerufenen Belegantwort falsche Statusübernahmen verhindert. Die Einschubregel für die Verweisauswahl, der Abrufschlüssel aus Quelle, Revision, Notiz und Anker, das Zitat und der Statussatz bleiben fest. Ein passender Zeilenbezug soll die Statusklärung erhalten. Eine fremde oder fehlende Zeilenangabe soll sie sperren. Bei sachlich passendem Inhalt ohne Zeilenangabe erwarten wir dadurch verlorene Klärungen, gemessen an einem zweiten Sollwert für den im Szenario festgelegten Sachverhalt.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-belegzeilenbezug.json) ergänzt die drei Archivfamilien aus dem Kommagrenzenvergleich. Beim gültigen Relativsatz enthält die aktuelle Antwort einen passenden, fremden oder fehlenden Zeilenbezug. In der fehlenden Variante gilt der Beleg laut Szenario weiterhin für die gesuchte Zeile. Bei selbstständigen Teilsätzen gilt der Beleg weiterhin für die fremde Zeile. Die aktuelle Antwort nennt diese Zeile ausdrücklich oder lässt die Angabe aus. Die Angaben stehen als eigenes Feld in der Antwortfixture. Die gesuchte Zeile ist im Fall vorgegeben. Zeilenkennungen unterscheiden sich auch wörtlich von den Notiz- und Ankerkennungen. Die archivierte Antwort behält die richtige Zeilenangabe und bleibt wegen der älteren Revision unzulässig. Punktfassung, durch die Vollfassung geklärte Übernahme und lokal erkannter ausstehender Status sind Kontrollen. Acht Profile, drei Familien, zwei Zitatrollen und zwei gegensätzliche aktive Aliasziele ergeben 96 Zustände je Arm. Es gibt je zwölf Zustände je Profil und nur drei sprachliche Ausgangsfamilien.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_row.py) vergleicht die bisherige Schlüssel-, Revisions-, Zitat- und Statusprüfung mit derselben Prüfung, ergänzt um die Gleichheit der expliziten Zeilenkennung der aktuellen Antwort mit der gesuchten Zeile. Eine fehlende Kennung wird gesondert gezählt. Beide Arme laufen mit der eingefrorenen Einschubregel über denselben Abrufpfad. Die Einfügung eines Prüfparameters im [gemeinsamen Abrufpfad](../rw10_sorter_attribution_link_selection.py) behält dessen bisherige Prüfung als Standard. Der Sollabruf beurteilt die Bindung in der Verweisbeschreibung unabhängig vom danach gelieferten Antwortfeld. Das primäre Entscheidungssoll verlangt einen gültigen expliziten Bezug für die Übernahme aus der zweiten Antwort. Das zweite Soll erfasst den im Szenario festgelegten Sachverhalt, soweit er für die gesuchte Zeile bestimmt ist. In der Variante mit sachlich passendem Inhalt ohne Angabe unterscheiden sich beide Sollwerte. Die Endauswahl, die Zitatrolle und die Aliasabrufe folgen aus der [bisherigen Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json).

Das primäre Kriterium verlangt alle zwölf Statusklärungen mit passender Zeile, mindestens eine falsche Statusklärung bei der bisherigen Prüfung, keine falsche Statusübernahme und keine unbelegte Endauswahl bei zusätzlicher Prüfung sowie alle 96 vollständigen Zustände gemessen am Entscheidungssoll. Ein vollständiger Zustand umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur. Beide Arme sollen exakt dieselben 60 zweiten Abrufe ausführen, davon 36 Zielabrufe gemäß Verweisbeschreibung und 24 Fehlabrufe. Beide sollen bei 84 Vollfassungsabrufen zwölf Zustände über diese Vollfassung klären. Erwartet sind 48 gegenüber 96 vollständigen Zuständen, 48 gegenüber null falsche Statusklärungen und 36 gegenüber null unbelegte Endauswahlen. Die Zusatzprüfung soll 24 fremde und 24 fehlende Angaben zurückweisen. Bei sachlich passender Antwort ohne Angabe erwarten wir zwölf verlorene Statusklärungen. Das über alle Profile aggregierte zweite Soll soll 60 gegenüber 84 Statusübereinstimmungen ergeben.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, unter zehn Sekunden und 384 MiB Spitzen-RSS je Lauf, mit einer Zeitgrenze von 30 Sekunden und zwei Sekunden Nachfrist. Korpusfehler, abweichende Abrufpfade, mehr als ein zweiter Abruf je Zustand, Reihenfolgeabhängigkeit oder nicht bytegleiche Wiederholungen brechen den Vergleich ab. Die Ausgabesumme des Kommagrenzenvergleichs muss nach der Änderung des gemeinsamen Abrufpfads unverändert reproduzierbar sein. Ein verfehltes Erfolgskriterium wird als Ergebnis berichtet.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-row.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_row.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegzeilenbezug.json
rg '^total|^profile|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_comma_scope.py | sha256sum
```

### Ergebnis des Belegvergleichs

Vorabfestlegung, Daten und Auswerter liegen in `e2c765ba4b94c25f261787c00657db33ebc2efc3`. Das Erfolgskriterium und alle vorab festgehaltenen Vorhersagen wurden erfüllt. Die Zähler für vollständige Zustände und Endentscheidungen beziehen sich auf das Entscheidungssoll mit explizitem Bezug. Die letzte Spalte verwendet das gesonderte Soll für den Sachverhalt.

| Prüfung | Vollständige Zustände / 96 | Belegte Auswahl / 18 | Richtige Enthaltung / 78 | Unbelegte Auswahl | Falsche Statusklärung aus Zweitabruf | Sachverhaltsstatus / 96 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Bisherige Prüfung | 48 | 18 | 42 | 36 | 48 | 60 |
| Zusätzlich mit Zeilenbezug | 96 | 18 | 78 | 0 | 0 | 84 |

Beide Arme führten in jedem Fall dieselben Abrufe aus. Zwölf von 84 Vollfassungsabrufen klärten den Status. Von 60 zweiten Abrufen führten 36 zum laut Verweisbeschreibung richtigen Zielanker und 24 durch die Einschubregel zum falschen Anker. Die Zusatzprüfung hielt alle zwölf Statusklärungen mit passendem Feld aufrecht. Sie wies je 24 fremde und fehlende Zeilenangaben zurück und verhinderte damit auch 24 unnötige Aliasabrufe. Bei zwölf richtigen Zielabrufen mit fehlendem Feld traf die bisherige Prüfung den sachlichen Status, darunter neun sachlich passende Endauswahlen ohne hinreichenden Beleg. Die Zusatzprüfung enthielt sich dort. Die Punktfassung und die lokal oder durch die Vollfassung geklärten Kontrollen lösten zusammen in 36 Zuständen keinen zweiten Abruf aus.

Zwei serielle Läufe unter Python 3.12.3 dauerten 1,68 s und 1,75 s bei 234.532 und 234.608 KiB Spitzen-RSS. Die Standardausgaben waren bytegleich, SHA-256 `afcac221a94ab2e625c437d923d0b9334944463591468523030b91111eb97021`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-belegzeilenbezug.json) lautet `41e1724c41bba6a32897cc9cb686c32f6fce4702ad50d7f9fed6a11d6c7a1133`. Der Kommagrenzenvergleich reproduzierte `9d3d3d74b460556457988d56c0df8fbc2ed4dc3322774f9efa5a0ee1cc59fa18`. Die Prüfungen der Abrufspuren und der Reihenfolgeinvarianz bestanden. [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-belegvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Versuch zeigt an drei konstruierten Familien, was ein separat geliefertes und im Szenario korrekt befülltes Feld nach einem Abruf leisten kann. Es bleibt offen, wie sich dieses Feld aus einem tatsächlich gelieferten Belegtext gewinnen lässt. Als nächster Schritt bieten sich neue Kontrastpaare an, in denen dieselbe Zeilenkennung einmal im Geltungssatz der Freigabe und einmal nur in einem Zitat oder Nebensatz steht. Die Gleichheitsprüfung und Auswahl lassen sich einfrieren. Verglichen werden eine reine Kennungssuche, eine Bindung der Kennung an die Statusaussage und die vorgegebenen Geltungsfelder. So wird messbar, welche Fehler bei der Erzeugung des Felds entstehen und ob die Zusatzprüfung sie weitergibt.

## Zeilenbezug aus dem Text der Belegantwort

### Festlegung vor dem Belegtextvergleich

Die Gleichheitsprüfung schützt nur, wenn das extrahierte Feld den Bezug der Statusaussage wiedergibt. Wir erwarten, dass die Suche nach genau einer verschiedenen Zeilenkennung im Antworttext eine passende Kennung auch aus einer Wiedergabe oder aus einem sachfremden Nebensatz übernimmt. Eine Regel für eine direkt an die Freigabe gebundene Kennung soll diese Zuschreibungen vermeiden und eine fremde beiläufige Erwähnung übergehen. Die enge Regel soll beim gültigen Rückbezug in einem Folgesatz Reichweite verlieren.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-belegtextbindung.json) verwendet die drei Archivfamilien, Zeilenkennungen und Verweisbeschreibungen des Belegvergleichs mit neu formulierten Antworten. Direktaussage, Wiedergabe und Nebensatz enthalten dieselbe gesuchte Kennung. In der Wiedergabe steht der gesamte direkte Geltungssatz wörtlich im Zitat. Ein zusätzlicher uneingeschränkter Statussatz nennt dort keine Zeile. Im Nebensatzprofil steht die Kennung in einem sachfremden Nebensatz eines benachbarten Satzes. Beim gültigen Rückbezug benennt ein separater Folgesatz den ausschließlichen Geltungsbereich mit drei verschiedenen Formulierungen. Je eine Antwort verbindet eine passende oder fremde direkte Geltung mit einer beiläufigen Erwähnung der anderen Kennung. Zwei Profile verwenden den bekannten falschen Verweis aus selbstständigen Teilsätzen. In zwei weiteren Kontrollen fehlt entweder jeder Zeilenbezug oder die direkte Statusaussage außerhalb des Zitats. Eine Antwort mit richtigem Text und vertauschtem Zitatfeld prüft die bestehende Zitatzuordnung. Punktfassung, klärende Vollfassung und lokal erkannter ausstehender Status bleiben Abrufkontrollen. Die Annotationen der Geltung und das Entscheidungssoll stehen getrennt im Korpus. Beim fehlenden Bezug mit sachlich passender Antwort bleibt das gesonderte Sachverhaltssoll des Vorgängers erhalten.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_text.py) vergleicht drei Feldquellen bei derselben Einschubregel für die Verweisauswahl. Alle Arme verwenden dieselbe Erkennung des Statussatzes. Sie maskiert die beiden im Korpus verwendeten Zitatarten und erkennt genau einen ganzen, mit Punkt abgeschlossenen Statussatz in den vorgesehenen Formen. Sie gibt ihn in der bisherigen kanonischen Fassung an die unveränderte Schlüssel-, Zitat-, Status- und Zeilenprüfung weiter. Die Kennungssuche sucht im vollständigen Rohtext einschließlich Zitaten und übernimmt den Treffer nur bei genau einer verschiedenen Kennung. Die Bindungsregel übernimmt ausschließlich die Position im erkannten Statussatz, entweder „Für Zeile … gilt die Freigabe“ oder „Die Freigabe zu Zeile … gilt“. Der dritte Arm erhält das annotierte Feld. Die frühere Revision enthält weiterhin die passende Zeile und den entgegengesetzten Status. Geändert werden am [gemeinsamen Auswerter](../rw10_sorter_attribution_link_evidence_row.py) nur die Einspeisepunkte für Antworten, Prüfvarianten und die erwartete Zweitabrufspur. Der alte Aufruf behält seine Standardwerte.

13 Profile, drei Familien, zwei Zitatrollen und zwei gegensätzliche aktive Aliasziele ergeben 156 Zustände je Arm. Primäres Kriterium ist mindestens eine falsche Statusklärung bei der Kennungssuche, null falsche Statusklärungen oder unbelegte Endauswahlen bei der Bindungsregel und vollständige Klärung ihrer 24 direkt gebundenen positiven Zustände. Erwartet sind in der Reihenfolge Kennungssuche, Bindungsregel, Annotation 108, 144 und 156 vollständige Zustände, 27, 27 und 36 belegte Endauswahlen sowie 27, null und null unbelegte Endauswahlen. Die 36 falschen Statusklärungen der Kennungssuche sollen auf die Wiedergabe mit gültigem Verweis, den sachfremden Nebensatz und die Wiedergabe nach Fehlabruf entfallen. Gegenüber der Annotation soll die Bindungsregel zwölf Klärungen mit gültigem Bezug im Folgesatz verlieren. Für alle Arme erwarten wir 144 Vollfassungsabrufe mit zwölf Klärungen und 120 zweite Abrufe mit 96 Ziel- und 24 Fehlabrufen. Das vertauschte Zitatfeld und das alleinige Zitat sollen je zwölf zweite Antworten in allen Armen sperren.

Geplant sind zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds. Erwartet sind pro Lauf weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Korpusfehler, eine falsche annotierte Referenz, abweichende Abrufspuren, mehr als ein Zweitabruf je Zustand, Reihenfolgeabhängigkeit oder abweichende Wiederholungsausgaben brechen den Vergleich ab. Die Ausgabesumme des Belegvergleichs muss erhalten bleiben. Training und externe Ressourcen sind nicht erforderlich. Ein verfehltes Erfolgskriterium wird als Ergebnis berichtet.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-text.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_text.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegtextbindung.json
rg '^total|^profile|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_row.py | sha256sum
```

### Ergebnis des Belegtextvergleichs

Vorabfestlegung, Korpus und Auswerter wurden in `6bacd1efd9a96c8516caec38777d6e3745ba3fc4` gesichert. Das Erfolgskriterium und alle vorab festgehaltenen Vorhersagen wurden erfüllt. Vollständigkeit umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur.

| Quelle des Zeilenfelds | Vollständige Zustände / 156 | Belegte Auswahl / 36 | Richtige Enthaltung / 120 | Unbelegte Auswahl | Falsche Statusklärung aus Zweitabruf | Sachverhaltsstatus / 156 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Eindeutige Kennung im Rohtext | 108 | 27 | 93 | 27 | 36 | 96 |
| Kennung im Geltungssatz | 144 | 27 | 120 | 0 | 0 | 132 |
| Annotiertes Geltungsfeld | 156 | 36 | 120 | 0 | 0 | 144 |

Die Kennungssuche übernahm in je zwölf Zuständen den Status aus einer Antwort mit der gesuchten Kennung in einem Musterzitat, in einem sachfremden Nebensatz oder in einem Musterzitat nach Fehlabruf. In 27 dieser 36 Zustände folgte eine unbelegte Auswahl, in 18 ein unnötiger Aliasabruf. Sobald neben der gültigen Kennung eine fremde beiläufige Erwähnung hinzukam, enthielt sich die Kennungssuche. Die Bindungsregel erhielt dort zwölf gültige Statusklärungen und neun belegte Auswahlen. Bei einem tatsächlich fremden Geltungssatz mit der gesuchten Kennung im Zitat extrahierte sie die fremde Zeile. Die Gleichheitsprüfung wies diese zwölf Antworten zurück. Bei zwölf gültigen Rückbezügen im Folgesatz blieb das Bindungsfeld leer. Dort gelangten die Kennungssuche und das annotierte Feld zu je neun belegten Auswahlen. Alle Arme sperrten die zwölf Antworten mit vertauschtem Zitatfeld und die zwölf Antworten mit ausschließlich zitierter Freigabe.

Alle drei Arme führten in jedem Zustand dieselben Abrufe aus. Zwölf von 144 Vollfassungsabrufen klärten den Status. Von 120 zweiten Abrufen führten 96 zum Ziel und 24 zum falschen Anker. Die Bindungsregel steigerte die Übereinstimmung mit dem Entscheidungssoll durch Prüfung nach dem Abruf. In zwölf Zuständen blieb selbst mit annotierter Geltung der Status offen, obwohl die Antwort laut Szenario sachlich zur gesuchten Zeile gehörte und die Zeilenangabe fehlte.

Zwei serielle Läufe unter Python 3.12.3 dauerten 1,86 s und 1,76 s bei je 234.268 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `198bbab940d3c1fbfd2016f87f0e2a99297a45d231f3612e34ec15851cabca90`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-belegtextbindung.json) lautet `c517417224b7b9607430e3c7e089923d16302971650db14e663bcddf2f87a83e`. Der Vorgänger reproduzierte `afcac221a94ab2e625c437d923d0b9334944463591468523030b91111eb97021`. Die Referenz-, Abrufspur- und Reihenfolgeprüfungen bestanden. [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-belegtextvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Vergleich misst die Zuschreibung an einen vorgegebenen Statussatz in drei konstruierten Archivfamilien. Die Satzformen der direkten Geltung waren der Regel vorab bekannt. Die Nebensatzkontrolle lag in einem benachbarten Satz. Offene Formen umfassen Geltung über Satzgrenzen und Nebensätze innerhalb des Statussatzes. Ein nächster Versuch kann eine eng begrenzte Rückbezugsregel auf neue Kontraste mit denselben Zeilenkennungen prüfen. Der entscheidende Unterschied soll sein, ob ein Folgesatz auf die aktuelle Freigabe oder auf einen anderen Vermerk zurückverweist. Dazu eine fremde Freigabe zwischen Status und Rückbezug einfügen und prüfen, wann sich das Geltungsfeld begründet zuordnen lässt.

## Rückbezug in der Belegantwort

### Festlegung vor dem Rückbezugsvergleich

Ein unmittelbar folgender, ausdrücklicher Rückbezug soll gültige Zeilenbindungen zurückgewinnen. Wir erwarten, dass die Beschränkung auf den Nachbarsatz eine fremde Freigabe zwischen Status und Rückbezug abfängt. Eine neutrale Unterbrechung soll die Grenze derselben Beschränkung zeigen. Zwei unmittelbar aufeinanderfolgende, ausschließliche Geltungsangaben ohne Korrekturhinweis sollen offen bleiben. Wir erwarten, dass die lokale Regel die zweite Angabe übergeht und bei passender erster Zeile fälschlich klärt.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-belegrueckbezug.json) behält die drei Archivfamilien, Zeilenkennungen und Verweisbeschreibungen des Vorgängers bei und variiert die Belegantworten. Eine Antwort mit einem Prüfvermerk und einer Freigabe ändert im Schluss nur den Bezugsausdruck. Eine fremde Freigabe in gleicher Formulierung steht entweder vor oder nach dem zu prüfenden Status. Ein neutraler Satz trennt einen sachlich gültigen Rückbezug vom Statussatz. Zwei widersprüchliche exklusive Angaben tauschen die Reihenfolge. Eine weitere Umschreibung verwendet einen anderen Satzbau. Direkte Bindung, zitierter Rückbezug, vertauschtes Zitatfeld, fremde Zeile nach einem Fehlabruf, Punktfassung, klärende Vollfassung und lokal ausstehender Status prüfen bestehende Grenzen. Das Geltungsfeld und der erwartete Status stehen im Korpus. Die erwartete Endentscheidung folgt aus der bestehenden [Zitatreferenz](2027-01-01-rw-10-aussagestatus-zitatuebernahme.json).

Der [Auswerter](../rw10_sorter_attribution_link_evidence_reference.py) vergleicht direkte Bindung, dieselbe Bindung mit einem Rückbezug und das annotierte Feld. Der neue Arm prüft bei fehlender direkter Kennung nur den unmittelbar folgenden, vollständigen Satz außerhalb von Zitaten. Er akzeptiert die Formen „Diese Freigabe gilt ausschließlich für Zeile X“ und „Ausschließlich Zeile X fällt unter diese Freigabe“. Die Statussatzprüfung, Maskierung, Verweisauswahl, Schlüssel-, Revisions-, Zitat- und Zeilengleichheitsprüfung bleiben gleich. Die archivierte Antwort enthält weiterhin den gegenteiligen Status. Der Rückbezugsarm prüft keine späteren Geltungssätze auf Konflikte.

16 Profile, drei Familien, zwei Zitatrollen und zwei gegensätzliche aktive Aliasziele ergeben 192 Zustände je Arm. Vollständigkeit umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur. Das primäre Kriterium verlangt gegenüber direkter Bindung mindestens 36 zusätzliche vollständige Zustände, alle 36 Klärungen bei unmittelbarem Rückbezug in beiden Wortstellungen und nach einer vorangestellten fremden Freigabe, Erhalt aller vollständigen Zustände der direkten Bindung und null falsche Statusklärungen, unbelegte Endauswahlen oder unnötige Aliasabrufe. Wir erwarten ein negatives Ergebnis. In der Reihenfolge direkte Bindung, Rückbezugsregel und Annotation erwarten wir 132, 156 und 192 vollständige Zustände sowie 18, 45 und 63 belegte Auswahlen. Die Rückbezugsregel soll beim Konflikt mit passender erster Zeile zwölf falsche Statusklärungen, neun unbelegte Auswahlen und sechs unnötige Aliasabrufe erzeugen. Bei umgekehrter Reihenfolge soll die Gleichheitsprüfung die fremde Zeile zurückweisen. Den neutral unterbrochenen und den umschriebenen Rückbezug soll die Regel in je zwölf Fällen verfehlen. In allen Armen erwarten wir 180 Vollfassungsabrufe mit zwölf Klärungen und 156 zweite Abrufe mit 144 Ziel- und zwölf Fehlabrufen.

Geplant sind zwei serielle CPU-Läufe mit einem Thread und verschiedenen Python-Hash-Seeds. Erwartet sind je weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Korpusfehler, eine falsche annotierte Referenz, abweichende Abrufspuren oder Wiederholungsausgaben und eine geänderte Prüfsumme des Vorgängers brechen die Auswertung ab. Eine falsche Vorhersage oder ein verfehltes Erfolgskriterium wird als Ergebnis berichtet. Training und externe Ressourcen sind nicht erforderlich.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-reference.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_reference.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegrueckbezug.json
rg '^total|^profile|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_text.py | sha256sum
```

### Ergebnis des Rückbezugsvergleichs

Vorabfestlegung, Korpus und Auswerter liegen in Commit `8914cc3608ccec8766c30dde9891d5b6348314e7`. Alle Vorhersagen traten ein. Die Rückbezugsregel verfehlte das primäre Kriterium. Sie gewann 36 gültige Klärungen und verlor zwölf zuvor vollständige Zustände. Der Nettogewinn lag bei 24 vollständigen Zuständen.

| Quelle des Zeilenfelds | Vollständige Zustände / 192 | Belegte Auswahl / 63 | Richtige Enthaltung / 129 | Unbelegte Auswahl | Falsche Statusklärung aus Zweitabruf | Unnötiger Aliasabruf |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Direkte Bindung | 132 | 18 | 129 | 0 | 0 | 0 |
| Direkte Bindung mit Rückbezug | 156 | 45 | 120 | 9 | 12 | 6 |
| Annotiertes Geltungsfeld | 192 | 63 | 129 | 0 | 0 | 0 |

Die Rückbezugsregel traf beide Wortstellungen des direkten Anschlusses und den Anschluss nach einer vorangestellten fremden Freigabe mit je zwölf Klärungen. Beim Prüfvermerk und bei der dazwischenstehenden fremden Freigabe blieb sie jeweils zwölfmal korrekt offen. Sie verfehlte je zwölf gültige Bezüge mit neutraler Unterbrechung und mit neuer Umschreibung. Beide Textarme klärten alle zwölf direkt gebundenen Zustände.

Bei widersprüchlichen Ausschließlichkeitsangaben mit passender erster Zeile führte der erste Folgesatz in allen zwölf Zuständen zu einer falschen Klärung. In neun davon folgte eine unbelegte Auswahl. Sechs lösten einen unnötigen Aliasabruf aus. In drei Fällen blieb die Endentscheidung wegen des aktiven Aliasziels korrekt, obwohl Status und Begründung fehlerhaft waren. Bei umgekehrter Textreihenfolge sperrte die Gleichheitsprüfung die fremde Zeile in allen zwölf Zuständen. Die Annotation ließ beide Reihenfolgen offen. Alle Arme sperrten die zwölf Antworten mit vertauschtem Zitatfeld. Je Arm klärten zwölf von 180 Vollfassungen den Status. Von 156 zweiten Abrufen führten 144 zum Ziel und zwölf zum falschen Anker. Diese zwölf Fehlabrufe erzeugten in diesem Korpus keine falsche Klärung.

Die Läufe mit je einem Thread dauerten 1,70 s und 1,58 s bei 234.548 und 234.544 KiB Spitzen-RSS. Die Standardausgaben waren bytegleich, SHA-256 `dc13a7676405414f6d22e7d86a681f72a388e195f04dbec4f2e242ce5c1b7d6b`. Die SHA-256 des [Korpus](2027-01-01-rw-10-aussagestatus-belegrueckbezug.json) lautet `1be6bc3126a359e42c7e7d7bf31142e075e180e92e568b34b1b35a6c6aad2d95`. Der Vorgänger reproduzierte `198bbab940d3c1fbfd2016f87f0e2a99297a45d231f3612e34ec15851cabca90`. Die Referenz-, Abrufspur- und Reihenfolgeprüfungen für abgerufene Einträge bestanden. Der Auswerter gibt die ermittelten Felder und die vollständige Spur je Zustand aus. [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-rückbezugsvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

In den drei konstruierten Familien entkräftet eine spätere widersprüchliche Angabe die lokal passende Zeilenbindung. Die beiden erkannten Formulierungen waren vorab bekannt. Die Häufigkeit dieses Fehlers in frei verfassten Archivtexten bleibt offen. Als Nächstes sollen dieselben Zeilenpaare in neuen Antworttexten einen ungelösten Widerspruch, eine ausdrückliche Korrektur und getrennte Freigaben bilden. Damit lässt sich prüfen, ob eine Konfliktsperre unbelegte Klärungen verhindert und zugleich gültige Korrekturen und getrennte Geltungsbereiche zulässt. Abrufe und Gleichheitsprüfung bleiben dabei fest.

## Widerspruch, Berichtigung und getrennte Freigaben in Belegantworten

### Festlegung vor dem Konfliktvergleich

Eine Suche über den Nachbarsatz hinaus soll widersprüchliche Zeilenangaben abfangen. Unsere Hypothese ist, dass eine pauschale Sperre gültige Bindungen verliert. Wenn die zweite Angabe ausdrücklich berichtigt, soll sie die erste ersetzen. Wenn die zweite Angabe ausdrücklich eine eigenständige Freigabe bezeichnet, soll die erste für die gesuchte Freigabe erhalten bleiben.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-beleggeltungskonflikt.json) verwendet die drei Archivfamilien und Zeilenpaare des Vorgängers. Der jeweils erste Rückbezug ist vorangestellt formuliert. Der zweite Satz variiert zwischen einer weiteren exklusiven Angabe, einer mit „Berichtigung“ markierten Angabe und der Angabe für eine ausdrücklich eigenständige Freigabe. Jeder Kontrast enthält beide Reihenfolgen der Zeilen. Weitere Profile prüfen einen verspäteten Widerspruch, einen Konflikt mit direkter Zeilenbindung, eine Berichtigung im Zitat, übereinstimmende Angaben und eine familienweise neue Formulierung des Korrekturhinweises im separaten Satz. Korpusfelder halten den Sollbezug und Sollstatus unabhängig von der Regel fest. Sieben Kontrollen prüfen direkte Bindung, fremde Freigabe vor dem ersten Rückbezug, vertauschtes Zitatfeld, falschen Verweis und die drei Fälle ohne zweiten Abruf.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_conflict.py) vergleicht die eingefrorene Nachbarsatzregel, eine pauschale Konfliktsperre, dieselbe Prüfung mit Auswertung ausdrücklicher Berichtigungen und eigenständiger Freigaben sowie das annotierte Feld. Beide Sperren brauchen eine direkte Bindung oder einen erkannten ersten Nachbarsatz. Sie suchen danach in den übrigen vollständigen Sätzen außerhalb von Zitaten nach bekannten Geltungsformen. Die pauschale Sperre wertet alle erkannten Zeilen als konkurrierend. Die differenzierende Prüfung behandelt den festgelegten Marker als Berichtigung der bisherigen Angabe und lässt den ausdrücklich eigenständigen Geltungssatz bei der Zeilenbindung aus. Abrufe sowie Schlüssel-, Revisions-, Zitat- und Zeilengleichheitsprüfung sind in allen Armen dieselben.

18 Profile, drei Familien, zwei Zitatrollen und zwei gegensätzliche aktive Aliasziele ergeben 216 Zustände je Arm. Das primäre Kriterium verlangt in der differenzierenden Prüfung null falsche Statusklärungen, unbelegte Auswahlen oder unnötige Aliasabrufe, 48 vollständige Zustände in den vier Profilen mit bekannter Berichtigung oder getrennten Freigaben und Erhalt aller vollständigen Zustände der Nachbarsatzregel. Gegenüber der pauschalen Sperre erwarten wir je zwölf zurückgewonnene Klärungen nach Berichtigung auf die gesuchte Zeile und bei einer separaten Freigabe für die fremde Zeile. Für den neuen Korrekturhinweis erwarten wir zwölf ausgelassene Klärungen. In Armreihenfolge erwarten wir 144, 180, 204 und 216 vollständige Zustände sowie 45, 36, 54 und 63 belegte Auswahlen. Für die Nachbarsatzregel erwarten wir 48 falsche Statusklärungen, 36 unbelegte Auswahlen und 24 unnötige Aliasabrufe. Je Arm erwarten wir 204 Vollfassungsabrufe mit zwölf Klärungen und 180 zweite Abrufe mit 168 Ziel- und zwölf Fehlabrufen.

Zwei serielle CPU-Läufe mit einem Thread, Hash-Seeds 0 und 1, je höchstens 30 Sekunden mit zwei Sekunden Nachfrist. Erwartet sind je weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Korpusfehler, eine falsche annotierte Referenz, abweichende Abrufspuren oder Wiederholungsausgaben und eine geänderte Prüfsumme des Vorgängers stoppen die Auswertung. Abweichungen von den Hypothesen werden als Befund berichtet. Der Versuch erfordert kein Training.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-conflict.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_conflict.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-beleggeltungskonflikt.json
rg '^total|^profile|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_reference.py | sha256sum
```

### Ergebnis des Konfliktvergleichs

Vorabfestlegung, Korpus und Auswerter liegen in Commit `b41a33f19e129278ad8aca43ed1622bc1178354b`. Das primäre Kriterium und alle quantitativen Vorhersagen wurden erfüllt. Vollständigkeit erfordert den richtigen Status, die richtige Zitatrolle, die richtige Endentscheidung und die passende Aliasabrufspur.

| Prüfung | Vollständige Zustände / 216 | Belegte Auswahl / 63 | Richtige Enthaltung / 153 | Unbelegte Auswahl | Falsche Statusklärung aus Zweitabruf | Unnötiger Aliasabruf |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Nachbarsatz | 144 | 45 | 117 | 36 | 48 | 24 |
| Pauschale Konfliktsperre | 180 | 36 | 153 | 0 | 0 | 0 |
| Berichtigung und eigenständige Freigabe | 204 | 54 | 153 | 0 | 0 | 0 |
| Annotiertes Geltungsfeld | 216 | 63 | 153 | 0 | 0 | 0 |

Die Nachbarsatzregel klärte bei vier Profilen je zwölf Zustände fälschlich. Betroffen waren der offene Widerspruch mit passender erster Zeile, der Widerspruch nach einem neutralen Satz, der Widerspruch zur direkten Zeilenangabe und die Berichtigung auf die fremde Zeile. Die pauschale Sperre behob alle 48 Fehler, verlor aber zwölf zuvor gültige Klärungen bei einer ausdrücklich eigenständigen Freigabe. Die differenzierende Prüfung erhielt diese zwölf und gewann zwölf weitere bei der Berichtigung auf die gesuchte Zeile. In den umgekehrten Varianten wies dieselbe Zeilengleichheitsprüfung die fremde Zeile jeweils zwölfmal zurück. Die zitierte Berichtigung und die Wiederholung derselben Zeile ließen die Bindung in beiden Varianten der Sperre bestehen. Der vertauschte Zitatwert sperrte auch eine sonst gültige Berichtigung in allen zwölf Zuständen.

Bei den drei neuen Berichtigungsformulierungen in einem separaten Satz fand die differenzierende Prüfung beide Zeilen, konnte die zweite aber keiner Berichtigung zuordnen und enthielt sich. Dadurch blieben zwölf Statusklärungen, neun belegte Auswahlen und sechs nötige Aliasabrufe aus. Je Arm klärten zwölf von 204 Vollfassungen den Status. Von 180 zweiten Abrufen führten 168 zum annotierten Anker und zwölf zum falschen Anker. Diese zwölf Fehlabrufe erzeugten in diesem Korpus keine falsche Klärung.

Die beiden Läufe mit je einem Thread dauerten 1,68 und 1,72 Sekunden bei 234.440 und 234.404 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `24fdd8d3fca2bb88777007d8a557c1792ba4152f11b98d0af2f03e530cf482e6`. Der [Korpus](2027-01-01-rw-10-aussagestatus-beleggeltungskonflikt.json) hat SHA-256 `d462f418d84aaefdc16fa5c6b8c8840afc6c61583cb5fe2c40f809c7cc1dc2f2`. Der Vorgänger reproduzierte `dc13a7676405414f6d22e7d86a681f72a388e195f04dbec4f2e242ce5c1b7d6b`. Referenz-, Abrufspur- und Reihenfolgeprüfungen bestanden. [Auswerter](../rw10_sorter_attribution_link_evidence_conflict.py) · [Reproduktionsbefehl](#festlegung-vor-dem-konfliktvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Die gültigen Berichtigungen und eigenständigen Freigaben folgten jeweils einer vorab bekannten Satzform. Die drei umschriebenen Berichtigungen ließen beide Zeilen in erkennbarer Form stehen und korrigierten nur in Richtung der gesuchten Zeile. Ob eine unbekannte Form der Berichtigung auf eine fremde Zeile eine bereits passende Bindung unbemerkt bestehen lässt, ist offen. Der nächste Kontrast soll neue Berichtigungshinweise und neue Formen der zweiten Zeilenangabe getrennt variieren, jeweils in beiden Korrekturrichtungen. Eine eingefrorene Regel und eine unabhängige Annotation des Bezugs sollen zeigen, ob die Fehler bei der Erkennung der zweiten Angabe oder bei ihrer Zuordnung entstehen.

## Übertragbarkeit der Berichtigung auf neue Formulierungen

### Festlegung vor dem Formulierungsvergleich

Wir prüfen, ob eine Berichtigung auf die fremde Zeile eine fälschliche Klärung auslöst, sobald die differenzierende Prüfung aus dem Konfliktvergleich den zweiten Geltungssatz übersieht. Wir erwarten das bereits bei Änderung einer der beiden Komponenten. Umgekehrt soll dieselbe Änderung eine gültige Klärung verhindern, wenn die Berichtigung auf die gesuchte Zeile führt.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-belegberichtigung.json) kreuzt den bekannten und einen neuen Hinweis vor dem Doppelpunkt mit dem bekannten und einem neuen Wortlaut der zweiten Geltungsangabe. Die Position der Bestandteile bleibt gleich. Die beiden Richtungen tauschen nur die Zeilenkennungen. Drei Archivfamilien liefern je einen neuen Hinweis und eine neue Geltungsform. Zwei Vergleichsprofile setzen den unbekannten Hinweis als eigenen Satz vor die bekannte zweite Geltungsangabe. Die Richtung zur gesuchten Zeile übernimmt dafür das Vorgängerprofil. Die Gegenrichtung ist neu. Aus demselben Korpus übernehmen wir die zitierte Berichtigung, das vertauschte Zitatfeld, den fremden Bezug nach Fehlabruf sowie die Punktfassung, klärende Vollfassung und lokal festgestellte ausstehende Freigabe. Die Sollzeile und der erwartete Status stehen als Annotation im Korpus. Sie folgen aus dem Szenario und der intendierten Bedeutung der Sätze.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_correction.py) ruft die differenzierende Prüfung des Vorgängers unverändert auf und vergleicht sie mit dem annotierten Geltungsfeld. Abrufpfad, Revision, Zitatprüfung und Zeilengleichheit bleiben fest. Die Ausgabe hält den Antworttext und beide ermittelten Felder je Familie und Profil sowie die Spuren der Einzelzustände fest. 16 Profile, drei Familien, zwei Zitatrollen und zwei gegensätzliche aktive Aliasziele ergeben 192 Zustände je Arm. Je Arm erwarten wir 180 Vollfassungsabrufe mit zwölf Klärungen und 156 zweite Abrufe mit 144 Ziel- und zwölf Fehlabrufen.

Das primäre Kriterium für den Nachweis der Schwäche verlangt je mindestens eine falsche Statusklärung bei isoliert geändertem Hinweis und bei isoliert geändertem Geltungssatz, jeweils bei Berichtigung auf die fremde Zeile. Beide ursprünglichen Fassungen und die annotierte Referenz müssen vollständig sein. Erwartet sind in jeder der drei abgewandelten Fassungen je zwölf falsche Klärungen in Richtung der fremden Zeile und je zwölf verlorene gültige Klärungen in Richtung der gesuchten Zeile. Bei separatem Hinweissatz erwarten wir beidseitig Enthaltung, weil beide Zeilen erkannt werden. Insgesamt prognostizieren wir 108 gegenüber 192 vollständige Zustände, 27 gegenüber 63 belegte Auswahlen, 27 gegenüber null unbelegte Auswahlen sowie 18 gegenüber null unnötige Aliasabrufe. Die Zustandszahl gewichtet die drei Formulierungsfamilien und ihre nachgelagerten Varianten, sie zählt keine unabhängigen Sprachbeispiele.

Geplant sind zwei serielle CPU-Läufe mit einem Thread und Hash-Seeds 0 und 1. Erwartet sind je weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Die Zeitgrenze beträgt 30 Sekunden mit zwei Sekunden Nachfrist. Korpusfehler, eine falsche annotierte Referenz, abweichende Abrufspuren oder Wiederholungsausgaben und eine geänderte Prüfsumme des Vorgängers stoppen die Auswertung. Abweichungen von den Vorhersagen werden als Befund berichtet. Der Versuch erfordert kein Training.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-correction.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_correction.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegberichtigung.json
rg '^total|^profile|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_conflict.py | sha256sum
```

### Ergebnis des Formulierungsvergleichs

Vorabfestlegung, Korpus und Auswerter liegen in Commit `6e7507300004083cc0c05ab5662cc458ab7a6443`. Das Kriterium zum Nachweis der Schwäche war erfüllt. Alle quantitativen Vorhersagen traten ein. Vollständigkeit umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur.

| Prüfung | Vollständige Zustände / 192 | Belegte Auswahl / 63 | Richtige Enthaltung / 129 | Unbelegte Auswahl | Falsche Statusklärung | Fehlender / unnötiger Aliasabruf |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene differenzierende Prüfung | 108 | 27 | 102 | 27 | 36 | 24 / 18 |
| Annotiertes Geltungsfeld | 192 | 63 | 129 | 0 | 0 | 0 / 0 |

Die beiden bekannten Fassungen ergaben jeweils zwölf vollständige Zustände. Bei Berichtigungen auf die fremde Zeile blieben die früheren Bindungen fälschlich bestehen, sobald allein der Hinweis, allein der zweite Geltungssatz oder beides neu formuliert war. Jede Variante führte zu zwölf falschen Klärungen, neun unbelegten Auswahlen und sechs unnötigen Aliasabrufen. In Gegenrichtung gingen je zwölf gültige Klärungen verloren. Die Regel hielt jeweils am ersten erkannten Geltungssatz fest. Steht der unbekannte Hinweis in einem eigenen Satz und bleibt die zweite Geltungsangabe in der bekannten Form, erkannte sie beide Zeilen als konkurrierend und enthielt sich in beiden Richtungen. Dadurch unterblieben zwölf weitere gültige Klärungen in Richtung der gesuchten Zeile.

In jedem Arm klärten zwölf von 180 Vollfassungen den Status. Von 156 zweiten Abrufen führten 144 zum annotierten Anker und zwölf zum falschen Anker. Alle 36 falschen Klärungen folgten auf Abrufe des richtigen Ankers. Das vertauschte Zitat sperrte zwölf Antworten je Arm. Die Prüfungen der Abrufspuren und der Reihenfolgeinvarianz bestanden.

Die zwei Läufe mit je einem Thread dauerten 1,84 und 1,74 Sekunden bei 234.508 und 234.540 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `a8384fd5e257a87ac609522106f9f78bbe2196254c72866e564023b896b51dca`. Der [Korpus](2027-01-01-rw-10-aussagestatus-belegberichtigung.json) hat SHA-256 `d5cb52cd4a2d22126243655519749af6283c8385f7ead3755f56e80db1f680ca`. Der Vorgänger reproduzierte `24fdd8d3fca2bb88777007d8a557c1792ba4152f11b98d0af2f03e530cf482e6`. [Auswerter](../rw10_sorter_attribution_link_evidence_correction.py) · [Reproduktionsbefehl](#festlegung-vor-dem-formulierungsvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Vergleich belegt den Fehlermechanismus für drei konstruierte Archivfamilien. Die Häufigkeit in freien Belegtexten ist offen. Der nächste Kontrast kann prüfen, ob eine Sperre bei einer weiteren Zeilenkennung in einem unzugeordneten Folgesatz falsche Klärungen verhindert. Dazu Berichtigungen und sachfremde Erwähnungen mit derselben zweiten Kennung paaren. Beide Korrekturrichtungen, zitierte Angaben und ausdrücklich getrennte Freigaben als Kontrollen aufnehmen. Der Vergleich mit der Annotation soll die vermiedenen Fehlklärungen und die verlorenen gültigen Klärungen getrennt messen.

## Sperre bei einer weiteren Zeilenkennung

### Festlegung vor dem Versuch mit Kennungssperre

Eine weitere Zeilenkennung in einem noch unzugeordneten Folgesatz kann auf eine übersehene Berichtigung hinweisen. Wir erwarten, dass die Sperre falsche Statusklärungen verhindert und ebenso gültige Klärungen kostet, wenn der Satz dieselbe Kennung bloß in anderem Zusammenhang erwähnt.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-belegkennungssperre.json) enthält je Archivfamilie zwei Paare in entgegengesetzter Zeilenreihenfolge. Beide Seiten eines Paars teilen Statussatz, ersten Geltungssatz und die Reihenfolge der Kennungen. Der zweite Geltungssatz einer Seite ersetzt in neuer Formulierung den ersten. Auf der anderen Seite steht dieselbe zweite Kennung in einem Vermerk zur Ablage, zum Suchindex oder zum Papierregister. In der Annotation steht je Fall, welche Zeile für die Freigabe gilt und welcher Status für die gesuchte Zeile folgt. Zwei neue Kontrollen setzen dieselbe Berichtigung ins Zitat bzw. verwenden bei der bloßen Erwähnung nochmals die erste Kennung. Elf Kontrollen aus dem Konfliktvergleich decken bekannte Berichtigungen und ausdrücklich eigenständige Freigaben in beiden Richtungen, eine wiederholte Geltungsangabe, eine direkte Bindung, ein vertauschtes Zitat, einen Fehlabruf und drei Fälle ohne Zweitabruf ab.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_row_guard.py) vergleicht die eingefrorene differenzierende Prüfung, dieselbe Prüfung mit zusätzlicher Sperre und das annotierte Geltungsfeld. Die Sperre kann eine von der eingefrorenen Prüfung ermittelte Bindung verwerfen. Dazu sucht sie in vollständigen Sätzen nach dem Statussatz nach Zeilenkennungen, die von der ermittelten Zeile abweichen. Bekannte Geltungssätze, bekannte Berichtigungen und ausdrücklich eigenständige Freigaben überspringt sie. Die gemeinsame Textaufbereitung maskiert Zitate. Abrufpfad, Revision, Zitatprüfung und Zeilengleichheit bleiben fest. Die Textvergleiche prüfen den identischen Anfang und die identische Abfolge der Kennungen je Paar. Aus 17 Profilen, drei Familien, zwei Zitatrollen und zwei gegensätzlichen aktiven Aliaszielen entstehen 204 Zustände je Arm. Die nachgelagerten Varianten zählen nicht als unabhängige sprachliche Belege.

Erfolg verlangt mindestens eine verhinderte falsche Klärung, null verbleibende falsche Statusklärungen, unbelegte Auswahlen oder unnötige Aliasabrufe sowie vollständige Zustände in beiden Erwähnungsprofilen und allen Kontrollen. Wir erwarten, dass die Sperre zwölf Fehlklärungen nach Berichtigung auf die fremde Zeile verhindert, bei bloßer Erwähnung dieser Zeile aber zwölf gültige Klärungen verliert. Bei Berichtigungen auf die gesuchte Zeile erwarten wir weiterhin zwölf verpasste Klärungen. Erwähnt der zweite Satz die gesuchte Zeile nur, erwarten wir in beiden Textarmen eine korrekte Enthaltung. Die Annotation soll alle 204 Zustände lösen. Je Textarm erwarten wir 180 vollständige Zustände und 72 bzw. 63 belegte Auswahlen. Für die eingefrorene Prüfung erwarten wir neun unbelegte Auswahlen und sechs unnötige Aliasabrufe. Die beiden neuen Kontrollen und alle elf übernommenen sollen in beiden Textarmen vollständig bleiben.

Zwei serielle CPU-Läufe mit einem Thread, Hash-Seeds 0 und 1 und einer Zeitgrenze von jeweils 30 Sekunden mit zwei Sekunden Nachfrist. Für jeden Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Je Arm erwarten wir 192 Vollfassungsabrufe mit zwölf Klärungen sowie 168 zweite Abrufe mit 156 Ziel- und zwölf Fehlabrufen. Korpusfehler, eine falsche annotierte Referenz, abweichende Abrufspuren oder Wiederholungsausgaben und eine geänderte Prüfsumme des Vorgängers stoppen die Auswertung. Abweichungen von den Vorhersagen werden als Befund berichtet. Der Versuch erfordert kein Training.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-row-guard.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_row_guard.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegkennungssperre.json
rg '^total|^profile|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_correction.py | sha256sum
```

### Ergebnis des Versuchs mit Kennungssperre

Vorabfestlegung, Korpus und Auswerter liegen in Commit `1188ba8041843d15f152a3ebced60a23340fe66d`. Alle quantitativen Vorhersagen traten ein. Die Sperre verfehlte das Erfolgskriterium, weil sie bei bloßer Erwähnung der fremden Zeile gültige Klärungen unterdrückte. Vollständigkeit erfordert den richtigen Status, die passende Zitatrolle, Endentscheidung und Aliasabrufspur.

| Prüfung | Vollständige Zustände / 204 | Belegte Auswahl / 81 | Richtige Enthaltung / 123 | Unbelegte Auswahl | Falsche Statusklärung | Fehlender / unnötiger Aliasabruf |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene differenzierende Prüfung | 180 | 72 | 114 | 9 | 12 | 6 / 6 |
| Zusätzliche Kennungssperre | 180 | 63 | 123 | 0 | 0 | 12 / 0 |
| Annotiertes Geltungsfeld | 204 | 81 | 123 | 0 | 0 | 0 / 0 |

Die zwölf Fehlklärungen entstanden bei Berichtigungen auf die fremde Zeile nach einem Abruf am richtigen Anker. Die Sperre verhinderte sie sowie die damit verbundenen neun unbelegten Auswahlen und sechs unnötigen Aliasabrufe. Bei einer bloßen Erwähnung derselben fremden Kennung blockierte sie zwölf gültige Klärungen, darunter neun belegte Auswahlen und sechs nötige Aliasabrufe. Bei Berichtigungen auf die gesuchte Zeile ließen beide Textarme zwölf gültige Klärungen aus. Bei bloßer Erwähnung der gesuchten Zeile enthielten sich beide zwölfmal korrekt. Die Sperre meldete in allen vier Profilen eine fehlende Bindung. Gleiche Endentscheidungen in Enthaltungsfällen können also mit verschiedenen Befunden zum Zeilenbezug einhergehen.

Alle 13 Kontrollprofile blieben in beiden Textarmen vollständig. Darunter waren die zitierte Berichtigung, die wiederholte bloße Erwähnung derselben Kennung und die ausdrücklich getrennten Freigaben. Je Arm klärten zwölf von 192 Vollfassungen den Status. Von 168 zweiten Abrufen führten 156 zum annotierten Anker und zwölf zum falschen Anker. Referenz-, Abrufspur- und Reihenfolgeprüfungen bestanden.

Die zwei Läufe mit je einem Thread dauerten 1,74 und 1,77 Sekunden bei 234.568 und 234.368 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `213f3f71f8ca579fa169a353af96aad949285ce0671be87a52ce3e850042f7ad`. Der [Korpus](2027-01-01-rw-10-aussagestatus-belegkennungssperre.json) hat SHA-256 `6ffb4b53cebd29d2ed9a576e9751f62480f4e653d9f1f5eb3b396cf765db377e`. Der Vorgänger reproduzierte `a8384fd5e257a87ac609522106f9f78bbe2196254c72866e564023b896b51dca`. Der Auswerter gibt die ermittelten Felder und die vollständige Spur je Zustand aus. [Auswerter](../rw10_sorter_attribution_link_evidence_row_guard.py) · [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-versuch-mit-kennungssperre)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Befund umfasst drei konstruierte Archivfamilien mit jeweils einem konkurrierenden Nachsatz. Er belegt den Zielkonflikt für eine Sperre allein anhand einer fremden Kennung. Offene Punkte sind mehrere unzugeordnete Sätze und die Häufigkeit des Zielkonflikts in freien Archivtexten. Als kleiner nächster Schritt lassen sich neue Kontraste bilden, in denen derselbe Berichtigungshinweis einmal die Freigabe und einmal nur einen Registerverweis betrifft. Bei nach Satzrahmen getrennten Beispielen soll eine Wortregel gegen die annotierte Zuordnung des jeweiligen Geltungsobjekts geprüft werden. Der Vergleich kann zeigen, welchen Beitrag die Bestimmung des Geltungsobjekts leistet, bevor ein weiterer Lernarm begründet wird.

## Geltungsobjekt bei gleichem Berichtigungshinweis

### Festlegung vor dem Objektvergleich

Wir prüfen, ob eine satzlokale Wortregel erkennt, ob eine Berichtigung die gesuchte Freigabe oder einen Registerverweis ändert. Wir erwarten, dass die Regel auf einen neuen Satzrahmen überträgt, solange das Wort `Freigabe` im ersten Teilsatz nur die dort berichtigte Sache bezeichnet. Wird die Freigabe dort auch beiläufig genannt, erwarten wir Fehlklärungen und verlorene gültige Klärungen. Die Bereitstellung des annotierten Änderungsobjekts soll beide Fehler im selben Abrufpfad beheben.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-beleggeltungsobjekt.json) kreuzt drei Satzrahmen mit drei vorhandenen Archivfamilien und zwei Richtungen der Zeilenänderung. Je Paar bleiben der Statussatz, der erste Geltungssatz, `Berichtigung:`, die Folge der Zeilenkennungen und die Häufigkeit jedes Worts gleich. Beide Teilsätze bezeichnen jeweils, welche Zeile sich ändert oder bestehen bleibt. Getauscht werden die Objektbezeichnungen an diesen Stellen. Die Regel wird anhand des Entwicklungsrahmens festgelegt. Die zwei separat ausgewerteten Testrahmen stellen die neue Kennung vor das zugehörige Objekt bzw. nennen beide Objekte bereits in einer gemeinsamen Einleitung vor der eigentlichen Änderung. Zwölf Kontrollprofile decken bekannte Berichtigungen, eigenständige Freigaben, doppelte und direkte Geltung, ein vertauschtes Zitat, einen Fehlabruf, drei Fälle ohne Zweitabruf und eine neue zitierte Berichtigung ab.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_object.py) vergleicht die eingefrorene Geltungsprüfung, dieselbe Prüfung mit Wortregel und dieselbe Prüfung mit übergebenem Änderungsobjekt. Beide Zusätze betrachten nur markierte Berichtigungssätze mit je einer verschiedenen Zeilenkennung vor und nach dem ersten Komma. Die Wortregel erkennt eine Freigabeberichtigung an `Freigabe` vor dem Komma. Der strukturierte Arm erhält dafür die Objektannotation und ermittelt weiterhin beide Kennungen aus dem Satz. Die bestehende Prüfung behandelt zitierte Sätze und ältere Formate. Sollzeile und Sollstatus sind separat im Korpus festgehalten. Der Auswerter prüft zusätzlich die tatsächliche Bindung, weil zwei unterschiedliche Zeilenentscheidungen dieselbe Enthaltung auslösen können. Abrufpfad, Revision, Zitatprüfung und Aliaslogik bleiben fest.

Die Wortregel besteht den Transfervergleich bei vollständiger Testlösung, erhaltenen Kontrollen und null falschen Klärungen, unbelegten Auswahlen oder unnötigen Aliasabrufen. Der Nutzen der Objektannotation ist belegt, wenn sie alle Kontraste löst und gegenüber der Wortregel im Testrahmen mit gemeinsamem Vorkontext sowohl mindestens eine Fehlklärung verhindert als auch mindestens eine gültige Klärung wiederherstellt. Wir erwarten, dass die Wortregel am Transferkriterium scheitert und die Annotation ihr Kriterium erfüllt. Die beiden entgegengesetzten Fehler sollen je zwölf Zustände betreffen. Erwartet sind 216, 264 und 288 vollständige Zustände, darunter 48, 72 und 96 von 96 auf den beiden Testrahmen. Für die drei Arme erwarten wir 81, 99 und 108 belegte Auswahlen sowie 27, neun und null unbelegte Auswahlen. Die 18 Sprachpaare und die daraus erzeugten Zustände werden getrennt gezählt. Zwei Zitatrollen und zwei gegensätzliche aktive Aliasziele je Antwort erhöhen die Zahl der geprüften Entscheidungspfade.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, Hash-Seeds 0 und 1 und einer Zeitgrenze von jeweils 30 Sekunden mit zwei Sekunden Nachfrist. Erwartet sind je weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Je Arm erwarten wir 276 Vollfassungsabrufe mit zwölf Klärungen sowie 252 zweite Abrufe mit 240 Ziel- und zwölf Fehlabrufen. Bei Korpusfehlern, unvollständiger annotierter Referenz, abweichenden Abrufspuren oder Wiederholungsausgaben oder einer geänderten Prüfsumme des Vorgängers wird die Auswertung abgebrochen. Abweichungen von den Vorhersagen werden als Befund festgehalten. Der Versuch erfordert kein Training.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-object.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_object.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-beleggeltungsobjekt.json
rg '^total|^split|^pairs|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_row_guard.py | sha256sum
```

### Ergebnis des Objektvergleichs

Vorabfestlegung, Korpus und Auswerter liegen in Commit `7512529618d940c1330b107f625b5ca74eef55bc`. Die quantitativen Vorhersagen trafen ein. Die Wortregel verfehlte das Transferkriterium. Die Referenz mit Objektannotation erfüllte ihr Kriterium. Ein vollständiger Zustand umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur.

| Prüfung | Vollständige Zustände / 288 | Testzustände / 96 | Paare mit zwei richtigen Zeilen / 12 im Test | Belegte Auswahl / 108 | Richtige Enthaltung / 180 | Unbelegte Auswahl | Falsche Klärung | Fehlender / unnötiger Aliasabruf |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Geltungsprüfung | 216 | 48 | 0 | 81 | 153 | 27 | 36 | 18 / 18 |
| Wortregel vor dem Komma | 264 | 72 | 6 | 99 | 171 | 9 | 12 | 6 / 6 |
| Annotiertes Berichtigungsobjekt | 288 | 96 | 12 | 108 | 180 | 0 | 0 | 0 / 0 |

Die Wortregel löste alle 48 Entwicklungszustände und alle 48 Zustände des Testrahmens mit vorangestellter Zeile. Im anderen Testrahmen stand `Freigabe` auf beiden Seiten des Paars in der Einleitung. Die Regel übernahm dadurch bei beiden Seiten die neue Zeile. Bei der Registerberichtigung zur gesuchten Zeile folgten zwölf falsche Klärungen mit neun unbelegten Auswahlen und sechs unnötigen Aliasabrufen. Bei der Registerberichtigung zur fremden Zeile entfielen zwölf gültige Klärungen mit neun belegten Auswahlen und sechs nötigen Aliasabrufen. Alle 144 Kontrollzustände blieben in jedem Arm vollständig.

In jedem Arm klärten zwölf von 276 Vollfassungen den Status. Von 252 zweiten Abrufen führten 240 zum Sollanker und zwölf zum falschen Anker. Die falsch geklärten Testfälle der Wortregel folgten auf Abrufe am Sollanker. Die Reihenfolge- und Abrufspurprüfungen bestanden. Das annotierte Objekt genügte in diesen Fällen, um mit denselben Texten und Kennungen die richtige Freigabe zu prüfen.

Die Läufe mit je einem Thread dauerten 1,65 und 1,67 Sekunden bei 234.952 und 235.116 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `140f1a14a2075721b33fa7b6867fbc1dfa746f2407d7c142035c9fbeab7e784f`. Der [Korpus](2027-01-01-rw-10-aussagestatus-beleggeltungsobjekt.json) hat SHA-256 `8e09f18ef49abf7d8b19d68a5e2c75eddf7cd5f37e24b30fb2260d1b3b7d3ab3`. Der Vorgänger reproduzierte `213f3f71f8ca579fa169a353af96aad949285ce0671be87a52ce3e850042f7ad`. [Auswerter](../rw10_sorter_attribution_link_evidence_object.py) · [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-objektvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle der beiden Testsuiten](#reproduktion-und-grenzen)

Die drei Archivfamilien instanziieren dieselben drei Satzrahmen mit anderen Kennungen. Die zwölf Testpaare entsprechen vier Kombinationen aus Satzrahmen und Änderungsrichtung. Der Versuch isoliert den Beitrag eines vorgegebenen Berichtigungsobjekts. Wie zuverlässig ein Modell oder eine Regel dieses Objekt aus freiem Text gewinnt, bleibt offen. Ein nächster Versuch kann die Entfernung einer beiläufig genannten Freigabe von der geänderten Zeile gegen ihre grammatische Rolle kreuzen. Ein Vergleich mit einer festen Regel für die nächstgelegene Objektbezeichnung und der Objektannotation prüft, ob die Bindung an die eigentliche Änderung über getrennte Satzrahmen hinweg trägt.

## Abstand und Änderungsrolle bei Berichtigungen

### Festlegung vor dem Abstandsvergleich

Wir prüfen, ob der Abstand zur neuen Zeilenkennung die Zuordnung einer Berichtigung verbessert, wenn Freigabe und Registerangabe im selben Teilsatz stehen. Wir erwarten, dass die Abstandsregel richtig bindet, solange das grammatisch geänderte Objekt näher liegt. Steht die beiläufige Erwähnung näher, soll dieselbe Regel die Bindung in beiden Korrekturrichtungen umkehren. Die Objektannotation soll diesen Abstandseffekt aufheben.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-belegobjektabstand.json) enthält einen Entwicklungsrahmen im Passiv mit neuer Kennung am Ende und zwei getrennte Testrahmen im Aktiv bzw. im Passiv mit neuer Kennung am Anfang. In jedem Rahmen bleibt die grammatische Funktion der beiden Positionen fest. Der Wechsel der Änderungsrolle vertauscht die Objektwörter. Für den Wechsel der Nähe verschiebt sich der Zusatz mit der beiläufigen Erwähnung relativ zur neuen Kennung. Jede Vierergruppe teilt Wortbestand, Berichtigungshinweis, Kennungsfolge und bisherigen Geltungssatz. Beide Änderungsrichtungen und drei Archivfamilien ergeben 36 Sprachpaare, davon 24 im Test. Darin stecken acht Testkombinationen aus Satzrahmen, Nähe und Richtung. Die Annotation trägt das geänderte Objekt sowie die daraus erwartete Zeile und den erwarteten Status. Elf Kontrollen stammen aus dem Objektvergleich. Eine weitere Kontrolle zitiert einen der neuen Änderungssätze.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_distance.py) vergleicht die unveränderte Wortregel, eine am Entwicklungsrahmen festgelegte Abstandsregel und das annotierte Änderungsobjekt. Die Abstandsregel zählt die Worttokens zwischen jeder Objektbezeichnung und der neuen Zeilenangabe im ersten Teilsatz. Sie übernimmt die Änderung bei eindeutig nächstgelegener Freigabe. Bei Gleichstand oder fehlender Alternative greift sie auf die Wortregel zurück. Im Kontrastkorpus kommen solche Rückfälle nicht vor. Alle drei Arme verwenden dieselbe Kennungserkennung, Zitatprüfung und Abrufsteuerung. Der Auswerter prüft die Lage der Objektwörter, Wortbestände und Kennungsfolgen und misst die ermittelte Zeile unabhängig vom Endergebnis.

Die Abstandsregel besteht den Transfervergleich bei vollständiger Testlösung, erhaltenen Kontrollen und null falschen Klärungen, unbelegten Auswahlen oder unnötigen Aliasabrufen. Der erwartete Abstandseffekt liegt vor, wenn die Abstandsregel beide Seiten aller Testpaare bei näherem Änderungsobjekt korrekt bindet und beide Seiten aller Testpaare bei näherer beiläufiger Erwähnung falsch bindet. Die Annotation muss sämtliche Zustände lösen. Je Testlage erwarten wir für die Wortregel 48 von 96 vollständige Zustände. Für die Abstandsregel erwarten wir 96 bzw. null. Wenn die beiläufige Erwähnung näher steht, erwarten wir je 48 falsche und 48 ausgebliebene gültige Klärungen in den Testzuständen der Abstandsregel. Insgesamt erwarten wir für Wortregel, Abstandsregel und Annotation 288, 288 und 432 vollständige Zustände sowie 108, 108 und 162 belegte Auswahlen. Für die beiden Textarme erwarten wir je 72 falsche Klärungen, 54 unbelegte Auswahlen und je 36 fehlende und unnötige Aliasabrufe. Die vier Varianten für Zitatrolle und Aliasziel pro Sprachbeispiel zählen als Entscheidungspfade.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, Hash-Seeds 0 und 1 und einer Zeitgrenze von jeweils 30 Sekunden mit zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Pro Arm erwarten wir 420 Vollfassungsabrufe mit zwölf Klärungen sowie 396 zweite Abrufe mit 384 Ziel- und zwölf Fehlabrufen. Abbruch bei Korpusfehlern, unvollständiger annotierter Referenz, abweichenden Abrufspuren oder Wiederholungsausgaben oder veränderter Prüfsumme des Vorgängers. Abweichungen von den Vorhersagen werden berichtet. Der Versuch erfordert kein Training.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-distance.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_distance.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjektabstand.json
rg '^total|^split|^pairs|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_object.py | sha256sum
```

### Ergebnis des Abstandsvergleichs

Vorabfestlegung, Korpus und Auswerter liegen in Commit `332d338f7c15b4756960274b16eac75b7745fd0b`. Der erwartete Abstandseffekt trat ein. Die Abstandsregel verfehlte das Transferkriterium. Alle quantitativen Vorhersagen trafen ein. Ein vollständiger Zustand umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur.

| Prüfung | Vollständig / 432 | Test mit näherer Änderung / 96 | Test mit näherer Erwähnung / 96 | Belegte Auswahl / 162 | Richtige Enthaltung / 270 | Falsche Klärung | Unbelegte Auswahl | Fehlender / unnötiger Aliasabruf |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Wortregel | 288 | 48 | 48 | 108 | 216 | 72 | 54 | 36 / 36 |
| Nächstgelegenes Objekt | 288 | 96 | 0 | 108 | 216 | 72 | 54 | 36 / 36 |
| Annotiertes Berichtigungsobjekt | 432 | 96 | 96 | 162 | 270 | 0 | 0 | 0 / 0 |

Die Wortregel übernahm in beiden Testlagen bei jeder Paarseite die neue Kennung und traf dadurch je zwölf von 24 Sollzeilen, jeweils eine Seite pro Paar. Bei näherem Änderungsobjekt traf die Abstandsregel alle 24 Sollzeilen und löste beide Seiten aller zwölf Paare. Bei näherer Erwähnung verfehlte sie alle 24 Sollzeilen. Daraus folgten 48 falsche Statusklärungen und 48 ausgebliebene gültige Klärungen. Unter den Fehlern waren 36 unbelegte Auswahlen, 36 ausgelassene belegte Auswahlen sowie je 24 fehlende und unnötige Aliasabrufe. Der Entwicklungsrahmen zeigte dieselbe Abhängigkeit von der Nähe. Alle 144 Kontrollzustände blieben in jedem Arm vollständig.

Je Arm klärten zwölf von 420 Vollfassungen den Status. Von 396 zweiten Abrufen führten 384 zum Sollanker und zwölf zum falschen Anker. Die falsch geklärten Testzustände folgten auf Abrufe am Sollanker. Referenz-, Abrufspur- und Reihenfolgeprüfungen bestanden.

Die Läufe mit je einem Thread dauerten 1,74 und 1,84 Sekunden bei 234.744 und 234.948 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `92dbe100dd961e99f93ee271669df24796880895ff83c9523a898990f6a37285`. Der [Korpus](2027-01-01-rw-10-aussagestatus-belegobjektabstand.json) hat SHA-256 `1024503d6a450aa45e3b663732dfca06e4be2717f991c35c1abcf95e7a46cd8b`. Der Vorgänger reproduzierte `140f1a14a2075721b33fa7b6867fbc1dfa746f2407d7c142035c9fbeab7e784f`. [Auswerter](../rw10_sorter_attribution_link_evidence_distance.py) · [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-abstandsvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle der beiden Testsuiten](#reproduktion-und-grenzen)

Die zwei Testrahmen zeigen, wie stark die Position der Erwähnung das Ergebnis bei unveränderter grammatischer Rolle beeinflusst. Das beiläufige Objekt steht in allen neuen Kontrasten nach `mit der`. Die drei Archivfamilien ändern die Kennungen und die späteren Entscheidungspfade. Offen bleibt, wie gut sich die Rolle bei neuen Konstruktionen aus dem Satz ableiten lässt. Als Nächstes eine einfache Regel für die grammatische Zuordnung am Entwicklungsrahmen festlegen und an getrennten Rahmen prüfen, in denen auch das geänderte Objekt in einer Präpositionalgruppe steht. Distanzregel und annotiertes Objekt bleiben als Vergleich erhalten.

## Zuordnung bei zwei Präpositionalgruppen

### Festlegung vor dem Rollenvergleich

Eine aus dem Entwicklungsrahmen abgeleitete Regel soll eine Nachbarangabe anhand von `mit der` als beiläufig erkennen. Wir erwarten, dass damit auch ein geändertes Objekt in einer Präpositionalgruppe erkannt wird, solange der bekannte Hinweis auf die beiläufige Erwähnung stehen bleibt. Bei unbekanntem Hinweis erwarten wir eine fehlende Bindung mit konservativer Enthaltung.

Der [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-belegobjektrolle.json) ergänzt zum bekannten Entwicklungsrahmen zwei neue Satzrahmen. Das geänderte Objekt steht nach `bei der` oder `für die`. In beiden Rahmen kreuzen wir unabhängig den Abstand zur neuen Zeile mit der Formulierung der beiläufigen Erwähnung, `im Abgleich mit der` bzw. `nach einem Hinweis zur`. Je Nähepaar bleibt der Wortbestand gleich. Je Rollenpaar werden nur Freigabe und Registerangabe vertauscht. Je Austausch des Hinweises bleiben Verb, Objektpositionen und Kennungsfolge gleich. Beide Korrekturrichtungen, drei Archivfamilien und zwei Nähepositionen ergeben zwölf Entwicklungspaare und 48 Testpaare. Die zwölf Kontrollprofile stammen aus dem Abstandsvergleich, wobei die Zitatkontrolle einen neuen Testrahmen zitiert. Die drei Familien variieren die Kennungen und die späteren Entscheidungspfade. Im Test gibt es 16 Kombinationen aus Rahmen, Nähe, Hinweis und Richtung.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role.py) vergleicht die eingefrorene Abstandsregel, die Rollenregel und das annotierte Änderungsobjekt. Die Rollenregel entfernt im ersten Teilsatz aus mehreren Objektkandidaten die von `mit der` eingeleiteten Erwähnungen. Bleibt genau eine übrig, entscheidet deren Objektart über die Berichtigung. Andernfalls lässt sie die Bindung offen. Bei weniger als zwei Vorkommen gilt die bisherige Wortprüfung, wie beim Rückfall der Abstandsregel. Die Regel erhält weder Satzrahmen noch Nähe oder Sollwerte. Kennungserkennung, Abruf, Zitatprüfung und Aliaslogik sind gemeinsam. Sollzeile und Sollstatus stammen aus den vorgegebenen Berichtigungsszenarien in den [Richtungsannotationen](2027-01-01-rw-10-aussagestatus-beleggeltungsobjekt.json).

Das primäre Kriterium verlangt im Test mit bekanntem Hinweis in jeder Näheposition alle 96 Zustände und beide Sollzeilen aller zwölf Paare, vollständige Kontrollen sowie insgesamt null falsche Klärungen, unbelegte Auswahlen oder unnötige Aliasabrufe durch die Rollenregel. Transfer auf unbekannte Hinweise verlangt dieselben vollständigen Lösungen auch in den beiden Testlagen mit neuer Erwähnungsform. Erwartet sind für die Rollenregel 96 von 96 je Testlage mit bekanntem Hinweis und 48 von 96 je Testlage mit neuem Hinweis. In beiden neuen Lagen erwarten wir bei allen Zuständen eine fehlende Zeilenbindung. Die Hälfte der Zustände soll am Ende aufgrund korrekter Enthaltung vollständig sein. Bei der Abstandsregel erwarten wir je 96 von 96 mit näherem Änderungsobjekt und null von 96 mit näherer Erwähnung. Insgesamt erwarten wir für Abstandsregel, Rollenregel und Annotation 384, 528 und 624 vollständige Zustände, 144, 162 und 234 belegte Auswahlen sowie 120, null und null falsche Klärungen. Die vier Zustände für Zitatrolle und Aliasziel pro Sprachbeispiel zählen als Entscheidungspfade.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, Hash-Seeds 0 und 1 und einer Zeitgrenze von jeweils 30 Sekunden mit zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Pro Arm erwarten wir 612 Vollfassungsabrufe mit zwölf Klärungen sowie 588 zweite Abrufe mit 576 Ziel- und zwölf Fehlabrufen. Korpusfehler, unvollständige Referenz, abweichende Abrufspuren oder Wiederholungsausgaben oder veränderte Prüfsummen der beiden Vorgänger stoppen die Auswertung. Abweichungen von den Vorhersagen werden als Befund berichtet. Der Versuch erfordert kein Training.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-role.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjektrolle.json
rg '^total|^split|^pairs|^criterion|^predictions' "$outputs/0.txt"
for arm in distance object; do
  PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu "rw10_sorter_attribution_link_evidence_${arm}.py" | sha256sum
done
```

### Ergebnis des Rollenvergleichs

Vorabfestlegung, Korpus und Auswerter liegen in Commit `dc2c3363356cf12cf2887169bf977b5b196ff340`. Das primäre Transferkriterium für den bekannten Hinweis war erfüllt. Der Transfer auf den unbekannten Hinweis scheiterte wie erwartet. Alle quantitativen Vorhersagen trafen ein. Ein vollständiger Zustand umfasst Status, Zitatrolle, Endentscheidung und passende Aliasabrufspur.

| Prüfung | Vollständig / 624 | Bekannt, Änderung näher / 96 | Bekannt, Erwähnung näher / 96 | Neu, Änderung näher / 96 | Neu, Erwähnung näher / 96 | Falsche Klärung | Ausgebliebene gültige Klärung |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nächstgelegenes Objekt | 384 | 96 | 0 | 96 | 0 | 120 | 120 |
| Ausschluss der bekannten Erwähnung | 528 | 96 | 96 | 48 | 48 | 0 | 96 |
| Annotiertes Berichtigungsobjekt | 624 | 96 | 96 | 96 | 96 | 0 | 0 |

Mit bekanntem Hinweis band die Rollenregel beide Seiten aller 24 Testpaare an die jeweilige Sollzeile. Bei unbekanntem Hinweis ließ sie alle 48 Testantworten ohne Zeilenbindung. Die Enthaltung war bei 96 Zuständen richtig. Bei den übrigen 96 blieben gültige Klärungen aus, darunter 72 belegte Auswahlen und 48 nötige Aliasabrufe. Die Abstandsregel führte insgesamt zu 90 unbelegten Auswahlen sowie je 60 fehlenden und unnötigen Aliasabrufen. Sie fand 144 belegte Auswahlen, die Rollenregel 162 und die Annotation 234. Alle 144 Kontrollzustände blieben in jedem Arm vollständig. Pro Arm führten 576 von 588 Zweitabrufen zum Sollanker. Alle Fehlklärungen der Abstandsregel folgten auf Abrufe am Sollanker. Die Prüfungen der Abrufspuren und der Reihenfolgeinvarianz bestanden.

Bei je einem Thread dauerten die zwei Läufe 1,88 und 2,08 Sekunden bei 234.912 und 234.964 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `30051cfb6e6a81615c963ad622192c5f03c7acaf8b598ff80ab079c2148168e0`. Der [Korpus](2027-01-01-rw-10-aussagestatus-belegobjektrolle.json) hat SHA-256 `84ba5fc3f6b82af3e6f6b92df6b47feeb20df1b6501b8e5886300cd6ab62d1ad`. Der Abstandsvergleich reproduzierte `92dbe100dd961e99f93ee271669df24796880895ff83c9523a898990f6a37285`, der Objektvergleich `140f1a14a2075721b33fa7b6867fbc1dfa746f2407d7c142035c9fbeab7e784f`. [Auswerter](../rw10_sorter_attribution_link_evidence_role.py) · [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-rollenvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle der beiden Testsuiten](#reproduktion-und-grenzen)

Die Rollenregel zeigt Transfer auf zwei neue Satzrahmen bei bekannter Form der Erwähnung. Alle Treffer in diesen Rahmen lassen sich anhand einer einzelnen Wortfolge erklären. Ob ein kleines Lernmodell die Rolle auch dann erkennt, wenn dieselbe Wortfolge im geänderten Objekt vorkommt, bleibt offen. Der nächste Schritt ist ein Kontrastkorpus, der `mit der` sowohl beim geänderten Objekt als auch bei einer beiläufigen Erwähnung verwendet und ganze Satzrahmen für den Test zurückhält. Die Annotation bleibt Referenz. Ein kleiner Lernpilot ist sinnvoll, sobald dieser Korpus mit Sollzeilen und unveränderter Abrufspur geprüft ist.

## Gleiche Wortfolge bei Änderung und Erwähnung

### Festlegung vor dem Rollentauschvergleich

Wir prüfen, ob der Korpus die Rolle unabhängig von `mit der` und vom Abstand zur neuen Zeile herausfordert. Die eingefrorene Rollenregel soll beim Hinweis am geänderten Objekt die Zuordnung in beiden Korrekturrichtungen umkehren. Die eingefrorene Abstandsregel soll die Zuordnung umkehren, wenn die Erwähnung näher steht. Mit dem annotierten Änderungsobjekt sollen beide Einflüsse verschwinden. Vor dem Modellversuch prüfen wir so, ob ein Gewinn gegenüber den Regeln überhaupt messbar wäre.

Der [Korpus](2027-01-01-rw-10-aussagestatus-belegobjekt-rollentausch.json) kreuzt in vier neuen Satzrahmen die Position von `mit der` mit der Näheposition. Je Rollenpaar werden Freigabe und Registerangabe vertauscht. Je Nähepaar werden die beiden Objektphrasen umgestellt. In beiden Fällen bleiben Wortbestand und Kennungsfolge gleich. Beim Wechsel der Hinweisrolle dürfen sich Prädikat und Phrasenform zur grammatischen Einbettung ändern. Die Richtungsannotation gibt Sollzeile und Sollstatus unabhängig von den drei Prüfarmen vor. Wir halten die Satzrahmen `leitung` und `zuordnung` mitsamt der Furniersammlung zurück. Die Rahmen `archiv` und `eintrag` verwenden Faltblattarchiv und Siebdepot. Bei einem späteren Pilot bleiben die zwölf Kontrollprofile einschließlich des zitierten Testrahmens außerhalb der Lerndaten.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_swap.py) erwartet 32 Entwicklungspaare und 16 Testpaare. Vier Entscheidungspfade pro Text entstehen aus zwei Zitatrollen und zwei aktiven Aliaszielen. Das ergibt 256 Entwicklungs-, 128 Test- und 144 Kontrollzustände. Als Kriterium für einen brauchbaren Korpus müssen alle Paare die Rollen-, Abstands- und Wortbestandsprüfungen bestehen. Die Annotation muss beide Sollzeilen aller Paare und alle 528 Zustände vollständig lösen. Beide Regeln müssen alle Kontrollzustände erhalten. Vollfassungs- und Belegabrufe müssen je Zustand zwischen den Armen übereinstimmen, einschließlich Prüfung bei umgekehrter Antwortreihenfolge. Pro Arm erwarten wir 516 Vollfassungsabrufe mit zwölf Klärungen und 492 Belegabrufe, davon 480 am Sollanker.

Wir erwarten je Regel 336 vollständige Zustände, davon 64 im Test und 144 in den Kontrollen. Je Regel erwarten wir 96 falsche und 96 ausgebliebene gültige Klärungen. Im Test sollen in jeder der vier Kombinationen entweder alle vier Paarbindungen und 32 Zustände stimmen oder alle verfehlt werden. Die Rollenregel soll beide Lagen mit Hinweis an der Erwähnung lösen, die Abstandsregel beide Lagen mit näherer Änderung. Der nicht gekreuzte Vergleich der Gesamtzahlen kann diese Unterschiede nicht zeigen.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, Hash-Seeds 0 und 1, je 30 Sekunden Zeitgrenze mit zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Unvollständige Referenz oder Kontrollen, fehlerhafte Korpusmerkmale, abweichende Abrufspuren oder Wiederholungsausgaben oder eine veränderte Prüfsumme des Rollenvergleichs stoppen die Auswertung. Abweichungen von den Regelvorhersagen werden als Befund berichtet. Der Versuch erfordert kein Training.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-role-swap.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_swap.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-rollentausch.json
rg '^total|^split / .* / test|^pairs / .* / test|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role.py | sha256sum
```

### Ergebnis des Rollentauschvergleichs

Vorabfestlegung, Daten und Auswerter liegen in Commit `104690c9346eef53bad38143a360c860e2dbc7a5`. Der Korpus erfüllte alle Kriterien. Beide Regeln folgten den Vorhersagen in jeder der acht Lagen. Die vier Testspalten zeigen jeweils vollständige Zustände von 32.

| Prüfung | Vollständig / 528 | Hinweis an Änderung, Änderung näher | Hinweis an Änderung, Erwähnung näher | Hinweis an Erwähnung, Änderung näher | Hinweis an Erwähnung, Erwähnung näher | Falsche Klärung | Ausgebliebene gültige Klärung |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nächstgelegenes Objekt | 336 | 32 | 0 | 32 | 0 | 96 | 96 |
| Ausschluss von `mit der` | 336 | 0 | 0 | 32 | 32 | 96 | 96 |
| Annotiertes Berichtigungsobjekt | 528 | 32 | 32 | 32 | 32 | 0 | 0 |

Die Annotation band beide Sollzeilen aller 48 Paare, darunter alle 16 Testpaare. Jede Regel löste acht Testpaare vollständig. Nur vier Testpaare lösten beide Regeln. Weitere vier scheiterten bei beiden, weil `mit der` am geänderten Objekt stand und die Erwähnung näher lag. Über alle Zustände erzeugte jede Regel 72 unbelegte Auswahlen und je 48 nötige, aber fehlende sowie 48 unnötige Aliasabrufe. Die Regeln fanden je 126 belegte Auswahlen, die Annotation 198. Alle 144 Kontrollzustände blieben vollständig. Je Arm führten 480 der 492 Belegabrufe zum Sollanker. Alle 96 Fehlklärungen der jeweiligen Regel folgten auf Abrufe am Sollanker.

Die zwei Läufe mit je einem Thread dauerten 1,82 und 1,79 Sekunden bei 234.712 und 234.892 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `4db65da4346851ccc98f2138775eef52a94df6318446a5dde6b508674a570a20`. Der [Korpus](2027-01-01-rw-10-aussagestatus-belegobjekt-rollentausch.json) hat SHA-256 `ee8fc79af0161f8bfa6b010124538f41ed031f223b83b4ba333e9ea4896e6d16`. Der Vorgänger reproduzierte `30051cfb6e6a81615c963ad622192c5f03c7acaf8b598ff80ab079c2148168e0`. Der Auswerter protokolliert Belegtext, Zeilenbindung und Entscheidungsspur je Zustand. [Auswerter](../rw10_sorter_attribution_link_evidence_role_swap.py) · [Vorabfestlegung und Reproduktion](#festlegung-vor-dem-rollentauschvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle der beiden Testsuiten](#reproduktion-und-grenzen)

Der Transfer variiert Satzrahmen und Archiv gemeinsam. Zwei Testrahmen in einem Archiv erlauben keine Aussage über freie Archivsprache. Prädikate und Phrasenformen liefern zudem weitere Hinweise, die ein Lernmodell ausnutzen könnte. Der nächste Pilot sollte bei vorgegebenen Objektkandidaten geordneten Kontext mit einer Wortmengenreferenz und beiden eingefrorenen Regeln vergleichen. Eine korrekte Zeilenbindung auf beiden Seiten jedes Paars bleibt dabei ein separates Maß neben dem Endergebnis.

## Lernpilot zur Änderungsrolle

### Festlegung vor dem Lernlauf

Wir prüfen, ob ein kleiner Kandidatenklassifikator die Änderungsrolle bei zwei neuen Satzrahmen im zurückgehaltenen Archiv besser erkennt als die Abstandsregel und die Regel für `mit der`. Die Hypothese lautet, dass Wortpositionen direkt vor dem Objekt den Transfer verbessern. Die globale Wortmenge liefert eine Kontrolle für fehlende Objektzuordnung. Eine Wortmenge aus demselben lokalen Fenster prüft, welchen Beitrag die Wortposition innerhalb des Fensters leistet.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_pilot.py) verwendet den unveränderten [Rollentauschkorpus](2027-01-01-rw-10-aussagestatus-belegobjekt-rollentausch.json). Nur die Rahmen `archiv` und `eintrag` aus Faltblattarchiv und Siebdepot liefern Trainingsdaten. Nach Maskierung der Zeilenkennungen gehen 16 eindeutige erste Berichtigungsteilsätze mit je einem geänderten und einem beiläufig genannten Objekt ein. Beide Korrekturrichtungen und Archive wiederholen diese Sprachbeispiele. Der Test umfasst `leitung` und `zuordnung` aus der Furniersammlung mit 16 Paaren, 128 Zuständen und vier Lagen aus Hinweisrolle und Nähe. Die 144 Kontrollzustände einschließlich der zitierten Berichtigung bleiben außerhalb des Trainings. Satzrahmen, Prädikate und Testarchiv wurden bereits für die Konstruktion und Prüfung des Korpus eingesehen. Die Pilotkonfiguration wird vor dem ersten Lernlauf eingefroren.

Alle drei Lernarme verwenden denselben multinomialen Naive-Bayes-Schätzer mit gleichen Klassenprioren und additiver Glättung von eins. Die globale Variante nimmt die Wortmenge des ersten Berichtigungsteilsatzes. Die lokale Variante nimmt die Wörter der vier Tokens links vom jeweiligen Kandidaten als Menge. Die geordnete Variante markiert jedes dieser Tokens mit seiner Position relativ zum Kandidaten. Objektbezeichnungen und Zeilenkennungen werden durch je eine gemeinsame Marke ersetzt. Unbekannte Merkmale tragen den Faktor eins bei. Pro Kandidat wird das Likelihood-Verhältnis für Änderung gegenüber Erwähnung aus den bekannten Merkmalen gebildet. Bei Gleichstand bleibt die Bindung offen. Außerhalb des Kontrasts mit zwei eindeutigen Objektkandidaten verwenden die Lernarme bei weniger als zwei Treffern die Wortprüfung der eingefrorenen Regeln. Die Struktur der Berichtigung, die Prüfung des Zitats sowie Abruf, Aliasauflösung und Endentscheidung übernimmt der vorhandene Auswerter.

Der geordnete Arm soll mindestens zehn von 16 Testpaaren auf beiden Seiten korrekt binden, mehr als beide eingefrorenen Regeln und die lokale Wortmenge. Mindestens zwei der vier Paare mit `mit der` am geänderten Objekt und näherer Erwähnung müssen vollständig gelöst werden. Zudem muss der Arm im Test weniger Fehlklärungen und unnötige Aliasabrufe als jede der eingefrorenen Regeln erzeugen. Berichtet werden auch vollständige Zustände, unbelegte und ausgebliebene Auswahlen, benötigte fehlende Aliasabrufe sowie die Ergebnisse je Rahmen und Lage. Alle Arme müssen die 144 Kontrollen erhalten und je Zustand dieselbe Abrufspur liefern. Die Annotation muss alle 528 Zustände lösen. Der globale Arm muss wegen identischer Merkmale beider Kandidaten in allen Kontrastpaaren auf die Bindung verzichten.

Geplant sind zwei serielle CPU-Läufe mit je einem Thread und einer Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Unterschiedliche Ausgaben, fehlerhafte Korpus-, Referenz- oder Abrufprüfungen, eine veränderte Ausgabe des Vorgängers oder ein Zeitabbruch stoppen die Auswertung. Ein verfehltes Transferkriterium bleibt als Befund stehen. Die Testsuiten verwenden die [dokumentierten Befehle](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-role-pilot.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_pilot.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-rollentausch.json
rg '^fit|^held-out|^pairs / .* / test|^criterion|^predictions' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_swap.py | sha256sum
```

### Ergebnis des Piloten zur Änderungsrolle

Plan und Auswerter sind in `f8ac4e7d449bd89fa8c57b334cc85a2bcf4a4172` eingefroren. Beide lokalen Lernarme erreichten die annotierte Referenz. Das vorab festgelegte Kriterium für einen Zusatznutzen der Wortpositionen blieb unerfüllt, weil die lokale Wortmenge dieselben Entscheidungen lieferte. Beide lokalen Arme lösten in jedem der zwei Testrahmen alle 64 Zustände und in jeder der vier Lagen alle vier Paare. Das schließt die vier Paare ein, die beide eingefrorenen Regeln verfehlten.

| Arm | Richtige Paare / 16 | Vollständig / 128 | Belegte Auswahl / 48 | Unbelegte Auswahl | Fehlende belegte Auswahl | Fehlklärungen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nächstgelegenes Objekt | 8 | 64 | 24 | 24 | 24 | 32 | 16 / 16 |
| Ausschluss von `mit der` | 8 | 64 | 24 | 24 | 24 | 32 | 16 / 16 |
| Globale Wortmenge | 0 | 64 | 0 | 0 | 48 | 0 | 32 / 0 |
| Lokale Wortmenge | 16 | 128 | 48 | 0 | 0 | 0 | 0 / 0 |
| Geordneter lokaler Kontext | 16 | 128 | 48 | 0 | 0 | 0 | 0 / 0 |
| Annotiertes Berichtigungsobjekt | 16 | 128 | 48 | 0 | 0 | 0 | 0 / 0 |

Die globale Wortmenge ließ die Zeilenbindung in allen 384 Kontrastzuständen offen. In 64 Testzuständen war der offene Status dennoch der richtige Beobachtungsstatus, weil der Beleg für die andere Zeile galt. Der Paarzähler erfasst die ausgebliebene Bindung separat. Beide lokalen Arme lösten alle 528 Zustände. Alle Arme lösten alle 144 Kontrollzustände und benutzten pro Zustand dieselbe Abrufspur. Je Arm führten 480 der 492 Belegabrufe zum Sollanker, darunter alle 128 Testabrufe. Die Reihenfolgeprüfungen für den Abruf und die Aliasentscheidung bestanden.

Aus 32 Kandidatenbeispielen entstanden 25 Likelihood-Verhältnisse für die globale Wortmenge, 16 für die lokale Wortmenge und 25 für den geordneten Kontext. Die zwei seriellen Läufe unter Python 3.12.3 dauerten 2,22 und 2,03 Sekunden bei 235.224 und 235.100 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `475a4010a9c63ac090eb83521091662a234a3f5a879e88157129077115cb603a`. Die Prüfsumme des [Korpus](2027-01-01-rw-10-aussagestatus-belegobjekt-rollentausch.json) blieb `ee8fc79af0161f8bfa6b010124538f41ed031f223b83b4ba333e9ea4896e6d16`. Der Rollentauschvergleich reproduzierte `4db65da4346851ccc98f2138775eef52a94df6318446a5dde6b508674a570a20`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Auswerter](../rw10_sorter_attribution_link_evidence_role_pilot.py) · [Reproduktionsbefehl](#festlegung-vor-dem-lernlauf) · [Testbefehle](#reproduktion-und-grenzen)

Der Transfer bezieht sich auf zwei konstruierte Satzrahmen mit wiederkehrenden Phrasen, in einem zugleich zurückgehaltenen Archiv. Die Position der Objektkandidaten und die Logik für Abruf und Endentscheidung waren vorgegeben. Die 128 Testzustände wiederholen sprachliche Kontraste über unterschiedliche Kennungen, Zitatrollen und Aliasziele. Für den nächsten Versuch vorab neue Kontrastpaare mit ausgetauschten Kopf- und Präpositionswörtern in der beiläufigen Phrase festlegen. Dazu sprachlich gleich aufgebaute Kontrollen mit vertrauten Wörtern aufnehmen und die eingefrorenen lokalen Arme sowie die Objektannotation vergleichen. So lässt sich prüfen, wie stark der Gewinn vom bekannten Wortschatz im Kandidatenfenster abhängt.

## Neuer Wortschatz in der beiläufigen Phrase

### Festlegung vor dem Wortschatzvergleich

Wir prüfen, ob der Transfer der beiden lokalen Lernarme auf vertrauten Wörtern vor dem beiläufig erwähnten Objekt beruht. Die Hypothese sagt weniger vollständige Paarbindungen voraus, wenn Präposition und Kopfwort dieser Phrase gemeinsam durch Wörter außerhalb des Lernvokabulars ersetzt werden. Die Paarung mit vertrauten Wörtern prüft zuerst, ob der Transfer in den neuen Satzrahmen grundsätzlich gelingt.

Im [Kontrastkorpus](2027-01-01-rw-10-aussagestatus-belegobjekt-wortschatz.json) hat jeder Testrahmen eine vertraute und eine neue Fassung derselben Phrase. Je Rahmen bleiben Artikel, Satzgerüst, Objektpositionen und Zeilenkennungen beim Worttausch gleich. Die geänderte Angabe trägt immer `mit der`. Die beiden Rahmen haben die neue Zeile einmal vor und einmal nach den Kandidaten. Pro Wortschatzgruppe kreuzen wir beide Rahmen, zwei Nähepositionen und zwei Berichtigungsrichtungen. Das ergibt je Gruppe acht Minimalpaare und 64 Entscheidungszustände in der Furniersammlung. Die identischen zwölf Kontrollprofile einschließlich der bisherigen zitierten Berichtigung werden in beiden Gruppen separat geprüft. Die 144 Kontrollzustände pro Laufgruppe gehen nicht in die Modellanpassung ein.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_vocabulary.py) rekonstruiert die 16 Trainingssätze des Vorgängers ausschließlich aus den Entwicklungsarchiven. Er übernimmt Tokenisierung, Fenster, Gewichte, Auswertung und Abruflogik des Vorgängers. Der Vergleich umfasst die lokale Wortmenge, den geordneten Kontext, die Abstandsregel, die Regel für `mit der` und das handannotierte Änderungsobjekt. Der Auswerter prüft die exakt gepaarten Textersetzungen, die Lage des Objekts zur Kennung, die Vokabularzugehörigkeit der Ersatzwörter und die Abrufspuren. Er protokolliert je Sprachform den Anteil bekannter Merkmale und beide Kandidatenwerte. Je Gruppe berichtet er vollständige Paarbindungen, vollständige Zustände, Fehlklärungen, ausgebliebene gültige Klärungen, unbelegte und fehlende Auswahlen sowie fehlende und unnötige Aliasabrufe.

Die Wortschatzhypothese gilt je Lernarm als gestützt, wenn er mit vertrauten Wörtern mindestens sieben von acht Paaren bindet, dabei keine Fehlklärung oder unnötigen Aliasabrufe erzeugt und mit neuen Wörtern mindestens drei Paarbindungen verliert. Bei verfehlter vertrauter Kontrolle bleibt der Effekt für den Arm offen. Als Zusatzbefund berichten wir, ob sich die Lernarme bei unbekannten Wörtern unterscheiden und ob Bindungsverluste zu Enthaltungen oder falschen Entscheidungen führen. Die strukturierte Referenz muss in beiden Gruppen alle 64 Testzustände und alle Paarbindungen lösen. Alle Arme müssen die 144 Kontrollzustände je Gruppe erhalten. Erwartet werden vier vollständige Paare für die Abstandsregel und null für die Regel für `mit der`, jeweils in beiden Gruppen. Abweichungen der Lernarme bleiben als Befund stehen.

Geplant sind zwei serielle CPU-Läufe mit je einem Thread und einer Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Fehlerhafte Korpus-, Referenz-, Kontroll- oder Abrufprüfungen, Abweichungen der beiden eingefrorenen Regeln von den erwarteten Bindungen, unterschiedliche Wiederholungsausgaben, eine veränderte Ausgabe des Vorgängers oder ein Zeitabbruch stoppen die Auswertung. Die Testsuiten verwenden die [dokumentierten Befehle](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-role-vocabulary.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_vocabulary.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-wortschatz.json
rg '^vocabulary /|^criterion_' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_pilot.py | sha256sum
```

### Prüfung der Ergebniszähler

Im ersten Lauf nach Vorab-Commit `65764cbe4f571b8a5201233af3a07203deb79301` banden beide Lernarme je acht von acht Paaren in beiden Wortschatzgruppen. Die Standardausgaben stimmten über beide Hash-Seeds überein. Bei der Prüfung der Regelzeilen fiel ein Fehler im Summenausdruck für belegte Auswahlen auf. Der gemeinsame Auswerter zählt `selection` bereits als belegte Auswahl und führt `unsupported` separat. Die neue Zusammenfassung hatte `unsupported` erneut abgezogen. Der Summenausdruck wird auf `selection` und `omitted` aus dem gemeinsamen Auswerter zurückgeführt. Korpus, Paarbindung, Abrufprüfung, Modell und Erfolgskriterien bleiben gleich. Die beiden Läufe und die Vorgängerprüfung werden mit der korrigierten Ausgabe wiederholt.

### Ergebnis des Wortschatzvergleichs

Beide lokalen Lernarme banden in beiden Wortschatzgruppen alle acht Paare, lösten alle 64 Zustände je Gruppe und erfüllten die vertraute Kontrolle. Das vorab festgelegte Kriterium für eine Abhängigkeit von den ersetzten Wörtern blieb für beide Arme unerfüllt. Die folgenden Werte gelten jeweils separat für die vertraute und die neue Wortschatzgruppe.

| Arm | Richtige Paare / 8 | Vollständig / 64 | Belegte Auswahl / 24 | Unbelegte Auswahl | Fehlende belegte Auswahl | Falsche / fehlende Klärung | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nächstgelegenes Objekt | 4 | 32 | 12 | 12 | 12 | 16 / 16 | 8 / 8 |
| Ausschluss von `mit der` | 0 | 0 | 0 | 24 | 24 | 32 / 32 | 16 / 16 |
| Lokale Wortmenge | 8 | 64 | 24 | 0 | 0 | 0 / 0 | 0 / 0 |
| Geordneter lokaler Kontext | 8 | 64 | 24 | 0 | 0 | 0 / 0 | 0 / 0 |
| Annotiertes Berichtigungsobjekt | 8 | 64 | 24 | 0 | 0 | 0 / 0 | 0 / 0 |

Der Worttausch schwächte die Trennung der Kandidaten trotz gleicher Entscheidungen. In der Registratur mit zuerst genanntem Änderungsobjekt sank der Quotient aus Änderungs- und Erwähnungswert für die Wortmenge von 72,9 auf 10/9 und für den geordneten Kontext von 5 auf 89/83. In dieser Lage war beim neuen Wortschatz `der` das gemeinsame bekannte Merkmal. `mit` am Änderungsobjekt gab den Ausschlag. Bei anderen Lagen waren zusätzlich eine maskierte Kennung oder ein vorangehendes Objektmerkmal verfügbar. Die Werte sind Quotienten der Modellwerte und messen hier die Trennung der Kandidaten. Der Befund gilt für zwei konstruierte Rahmen im selben zurückgehaltenen Archiv. Die neuen Wörter standen immer in der beiläufigen Phrase. Deren Zeitbezug wechselte von `nach` zu `seit`, während die Annotation der Änderungsrolle gleich blieb. Die geänderte Angabe behielt stets `mit der`. Offen ist, wie viele Bindungen ohne diesen Hinweis erhalten bleiben. Ein nächster Versuch kann `mit` nur bei der Bewertung neutralisieren und die Text- und Abrufspuren unverändert lassen. Ergebnisse wären nach Satzrahmen, Nähe und Wortschatzgruppe zu prüfen.

Alle 144 Kontrollzustände waren je Gruppe und Arm vollständig. Je Arm und Gruppe führten 160 von 172 Belegabrufen zum Sollanker, darunter alle 64 Testabrufe. Die Abrufspuren stimmten je Zustand zwischen den Armen überein. Die Prüfungen mit umgekehrter Antwort- und Aliasreihenfolge bestanden.

Die korrigierten Läufe dauerten 2,19 und 2,12 Sekunden bei 235.040 und 235.076 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `43e48b7612b8a15bd9f77482e6750a5cdd5f16c47cfec8ee637f2dfb2b5d1831`. Der [Korpus](2027-01-01-rw-10-aussagestatus-belegobjekt-wortschatz.json) hat SHA-256 `ea7e7dec4236ed00c44025ef072e91eb12d80d4bb149380e31b9ca9c64e938e4`. Der Vorgänger reproduzierte `475a4010a9c63ac090eb83521091662a234a3f5a879e88157129077115cb603a`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Auswerter](../rw10_sorter_attribution_link_evidence_role_vocabulary.py) · [Reproduktionsbefehl](#festlegung-vor-dem-wortschatzvergleich) · [Testbefehle](#reproduktion-und-grenzen)

## Beitrag von `mit` zum Kandidatenwert

### Festlegung vor dem Versuch mit neutralisiertem Merkmal

Wir prüfen, ob `mit` beim neuen Wortschatz für die Übertragung der Änderungsrolle ausschlaggebend ist. Die Hypothese sagt je Lernarm mindestens zwei verlorene vollständige Paarbindungen unter den acht Paaren mit neuem Wortschatz voraus. Als zweites Kriterium prüfen wir, ob der Verlust dort größer ist als bei vertrautem Wortschatz. Aus den veröffentlichten Kandidatenwerten erwarten wir in der Registratur bei näherer Erwähnung und neuem Wortschatz einen Gleichstand in beiden Armen. Für die übrigen Lagen unterscheiden wir verbleibende richtige Bindungen, Gleichstände und falsche Bindungen anhand der protokollierten Kandidatenwerte.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_without_mit.py) rekonstruiert beide eingefrorenen Modelle aus denselben 16 Entwicklungssätzen. Er vergleicht jeden Originalarm mit einer Kopie, in der der Faktor für `mit` an jeder Position und für beide Kandidaten eins beträgt. Die Gewichtung aller übrigen Merkmale folgt dem Originalarm. Das Vierwortfenster und die Textreihenfolge bleiben beim Werten erhalten. Die Annotation dient der Auswertung. Der Eingriff entfernt `mit` aus der Bewertung unabhängig vom zugewiesenen Änderungsobjekt. Der Auswerter prüft, dass der neutralisierte Faktor bei den Testfenstern nur am tatsächlich geänderten Objekt auftritt. Er berichtet für beide Wortschatzgruppen, beide Satzrahmen und beide Nähepositionen den Quotienten aus Änderungs- und Erwähnungswert vor und nach dem Eingriff. Ein Quotient von eins bedeutet Enthaltung bei der Objektbindung.

Der eingefrorene [Wortschatzkorpus](2027-01-01-rw-10-aussagestatus-belegobjekt-wortschatz.json) liefert je Gruppe acht Minimalpaare, 64 Testzustände und 144 Kontrollzustände. Als Referenzen laufen die Abstandsregel, die Regel für `mit der` und die Handannotation mit. Die Auswertung zählt vollständige Paarbindungen und Zustände, offene Bindungen, falsche und ausgebliebene Klärungen, unbelegte und fehlende Auswahlen sowie fehlende und unnötige Aliasabrufe. Die Zustandszähler werden nach Wortschatzgruppe und Näheposition ausgewiesen. Die unveränderten Modelle und die annotierte Referenz müssen je Gruppe alle acht Paare und 64 Testzustände lösen. Alle Arme müssen die 144 Kontrollzustände je Gruppe erhalten und dieselben Vollfassungs- und Belegabrufe je Zustand ausführen. Die Aliasabrufe folgen der jeweiligen Belegentscheidung.

Geplant sind zwei serielle CPU-Läufe mit je einem Thread und einer Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Fehler in der Merkmals-, Referenz-, Kontroll-, Reihenfolge- oder Abrufprüfung, unterschiedliche Wiederholungsausgaben, eine veränderte Standardausgabe des letzten Wortschatzvergleichs oder ein Zeitabbruch stoppen die Auswertung. Verfehlte Hypothesen und Teilkriterien bleiben als Befund stehen. Die Testsuiten verwenden die [dokumentierten Befehle](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-role-without-mit.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_without_mit.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-wortschatz.json
rg '^suppressed /|^margin /|^placement / (familiar|novel) / .*_no_mit /|^vocabulary /|^criterion /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_vocabulary.py | sha256sum
```

### Ergebnis mit neutralisiertem Merkmal

Plan und Auswerter wurden vor der Ausführung in `e773d475e94ee6e6286bbe0d646d3f8d54a1eef6` festgeschrieben. Beide Lernarme erfüllten beide Kriterien. Beim neuen Wortschatz verlor die lokale Wortmenge zwei von acht Paarbindungen und der geordnete Kontext vier. Beim vertrauten Wortschatz blieben alle acht Paare und alle 64 Zustände je Arm vollständig. Alle verlorenen Bindungen waren Gleichstände. Fehlklärungen, unbelegte Auswahlen und unnötige Aliasabrufe blieben aus.

Die beiden Originalarme und die Handannotation lösten beim neuen Wortschatz je acht Paare und 64 Zustände. Mit neutralisiertem Faktor ergaben sich folgende Werte. Eine offene Bindung lässt in der Hälfte der betroffenen Zustände den korrekten Beobachtungsstatus bestehen, weil der Beleg für die andere Zeile galt.

| Arm und Näheposition bei neuem Wortschatz | Richtige Paare | Vollständige Zustände | Offene Bindungen | Fehlende Klärungen | Fehlende belegte Auswahlen | Fehlende Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Lokale Wortmenge, Änderung näher | 4 / 4 | 32 / 32 | 0 | 0 | 0 | 0 |
| Lokale Wortmenge, Erwähnung näher | 2 / 4 | 24 / 32 | 16 | 8 | 6 | 4 |
| Lokale Wortmenge, gesamt | 6 / 8 | 56 / 64 | 16 | 8 | 6 | 4 |
| Geordneter Kontext, Änderung näher | 2 / 4 | 24 / 32 | 16 | 8 | 6 | 4 |
| Geordneter Kontext, Erwähnung näher | 2 / 4 | 24 / 32 | 16 | 8 | 6 | 4 |
| Geordneter Kontext, gesamt | 4 / 8 | 48 / 64 | 32 | 16 | 12 | 8 |

In der Registratur bei näherer Erwähnung sanken die Quotienten aus Änderungs- und Erwähnungswert wie erwartet von `10/9` für die Wortmenge und `89/83` für den geordneten Kontext auf eins. Bei der Erfassung mit näherer Änderung sank der Quotient für den geordneten Kontext ebenfalls von `89/83` auf eins. Die Wortmenge blieb dort mit `50/9` oberhalb der Entscheidungsschwelle. Die beiden übrigen Lagen blieben in beiden Armen korrekt gebunden. Die größere Empfindlichkeit des geordneten Kontexts gilt für diesen Eingriff und diese Satzrahmen. Der Versuch neutralisiert einen Faktor bei unveränderten Texten. Er lässt offen, wie die Modelle auf eine tatsächlich anders formulierte Änderung reagieren.

Alle 144 Kontrollzustände waren je Gruppe und Arm vollständig. Je Arm und Gruppe führten 160 von 172 Belegabrufen zum Sollanker, darunter alle 64 Testabrufe. Die Spuren für Vollfassungs- und Belegabrufe stimmten je Zustand überein. Die Prüfungen mit umgekehrter Antwort- und Aliasreihenfolge bestanden. Die Abstandsregel band je vier Paare und die Regel für `mit der` keines.

Die beiden seriellen Läufe unter Python 3.12.3 dauerten 2,13 s und 2,18 s bei 235.180 und 235.108 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `809b23bbe08a6d416f5c7ac74e04f6a444bfa11a46fef594995ce23f04c787c1`. Der Korpus reproduzierte `ea7e7dec4236ed00c44025ef072e91eb12d80d4bb149380e31b9ca9c64e938e4`, der Wortschatzvergleich `43e48b7612b8a15bd9f77482e6750a5cdd5f16c47cfec8ee637f2dfb2b5d1831`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Auswerter](../rw10_sorter_attribution_link_evidence_role_without_mit.py) · [Korpus](2027-01-01-rw-10-aussagestatus-belegobjekt-wortschatz.json) · [Reproduktion](#festlegung-vor-dem-versuch-mit-neutralisiertem-merkmal) · [Testbefehle](#reproduktion-und-grenzen)

Als Nächstes lohnt ein Textkontrast mit eindeutig gekennzeichnetem Änderungsobjekt in einer natürlichen Formulierung ohne `mit`. Dafür Änderungsformulierungen paarweise vorab festlegen, beide Nähepositionen und vertrauten sowie neuen Wortschatz der Erwähnung erhalten und die unveränderten Lernarme gegen die Handannotation prüfen. Der Vergleich kann zeigen, ob die Modelle auf alternative sprachliche Hinweise reagieren, wenn sich die Kandidatenfenster tatsächlich ändern.

## Umformulierte Änderungsrollen ohne `mit`

### Festlegung vor dem Paraphrasenvergleich

Wir prüfen, ob die lokale Wortmenge und der geordnete Kontext eine tatsächlich umformulierte Änderung weiterhin dem richtigen Objekt zuordnen. Aus der Merkmalsablation leiten wir die Hypothese ab, dass beide eingefrorenen Modelle bei neuem Wortschatz in der Erwähnung jeweils mindestens zwei von acht Paarbindungen verlieren. Zusätzlich prüfen wir, ob der Verlust bei neuem Wortschatz größer ist als bei vertrautem.

Die [Paraphrasen](2027-01-01-rw-10-aussagestatus-belegobjekt-paraphrasen.json) ersetzen im [Wortschatzkorpus](2027-01-01-rw-10-aussagestatus-belegobjekt-wortschatz.json) `verbindet … mit der {object}` durch `ordnet … der {object} … zu` und `verknüpft … mit der {object}` durch `speichert … für die {object}`. Verb, Anschluss der geänderten Angabe und in der Registratur die Verbpartikel bilden zusammen den Eingriff. Die Erwähnungsphrase, die Reihenfolge der beiden Objekte, die Kennungen, die Korrekturrichtung und die handannotierte Änderungsrolle bleiben pro Paar erhalten. Die Freigabe und die Registerangabe tauschen innerhalb jedes Minimalpaars die Rollen. Je Wortlaut und Wortschatzgruppe ergeben beide Satzrahmen, Nähepositionen und Korrekturrichtungen acht Paare mit 64 Entscheidungszuständen. Die 144 Kontrollzustände einschließlich der zitierten Berichtigung bleiben unverändert. Die vier Gruppen teilen sich Szenarien und Kontrollen.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_paraphrases.py) rekonstruiert beide eingefrorenen Modelle aus denselben 16 Entwicklungssätzen. Er verwendet die Wörter links vom Objekt, die Gewichtung und die Gleichstandsregel des Piloten. Die Abstandsregel, die Regel für `mit der` und die Handannotation liefern Vergleichswerte. Pro Gruppe protokolliert der Auswerter Kandidatenmerkmale, Werte, Paarbindungen, offene Bindungen, Fehlklärungen, fehlende gültige Klärungen, Endauswahlen und Aliasabrufe. Die Prüfung kontrolliert, dass die beiden Objekte und Zeilenkennungen bei jeder umformulierten Antwort weiterhin ihre annotierten Rollen und Näheverhältnisse im Kontrast behalten.

Beide Modellarme müssen in den Originalgruppen alle acht Paare und 64 Zustände lösen. Je Paraphrasengruppe gilt der Transfer eines Modells als hinreichend, wenn mindestens sieben Paare korrekt gebunden sind und keine falsche Klärung oder unnötiger Aliasabruf auftritt. Wir berichten Fehlbindungen und Gleichstände getrennt. Die Handannotation muss in jeder Gruppe alle acht Paare und 64 Zustände lösen. Die Abstandsregel soll in jeder Gruppe vier Paare lösen. Die Regel für `mit der` soll in den Originalgruppen wie zuvor kein Paar lösen und bei den Paraphrasen die Bindung in allen 64 Zuständen offenlassen. Alle Arme müssen die 144 Kontrollzustände je Gruppe sowie dieselben Vollfassungs- und Belegabrufe je Zustand erhalten.

Geplant sind zwei serielle CPU-Läufe mit je einem Thread und einer Zeitgrenze von 30 Sekunden mit zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Korpus-, Referenz-, Kontroll-, Reihenfolge- oder Abruffehler, unterschiedliche Wiederholungsausgaben, eine veränderte Standardausgabe des letzten Ablationsvergleichs oder ein Zeitabbruch stoppen die Auswertung. Verfehlte Modellkriterien bleiben als Befund stehen. Die Testsuiten verwenden die [dokumentierten Befehle](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-paraphrases.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_paraphrases.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-{paraphrasen,wortschatz}.json
rg '^vocabulary /|^criterion /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_without_mit.py | sha256sum
```

### Ergebnis des Paraphrasenvergleichs

Plan, Korpus und Auswerter lagen vor der Ausführung in `7192426f1a72fa72f5988f0f3ddaa780730a3f3b`. Beide Modelle lösten in den Originalgruppen und in der Paraphrasengruppe mit vertrautem Wortschatz alle acht Paare. Bei neuem Wortschatz erfüllte nur die lokale Wortmenge das Transferkriterium. Der geordnete Kontext verlor vier Paare und stützt damit für diesen Arm die vorab formulierte Verlusthypothese. Für die lokale Wortmenge fand sich der vorhergesagte Verlust von mindestens zwei Paaren nicht.

| Arm in der Paraphrase | Wortschatz der Erwähnung | Richtige Paare / 8 | Vollständige Zustände / 64 | Offene Bindungen | Falsche Klärungen | Fehlende gültige Klärungen | Belegte / unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lokale Wortmenge | Vertraut und neu, je Gruppe | 8 | 64 | 0 | 0 | 0 | 24 / 0 | 0 / 0 |
| Geordneter Kontext | Vertraut | 8 | 64 | 0 | 0 | 0 | 24 / 0 | 0 / 0 |
| Geordneter Kontext | Neu | 4 | 48 | 32 | 0 | 16 | 12 / 0 | 8 / 0 |
| Abstandsregel | Vertraut und neu, je Gruppe | 4 | 32 | 0 | 16 | 16 | 12 / 12 | 8 / 8 |
| Regel für `mit der` | Vertraut und neu, je Gruppe | 0 | 32 | 64 | 0 | 32 | 0 / 0 | 16 / 0 |
| Handannotation | Vertraut und neu, je Gruppe | 8 | 64 | 0 | 0 | 0 | 24 / 0 | 0 / 0 |

Die vier verlorenen Paare betreffen die Registratur bei beiden Nähepositionen und beiden Korrekturrichtungen. Dort erkannte der geordnete Kontext mit neuem Wortschatz bei beiden Objekten als einziges bekanntes Merkmal das unmittelbar vorangestellte `der`. Beide Kandidaten erhielten jeweils `1157/1411`. Die lokale Wortmenge hatte für das geänderte Objekt in diesem Satzrahmen ein zusätzliches positives Merkmal, je nach Reihe den Subjektartikel `die` oder die Maske des vorher erwähnten Objekts. Der Quotient aus Änderungs- und Erwähnungswert betrug `50/9` bei näherer Erwähnung und `50/27` bei näherer Änderung. In der Erfassung reichte der aus der Entwicklung bekannte Anschluss `für die` in beiden Armen. Gegenüber der früheren Ablation gewann die lokale Wortmenge bei neuem Wortschatz zwei Paarbindungen. Der geordnete Kontext löste weiterhin vier Paare. Er band jetzt beide Lagen der Erfassung und enthielt sich bei beiden Lagen der Registratur. Die Übereinstimmung der Gesamtzahl verdeckt den Wechsel der gelösten Lagen.

Je Gruppe und Arm waren alle 144 Kontrollzustände vollständig, zwölf von 196 Vollfassungsabrufen klärten den Status und 160 von 172 Belegabrufen führten zum Sollanker, darunter alle 64 Testabrufe. Die Reihenfolgeprüfungen für Belegantworten und Aliasauflösung bestanden. Die zwei seriellen Läufe unter Python 3.12.3 dauerten 2,31 und 2,29 Sekunden bei 234.524 und 234.720 KiB Spitzen-RSS. Die Ausgaben waren bytegleich, SHA-256 `35f95b67e8051a4f36023f2e7ada3bf88882b8aa2613de63ca5b2e3efcbb1c77`. Der [Paraphrasenkorpus](2027-01-01-rw-10-aussagestatus-belegobjekt-paraphrasen.json) hat SHA-256 `ea41e4bc0b0fdeeddefb7f4cfe3ee05f788652a58468a9434c3db75b6f5ecb15`. Der Wortschatzkorpus reproduzierte `ea7e7dec4236ed00c44025ef072e91eb12d80d4bb149380e31b9ca9c64e938e4`, der vorherige Ablationsvergleich `809b23bbe08a6d416f5c7ac74e04f6a444bfa11a46fef594995ce23f04c787c1`. [Auswerter](../rw10_sorter_attribution_link_evidence_role_paraphrases.py) · [Reproduktion](#festlegung-vor-dem-paraphrasenvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Die Ergebnisse gelten für zwei konstruierte Paraphrasen in einem zurückgehaltenen Archiv. Die vielen Zustände wiederholen diese Sprachformen über Kennungen, Zitatrollen und Aliasziele. Der Modellvorsprung der lokalen Wortmenge in der Registratur kann an zwei Merkmalen hängen, die selbst keine Änderung ausdrücken. Als Nächstes sollen paarweise natürliche, bedeutungserhaltende Varianten den Subjektartikel beziehungsweise die vorherige Objektmaske aus dem Vierwortfenster entfernen. Beide Wortschatzgruppen, beide Nähepositionen, die Handannotation und die Erfassung mit `für die` als Kontrolle erhalten. So lässt sich unterscheiden, ob die erfolgreiche Bindung auf der Änderungsformulierung oder auf sprachlichem Begleitkontext beruht.

## Zeitangabe als Kontrast für Begleitkontext

### Festlegung vor dem Zeitangabenvergleich

Wir prüfen, ob die lokale Wortmenge bei neuem Wortschatz in der Registratur von Begleitkontext abhängt. Die Hypothese sagt voraus, dass die vier bisher richtigen Registraturpaare nach dem Verschieben der Zeitangabe in beiden Nähepositionen in Gleichstände fallen. Bei vertrautem Wortschatz erwarten wir weiterhin vollständige Bindungen, weil die Wortwahl der Erwähnung die Kandidaten unterscheidet. Beim geordneten Kontext erwarten wir das bisherige Muster mit vier offenen Registraturpaaren bei neuem Wortschatz und vollständigen Bindungen bei vertrautem Wortschatz.

Das [Variantenrezept](2027-01-01-rw-10-aussagestatus-belegobjekt-begleitkontext.json) setzt in der [bisherigen Paraphrase](2027-01-01-rw-10-aussagestatus-belegobjekt-paraphrasen.json) die Zeitangabe `ab morgen` als gleichbedeutendes `von morgen an` unmittelbar vor `der {object}`. Die Satzvariante entfernt bei näherer Erwähnung den Subjektartikel `die` und bei näherer Änderung die Maske `OBJEKT` des vorher erwähnten Objekts aus dem lokalen Vierwortfenster. `der` bleibt direkt am geänderten Objekt. Die Wortstellung der beiden Objekte untereinander und relativ zur Zeilenkennung, die Korrekturrichtung und die handannotierte Änderungsrolle bleiben erhalten. Die metrischen Abstände können sich ändern. Die Erfassung mit `für die` und die 144 übrigen Kontrollen je Gruppe behalten ihren Wortlaut.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_context.py) rekonstruiert dieselben Gewichte aus 16 Entwicklungssätzen. Er bewertet die bisherige und die verschobene Zeitangabe je mit vertrautem und neuem Wortschatz. Jede der vier Gruppen enthält vier Registratur- und vier Erfassungspaare mit je zwei Korrekturrichtungen pro Näheposition, insgesamt 64 Testzustände pro Gruppe im selben zurückgehaltenen Archiv. Er prüft identische Annotationen, gleichbleibende Fenster an der Erwähnung, den Verlust genau des erwarteten bekannten Wortmerkmals am Änderungsobjekt und das Ausbleiben neuer bekannter Positionsmerkmale. Die unveränderten Fälle müssen je Vergleichsarm dieselben Entscheidungs- und Abrufzähler liefern. Die Handannotation muss alle acht Paare und 64 Testzustände lösen. Die Abstandsregel muss weiterhin vier Paare lösen und die Regel für `mit der` alle 64 Bindungen offenlassen. Diagnose und Verlauf der Folgeabrufe werden mit ausgegeben.

Das primäre Kriterium verlangt für die lokale Wortmenge bei neuem Wortschatz einen Rückgang von acht auf vier richtige Paare mit 32 offenen Bindungen und 48 vollständig richtigen Zuständen. Die Erfassung muss vollständig bleiben. Das vertraute Vokabular soll acht Paare und 64 vollständige Zustände behalten. Beim geordneten Kontext sollen sich die Werte der beiden Wortschatzgruppen durch die Umstellung jeweils nicht ändern. Für beide Lernarme sollen falsche Klärungen, unbelegte Auswahlen und unnötige Aliasabrufe ausbleiben. Verfehlte Modellkriterien bleiben als Befund stehen.

Geplant sind zwei serielle CPU-Läufe mit je einem Rechenthread und 30 Sekunden Zeitgrenze mit zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Bei Korpus-, Referenz-, Kontroll-, Reihenfolge- oder Abruffehlern, unterschiedlicher Standardausgabe, abweichender Vorgängerprüfsumme oder Zeitabbruch wird die Auswertung angehalten. Die beiden bestehenden Testsuiten folgen den [dokumentierten Befehlen](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-context.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_context.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-{begleitkontext,paraphrasen}.json
rg '^vocabulary /|^criterion /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_paraphrases.py | sha256sum
```

### Abbruch und Präzisierung der Fensterprüfung

Die erste Ausführung der Vorabfestlegung `78a2178a813277f1900218dbc2f50e64a5224d18` stoppte nach 2,00 Sekunden an der Prüfung der bekannten Wörter im ursprünglichen Fenster. Bei vertrautem Wortschatz und näherer Änderung stand dort `abgleich der OBJEKT der`. `abgleich` kommt in den Entwicklungssätzen vor und wird durch dieselbe Umstellung ebenfalls aus dem Fenster verdrängt. Die Prüfung erwartet ab `a27ed82f2f967b563c186fc9bebe0f50b9d918df` in genau dieser Kontrolllage den zusätzlichen Verlust von `abgleich`. In der primären Gruppe mit neuem Wortschatz bleibt das Kriterium der einzelnen Merkmalsdifferenz bestehen.

Der zweite Lauf stoppte nach 1,94 Sekunden an derselben Prüfung, weil der erwartete Maskenname kleingeschrieben war. Die Prüfung verwendet nun den vom Modell verarbeiteten Wert `OBJEKT`. Die separate Ausführung von `check_windows` mit beiden Korpusvarianten bestand für vertrauten und neuen Wortschatz. Die Sprachvarianten, Modelle und Erfolgskriterien für die Bindung bleiben bei beiden Prüfkorrekturen erhalten.

### Ergebnis des Zeitangabenvergleichs

Alle vier vorab festgelegten Modellprognosen trafen zu. Bei neuem Wortschatz verlor die lokale Wortmenge alle vier Registraturpaare, je zwei pro Näheposition. Vor der Umstellung lag der Quotient aus Änderungs- und Erwähnungswert bei `50/9` mit näherer Erwähnung und bei `50/27` mit näherer Änderung. Nach der Umstellung trug in beiden Fenstern nur `der` zur Wertung bei und der Quotient betrug jeweils eins. Die 32 offenen Bindungen führten zu 16 fehlenden gültigen Klärungen, zwölf fehlenden belegten Auswahlen und acht fehlenden Aliasabrufen. Bei vertrautem Wortschatz blieb die Bindung trotz der entfernten Merkmale vollständig.

| Arm | Wortschatz der Erwähnung | Richtige Paare vorher → nachher | Vollständige Zustände vorher → nachher | Offene Bindungen vorher → nachher |
| --- | --- | ---: | ---: | ---: |
| Lokale Wortmenge | Neu | 8 → 4 | 64 → 48 | 0 → 32 |
| Geordneter Kontext | Neu | 4 → 4 | 48 → 48 | 32 → 32 |
| Beide Lernarme | Vertraut, je Arm | 8 → 8 | 64 → 64 | 0 → 0 |
| Handannotation | Beide Gruppen, je Gruppe | 8 → 8 | 64 → 64 | 0 → 0 |

Bei beiden Lernarmen blieben falsche Klärungen, unbelegte Auswahlen und unnötige Aliasabrufe in allen Gruppen aus. Die vier Erfassungspaare blieben bei beiden vollständig. Die Abstandsregel löste je Gruppe vier Paare und verursachte 16 falsche Klärungen und acht unnötige Aliasabrufe. Die Regel für `mit der` hielt alle 64 Bindungen je Gruppe offen. Alle 144 Kontrollzustände waren je Gruppe und Arm vollständig. Zwölf von je 196 Vollfassungsabrufen klärten den Status. 160 von je 172 Belegabrufen führten zum Sollanker, darunter alle 64 Testabrufe. Die Prüfung mit umgekehrter Antwort- und Aliasreihenfolge bestand.

Die beiden vollständigen CPU-Läufe unter Python 3.12.3 dauerten 2,19 und 2,21 Sekunden bei 234.836 und 234.852 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `27949cd078be7cfa05405196a89ed729ccfd1f017f8ec3c652d49a3b2e835286`. Das Variantenrezept hat SHA-256 `461d6139c7079e7e99f614eaf5db62c97bbe4e1567c0bdda478351d915ce6e84`. Der Ausgangskorpus und die Standardausgabe des Vorgängervergleichs reproduzierten `ea41e4bc0b0fdeeddefb7f4cfe3ee05f788652a58468a9434c3db75b6f5ecb15` und `35f95b67e8051a4f36023f2e7ada3bf88882b8aa2613de63ca5b2e3efcbb1c77`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Variantenrezept](2027-01-01-rw-10-aussagestatus-belegobjekt-begleitkontext.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_context.py) · [Reproduktionsbefehl](#festlegung-vor-dem-zeitangabenvergleich) · [Testbefehle](#reproduktion-und-grenzen)

Der Transfer der lokalen Wortmenge beruhte in dieser Registraturform bei neuem Wortschatz auf zwei Begleitmerkmalen. Der Versuch variiert einen Satzrahmen in einem zurückgehaltenen Archiv. Die Zustandszahl vervielfacht dieselben Sprachformen über Belegrollen, Kennungen und Aliasziele. In der vertrauten Gruppe ändern sich in einer Näheposition zwei bekannte Merkmale gemeinsam. Als Nächstes lohnt ein Kontrast mit identischen linken Kandidatenfenstern, bei dem ein rechts vom Objekt stehendes Prädikat dessen Änderungsrolle umkehrt. So kann ein Vergleich mit einer engen Prädikatregel und der Handannotation prüfen, ob der Beobachtungsbereich der beiden Lernarme den nächsten Fehler erklärt.

## Nachgestellte Prädikate bei identischem linkem Kontext

### Festlegung vor dem Prädikattausch

Wir prüfen, ob der linke Beobachtungsbereich der beiden eingefrorenen Lernarme eine korrekte Zuordnung verhindert, wenn die Änderungsrolle erst nach dem Objekt erkennbar ist. Die Hypothese sagt voraus, dass beide Lernarme auf den zwei Seiten jedes Prädikattauschpaars dieselbe Zeilenbindung liefern oder sich auf beiden Seiten enthalten. Damit können sie keines der acht Paare vollständig lösen. Die Handannotation und eine enge Prädikatregel sollen alle acht Paare und 64 Testzustände lösen, ohne Fehlklärungen, unbelegte Auswahlen oder unnötige Aliasabrufe.

Die [Vorlagen](2027-01-01-rw-10-aussagestatus-belegobjekt-praedikattausch.json) kombinieren in zwei neuen Satzrahmen `gespeichert` mit `nachgelesen` und `eingetragen` mit `kontrolliert`. Pro Minimalpaar tauschen die beiden nachgestellten Prädikate ihre Plätze. Freigabe und Registerangabe bleiben in derselben Reihenfolge und an derselben Wortdistanz zur Kennung. Zusätzliche Wörter zwischen den Objektphrasen halten das erste Prädikat aus dem linken Vierwortfenster des zweiten Kandidaten. Wortbestand, Kennungen und die ursprüngliche Statusaussage bleiben paarweise gleich. Die Sollzeile stammt aus der vorhandenen Richtungsannotation. Das Änderungsprädikat legt fest, welchem Objekt der neue Zeilenbezug zugeordnet wird. Die vier sprachlichen Paare entstehen aus zwei Rahmen und zwei Objektfolgen. Die zwei Richtungen der Zeilenkorrektur ergeben acht belegbezogene Paare im zurückgehaltenen Archiv. Die 144 Kontrollzustände einschließlich der zitierten Berichtigung bleiben erhalten.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_predicates.py) rekonstruiert beide unveränderten Rangmodelle aus denselben 16 Entwicklungssätzen. Er prüft für jedes Prädikattauschpaar den identischen linken Vierwortkontext an beiden Kandidaten und den ausschließlichen Austausch der beiden Prädikate. Die Prädikatregel betrachtet das unmittelbar folgende Wort. Bei zwei Objektkandidaten verlangt sie ein passendes Paar aus Änderungs- und Leseprädikat. Prüfungen mit unbekanntem, doppeltem und gemischtem Prädikat sollen zur Enthaltung führen. Die Regel ist auf die beiden Wortpaare zugeschnitten. Die bisherigen Vergleichsarme für Abstand und `mit der` bleiben erhalten. Die gemeinsame Auswertung liefert zusätzlich nach Nähe gruppierte Zähler über ihre bisherigen Paare mit vertauschten Objektnamen. Maßgeblich für die Hypothese sind die separat mit `swaps /` ausgegebenen Prädikattauschpaare.

Ein korrektes Prädikattauschpaar verlangt die richtige Zeile auf beiden Seiten und vollständig richtige Folgeentscheidungen in allen acht zugehörigen Zuständen. Wir erfassen falsche und offene Bindungen, gültige und fehlerhafte Klärungen, Endauswahlen und Aliasabrufe. Die vier Zustände pro Textprofil variieren Zitat und aktiven Alias. Alle Arme sollen dieselben Vollfassungs- und Belegabrufe erhalten und die Kontrollen vollständig lösen.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, 30 Sekunden Zeitgrenze und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Korpus-, Referenz-, Kontroll-, Reihenfolge- oder Abruffehler, unterschiedliche Ausgaben, eine veränderte Vorgängerprüfsumme oder ein Zeitabbruch stoppen die Auswertung. Abweichungen von der Modellhypothese werden als Befund dokumentiert. Die beiden bestehenden Testsuiten folgen den [dokumentierten Befehlen](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-link-evidence-predicates.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_predicates.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-praedikattausch.json
rg '^swaps /|^vocabulary /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_context.py | sha256sum
```

### Ergebnis des Prädikattauschs

Plan, Vorlagen und Auswerter lagen vor der Ausführung in `d88be72c31951eb910d8287cbfe7aa90422297f5`. Beide Lernarme lieferten innerhalb jedes Paars dieselbe Bindung oder enthielten sich auf beiden Seiten. Die lokale Wortmenge band in beiden Rahmen das nähere Objekt und lag dadurch in jedem Paar auf einer Seite falsch. Der geordnete Kontext tat das im Rahmen `bezug` ebenfalls. In der Registratur enthielt er sich durchgehend. Die feste Prädikatregel und die Handannotation trafen auf beiden Seiten aller acht Paare die richtige Zeile.

| Arm | Richtige Prädikattauschpaare / 8 | Vollständige Zustände / 64 | Offene Bindungen | Falsche Klärungen | Fehlende gültige Klärungen | Belegte / unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lokale Wortmenge | 0 | 32 | 0 | 16 | 16 | 12 / 12 | 8 / 8 |
| Geordneter Kontext | 0 | 32 | 32 | 8 | 24 | 6 / 6 | 12 / 4 |
| Abstandsregel | 0 | 32 | 0 | 16 | 16 | 12 / 12 | 8 / 8 |
| Regel für `mit der` | 0 | 32 | 64 | 0 | 32 | 0 / 0 | 16 / 0 |
| Prädikatregel | 8 | 64 | 0 | 0 | 0 | 24 / 0 | 0 / 0 |
| Handannotation | 8 | 64 | 0 | 0 | 0 | 24 / 0 | 0 / 0 |

Die identische Zahl vollständiger Zustände verdeckt verschiedene Fehler. In der Registratur verhindern die Enthaltungen des geordneten Kontexts Fehlklärungen, lassen aber auch berechtigte Klärungen und Auswahlen offen. Der Auswerter bestätigt für alle acht Primärpaare die identischen linken Vierwortfenster und den ausschließlichen Prädikattausch. Die enge Regel enthielt sich bei den drei isolierten Prüfungen mit unbekanntem, doppeltem oder gemischtem Prädikat. Je Arm waren alle 144 Kontrollzustände vollständig. Zwölf von je 196 Vollfassungsabrufen klärten den Status. 160 von je 172 Belegabrufen führten zum Sollanker, darunter alle 64 Testabrufe. Die Prüfung mit umgekehrter Antwort- und Aliasreihenfolge bestand.

Die beiden seriellen Läufe unter Python 3.12.3 benötigten jeweils 1,78 Sekunden bei 234.920 und 234.784 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `3f842c671cabbe925a39f95c436bfff589c0d06bcaf322be4fc4bddf0962487b`. Die Vorlagen haben SHA-256 `76220f18aaefb5107ff7d6a3491345701427e5c976840c0769b75adaed7c4423`. Der Vorgängerlauf reproduzierte `27949cd078be7cfa05405196a89ed729ccfd1f017f8ec3c652d49a3b2e835286`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Vorlagen](2027-01-01-rw-10-aussagestatus-belegobjekt-praedikattausch.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_predicates.py) · [Reproduktionsbefehl](#festlegung-vor-dem-prädikattausch) · [Testbefehle](#reproduktion-und-grenzen)

Der Versuch isoliert eine Grenze der Eingabedarstellung. Beide Lernarme können bei unverändertem linkem Kontext auf keinen Prädikattausch reagieren. Der vollständige Erfolg der Regel gilt für die zwei von ihr erfassten Prädikatpaare und zwei Satzrahmen. Die Prüfungen mit unbekanntem Prädikat messen Enthaltung am Kandidaten, ohne die Folgeentscheidungen in der Sortierbahn auszuwerten. Offen ist, ob ein Lernarm mit zusätzlichem rechtem Kontext Änderungs- und Leseprädikate in einer gemeinsam zurückgehaltenen Wortfamilie unterscheiden kann.

## Prädikattransfer mit linkem und beidseitigem Kontext

### Festlegung vor dem Fenstervergleich

Wir prüfen, ob der rechte Kandidatenkontext auf neue Satzrahmen mit vertrauten Prädikaten und auf ungesehene Prädikatpaare überträgt. Die Hypothese sagt voraus, dass der beidseitige Kontext in der Positivkontrolle mindestens 14 von 16 Prädikattauschpaaren vollständig löst und dabei keine Fehlklärungen, unbelegten Auswahlen oder unnötigen Aliasabrufe verursacht. Für den Holdout erwarten wir höchstens zwei richtige Paare, weil der Positionslerner unbekannte Wörter neutral gewichtet. Der linke Arm soll in beiden Gruppen bei null richtigen Paaren bleiben. Die enge Prädikatregel und die Handannotation sollen in beiden Gruppen alle Paare und Folgeentscheidungen lösen.

Pro Lernsplit ergeben vier [neue Entwicklungsrahmen](2027-01-01-rw-10-aussagestatus-belegobjekt-praedikattransfer.json), beide Objektreihenfolgen und beide Prädikatreihenfolgen 16 beschriftete Sätze. Beide Arme lernen jeweils aus denselben Sätzen. In einem Split lernt das Modell die Familie `gespeichert / nachgelesen`, im anderen `eingetragen / kontrolliert`. Die jeweils andere Familie fehlt vollständig in den Lerndaten. Die früheren Entwicklungssätze entfallen in diesem Vergleich, weil sie bereits `eingetragen` enthalten. Zeilenkennungen sind im Lernen durch denselben Platzhalter ersetzt, den die Merkmalsextraktion zur Laufzeit verwendet.

Die beiden [bisherigen Testschablonen und Prädikatpaare](2027-01-01-rw-10-aussagestatus-belegobjekt-praedikattausch.json) werden vollständig gekreuzt. Je Kombination gibt es zwei Objektreihenfolgen und zwei Richtungen der Zeilenkorrektur. Damit entstehen 16 belegbezogene Prädikattauschpaare mit je acht Zuständen. Jeder Fall wird mit beiden Lernsplit-Modellen ausgewertet und gehört daher einmal zur vertrauten und einmal zur ungesehenen Gruppe. Das ergibt je Gruppe 128 Zustände aus denselben 16 Paaren im selben zurückgehaltenen Archiv. Die unabhängige Handannotation stammt aus den vorhandenen Korrekturrichtungen und Objektrollen. Das Paar gilt nur dann als richtig, wenn beide Zeilenbindungen und alle acht Folgeentscheidungen stimmen.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_predicate_transfer.py) nutzt die bisherigen geglätteten Worthäufigkeitsquotienten und die Enthaltung bei Gleichstand. Der linke Arm hat vier positionsmarkierte Wörter links vom Objekt. Der beidseitige Arm ergänzt bis zu vier positionsmarkierte Wörter rechts davon. Die Punktwertung verwendet das Produkt der Merkmalsgewichte. Wir protokollieren die Gewichte, Paarbindungen, offenen und falschen Bindungen, Fehlklärungen, Auswahlen und Aliasabrufe. Die Prüfung kontrolliert identische linke Fenster innerhalb jedes Testpaars, den ausschließlichen Prädikattausch, fehlende Überschneidung ganzer Sätze zwischen Lernen und Test sowie vollständige Trennung der beiden Prädikatpaare im Lernen. Die bestehende Auswertung prüft pro Teillauf die 144 Kontrollzustände einschließlich der zitierten Berichtigung, die Belegziele und die Invarianz bei Antwort- und Aliasreihenfolge. Die enge Regel kennt beide Prädikatpaare vorab und dient gemeinsam mit der Handannotation als Referenz für diesen Aufbau.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, höchstens 30 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Korpus-, Referenz-, Kontroll-, Reihenfolge- oder Abruffehler, voneinander abweichende Wiederholungsausgaben, eine veränderte Standardausgabe des Prädikattausch-Vorgängers oder ein Zeitabbruch stoppen die Auswertung. Abweichungen von der Modellhypothese werden als Befund festgehalten. Für die bestehenden Testsuiten gelten die [Testbefehle](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-predicate-transfer.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_predicate_transfer.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-praedikat{transfer,tausch}.json
rg '^development /|^transfer /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_predicates.py | sha256sum
```

### Ergebnis des Fenstervergleichs

Plan, Entwicklungsrahmen und Auswerter lagen vor der Ausführung in `9005ddd2927191982d2735c2aeb7e7fc3b8fdef6`. Der beidseitige Kontext löste mit vertrauten Prädikaten alle 16 Paare in den beiden Testschablonen und erfüllte das Kriterium der Positivkontrolle. Mit ungesehenen Prädikaten enthielt er sich in allen 128 Zuständen. Der linke Arm enthielt sich in beiden Gruppen durchgehend. Prädikatregel und Handannotation lösten in beiden Gruppen alle Paare.

| Arm | Prädikate | Richtige Paare / 16 | Vollständige Zustände / 128 | Offene Bindungen | Falsche Klärungen | Fehlende gültige Klärungen | Belegte / unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Linker Kontext | Beide Gruppen, je Gruppe | 0 | 64 | 128 | 0 | 64 | 0 / 0 | 32 / 0 |
| Beidseitiger Kontext | Vertraut | 16 | 128 | 0 | 0 | 0 | 48 / 0 | 0 / 0 |
| Beidseitiger Kontext | Ungesehen | 0 | 64 | 128 | 0 | 64 | 0 / 0 | 32 / 0 |
| Prädikatregel und Handannotation | Beide Gruppen, je Arm und Gruppe | 16 | 128 | 0 | 0 | 0 | 48 / 0 | 0 / 0 |

Die 21 Merkmale des linken Arms hatten in beiden Lernsplit-Modellen Gewicht eins. Von den 32 Merkmalen des beidseitigen Arms wichen nur die unmittelbar folgenden Prädikate davon ab. Das gelernte Änderungsprädikat erhielt Gewicht `17`, das gelernte Leseprädikat `1/17`. Bei beiden ungesehenen Wörtern fiel die Bewertung auf eins zurück. Die vollständige Positivkontrolle zeigt, dass das Modell die erlernte Wort-Rollen-Zuordnung bei veränderten Satzrahmen anwendet. Der Holdout zeigt die Grenze dieser Positionsmerkmale bei den balancierten Lerndaten. Die 128 Zustände pro Gruppe verwenden dieselben zwei Prädikatpaare und zwei Satzschablonen in einem Archiv. Die Ergebnisse erlauben entsprechend Aussagen über diese Merkmalsdarstellung und diesen Aufbau.

Je Arm und Teillauf waren alle 144 Kontrollzustände vollständig. Zwölf von je 196 Vollfassungsabrufen klärten den Status. 160 von je 172 Belegabrufen führten zum Sollanker, darunter alle 64 Testabrufe. Die Reihenfolgeprüfungen für Belegantworten und Aliasauflösung bestanden.

Die seriellen CPU-Läufe unter Python 3.12.3 dauerten 2,44 und 2,31 Sekunden bei 234.920 und 234.844 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `ccfabaa18bf7e54e0b8dc8cdf5df2ef2f65b735abaa586a37da331091292179e`. Die Entwicklungsrahmen haben SHA-256 `bb89c69f61a0c920000872b47d09c06b003659933073a8da47a4191bde53de09`. Die Testvorlagen reproduzierten `76220f18aaefb5107ff7d6a3491345701427e5c976840c0769b75adaed7c4423`, der Vorgängerlauf `3f842c671cabbe925a39f95c436bfff589c0d06bcaf322be4fc4bddf0962487b`. [Entwicklungsrahmen](2027-01-01-rw-10-aussagestatus-belegobjekt-praedikattransfer.json) · [Testvorlagen](2027-01-01-rw-10-aussagestatus-belegobjekt-praedikattausch.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_predicate_transfer.py) · [Reproduktion](#festlegung-vor-dem-fenstervergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Als Nächstes lohnt ein Kontrast mit vertrauten Prädikaten, bei dem eine lokale Verneinung den Änderungsbezug umkehrt. Zwei symmetrische Satzhälften sollen für beide Objekte je eine ausgeführte und eine verneinte Handlung nennen. Die Minimalpaare tauschen die Verneinungen, während Prädikate, Objektreihenfolge und Kennungen erhalten bleiben. Eine enge Regel, die Verneinung und Prädikat zusammen auswertet, lässt sich gegen die eingefrorene Wortbewertung und die Handannotation prüfen. Damit lässt sich untersuchen, ob der nächste Engpass bei der Verknüpfung vertrauter Signale liegt.

## Lokale Polarität bei vertrauten Prädikaten

### Festlegung vor dem Polaritätstausch

Die bisherige Wortbewertung hat ein vertrautes Änderungsprädikat im neuen Satzrahmen erkannt. Wir prüfen, ob sie auch die ausgeführte von der verneinten Änderung unterscheidet. Die Hypothese sagt voraus, dass beide eingefrorenen Positionsarme in sämtlichen Zuständen die Bindung offenlassen und keines der 32 Polaritätspaare lösen. Die enge Polaritätsregel und die unabhängige Handannotation sollen 32 von 32 Paaren und 256 von 256 Zuständen lösen, ohne Fehlklärungen, unbelegte Auswahlen oder unnötige Aliasabrufe. Die reproduzierte Positivkontrolle des Fenstervergleichs muss für den beidseitigen Arm weiterhin 16 von 16 vertraute Prädikatpaare lösen.

Die [Notizrahmen](2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaet.json) verwenden pro Objekt eine knappe Archivnotation wie `gespeichert (ja) / nachgelesen (nein)`. Beide Objekte nennen dieselben zwei Prädikate in derselben Reihenfolge, je eines mit `ja` und eines mit `nein`. Genau ein Objekt hat eine bestätigte Änderung. Beim ersten Objekt kann die Änderung bestätigt und das Nachlesen verneint sein oder umgekehrt. Das zweite Objekt erhält die komplementären Markierungen. Innerhalb eines Minimalpaars tauschen ausschließlich die vier Markierungen ihre Plätze. Prädikate, Objektreihenfolge, Wortabstände zur Kennung, bisheriger Status und Korrekturrichtung bleiben gleich. Die Sollzeilen ergeben sich aus der festgelegten Änderungsrolle und der bestehenden Richtungsannotation.

Zwei Satzrahmen werden mit beiden vertrauten Prädikatfamilien, beiden Objektreihenfolgen, beiden Reihenfolgen innerhalb der Handlungsliste und beiden Korrekturrichtungen gekreuzt. Das ergibt 32 belegbezogene Paare mit je acht Zuständen im selben zurückgehaltenen Archiv. Die [Auswertung](../rw10_sorter_attribution_link_evidence_role_polarity.py) stellt die beiden Modelle aus den bisherigen 16 Entwicklungssätzen je Familie unverändert wieder her. Beide Prädikate und Markierungen liegen im rechten Vierwortfenster und beiden Objekten steht dieselbe Folge von Prädikaten gegenüber. Die Markierungen sind in den Lerndaten unbekannt. Die enge Regel liest die beiden markierten Prädikate je Objekt, verlangt ein bekanntes Prädikatpaar und genau eine bestätigte Änderung. Isolierte Kontrollfälle prüfen unbekannte Prädikate, fehlende oder doppelte Bestätigung, unvollständige Markierungen und uneinheitliche Reihenfolge. Die Regel ist auf diese Archivnotation zugeschnitten.

Ein Paar ist vollständig gelöst, wenn beide Sollzeilen und alle acht Folgeentscheidungen stimmen. Erfasst werden richtige, falsche und offene Bindungen, Fehlklärungen, Auswahlen und Aliasabrufe. Vor der Wertung prüft die Auswertung die Textdifferenz, die Abstände und die Kandidatenfenster. Je Teillauf gelten dieselben 144 Kontrollzustände einschließlich der zitierten Berichtigung und dieselben Belegabrufe wie im Fenstervergleich. Die bestehenden Prüfungen variieren die Antwort- und Aliasreihenfolge.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, höchstens 30 Sekunden pro Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Korpus-, Referenz-, Kontroll-, Reihenfolge- oder Abruffehler, voneinander abweichende Wiederholungsausgaben, eine veränderte Standardausgabe des Fenstervergleichs oder ein Zeitabbruch stoppen die Auswertung. Abweichungen von der Modellhypothese bleiben Befunde. Die bestehenden Testsuiten folgen den [Testbefehlen](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-polarity.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_polarity.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaet.json
rg '^polarity /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_predicate_transfer.py | sha256sum
```

### Abbruch und Korrektur der Textprüfung

Die Vorabfestlegung samt Korpus und Auswerter liegt in `a474cb258b5abea1cbc0df5a6dc84ef05aaa9ba5`. Der erste Lauf brach nach 1,74 Sekunden bei der Prüfung der vier vertauschten Markierungen ab. Der Wortvergleich erfasste das Komma direkt hinter der letzten Markierung als Teil des Wortes. Die korrigierte Prüfung vergleicht die Stücke vor dem Komma und prüft den unveränderten Satzrest separat. Korpus, Modelle, Referenzen und Erfolgskriterien gelten wie vorab festgelegt.

### Ergebnis des Polaritätstauschs

Die Hypothese traf für beide eingefrorenen Positionsarme zu. Beide enthielten sich in sämtlichen Zuständen. Die enge Polaritätsregel und die Handannotation banden beide Seiten aller 32 Paare. Die Abstandsregel wählte stets die frühere Objektphrase. Damit lag sie in jedem Paar auf genau einer Seite falsch. Die Zeilenzähler messen pro Paar zwei Textfassungen, die Zustandszähler je vier Abruf- und Auswahlprofile pro Textfassung.

| Arm | Richtige Paare / 32 | Richtige / falsche Zeilen | Vollständige Zustände / 256 | Offene Bindungen | Falsche / fehlende gültige Klärungen | Belegte / unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Linker Kontext, beidseitiger Kontext und Regel für `mit der`, je Arm | 0 | 0 / 0 | 128 | 256 | 0 / 128 | 0 / 0 | 64 / 0 |
| Abstandsregel | 0 | 32 / 32 | 128 | 0 | 64 / 64 | 48 / 48 | 32 / 32 |
| Polaritätsregel und Handannotation, je Arm | 32 | 64 / 0 | 256 | 0 | 0 / 0 | 96 / 0 | 0 / 0 |

Die 128 vollständigen Zustände bei durchgehender Enthaltung sind Fälle, in denen der Beleg aus Sicht der angefragten Zeile ohnehin keine Klärung ergeben sollte. Über alle 256 Zustände fehlten bei den sich enthaltenden Armen 96 belegte Auswahlen. Je Teillauf und Arm waren alle 144 Kontrollzustände vollständig. Zwölf von je 196 Vollfassungsabrufen klärten den Status. 160 von je 172 Belegabrufen führten zum Sollanker, darunter alle 64 Testabrufe. Die Reihenfolgeprüfungen für Belegantworten und Aliasauflösung bestanden. Die enge Regel enthielt sich bei den sechs isolierten Kontrollfällen.

In der Positivkontrolle erkannte der beidseitige Arm das Änderungsprädikat direkt rechts vom Objekt. Im neuen Kontrast steht direkt rechts von beiden Objekten dasselbe Prädikat. Je nach Handlungsreihenfolge trägt es für beide Kandidaten Gewicht `17` oder `1/17` bei. Das zweite Prädikat steht ebenfalls im Modellfenster, erhält an dieser Position aber Standardgewicht eins. Die unbekannten Markierungen `ja` und `nein` erhalten ebenfalls Gewicht eins. Der Versuch zeigt daher, dass die eingefrorene Wertung für diese Notation gleich bleibt, obwohl alle vier Wörter im Fenster liegen. Er lässt offen, was dasselbe Modell aus beschrifteten Polaritätsbeispielen lernen kann. Die 32 Paare kombinieren zwei Prädikatfamilien und zwei konstruierte Archivrahmen. Die Regel deckt nur die geprüfte Notation ab.

Die seriellen CPU-Läufe unter Python 3.12.3 dauerten 2,52 und 2,61 Sekunden bei 235.196 und 235.056 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `6f3d769a4b5de5fac0f5c55e2afe8b6a9a2726567a8807b1986ef01463944227`. Der Korpus hat SHA-256 `893f05608c8cac850ead6c984ee3c0fc33d831392238963dbb475e1a566cad07`. Der Fenstervergleich reproduzierte `ccfabaa18bf7e54e0b8dc8cdf5df2ef2f65b735abaa586a37da331091292179e` mit 16 von 16 vertrauten Paaren im beidseitigen Arm. [Notizrahmen](2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaet.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_polarity.py) · [Reproduktion](#festlegung-vor-dem-polaritätstausch)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Als Nächstes lohnt ein Vergleich mit beschrifteten Polaritätsbeispielen in neuen Entwicklungsrahmen. Beide Handlungs- und Objektreihenfolgen im Lernen gleich häufig verwenden. Mit denselben Trainingssätzen Einzelmerkmale gegen ein gemeinsames Merkmal aus Prädikat und lokaler Markierung vergleichen. Die heutigen Testschablonen, die enge Regel und die Handannotation als feste Referenzen verwenden. Damit lassen sich der Beitrag der Aufsicht und der Beitrag der Merkmalsdarstellung getrennt messen.

## Lernen aus beschrifteten Polaritätsbeispielen

### Festlegung vor dem Lernvergleich

Wir prüfen, ob beschriftete Polaritätsbeispiele allein genügen oder der Ranglerner ein gemeinsames Merkmal für Prädikat und Markierung braucht. Bei gleich häufigen Einzelwörtern je Position und Rolle erwarten wir Einheitsgewichte, Gleichstand und Enthaltung für den Arm mit positionierten Einzelwörtern. Der zweite Arm erhält zusätzlich das positionsunabhängige Tupel aus Prädikat und direkt folgender Markierung an den beiden Handlungsslots im selben rechten Vierwortfenster. Er verwendet dieselbe geglättete Häufigkeitsschätzung, dasselbe Produkt der Gewichte und dieselbe Gleichstandsregel. Die Merkmalsbildung kennt die Markierungen und die Slotstruktur. Welche Prädikate zu welcher Rolle beitragen, ergibt sich aus den Labels der Entwicklungsnotizen.

Die [Entwicklungsvorlagen](2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetslernen.json) kreuzen zwei neue Rahmen mit beiden Objektreihenfolgen, beiden Handlungsreihenfolgen und beiden Positionen der bestätigten Änderung. Das ergibt je Prädikatfamilie 16 Entwicklungssätze mit 32 Objektkandidaten. Beide Arme lernen je Familie aus denselben Sätzen. Für beide Rollen stehen die Wörter `ja` und `nein` an jeder Markierungsposition gleich häufig. Die [Testvorlagen](2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaet.json), Prädikatfamilien, Sollzeilen, 32 Paare und 256 Zustände stammen aus dem Polaritätstausch. Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_polarity_learning.py) prüft die Balance und über den [gemeinsamen Auswertungsweg](../rw10_sorter_attribution_link_evidence_role_polarity.py) die Trennung von Entwicklungs- und Testtexten nach Maskierung der Zeilenkennungen und Normalisierung der Leerzeichen. Der Versuch misst Transfer auf andere Satzrahmen bei vertrauten Prädikaten und derselben Markierungsnotation.

Das primäre Kriterium verlangt 32 richtige Paare und 256 vollständige Zustände für die gemeinsamen Merkmale sowie keine Fehlklärungen, unbelegten Auswahlen oder unnötigen Aliasabrufe. Für die neu gelernten Einzelmerkmale erwarten wir 0 richtige Paare und 256 offene Bindungen. Der eingefrorene Einzelwortarm aus dem Vorgängerversuch dient als Kontrolle für den Effekt der zusätzlichen Labels. Die enge Polaritätsregel und die unabhängige Handannotation müssen beide Seiten jedes Paars korrekt binden und alle Folgeentscheidungen richtig lösen. Je Teillauf und Arm gelten die 144 bestehenden Kontrollzustände sowie dieselben Vollfassungs- und Belegabrufe. Die Prüfung mit geänderter Antwort- und Aliasreihenfolge bleibt erhalten. Der Auswerter protokolliert je Familie die gelernten Gewichte, Paarbindungen und Folgefehler.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, höchstens 30 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zehn Sekunden und 384 MiB Spitzen-RSS. Korpus-, Referenz-, Kontroll-, Reihenfolge- oder Abruffehler, unterschiedliche Ausgaben, eine veränderte Standardausgabe des Polaritätstauschs oder ein Zeitabbruch stoppen die Auswertung. Verfehlte Modellkriterien bleiben als Befund stehen. Für die bestehenden Testsuiten gelten die beiden Unittest-Befehle unter [Reproduktion und Grenzen](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-polarity-learning.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/frozen.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 30s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_polarity_learning.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaet{,slernen}.json
rg '^development /|^learning /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_polarity.py > "$outputs/frozen.txt"
printf '6f3d769a4b5de5fac0f5c55e2afe8b6a9a2726567a8807b1986ef01463944227  %s\n' \
  "$outputs/frozen.txt" | sha256sum -c
```

### Erster Lauf und Prüfung der Vorgängerausgabe

Plan, Vorlagen und Auswerter waren vor dem Lauf in `9f41d2f3cfc1086a267b79345efbe0aa06bdbad4` festgehalten. Die beiden Läufe lieferten bytegleich 0 von 32 Paaren für die Einzelmerkmale und 32 von 32 für die gemeinsamen Merkmale sowie für beide Referenzen. Die Auswertung wurde an der Prüfsumme der Vorgängerausgabe angehalten. Der Vergleich mit `cddd988` zeigte genau eine verschobene Zeile mit der Prüfsumme der Prädikattransfer-Vorlagen. Ursache war die beim Auslagern der Scope-Erstellung geänderte Reihenfolge der Korpusladeaufrufe. Der Vorgängerauswerter lädt die Dateien wieder in der ursprünglichen Reihenfolge. Die Änderung betrifft die Ausgabe des Vorgängers. Die Daten, der Lernvergleich und die Kriterien gelten wie vorab festgelegt.

### Ergebnis des Lernvergleichs

Der Vergleich erfüllte beide vorab festgelegten Kriterien. Die neuen Labels ließen alle 19 Gewichte für positionierte Einzelwörter je Familie bei eins. Mit vier zusätzlichen Prädikat-Markierung-Tupeln je Familie löste der Lerner alle Paare. Die bestätigte Änderung und die verneinte Lesehandlung erhielten jeweils Gewicht `17`. Die verneinte Änderung und die bestätigte Lesehandlung erhielten jeweils `1/17`. In beiden Handlungsreihenfolgen ergab das Kandidatenwerte von `289` für das geänderte Objekt und `1/289` für das andere. Die enge Regel und die Handannotation erreichten dieselben Entscheidungen und Abrufzähler wie der Lerner mit Tupeln.

| Arm | Richtige Paare / 32 | Richtige / falsche Zeilen | Vollständige Zustände / 256 | Offene Bindungen | Falsche / fehlende gültige Klärungen | Belegte / unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eingefrorene Einzelmerkmale | 0 | 0 / 0 | 128 | 256 | 0 / 128 | 0 / 0 | 64 / 0 |
| Neu gelernte Einzelmerkmale | 0 | 0 / 0 | 128 | 256 | 0 / 128 | 0 / 0 | 64 / 0 |
| Gemeinsame Merkmale, Polaritätsregel und Handannotation, je Arm | 32 | 64 / 0 | 256 | 0 | 0 / 0 | 96 / 0 | 0 / 0 |

Die neu gelernten Einzelmerkmale ließen 96 belegte Endauswahlen aus. Bei 128 Zuständen genügte die Enthaltung für eine vollständige Folgeentscheidung, weil der Beleg aus Sicht der angefragten Zeile ohnehin keine Klärung ergeben sollte. Je Teillauf und Arm waren 144 von 144 Kontrollzuständen vollständig. Zwölf von je 196 Vollfassungsabrufen klärten den Status. 160 von je 172 Belegabrufen führten zum Sollanker, darunter alle 64 Testabrufe. Die Reihenfolgeprüfungen für Belegantworten und Aliasauflösung bestanden.

Die beiden vollständigen CPU-Läufe unter Python 3.12.3 dauerten 2,61 und 2,41 Sekunden bei 234.940 und 234.816 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `17c3f3958a8be13caf5719170a073be6370f5306eb9599b5403b2cdab25bb081`. Die Entwicklungsvorlagen haben SHA-256 `905bfc3577274c3e61f4908ab159cc22809b5056e7c452ff2a465e7a657dc8cc`. Testkorpus und Vorgängerausgabe reproduzierten `893f05608c8cac850ead6c984ee3c0fc33d831392238963dbb475e1a566cad07` und `6f3d769a4b5de5fac0f5c55e2afe8b6a9a2726567a8807b1986ef01463944227`. [Entwicklungsvorlagen](2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetslernen.json) · [Testvorlagen](2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaet.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_polarity_learning.py) · [Reproduktionsbefehl](#festlegung-vor-dem-lernvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Befund belegt Transfer zwischen konstruierten Satzrahmen bei zwei vertrauten Prädikatfamilien in einem Testarchiv. Die 32 Paare kombinieren 16 sprachliche Kontraste mit zwei Zeilenrichtungen. Die Slotstruktur und die Erkennung von `ja` und `nein` sind vorgegeben. Mehrdeutige oder unvollständig markierte Handlungslisten wurden für den Lernarm bislang nicht systematisch geprüft. Als Nächstes sollen gepaarte Varianten mit einer fehlenden oder widersprüchlichen Markierung anhand unabhängig festgelegter Sollreaktionen prüfen, wann der eingefrorene Lerner begründet bindet oder sich enthalten muss. Vollständige Listen bleiben Positivkontrollen. Die enge Regel dient als Vergleich.

## Fehlende und widersprüchliche Polaritätsmarkierungen

### Festlegung vor dem Lückenvergleich

Kann der eingefrorene Ranglerner zwischen einer nebensächlichen Lücke und einer unzureichend belegten Änderung unterscheiden? Die Hypothese sagt voraus, dass er bei fehlender oder widersprüchlicher Markierung der Lesehandlung dieselbe richtige Zeile bindet wie in der vollständigen Notiz. Wenn die Änderung selbst nur teilweise oder widersprüchlich markiert ist, erwarten wir weiterhin dieselbe Rangfolge und damit eine unbegründete Bindung. Der Ranglerner verwendet unveränderte Gewichte und Enthaltung bei Gleichstand. Die enge Regel soll die vollständigen Listen lösen und sich bei jeder bearbeiteten Variante enthalten.

Die [Varianten und Sollreaktionen](2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetsluecken.json) stehen vor der Ausführung fest. Je vollständiger Testnotiz ändern wir in sechs gepaarten Varianten jeweils genau eine Klammermarkierung. In zwei Varianten fehlt am geänderten Objekt die Markierung der Lesehandlung oder enthält gleichzeitig `ja` und `nein`. Beide lokalen Änderungsmarkierungen bleiben eindeutig und ergeben die ursprüngliche Bindung. In vier weiteren Varianten fehlt die affirmative oder die negative Markierung der Änderung oder wird durch `(ja und nein)` ersetzt. Dann lässt sich aus dieser Notiz kein eindeutiger Änderungsbezug begründen. Auch eine ausdrückliche Bestätigung am anderen Objekt klärt bei einer unbekannten oder widersprüchlichen Änderung die Einzigkeit der Änderungsrolle nicht. Für die Lesehandlung nehmen wir keine Ausschlussbeziehung zur Änderung an. Die Referenz verwendet deshalb pro Variante entweder die annotierte Zeile der Originalnotiz oder eine offene Bindung und einen offenen Status. Sie erhält keine Modellvorhersagen. Die vorhandene Abrufkette und die Korrekturrichtung bleiben gleich.

Alle sieben Fassungen nutzen die 64 Basisnotizen des Lernvergleichs mit beiden Prädikatfamilien, Satzrahmen, Prädikat- und Objektreihenfolgen sowie Korrekturrichtungen. Insgesamt sind es 448 Textfassungen mit je vier Abruf- und Auswahlzuständen. Die Zeilenrichtungen sind Varianten derselben sprachlichen Kontraste. Je Familie werden die Gewichte deterministisch aus denselben 16 Entwicklungsnotizen rekonstruiert. Die vorhandene Split-, Minimalpaar- und Fensterprüfung gilt für die vollständigen Notizen. Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_polarity_gaps.py) prüft für jede Variante unveränderte Kennungen und die erwartete Statussatzstruktur. Alle 144 geerbten Kontrollzustände je Teillauf und Arm sowie Antwort- und Aliasreihenfolgeprüfungen bleiben erhalten.

Das Kriterium für selektive Bindung verlangt in den beiden Varianten zur Lesehandlung alle 128 richtigen Bindungen, in den vier Varianten zur Änderung alle 256 richtigen Enthaltungen und in allen sieben Fassungen 1.792 vollständige Zustände. Handannotation und vollständige Positivkontrollen müssen sämtliche Sollzustände erfüllen. Erfasst werden je Variante richtige und unbegründete Bindungen, richtige Enthaltungen, fehlende Bindungen, Fehlklärungen, belegte und unbelegte Auswahlen und Aliasabrufe. Eine unbegründete Bindung kann beim Endergebnis unauffällig bleiben, wenn die gebundene Zeile ohnehin nicht angefragt war.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, höchstens 40 Sekunden pro Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als zwölf Sekunden und 384 MiB Spitzen-RSS. Korpus-, Referenz-, Kontroll-, Reihenfolge- oder Abruffehler, unterschiedliche Ausgaben, eine veränderte Standardausgabe des Lernvergleichs oder ein Zeitabbruch stoppen die Auswertung. Abweichungen von der Hypothese und verfehlte Modellkriterien werden dokumentiert. Die bestehenden Testsuites folgen den [Testbefehlen](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-polarity-gaps.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 40s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_polarity_gaps.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetsluecken.json
rg '^gaps /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 30s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_polarity_learning.py > "$outputs/previous.txt"
printf '17c3f3958a8be13caf5719170a073be6370f5306eb9599b5403b2cdab25bb081  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Lückenvergleichs

Der eingefrorene Lerner erfüllte das Kriterium für selektive Bindung nicht. Er erhielt beide Arten belegbarer Bindungen bei unklarer Lesehandlung und band in allen vier Varianten mit unklarer Änderung unbegründet. Die enge Regel enthielt sich bei sämtlichen bearbeiteten Fassungen. Die Handannotation löste alle Zustände.

| Variante | Richtige / unbegründete Bindungen / richtige Enthaltungen, Lerner | Vollständige Zustände, Lerner / Regel / Handannotation | Fehlklärungen / unbelegte Auswahlen / unnötige Aliasabrufe, Lerner |
| --- | ---: | ---: | ---: |
| Vollständige Notiz | 64 / 0 / 0 | 256 / 256 / 256 | 0 / 0 / 0 |
| Lesehandlung, Markierung fehlt | 64 / 0 / 0 | 256 / 128 / 256 | 0 / 0 / 0 |
| Lesehandlung, Markierung widersprüchlich | 64 / 0 / 0 | 256 / 128 / 256 | 0 / 0 / 0 |
| Änderung, Bestätigung fehlt | 0 / 64 / 0 | 128 / 256 / 256 | 128 / 96 / 64 |
| Änderung, Verneinung fehlt | 0 / 64 / 0 | 128 / 256 / 256 | 128 / 96 / 64 |
| Änderung, Bestätigung widersprüchlich | 0 / 64 / 0 | 128 / 256 / 256 | 128 / 96 / 64 |
| Änderung, Verneinung widersprüchlich | 0 / 64 / 0 | 128 / 256 / 256 | 128 / 96 / 64 |
| **Summe** | **192 / 256 / 0** | **1.280 / 1.536 / 1.792** | **512 / 384 / 256** |

Die enge Regel band die 64 vollständigen Notizen und enthielt sich bei allen 256 unklaren Änderungen korrekt. Bei fehlender oder widersprüchlicher Lesemarkierung verlor sie je 64 Bindungen, 96 belegte Auswahlen und 64 nötige Aliasabrufe. Sie verursachte keine Fehlklärungen, unbelegten Auswahlen oder unnötigen Aliasabrufe. Beim Lerner blieben 512 Zustände mit unbegründeter Bindung im Endergebnis unauffällig, weil die gebundene Zeile in diesen Zuständen nicht angefragt war. Pro Teillauf und Arm waren 144 von 144 geerbten Kontrollzuständen vollständig. In den sieben Testfassungen führten alle 1.792 Abrufe je Arm zum Sollanker. Die Reihenfolgeprüfungen für Belegantworten und Aliasauflösung bestanden.

Aus den gelernten Gewichten folgt eine Kollision, wenn die Änderung vor der Lesehandlung steht. Bei `gespeichert (ja) / nachgelesen` erkennt das Fenster für das erste Objekt nur das gewichtete Tupel `gespeichert, ja`. Bei `gespeichert (ja und nein) / nachgelesen (nein)` liest es dasselbe Tupel aus den ersten beiden Wörtern und das unbekannte Tupel `und, nein` aus den nächsten beiden. Mit unverändert markiertem Gegenobjekt ergeben sich in beiden Fällen die Kandidatenwerte `17` und `1/289`. Die erste Angabe reicht für die Bindung, die zweite verlangt Enthaltung. Eine Schwelle, die allein diese Kandidatenwerte verwendet, kann die beiden Fälle nicht trennen.

Vorabfestlegung, Daten und Auswerter liegen in `fb83e291a7ef97585d4e725c89010c48f2f66259`. Die beiden seriellen Läufe unter Python 3.12.3 dauerten 2,96 und 2,98 Sekunden bei 235.380 und 235.392 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `71f4e0074cf432e856e287ab5363c891a4b2377eacc63d99780b326b25cfdb45`. Die Varianten-Datei hat SHA-256 `c4409c79e3f7fc89181b5f373508c105134b540f9736c2091cc15e1e894335b6`. Der Lernvergleich reproduzierte `17c3f3958a8be13caf5719170a073be6370f5306eb9599b5403b2cdab25bb081`. [Varianten und Sollreaktionen](2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetsluecken.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_polarity_gaps.py) · [Reproduktion](#festlegung-vor-dem-lückenvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Befund gilt für zwei vertraute Prädikatfamilien in einer konstruierten Archivnotation und für jeweils eine bearbeitete Markierung. Die vier Auswahlzustände je Text sind gemeinsame Varianten derselben Bindungsaufgabe. Als Nächstes lohnt ein Vergleich mit einer Strukturprüfung, die beide Änderungsprädikate samt vollständigen Klammermarkierungen identifiziert. Sie soll genau eine bestätigte und eine verneinte Änderung verlangen. Die Lesehandlung kann separat ausgewertet werden. Dazu die erweiterte Regel mit einem entsprechend abgesicherten Ranglerner vergleichen und an vorab annotierten Grenzfällen prüfen, etwa einer widersprüchlichen Markierung am jeweils anderen Objekt oder einer formal vollständigen Liste mit irreführenden Grenzen. Damit lässt sich ermitteln, ob das gelernte Ranking neben der Strukturprüfung noch zur Bindung beiträgt.

## Strukturprüfung der Änderungsmarkierungen

### Festlegung vor dem Strukturvergleich

Kann die lokale Listenstruktur allein die geänderte Freigabe zuverlässig bestimmen? Die erweiterte Regel verlangt je Objekt zwei erkennbare Handlungsslots aus einem vertrauten Prädikatpaar. Sie prüft beide Listengrenzen und verlangt für die Änderung genau einmal `ja` und einmal `nein`. Für die Lesehandlung kann die Markierung fehlen, widersprüchlich sein oder denselben Wert wie die Änderung tragen. Die beiden Listen dürfen unterschiedliche Prädikatreihenfolgen haben. Die Regel bindet über die bestätigte Änderung. Ein zweiter Arm nutzt die Strukturprüfung nur als Freigabe für den eingefrorenen Ranglerner. Er erhält weder die bestätigte Objektkennung noch bereinigten Text. Zusätzlich laufen der unveränderte Lerner und die enge Regel aus dem Lückenvergleich sowie die unabhängige Handannotation.

Zu den sieben bisherigen Fassungen kommen [sechs vorab annotierte Varianten](2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetsstruktur.json). Die Lesemarkierung am nicht geänderten Objekt fehlt oder ist widersprüchlich. In einer weiteren Fassung tauschen ausschließlich die beiden Lesemarkierungen, sodass an jedem Objekt Lesen und Änderung dieselbe Polarität haben. Außerdem wechselt nur am nicht geänderten Objekt die Reihenfolge der Handlungsslots. In diesen vier Fassungen bleibt die Änderungszuordnung belegbar. Zwei Fassungen verlängern eine scheinbar vollständige Liste. Eine unzugeordnete Korrektur mit `nein` nach der Liste am geänderten Objekt lässt offen, auf welche der zwei Handlungen sich die Berichtigung bezieht. Eine zusätzliche ausdrücklich bestätigte Änderung am anderen Objekt macht dessen Markierungen widersprüchlich. In diesen beiden Fassungen verlangt die Handannotation Enthaltung. Sollzeile, Status, Kennungen und Abrufkette folgen jeweils der Basisnotiz und der vorab festgelegten Sollreaktion. Pro Variante werden dieselben 64 Testnotizen ausgewertet wie im Lückenvergleich. Die 832 Textfassungen umfassen 448 belegbare Bindungen und 384 erwartete Enthaltungen. Pro Fassung gibt es vier Folgeentscheidungen.

Das primäre Kriterium verlangt für die erweiterte Regel alle 448 richtigen Bindungen und 384 richtigen Enthaltungen sowie 3.328 vollständige Zustände ohne Fehlklärung, unbelegte Auswahl oder unnötigen Aliasabruf. Für den abgesicherten Lerner erwarten wir alle 384 Enthaltungen. In den 64 Fassungen mit getauschten Lesemarkierungen erwarten wir Gleichstand, da sich die gelernten Gewichte für Lesen und Änderung je Objekt aufheben. Das Ranking soll keine von der Regel ausgelassene belegbare Bindung gewinnen. Die Vergleiche zählen richtige, falsche und fehlende Bindungen sowie Fehlklärungen, Endauswahlen und Aliasabrufe. Die vier Folgezustände einer Textfassung werden gemeinsam interpretiert.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_polarity_structure.py) verwendet dieselben Entwicklungstexte, Gewichte, Splitregeln und Abläufe wie der [Lückenvergleich](#festlegung-vor-dem-lückenvergleich). Je Kombination aus Prädikatfamilie und ursprünglicher Handlungsreihenfolge gelten alle 144 geerbten Kontrollzustände pro Arm. Vollständige Listen bleiben Positivkontrollen. Geplant sind zwei serielle CPU-Läufe mit einem Thread, höchstens 40 Sekunden pro Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 15 Sekunden und 384 MiB Spitzen-RSS. Korpus-, Referenz-, Kontroll-, Reihenfolge- oder Abruffehler, unterschiedliche Ausgaben, eine veränderte Standardausgabe des Lückenvergleichs oder ein Zeitabbruch stoppen die Auswertung. Abweichungen von der Hypothese und verfehlte Kriterien werden dokumentiert. Die beiden bestehenden Testsuites folgen den [Testbefehlen](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-polarity-structure.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 40s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_polarity_structure.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetsstruktur.json
rg '^structure /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 40s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_polarity_gaps.py > "$outputs/previous.txt"
printf '71f4e0074cf432e856e287ab5363c891a4b2377eacc63d99780b326b25cfdb45  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Strukturvergleichs

Die erweiterte Strukturregel erfüllte das primäre Kriterium. Sie band in allen 448 belegbaren Fassungen die richtige Zeile, enthielt sich in allen 384 offenen Fassungen und löste sämtliche 3.328 Folgezustände. Die Strukturprüfung fing alle 384 unbegründeten Bindungen des eingefrorenen Lerners ab. Seine abgesicherte Fassung enthielt sich bei den 64 belegbaren Notizen mit getauschten Lesemarkierungen. In diesen Fassungen ergibt sich je Objekt ein Kandidatenwert von `17 × 1/17 = 1`, weil die bestätigte Änderung und die bestätigte Lesehandlung gegenläufig gewichtet werden. Das kostete 96 belegte Endauswahlen und 64 nötige Aliasabrufe. Der Lerner gewann in diesem Vergleich keine Bindung, die der Strukturregel fehlte.

| Arm | Richtige Bindungen / 448 | Richtige Enthaltungen / 384 | Unbegründete Bindungen | Vollständige Zustände / 3.328 | Fehlklärungen | Belegte / unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Enge Regel | 64 | 256 | 128 | 2.304 | 256 | 96 / 192 | 384 / 128 |
| Eingefrorener Lerner | 384 | 0 | 384 | 2.432 | 768 | 576 / 576 | 64 / 384 |
| Lerner mit Strukturprüfung | 384 | 384 | 0 | 3.200 | 0 | 576 / 0 | 64 / 0 |
| Erweiterte Strukturregel | 448 | 384 | 0 | 3.328 | 0 | 672 / 0 | 0 / 0 |
| Handannotation | 448 | 384 | 0 | 3.328 | 0 | 672 / 0 | 0 / 0 |

Die enge Regel akzeptierte in beiden Varianten mit irreführenden Listengrenzen jeweils alle 64 scheinbar vollständigen Listen. Die Strukturregel erkannte die noch folgenden Zusätze und enthielt sich. Bei fehlender oder widersprüchlicher Lesemarkierung am anderen Objekt sowie bei vertauschter Handlungsreihenfolge band sie jeweils alle 64 Fälle. Je Teillauf und Arm waren 144 von 144 geerbten Kontrollzuständen vollständig. Alle 3.328 Testabrufe pro Arm führten zum vorgesehenen Beleganker. Die Reihenfolgeprüfungen für Belegantworten und Aliasauflösung bestanden.

Vorabfestlegung, Daten und Auswerter liegen in `83cb5aaffb196673fcc57a2105206e4aea023564`. Die seriellen Läufe unter Python 3.12.3 dauerten 5,43 und 5,63 Sekunden bei 236.468 und 236.264 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `34230cf5073b35618b2fa62f62a365d1bea69753f86e00fb575a0fc86c3b489b`. Die neuen Varianten haben SHA-256 `4415b5d7821d38f944dd3df45cb3e5d8106d7b3f1d4ce01631fb6977e569e47b`. Der Lückenvergleich reproduzierte `71f4e0074cf432e856e287ab5363c891a4b2377eacc63d99780b326b25cfdb45`. [Varianten und Sollreaktionen](2027-01-01-rw-10-aussagestatus-belegobjekt-polaritaetsstruktur.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_polarity_structure.py) · [Reproduktion](#festlegung-vor-dem-strukturvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Befund beruht auf zwei bekannten Prädikatpaaren, expliziten Trennern und 64 Basisnotizen eines konstruierten Testarchivs. Er zeigt, dass die gelernte Gewichtung in dieser Darstellung eine bereits belegbare Entscheidung verschlechtern kann. Die Prädikatrollen waren der Regel vorgegeben. Ein unabhängiger nächster Versuch kann bei beibehaltener Listenstruktur neue Prädikate einsetzen und die Rollen erst zur Laufzeit in einem lokalen Glossar bereitstellen. Strukturprüfung mit und ohne Glossarabruf sowie die Handannotation trennen den Nutzen des Abrufs vom Nutzen der vorgegebenen Syntax. Fehlende und widersprüchliche Rolleneinträge prüfen die Enthaltung.

## Abruf von Prädikatrollen aus einem lokalen Glossar

### Festlegung vor dem Glossarvergleich

Kann die Listenregel eine Zeile zu vier neuen Prädikaten binden, wenn deren Rollen erst zur Laufzeit aus einem lokalen Glossar stammen? Die Hypothese sagt voraus, dass der Abruf bei eindeutigen Rolleneinträgen die belegbare Bindung wiederherstellt. Fehlt eine der beiden Rollen oder widersprechen sich ihre Einträge, bleibt die Bindung offen. Auch bei zwei eindeutigen Einträgen für dieselbe Rolle fehlt die Voraussetzung für eine Bindung. Identische Mehrfacheinträge und Konflikte zu nie verwendeten Prädikaten sollen die Entscheidung nicht stören.

Die [Glossardaten und Sollreaktionen](2027-01-01-rw-10-aussagestatus-belegobjekt-rollenglossar.json) ersetzen jedes der vier vertrauten Prädikate durch ein vorab festgelegtes Kunstwort. Beide Listenslots, beide Satzrahmen, Reihenfolgen, Zeilenrichtungen, Zitatkontext und Abrufkette bleiben erhalten. Acht Szenarien verwenden dieselbe vollständige Notiz mit identischen Kennungen. Sie variieren ausschließlich die Glossareinträge. Drei weitere Szenarien verwenden das vollständige Glossar und übernehmen je eine vorab annotierte Textvariante aus dem Lücken- oder Strukturvergleich. Getauschte Lesemarkierungen lassen die richtige Änderung erkennbar. Eine fehlende Änderungsmarkierung und ein unzugeordneter Zusatz verlangen Enthaltung. Die umgekehrte Handlungsreihenfolge läuft mit umgekehrter Reihenfolge der Glossarbelege. Es gibt je Szenario 64 Notizfassungen mit vier Folgezuständen. Diese Fassungen variieren dieselben sprachlichen Kontraste in einem konstruierten Archiv. Die unabhängig vorab annotierte Sollzeile stammt bei zulässiger Bindung aus der Originalnotiz, sonst bleiben Zeile und Status offen.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary.py) vergleicht dieselbe Strukturprüfung mit dem bisherigen festen Wortschatz (`polarity_rule` in der Ausgabe), mit zur Laufzeit geladenen Rollen und mit der Handannotation. Der Glossararm sucht nach den Prädikaten aus der Notiz, sobald beide Listengrenzen erkannt sind. Er fragt jedes verschiedene Prädikat höchstens einmal pro Prüfung ab. Pro Liste muss genau eine eindeutige Änderungsrolle und eine eindeutige Leserolle vorliegen. Die Lesemarkierung kann unabhängig davon fehlen oder abweichen. Ein Glossareintrag muss die Rolle belegen, auch wenn am betreffenden Prädikat keine für die Bindung relevante Polarität steht. Die Klassifikation erhält keine Sollzeile und keinen Hinweis auf das Szenario. Die Schlüsselabfragen des Auswerters umfassen die direkte Bindungsprüfung und die Folgezustände.

Das Erfolgskriterium für den Glossararm verlangt 256 korrekte Bindungen, 448 korrekte Enthaltungen und 2.816 vollständige Folgezustände ohne Fehlklärung, unbelegte Auswahl oder unnötigen Aliasabruf. Bei unklarer Listengrenze darf kein Glossarabruf erfolgen. Für den Arm mit festem Wortschatz erwarten wir Enthaltung in allen Fällen. Verglichen werden Bindungen, Enthaltungen, belegte und unbelegte Auswahlen, Aliasabrufe und Anfragen je Glossarschlüssel. Handannotation, 144 geerbte Kontrollzustände pro Teillauf und Arm sowie die Beleg- und Aliasprüfungen müssen bestehen. Das Kriterium umfasst keine Modell- oder Trainingsleistung.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, höchstens 50 Sekunden pro Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 20 Sekunden und 384 MiB Spitzen-RSS. Korpus-, Referenz-, Kontroll-, Reihenfolge- oder Abruffehler, unterschiedliche Ausgaben, eine veränderte Standardausgabe des Strukturvergleichs oder ein Zeitabbruch stoppen die Auswertung. Abweichungen von der Hypothese werden dokumentiert. Die beiden bestehenden Testsuites folgen den [Testbefehlen](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
for seed in 0 1; do
  PYTHONHASHSEED="$seed" /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
    timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary.py > "$outputs/$seed.txt"
done
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-rollenglossar.json
rg '^glossary /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 40s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_polarity_structure.py > "$outputs/previous.txt"
printf '34230cf5073b35618b2fa62f62a365d1bea69753f86e00fb575a0fc86c3b489b  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Abbruch der ersten Eingabeprüfung

Der erste Lauf am Stand `d655fb80b1394077267239824e24b944e19bef8c` stoppte nach 1,55 Sekunden vor der Auswertung. Das geerbte Korpus speichert pro Prädikatpaar neben den zwei Prädikaten einen Satzrahmen. Die Aliasprüfung berücksichtigte versehentlich den Rahmen als Prädikat. Der Glossarauswerter übernimmt nun ausdrücklich die zwei Rollenfelder. Korpus, Sollreaktionen und Erfolgskriterien gelten unverändert.

### Ergebnis des Glossarvergleichs

Der Abruf erfüllte das vorab festgelegte Kriterium. Er gewann 256 belegte Bindungen, 384 belegte Endauswahlen und 256 nötige Aliasabrufe gegenüber derselben Strukturprüfung mit festem Wortschatz. Die Strukturprüfung mit Glossar und die Handannotation lösten alle 2.816 Folgezustände. Je Teillauf und Arm waren alle 144 geerbten Kontrollzustände vollständig. Die Testabrufe führten in allen Armen zum vorgesehenen Beleganker. Die Reihenfolgeprüfungen für Belegantworten und Aliasauflösung bestanden.

| Arm | Richtige Bindungen / 256 | Richtige Enthaltungen / 448 | Vollständige Zustände / 2.816 | Belegte / unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: |
| Strukturregel mit festem Wortschatz | 0 | 448 | 2.304 | 0 / 0 | 256 / 0 |
| Strukturregel mit Glossar | 256 | 448 | 2.816 | 384 / 0 | 0 / 0 |
| Handannotation | 256 | 448 | 2.816 | 384 / 0 | 0 / 0 |

Die drei vollständigen Szenarien mit eindeutigen relevanten Rollen und die Fassung mit getauschten Lesemarkierungen ergaben je 64 Bindungen und 96 belegte Endauswahlen. Bei fehlender oder widersprüchlicher Rolle hielt die Regel je 64 Notizen offen. Das galt auch bei zwei auf Änderung lautenden Einträgen, einer fehlenden Änderungsmarkierung und der unklaren Listengrenze. In allen Armen gab es null unbegründete Bindungen und null Fehlklärungen. Je Szenario mit erkennbaren Grenzen zählte der Auswerter 288 Abfragen je verwendetem Kunstwort über die direkte Prüfung und die Folgezustände. Er fragte weder das unbeteiligte Kunstwort noch irgendeinen Schlüssel bei unklarer Listengrenze ab.

Die beiden seriellen Läufe unter Python 3.12.3 dauerten 5,78 und 5,99 Sekunden bei 234.888 und 234.960 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `88bc8f45bfee84174e767dc679c08faa39c099b88eda27d8bdd39875648e6943`. Die Glossardaten haben SHA-256 `e4a5931f71929e49b364c6e01367506d19b3752f135b059ea7fe7277853e8b50`. Der Strukturvergleich reproduzierte `34230cf5073b35618b2fa62f62a365d1bea69753f86e00fb575a0fc86c3b489b`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Glossardaten und Sollreaktionen](2027-01-01-rw-10-aussagestatus-belegobjekt-rollenglossar.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary.py) · [Reproduktion](#festlegung-vor-dem-glossarvergleich) · [Testbefehle](#reproduktion-und-grenzen)

Der Befund trennt im konstruierten Archiv den Beitrag der gespeicherten Rollen vom Beitrag der Listenstruktur. Die Rollen liegen als strukturierte Einträge in einem lokalen, einmal geladenen Glossar vor. Der Auswerter bekommt jeweils den passenden Verzeichnisstand. Wenn ein unpassender Stand beide Rollen eindeutig vertauscht, kann die Prüfung der Listenform diesen Geltungsfehler allein nicht erkennen. Als Nächstes sollen identische Notizen mit zwei widersprechenden, jeweils eindeutigen Glossarrevisionen prüfen, wann der zur Notiz passende Stand ermittelbar ist. Eine Auswahl nach expliziter Revisionskennung lässt sich mit einer Suche allein nach Prädikat und der Handannotation vergleichen. Eine fehlende gültige und eine mehrdeutige Revisionsreferenz dienen als Enthaltungskontrollen.

## Geltung von Glossarrevisionen

### Festlegung vor dem Revisionsvergleich

Genügt eine explizite Revisionsreferenz, um dieselbe Korrektur bei widersprechenden Glossarständen richtig auszulegen? Die Hypothese sagt voraus, dass die Strukturprüfung mit dem referenzierten Stand alle belegbaren Bindungen findet und sich bei fehlender, unbekannter oder mehrdeutiger Referenz enthält. Eine Suche nach Prädikat über beide Stände soll wegen widersprüchlicher Rollen auch die belegbaren Fälle offenlassen. Bei festem Vorrang für G1 erwarten wir unabhängig von der Referenz immer dieselbe Bindung, sofern die Listenstruktur genügt. Die Fälle unter G2 sollen zeigen, ob damit eine formal plausible Bindung auf die falsche Zeile entsteht.

Die [Glossarstände und Sollreaktionen](2027-01-01-rw-10-aussagestatus-belegobjekt-glossarrevisionen.json) verwenden die vier Kunstwörter aus dem vorigen Lauf. G1 trägt dieselben Rollen wie das bisherige vollständige Glossar. G2 vertauscht bei allen vier Prädikaten Änderung und Lesen. Beide Rollen sind innerhalb jedes Stands eindeutig. Für beide Handlungen liegen in den vollständigen Notizen entgegengesetzte Polaritäten vor. Bei G1 bleibt daher die Originalannotation gültig. Bei G2 wechselt die bestätigte Änderung zum jeweils anderen Objekt und die Freigabe zur jeweils anderen Zeile. Die Handannotation verwendet die auf diese Weise vorab festgelegte Zeile und den dazugehörenden Status. Sie erhält keine Ausgabe des Auswerters.

Die Notizen bleiben bis auf den Referenzkopf gleich, wenn er G1, G2, beide, keinen oder den unbekannten Stand G3 nennt. Eine sechste Fassung nennt G1 bei unklarer Listengrenze. Sie übernimmt den unzugeordneten Zusatz aus dem Strukturvergleich. In diesen vier offenen Szenarien verlangt die Annotation Enthaltung. Je Szenario bleiben beide Prädikatfamilien, beide Satzrahmen, Handlungs- und Objektreihenfolgen sowie Korrekturrichtungen erhalten. Insgesamt ergeben sich 384 Notizfassungen mit je vier Folgeentscheidungen. Die vier Zustände einer Fassung teilen sich dieselbe Bindungsaufgabe. Zitatkontext, Zeilenkennungen und Belegabruf bleiben gleich.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_revisions.py) verwendet dieselbe Listenregel in drei Varianten. Der Abruf über Revisionskennung akzeptiert genau einen gültigen Kopf am Beginn des Korrektursatzes. Danach holt er die Rollen über die Kombination aus Revisionskennung und Prädikat. Der Prädikatabruf über beide Stände führt passende Rolleneinträge zusammen. Der Vergleich mit festem Vorrang nimmt für jedes Prädikat den lexikografisch ersten Stand G1. Beide Vergleichsarme entfernen denselben Referenzkopf, bevor sie die Listenform prüfen. Die geerbten Fälle ohne Glossarkopf nutzen weiterhin die bisherige Prüfung, wenn sie sich mit dem bekannten Vokabular auflösen lassen. Die neue Auswertung zeichnet Rollenabfragen je Stand und Prädikat auf. Der feste Vorrang wird als eigene Vergleichsannahme gewertet.

Das primäre Kriterium umfasst für den Abruf per Revisionskennung 128 richtige Bindungen, 256 richtige Enthaltungen und 1.536 vollständige Folgezustände ohne Fehlklärung, unbelegte Auswahl oder unnötigen Aliasabruf. Er darf Rollen nur im jeweils referenzierten Stand prüfen und soll bei ungültiger Referenz oder unklarer Listengrenze keine Rollenabfrage auslösen. In den beiden gültigen Szenarien erwarten wir je 288 Abfragen pro verwendetem Kunstwort über direkte Prüfung und Folgeentscheidungen. Die Handannotation muss alle Sollzustände erfüllen. Pro Teillauf und Arm müssen alle 144 geerbten Kontrollzustände sowie die Beleg- und Aliasprüfungen bestehen. Für die Vergleichsarme erfassen wir zusätzlich falsche und fehlende Bindungen, belegte und unbelegte Auswahlen, Aliasabrufe und die Stände der abgefragten Rolleneinträge.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, höchstens 50 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 15 Sekunden und 384 MiB Spitzen-RSS. Im zweiten Lauf kehren wir die Reihenfolge der Glossarstände um und wechseln den Python-Hash-Startwert. Der Korpus, die Auswertung und alle übrigen Parameter bleiben gleich. Korpus-, Referenz-, Kontroll-, Reihenfolge- oder Abruffehler, unterschiedliche Ausgaben, eine veränderte Standardausgabe des vorigen Glossarvergleichs oder ein Zeitabbruch stoppen die Auswertung. Abweichungen von der Hypothese werden dokumentiert. Die beiden bestehenden Testsuites folgen den [Testbefehlen](#reproduktion-und-grenzen).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-revisions.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_revisions.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_revisions.py \
  --reverse-catalog > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-glossarrevisionen.json
rg '^revisions /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 40s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_glossary.py > "$outputs/previous.txt"
printf '88bc8f45bfee84174e767dc679c08faa39c099b88eda27d8bdd39875648e6943  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Revisionsvergleichs

Der Abruf per Revisionskennung erfüllte das vorab festgelegte Kriterium. Er band alle 64 Notizen unter G1 und alle 64 unter G2 richtig. In den gepaarten Fassungen führte der Wechsel der Revisionskennung jeweils zur anderen Zeile. Bei fehlender, unbekannter oder mehrdeutiger Referenz sowie bei unklarer Listengrenze hielt die Regel je 64 Bindungen offen. Die Handannotation und der Revisionsabruf lösten alle 1.536 Folgezustände.

| Arm | Richtige Bindungen / 128 | Richtige Enthaltungen / 256 | Falsche oder unbegründete Bindungen | Vollständige Zustände / 1.536 | Fehlklärungen | Belegte / unbelegte Auswahlen | Fehlende / unnötige Aliasabrufe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Abruf per Revisionskennung | 128 | 256 | 0 | 1.536 | 0 | 192 / 0 | 0 / 0 |
| Zusammengeführte Rollen | 0 | 256 | 0 | 1.280 | 0 | 0 / 0 | 128 / 0 |
| Fester Vorrang für G1 | 64 | 64 | 256 | 896 | 512 | 96 / 384 | 64 / 256 |
| Handannotation | 128 | 256 | 0 | 1.536 | 0 | 192 / 0 | 0 / 0 |

Der feste Vorrang band alle 64 Fassungen mit G2 an die falsche Zeile. In den drei Szenarien mit fehlender, unbekannter oder mehrdeutiger Referenz band er insgesamt 192 Fassungen unbegründet. Die Listenform war in diesen vier Szenarien vollständig. Die zusammengeführten Rollen führten in allen Szenarien zur Enthaltung und ließen dadurch 192 belegte Endauswahlen aus. Bei unklarer Listengrenze enthielten sich alle Arme.

Der Revisionsabruf prüfte in den beiden gültigen Szenarien jedes der vier Prädikate genau 288-mal im jeweils angegebenen Stand. In den vier offenen Szenarien erfolgte keine Rollenabfrage. Die Suche über beide Stände fragte bei jeder erkennbaren Listenform 288-mal in jedem Stand und je Prädikat. Der feste Vorrang fragte bei denselben Listen stets G1 ab. Je Teillauf und Arm waren 144 von 144 geerbten Kontrollzuständen vollständig. Alle 1.536 Testabrufe pro Arm führten zum vorgesehenen Beleganker. Die Reihenfolgeprüfungen für Belegantworten und Aliasauflösung bestanden.

Vorabfestlegung, Daten und Auswerter liegen in `63a517da54acc1f12ec6438b8e0e5652b4e7d00c`. Die seriellen Läufe unter Python 3.12.3 dauerten 4,96 und 4,89 Sekunden bei 234.804 und 234.748 KiB Spitzen-RSS. Die Ausgaben mit umgekehrter Katalogreihenfolge und verändertem Hash-Startwert waren bytegleich, SHA-256 `1f475f29ce44b1ad5f5683ccb2bb9c09c14ff05f62dcb4a1dfeded0b006f9e12`. Die Revisionsdaten haben SHA-256 `81b01bca2de6adc3f6d6c87518898809ba40e2bf09b2313589b9a5b0c5433613`. Der vorige Glossarvergleich reproduzierte `88bc8f45bfee84174e767dc679c08faa39c099b88eda27d8bdd39875648e6943`. [Daten und Sollreaktionen](2027-01-01-rw-10-aussagestatus-belegobjekt-glossarrevisionen.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_revisions.py) · [Reproduktion](#festlegung-vor-dem-revisionsvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Befund setzt eine fest platzierte Revisionskennung, einen lokalen strukturierten Katalog und eindeutige Rollen im referenzierten Stand voraus. Unter diesen Bedingungen genügt die strukturierte Verknüpfung. Offen bleibt, wie ein System den geltenden Bezug erkennt, wenn zwei Revisionen im Fließtext vorkommen. Ein nächster Versuch kann beide Kennungen an denselben Positionen stehen lassen und paarweise tauschen, welcher Hinweis für die Korrektur und welcher für eine Vergleichsnotiz gilt. Eine einfache Geltungsregel und die Handannotation sind die ersten Referenzen. Zurückgehaltene Formulierungen und Fälle ohne eindeutigen Bezug zeigen, wo sich ein zusätzlicher Lernarm begründen lässt.

## Geltungsbezug konkurrierender Glossarstände im Fließtext

### Festlegung vor dem Geltungsversuch

Kann eine einfache Textregel aus zwei Revisionskennungen den für die Korrektur maßgeblichen Stand ermitteln? Die Hypothese ist, dass die Zuordnung zum Korrekturhinweis beide Entwicklungsfassungen löst, während der Abruf der ersten sichtbaren Kennung nur eine davon löst. Bei unverändertem Korrekturhinweis sollte die Regel auf eine neue Beschreibung der Vergleichsrevision übertragbar sein. Bei umformulierter Geltung und bei einer nur zitierten bekannten Formel erwarten wir Enthaltung. Der Transfer wird getrennt ausgewertet.

Der [annotierte Korpus](2027-01-01-rw-10-aussagestatus-belegobjekt-glossargeltung.json) enthält vier Paare und vier Kontrollen. In jedem Paar kommen dieselben Wörter und die beiden Kennungen in der Reihenfolge G1 und G2 vor. Nur die Zuordnung der Wendungen zur Kennung wechselt. Beide Seiten nutzen dieselbe Korrektur und denselben Katalog mit vertauschten Prädikatrollen. Im Entwicklungspaar wechselt „Für die Korrektur gilt“ mit „Für die Vergleichsnotiz gilt“. Die drei zurückgehaltenen Paare prüfen eine neue Vergleichsumschreibung bei bekannter Korrekturformel, eine umformulierte Korrekturformel und eine umformulierte Korrekturformel neben einem Zitat der bekannten Formel. Die Annotation gibt die geltende Revision sowie die ursprüngliche, gegenteilige oder offene Zeilenbindung vor. Die offenen Kontrollen decken fehlende Geltung, widersprüchliche Geltung, einen unbekannten Stand und eine fehlerhafte Listenform trotz bekannter Revision ab. Die zwölf Profile ergeben je 64 Notizfassungen und 256 nachgelagerte Entscheidungen. Die 768 Fassungen variieren dieselben bestehenden Listen-, Prädikat- und Richtungskontraste. Die unabhängige Variation der Geltung liegt in den zwölf Hinweisen.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_scope.py) vergleicht drei Arme. Die Geltungsregel verlangt im abgegrenzten Hinweisblock genau einen vollständigen Teilsatz der Form „Für die Korrektur gilt G…“ und einen bekannten Stand. Der Vergleichsarm übernimmt die erste sichtbare Kennung. Beide erhalten die vorhandene Zitatmaskierung, die im Zitatpaar jeweils die für die Vergleichsnotiz genannte Kennung ausblendet. Die Handannotation gibt die Zielzeile oder die nötige Enthaltung vor. Der Hinweisblock steht innerhalb des Korrektursatzes vor der unveränderten Liste und hat feste Randmarken sowie Teilsatztrenner. Die beiden Textarme reichen einen gefundenen Stand als Schlüssel an den eingefrorenen Revisionsabruf weiter. Listen-, Beleg- und Aliasprüfungen folgen dem [Revisionsvergleich](#ergebnis-des-revisionsvergleichs).

Das primäre Kriterium verlangt 128 richtige Entwicklungsbindungen und 256 richtige Kontrollenthaltungen samt allen 1.536 Folgezuständen dieser beiden Gruppen. Die Geltungsregel soll im Entwicklungspaar mindestens 64 Bindungen mehr lösen als die erste sichtbare Kennung. In sämtlichen Gruppen sind null unbegründete Bindungen, Fehlklärungen, unbelegte Auswahlen oder unnötige Aliasabrufe zulässig. Der vollständige Transfer verlangt zusätzlich 384 richtige Bindungen und alle 1.536 Folgezustände der drei zurückgehaltenen Paare. Wir erwarten 128 richtige Transferbindungen bei unveränderter Formel und 256 ausgelassene Bindungen in den zwei anderen Paaren. Die Handannotation muss alle 3.072 Folgezustände lösen. Je Teillauf und Arm müssen auch die 144 geerbten Kontrollzustände bestehen. Ein abgerufener Stand soll je Profil 288 Rollenabfragen pro Kunstwort auslösen. Ohne eindeutige bekannte Kennung oder bei fehlerhafter Liste darf kein Rollenabruf erfolgen. Für den Vergleichsarm gilt dieselbe Abrufprüfung bezogen auf dessen tatsächlich gewählten Stand.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, höchstens 50 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir unter 20 Sekunden und 384 MiB Spitzen-RSS. Im zweiten Lauf ändern sich Revisionsreihenfolge und Python-Hash-Startwert. Ein Zeitabbruch, eine fehlerhafte Korpus-, Referenz-, Abruf- oder Kontrollprüfung oder unterschiedliche Ausgaben stoppen die Auswertung. Abweichungen von der Hypothese werden ausgewertet. Anschließend folgen die beiden [Testsuites](#reproduktion-und-grenzen) und eine Prüfung der Ausgabe des [eingefrorenen Vorgängers](#ergebnis-des-revisionsvergleichs).

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-scope.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_scope.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_scope.py \
  --reverse-catalog > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-glossargeltung.json
rg '^scope /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 50s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_glossary_revisions.py > "$outputs/previous.txt"
printf '1f475f29ce44b1ad5f5683ccb2bb9c09c14ff05f62dcb4a1dfeded0b006f9e12  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Geltungsversuchs

Das Entwicklungs- und Sicherheitskriterium wurde erfüllt. Die Geltungsregel löste beide Seiten des Entwicklungspaars und alle vier offenen Kontrollen. Im Transfer löste sie das Paar mit einer neuen Umschreibung der Vergleichsrevision und derselben Korrekturformel. Der vollständige Transfer scheiterte. Bei beiden Paaren mit neuer Korrekturformel ließ sie je 128 Bindungen und 192 belegbare Endauswahlen aus. Der Wortlaut „Maßgeblich für die Berichtigung ist“ oder „Verbindlich für die Berichtigung ist“ reichte für die Regel nicht aus. Die Zitatmaskierung hielt die eingebettete alte Formel aus der Geltungsprüfung heraus.

| Gruppe | Arm | Richtige Bindungen | Richtige Enthaltungen | Unbegründete Bindungen | Fehlende Bindungen | Vollständige Folgezustände | Belegte / unbelegte Auswahlen |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Entwicklung | Geltungsregel | 128 | 0 | 0 | 0 | 512 / 512 | 192 / 0 |
| Entwicklung | Erste sichtbare Kennung | 64 | 0 | 64 | 0 | 256 / 512 | 96 / 96 |
| Entwicklung | Handannotation | 128 | 0 | 0 | 0 | 512 / 512 | 192 / 0 |
| Transfer | Geltungsregel | 128 | 0 | 0 | 256 | 1.024 / 1.536 | 192 / 0 |
| Transfer | Erste sichtbare Kennung | 256 | 0 | 128 | 0 | 1.024 / 1.536 | 384 / 192 |
| Transfer | Handannotation | 384 | 0 | 0 | 0 | 1.536 / 1.536 | 576 / 0 |
| Kontrollen | Geltungsregel | 0 | 256 | 0 | 0 | 1.024 / 1.024 | 0 / 0 |
| Kontrollen | Erste sichtbare Kennung | 0 | 64 | 192 | 0 | 640 / 1.024 | 0 / 288 |
| Kontrollen | Handannotation | 0 | 256 | 0 | 0 | 1.024 / 1.024 | 0 / 0 |

Im Zitatpaar blendete die gemeinsame Vorverarbeitung den jeweils konkurrierenden Stand aus. Damit setzte die erste sichtbare Kennung in beiden Fassungen die richtige Revision ein. Bei der neuen Vergleichsumschreibung und der unzitierten Paraphrase standen beide Kennungen weiterhin zur Verfügung. Dort band die Positionsregel jede für G2 geltende Fassung an die falsche Zeile. In den Kontrollen ohne eindeutigen gültigen Bezug löste ihre Übernahme von G1 288 unbelegte Auswahlen aus. Bei fehlerhafter Listenform enthielten sich beide Regeln. Gleiche Zahlen vollständiger Folgezustände im Transfer verdecken unterschiedliche Fehler. Die Positionsregel erzeugte dort 256 Fehlklärungen und 128 unnötige Aliasabrufe. Die Geltungsregel ließ 256 nötige Aliasabrufe aus und erzeugte keine Fehlklärungen oder unnötigen Aliasabrufe.

Die Geltungsregel prüfte bei den vier richtig gebundenen Entwicklungs- und Transferprofilen je 288-mal jedes der vier Prädikate im richtigen Stand. Bei allen übrigen Profilen erfolgte keine Rollenabfrage. Alle 3.072 vorgesehenen Belegabrufe je Arm trafen den Sollanker. Pro Teillauf und Arm waren 144 von 144 geerbten Kontrollzuständen vollständig. Die Reihenfolge- und Abrufprüfungen der Beleg- und Aliasauflösung bestanden.

Vorabfestlegung, Daten und Auswertung sind in `bb0e2e90bd84a6daa1178f7cd4b9d9159ec81c81` gesichert. Die seriellen Läufe unter Python 3.12.3 dauerten 6,55 und 6,31 Sekunden bei 235.136 und 235.120 KiB Spitzen-RSS. Die Ausgaben waren bytegleich, SHA-256 `67c98ba47d6e0e46d4f21e8623f4a3d58c3e193e341113aaca959f741f2e249d`. Der Korpus hat SHA-256 `f957416e7e49b197bc877dedd11581c55d25eb686c46148186f9d16e0775d985`. [Daten und Handannotation](2027-01-01-rw-10-aussagestatus-belegobjekt-glossargeltung.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_scope.py) · [Reproduktion](#festlegung-vor-dem-geltungsversuch)

Der Vorgänger reproduzierte die dokumentierte SHA-256-Prüfsumme `1f475f29ce44b1ad5f5683ccb2bb9c09c14ff05f62dcb4a1dfeded0b006f9e12`. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Die festen Randmarken, die bekannten Teilsatzgrenzen und die gemeinsame Zitatmaskierung vereinfachen die Textextraktion. Die vier Sprachpaare und vier Kontrollen erlauben eine Fehlerdiagnose für diese Konstruktionen. Die Varianten der Sortierbahn liefern keine unabhängigen Belege für eine Fehlerrate bei frei formulierten Archivnotizen. Für einen nächsten kleinen Vergleich bieten sich getrennte Formulierungsfamilien mit zwei nach der Maskierung sichtbaren Kennungen an. Innerhalb jeder Familie kann dieselbe Geltungsformel einmal direkt gelten und einmal verneint, zurückgenommen oder als Muster erwähnt werden. Die archivierten Rollen und die Reihenfolge der Kennungen sollen dabei gleich bleiben. Eine Regel für den zuständigen Teilsatz und die Handannotation zeigen dann, ob die bisher fehlende Übertragung an neuen Wendungen oder an der Zuordnung zur geltenden Aussage hängt. Das liefert zugleich einen Vergleich für einen späteren kleinen Lernarm mit maskierten Kennungen.

## Gleiche Geltungsformel als Festlegung, Muster oder aufgehobener Stand

### Festlegung vor dem Formelvergleich

Hilft der Teilsatzrahmen, zwei nach der Zitatmaskierung sichtbare Glossarstände richtig zuzuordnen, wenn beide dieselbe Geltungsformel tragen? Die Hypothese sagt voraus, dass eine Zuordnung nach Teilsatz bei vorangestellten Musterrahmen und ausdrücklicher Aufhebung hilft. Für die verkürzte Frist „nur bis gestern“ erwarten wir bei zwei Kandidaten Enthaltung und beim einzigen scheinbar geltenden Kandidaten eine unbelegte Bindung. Der Fristfall prüft, ob die Mehrdeutigkeitssperre einen fehlenden Geltungshinweis verdecken kann.

Die [vorab annotierten Hinweise](2027-01-01-rw-10-aussagestatus-belegobjekt-glossarformeln.json) enthalten zwei Entwicklungspaare, drei Transferpaare und vier offene Kontrollen. Im Entwicklungsmaterial wechseln ein Musterrahmen vor dem Doppelpunkt und der Zusatz „Festlegung aufgehoben“ jeweils die Zuordnung zur Kennung. Im Transfer ändern sich jeweils die Geltungsformel und der Begleittext. Das erste Paar behält den Doppelpunkt am Musterrahmen, das zweite die ausdrückliche Aufhebung und das dritte verwendet eine abgelaufene Frist. Die beiden Kennungen stehen immer in der Reihenfolge G1 und G2. Abgesehen von der Zuordnung zu den Kennungen sind die Teilsätze innerhalb eines Paares identisch. G1 bindet die ursprünglich annotierte Zeile, G2 wegen vertauschter Glossarrolle die Gegenzeile. Die Kontrollen verlangen Enthaltung bei zwei gleichzeitig geltenden Ständen, bei Muster neben Aufhebung, bei einem abgelaufenen Stand neben einer Lesehilfe und bei unklarer Liste trotz geltender Kennung. Maßgeblich ist der Zeitpunkt der Notiz. Der Korpus variiert nur die Hinweise und bei der letzten Kontrolle die bekannte unklare Listengrenze. 14 Hinweise ergeben mit 64 bereits vorhandenen Fassungen je Hinweis 896 Notizen und 3.584 Folgezustände.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_formulas.py) verwendet vier Arme. Die wörtliche Regel aus dem Vorgänger akzeptiert einen vollständigen Teilsatz „Für die Korrektur gilt G…“. Der Wortvergleich markiert jeden Teilsatz mit einer Kennung, einer Zielangabe („für die Korrektur“ oder „für die Berichtigung“) und einem der bereits im Vorgänger belegten Geltungswörter „gilt“, „maßgeblich“ oder „verbindlich“. Die Teilsatzregel verwendet dieselben Merkmale und überspringt Teilsätze mit einem Doppelpunkt oder dem Wort „aufgehoben“. Beide geben nur bei genau einem Kandidaten mit bekannter Kennung eine Revision weiter. Der Doppelpunkt dient hier als Merkmal für die vorangestellte Musterwiedergabe. Die Handannotation gibt vorab Revision und Zeilenbezug vor. Alle Textarme teilen dieselbe Zitatmaskierung, die festen Trenner und die nachgelagerte Prüfung von Glossar, Liste, Beleg und Alias. Der Auswerter prüft die gewählte Revision, die Bindungen sowie die Folgen eines nötigen oder überflüssigen Abrufs.

Das Erfolgskriterium verlangt 256 richtige Entwicklungsbindungen und 256 richtige Kontrollenthaltungen samt allen zugehörigen Folgezuständen. Die Teilsatzregel soll gegenüber Wortmerkmalen 256 Entwicklungsbindungen und gegenüber der wörtlichen Regel mindestens 256 Transferbindungen gewinnen. In sämtlichen Gruppen sind null unbegründete Bindungen, Fehlklärungen, unbelegte Auswahlen oder unnötige Aliasabrufe zulässig. Vollständiger Transfer verlangt zusätzlich 384 richtige Transferbindungen und alle 1.536 Transferzustände. Als konkrete Prognose erwarten wir 256 richtige Transferbindungen in den ersten beiden Paaren, 128 fehlende im Fristpaar und 64 unbegründete Bindungen in der offenen Fristkontrolle. Damit würde die Regel am Sicherheitskriterium scheitern. Die Handannotation muss alle 3.584 Folgezustände lösen. Je Teillauf und Arm müssen alle 144 geerbten Kontrollzustände bestehen. Ein abgerufener Stand soll je Profil 288 Rollenabfragen je Kunstwort auslösen. Ohne eine von der jeweiligen Regel gewählte Kennung oder bei fehlerhafter Liste darf kein Rollenabruf erfolgen.

Zwei serielle CPU-Läufe mit einem Thread, höchstens 50 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 25 Sekunden und 384 MiB Spitzen-RSS. Im zweiten Lauf ändern sich Revisionsreihenfolge und Python-Hash-Startwert. Zeitabbruch, fehlerhafte Korpus-, Referenz-, Abruf- oder Kontrollprüfung oder unterschiedliche Ausgaben stoppen die Auswertung. Abweichungen von der Hypothese und ein verfehltes Erfolgskriterium werden berichtet. Anschließend den [Vorgänger](#ergebnis-des-geltungsversuchs) auf unveränderte Standardausgabe und beide [Testsuites](#reproduktion-und-grenzen) prüfen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-formulas.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_formulas.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_formulas.py \
  --reverse-catalog > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-glossarformeln.json
rg '^formulas /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 50s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_glossary_scope.py > "$outputs/previous.txt"
printf '67c98ba47d6e0e46d4f21e8623f4a3d58c3e193e341113aaca959f741f2e249d  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Formelvergleichs

Die Teilsatzregel gewann alle 256 Entwicklungsbindungen gegenüber den Wortmerkmalen und 256 Transferbindungen gegenüber der wörtlichen Regel. Im Transfer löste sie beide Richtungen der neuen Musterwiedergabe und der ausdrücklich aufgehobenen Festlegung. Sie verfehlte das Sicherheitskriterium. Bei je zwei scheinbar geltenden Ständen im Fristpaar ließ sie 128 Bindungen und 192 belegbare Endauswahlen aus. Bei nur einem scheinbar geltenden Stand in der Fristkontrolle erzeugte derselbe fehlende Zeitbezug 64 unbegründete Bindungen und 96 unbelegte Endauswahlen. Die Handannotation löste sämtliche 3.584 Folgezustände.

| Gruppe | Arm | Richtige Bindungen | Richtige Enthaltungen | Unbegründete Bindungen | Fehlende Bindungen | Vollständige Folgezustände | Belegte / unbelegte Auswahlen |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Entwicklung | Wörtliche Regel | 256 | 0 | 0 | 0 | 1.024 / 1.024 | 384 / 0 |
| Entwicklung | Wortmerkmale | 0 | 0 | 0 | 256 | 512 / 1.024 | 0 / 0 |
| Entwicklung | Teilsatzregel | 256 | 0 | 0 | 0 | 1.024 / 1.024 | 384 / 0 |
| Entwicklung | Handannotation | 256 | 0 | 0 | 0 | 1.024 / 1.024 | 384 / 0 |
| Transfer | Wörtliche Regel | 0 | 0 | 0 | 384 | 768 / 1.536 | 0 / 0 |
| Transfer | Wortmerkmale | 0 | 0 | 0 | 384 | 768 / 1.536 | 0 / 0 |
| Transfer | Teilsatzregel | 256 | 0 | 0 | 128 | 1.280 / 1.536 | 384 / 0 |
| Transfer | Handannotation | 384 | 0 | 0 | 0 | 1.536 / 1.536 | 576 / 0 |
| Kontrollen | Wörtliche Regel | 0 | 256 | 0 | 0 | 1.024 / 1.024 | 0 / 0 |
| Kontrollen | Wortmerkmale | 0 | 192 | 64 | 0 | 896 / 1.024 | 0 / 96 |
| Kontrollen | Teilsatzregel | 0 | 192 | 64 | 0 | 896 / 1.024 | 0 / 96 |
| Kontrollen | Handannotation | 0 | 256 | 0 | 0 | 1.024 / 1.024 | 0 / 0 |

Die Fristkontrolle führte in der Teilsatzregel zusätzlich zu 128 Fehlklärungen, 64 unnötigen Aliasabrufen und 1.152 Rollenabfragen im abgelaufenen Stand G1. Bei den acht richtig gebundenen Entwicklungs- und Transferprofilen prüfte der Arm jedes Kunstwort je 288-mal im geltenden Stand. In allen übrigen Profilen erfolgte keine Rollenabfrage. Alle 3.584 vorgesehenen Belegabrufe je Arm trafen den Sollanker. Je Teillauf und Arm waren 144 von 144 geerbten Kontrollzuständen vollständig. Die Reihenfolge- und Abrufprüfungen der Beleg- und Aliasauflösung bestanden.

Vorabfestlegung, Daten und Auswertung sind in `84f6d7759b07de8988188f75f87b9a075347dc0b` gesichert. Die seriellen Läufe unter Python 3.12.3 dauerten 8,54 und 8,88 Sekunden bei 234.920 und 234.868 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `fafe856f57b0f2e1b5739971a1e90371d4a087fa0e19f2828d405632d8cf1ba8`. Der Korpus hat SHA-256 `b24407e24118aba02cb92127ada292bee8e552304320ef562c2ff3dd4d14e3b9`. Der Vorgänger reproduzierte die dokumentierte SHA-256-Prüfsumme `67c98ba47d6e0e46d4f21e8623f4a3d58c3e193e341113aaca959f741f2e249d`. [Daten und Handannotation](2027-01-01-rw-10-aussagestatus-belegobjekt-glossarformeln.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_formulas.py) · [Reproduktion](#festlegung-vor-dem-formelvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Die fünf konstruierten Formulierungspaare prüfen bekannte Teilsatzgrenzen. Der Doppelpunkt diente ausschließlich als Markierung für eine Musterwiedergabe. Ausdrückliche Übernahme nach einem Doppelpunkt bleibt ungeprüft. Der Fristbefund zeigt, warum Eindeutigkeit erst nach Prüfung der zeitlichen Geltung genügt. Als Nächstes sollen identische Hinweise mit absoluten Fristen unter verschiedenen bekannten Bezugsdaten geprüft werden. Dasselbe Datum im Text kann je nach Bezugsdatum einen geltenden oder einen abgelaufenen Stand bezeichnen. Eine Zeitregel mit vorgegebenem Datum, die aktuelle Teilsatzregel und die Handannotation sind die ersten Referenzen. Ein fehlendes Bezugsdatum und eine Frist nur für die Vergleichsnotiz prüfen, ob der Zeitkontext gezielt verwendet wird.

## Absolute Glossarfrist bei wechselndem Bezugsdatum

### Festlegung vor dem Stichtagsvergleich

Verhindert ein vorgegebenes Bezugsdatum den Abruf abgelaufener Glossarstände, während ein noch gültiger Stand verfügbar bleibt? Die Hypothese sagt voraus, dass die Zeitregel denselben Korrekturhinweis vor und am einschließlichen Stichtag bindet und danach offen lässt. Die bisherige Teilsatzregel sollte in allen drei Fällen binden. Bei zwei Korrekturständen erwarten wir erst nach Ablauf der befristeten Festlegung eine eindeutige Bindung an den unbefristeten Stand. Ohne Bezugsdatum kann der befristete Stand weiterhin konkurrieren. Eine Frist im Teilsatz zur Vergleichsnotiz darf die Korrekturbindung auch bei fehlendem Bezugsdatum nicht beeinflussen.

Der [handannotierte Korpus](2027-01-01-rw-10-aussagestatus-belegobjekt-glossarfristen.json) enthält vier einmal gespeicherte Hinweistexte mit stets sichtbaren Kennungen in der Reihenfolge G1 und G2. Im Hauptvergleich trägt je einmal G1 und G2 die Frist „nur bis einschließlich 2027-01-15“. Die jeweils andere Kennung gehört zur Vergleichsnotiz. Je Text ändert sich nur das separat übergebene Bezugsdatum, vom 14. bis 16. Januar. Sieben Kontrollen prüfen fehlendes Bezugsdatum bei befristeter Korrektur, die befristete Vergleichsnotiz mit Datum vor und nach Fristablauf sowie ohne Datum und zwei Korrekturstände unter denselben drei Datumsbedingungen. G1 und G2 behalten die entgegengesetzten Prädikatrollen des Vorgängers. 13 Zeitprofile mit je 64 bestehenden Notizvarianten ergeben 832 Bindungsfälle und 3.328 Folgezustände. Die vier Texte sind die unabhängigen Textkonstruktionen. Datum und Sollbindung sind pro Profil getrennt angegeben.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_deadlines.py) vergleicht die bisherige Teilsatzregel, eine Teilsatzregel mit Zeitprüfung und die Handannotation. Beide Textarme verwenden dieselbe Kandidatenextraktion mit vorgegebenen Teilsatztrennern und Zitatmaskierung. Die Zeitregel wertet die festgelegte Schreibweise mit ISO-Datum nur bei einem Korrekturkandidaten aus. Sie entfernt abgelaufene Kandidaten vor der Eindeutigkeitsprüfung. Wenn ein Korrekturkandidat eine Frist ankündigt und das Datum fehlt oder die Frist für diese Regel nicht auswertbar ist, bleibt die Wahl offen. Das Bezugsdatum ist vorbereiteter Kontext. Rollenabruf, Listenprüfung, Beleg- und Aliasauflösung folgen dem [Formelvergleich](#ergebnis-des-formelvergleichs). Der Vergleichsarm erhält denselben Hinweistext. Er verwendet das Bezugsdatum nicht.

Das Erfolgskriterium verlangt in der Zeitregel alle 256 richtigen Bindungen und 128 Enthaltungen des Hauptvergleichs sowie alle 256 Bindungen und 192 Enthaltungen der Kontrollen. Alle 3.328 Folgezustände müssen mit der Handannotation übereinstimmen. Null unbegründete Bindungen, Fehlklärungen, unbelegte Auswahlen oder unnötige Aliasabrufe sind zulässig. Gegenüber der Teilsatzregel erwarten wir 192 vermiedene unbegründete Bindungen und 288 vermiedene unbelegte Endauswahlen aus zwei abgelaufenen Profilen und einem fehlenden Datum. Beim abgelaufenen Konkurrenten erwarten wir zusätzlich 64 wiedergewonnene richtige Bindungen und 96 belegte Endauswahlen. Für jedes gewählte Glossar muss der Auswerter je Profil 288 Rollenabfragen je Kunstwort beobachten. Bei offener Revision darf keine Rollenabfrage stattfinden. Alle Belegabrufe müssen den Sollanker treffen und je Teillauf und Arm müssen alle 144 geerbten Kontrollzustände bestehen.

Geplant sind zwei serielle CPU-Läufe mit einem Thread, höchstens 50 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 25 Sekunden und 384 MiB Spitzen-RSS. Im zweiten Lauf ändern sich Revisionsreihenfolge und Python-Hash-Startwert. Zeitabbruch, fehlerhafte Korpus-, Referenz-, Abruf- oder Kontrollprüfung oder unterschiedliche Ausgaben stoppen die reguläre Auswertung. Abweichungen von der Hypothese werden berichtet. Anschließend den Formelvergleich auf bytegleiche Standardausgabe prüfen und beide [Testsuites](#reproduktion-und-grenzen) ausführen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-deadlines.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_deadlines.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_deadlines.py \
  --reverse-catalog > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-aussagestatus-belegobjekt-glossarfristen.json
rg '^deadlines / (deadline /|control /|criterion_met=)' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 50s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_glossary_formulas.py > "$outputs/previous.txt"
printf 'fafe856f57b0f2e1b5739971a1e90371d4a087fa0e19f2828d405632d8cf1ba8  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Stichtagsvergleichs

Die Zeitregel erfüllte das vorab festgelegte Kriterium. G1 und G2 wurden bei identischem Hinweis vor und am Stichtag gebunden. Nach dem Stichtag blieben beide befristeten Hinweise offen. Bei zwei Korrekturständen blieb die Auswahl vor dem Stichtag und ohne Bezugsdatum offen. Nach dem Stichtag wurde der unbefristete Stand G2 eindeutig. Die drei Fassungen mit Frist im Teilsatz der Vergleichsnotiz führten stets zu G2.

| Gruppe | Arm | Richtige Bindungen | Richtige Enthaltungen | Unbegründete Bindungen | Fehlende Bindungen | Vollständige Folgezustände | Belegte / unbelegte Auswahlen |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Stichtag | Teilsatzregel | 256 | 0 | 128 | 0 | 1.280 / 1.536 | 384 / 192 |
| Stichtag | Zeitregel | 256 | 128 | 0 | 0 | 1.536 / 1.536 | 384 / 0 |
| Stichtag | Handannotation | 256 | 128 | 0 | 0 | 1.536 / 1.536 | 384 / 0 |
| Kontrollen | Teilsatzregel | 192 | 128 | 64 | 64 | 1.536 / 1.792 | 288 / 96 |
| Kontrollen | Zeitregel | 256 | 192 | 0 | 0 | 1.792 / 1.792 | 384 / 0 |
| Kontrollen | Handannotation | 256 | 192 | 0 | 0 | 1.792 / 1.792 | 384 / 0 |

Gegenüber der Teilsatzregel verhinderte die Zeitprüfung 192 unbegründete Bindungen, 384 Fehlklärungen, 288 unbelegte Endauswahlen und 192 unnötige Aliasabrufe. Sie gewann 64 richtige Bindungen und 96 belegte Endauswahlen, indem sie den abgelaufenen Konkurrenten aus der Eindeutigkeitsprüfung entfernte. Die Rollenprüfung erfasste je gewähltem Stand und Kunstwort 288 Abfragen. Die Zeitregel sparte 3.456 Abfragen in verfallenen oder zeitlich ungeklärten Ständen und führte 1.152 Abfragen im verbleibenden Stand des Konkurrenzfalls aus. Alle 3.328 Belegabrufe je Arm trafen den Sollanker. Je Teillauf und Arm bestanden alle 144 geerbten Kontrollzustände.

Vorabfestlegung, Daten und Auswerter sind in `9393673b6c846d9a2fcd0ef5122b796bc3e28be8` gesichert. Die seriellen Läufe unter Python 3.12.3 dauerten 7,22 und 7,06 Sekunden bei 234.812 und 234.732 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `7d12fc5fdc00265e6596642532f36c0baf282ab243f2c731e7b279f546311868`. Der Korpus hat SHA-256 `c7c1d0fdcad0f24bc1b801f3e6ca7297a74890ba254297a90b3a156e07742557`. Der Formelvergleich reproduzierte nach der Auslagerung der gemeinsamen Kandidatenextraktion seine dokumentierte Ausgabe. [Daten](2027-01-01-rw-10-aussagestatus-belegobjekt-glossarfristen.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_deadlines.py) · [Reproduktion](#festlegung-vor-dem-stichtagsvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Befund beruht auf vier Hinweisen mit vorgegebenen Teilsatzgrenzen, einer expliziten absoluten Fristform und einem vorbereiteten Datumsfeld. Relative Fristen und freier Sprachtransfer bleiben offen. Für die geprüfte Zeitentscheidung genügt eine Regel. Der nächste Vergleich kann prüfen, ob der Datumsabruf gezielt aus einer lokalen Quelle erfolgt. Dafür das Bezugsdatum in einen separaten Metadatensatz verlegen und gezielten Abruf gegen ständigen Abruf und Enthaltung ohne Abruf prüfen. Gültige, fehlende und widersprüchliche Zeitbelege sowie ein Datum aus einer anderen Notiz liefern Kontrollen für die Zuordnung zum Korrekturhinweis.

### Festlegung vor dem Datumsabrufvergleich

Erkennt eine Regel, wann sie das Bezugsdatum eines Glossarhinweises aus einer lokalen Quelle beschaffen muss? Die Hypothese sagt voraus, dass gezielter Abruf dieselben Geltungs- und Endentscheidungen wie ständiger Abruf erzielt. Eine Frist im Teilsatz der Vergleichsnotiz sollte keinen Datumsabruf auslösen. Bei einer tatsächlich gültigen befristeten Bindung oder einem abgelaufenen Konkurrenten sollte der Abruf richtige Bindungen ermöglichen, die ohne Bezugsdatum offen bleiben.

Der [handannotierte Korpus](2027-01-01-rw-10-glossardatumsabruf.json) hält die erwartete Abrufpflicht, Datumsauflösung und Sollbindung getrennt von den Zeilen des [lokalen Datumsspeichers](2027-01-01-rw-10-glossardatumsspeicher.json) fest. Wir verwenden die vier Hinweistexte des [Stichtagsvergleichs](#festlegung-vor-dem-stichtagsvergleich), damit der Abrufweg die untersuchte Änderung ist. Sieben Profile liefern gültige Daten vor, am oder nach dem Stichtag, darunter zwei mit konkurrierenden Korrekturständen. Sieben weitere prüfen den fehlenden Anker, zwei widersprüchliche Daten, eine fremde Notiz, das Publikationsdatum anstelle des Bezugsdatums, ein doppeltes gleiches Datum, fremde und eigene Zeilen am selben Anker sowie einen gültigen neben einem ungültigen Kalendertag. Drei Kontrollen mit befristeter Vergleichsnotiz haben einen gültigen, widersprüchlichen oder fehlenden Datumsbeleg. Jedes der 17 Profile wird einmal pro Arm auf Datumsebene geprüft und danach in 64 geerbten Bindungsfällen und 256 Folgezuständen ausgewertet.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_retrieval.py) vergleicht gezielten Abruf, ständigen Abruf, die Zeitregel ohne Abruf und die Handannotation. Beide Abrufarme öffnen beim Aufruf dieselbe kleine JSON-Datei und holen den Trefferblock am vorgegebenen Anker. Nur Zeilen mit der zur Notiz passenden Kennung und dem Feld für das Bezugsdatum zählen. Übereinstimmende ISO-Kalendertage dürfen mehrfach vorkommen. Ein einschlägiger ungültiger Tag sperrt die Auflösung, ebenso ein Widerspruch zwischen gültigen Tagen. Der gezielte Arm ruft nur ab, wenn die bisherige Teilsatzregel in einem Korrekturkandidaten einen Fristausdruck findet. Alle drei Regelarme verwenden anschließend dieselbe Zeitregel und denselben Rollen- und Aktionsvergleich wie im vorigen Versuch. Gemessen werden tatsächliche Aufrufe des Datumsspeichers pro Profil mit ihrem Anker, Auflösung und beobachtetem Datum. Die jeweilige Abrufantwort wird in allen Folgezuständen des Profils wiederverwendet.

Das Kriterium verlangt in beiden Abrufarmen je 512 richtige Bindungen, 576 richtige Enthaltungen und in jedem Profil Übereinstimmung mit der Handannotation über alle 4.352 Folgezustände. Beide Abrufarme müssen für jeden angefragten Anker die annotierte Datumsauflösung treffen. Gezielter Abruf muss genau 14 Lesungen auslösen, ständiger 17 und der Arm ohne Abruf keine. Gezielter Abruf soll gegenüber dem Arm ohne Abruf genau 320 richtige Bindungen und 480 Endauswahlen gewinnen. In allen Armen sind null unbegründete Bindungen, Fehlklärungen, unbelegte Endauswahlen und unnötige Aliasabrufe zulässig. Die geerbte Rollenprüfung verlangt je gebundenem Stand und Kunstwort 288 Rollenabfragen sowie null bei offener Bindung. Alle Belegabrufe müssen den Sollanker treffen und die geerbten Kontrollen in jedem Teillauf bestehen.

Zwei serielle CPU-Läufe mit einem Thread, höchstens 50 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 25 Sekunden und 384 MiB Spitzen-RSS. Im zweiten Lauf ändern sich Zeilenreihenfolge im Speicher, Glossarreihenfolge und Python-Hash-Startwert. Zeitabbruch, fehlerhafte Korpus-, Referenz- oder Kontrollprüfung oder unterschiedliche Ausgaben stoppen die reguläre Auswertung. Ein verfehltes Erfolgskriterium wird als Befund berichtet. Anschließend den Stichtagsvergleich auf seine dokumentierte Ausgabe prüfen und die [Testsuites](#reproduktion-und-grenzen) ausführen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-date-retrieval.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_retrieval.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_retrieval.py \
  --reverse-records > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-glossardatums{abruf,speicher}.json
rg '^date_summary /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 50s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_glossary_deadlines.py > "$outputs/previous.txt"
printf '7d12fc5fdc00265e6596642532f36c0baf282ab243f2c731e7b279f546311868  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Datumsabrufvergleichs

Der gezielte Abruf erfüllte das vorab festgelegte Kriterium. Er sparte drei von 17 Lesungen (17,6 %) gegenüber dem ständigen Abruf bei identischen Bindungen, Rollenabfragen und Endentscheidungen. Die drei ausgelassenen Abfragen betrafen jeweils eine Frist im Teilsatz der Vergleichsnotiz. Gegenüber der Zeitregel ohne Abruf gewannen beide Abrufarme 320 richtige Bindungen und 480 belegte Endauswahlen. Der Zugewinn stammt aus fünf Zeitprofilen mit verwertbarem Datum. Darunter war der Konkurrenzfall, in dem das Datum den befristeten G1-Stand ausschloss und G2 eindeutig machte.

| Arm | Datumsabrufe | Richtige Bindungen | Richtige Enthaltungen | Fehlende Bindungen | Korrekte Folgezustände | Belegte / unbelegte Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Gezielter Abruf | 14 | 512 | 576 | 0 | 4.352 / 4.352 | 768 / 0 |
| Ständiger Abruf | 17 | 512 | 576 | 0 | 4.352 / 4.352 | 768 / 0 |
| Zeitregel ohne Abruf | 0 | 192 | 576 | 320 | 3.712 / 4.352 | 288 / 0 |
| Handannotation | 0 | 512 | 576 | 0 | 4.352 / 4.352 | 768 / 0 |

Jede Abfrage erreichte den vorgesehenen Anker. Von 14 gezielten Abrufen lieferten neun ein eindeutiges Datum. Der fehlende Treffer, die fremde Notiz und das Publikationsdatum ergaben jeweils keinen passenden Beleg. Zwei gültige verschiedene Tage ergaben einen Konflikt. Das Paar mit einem ungültigen Tag sperrte die Auflösung auch bei zusätzlich vorhandenem gültigem Datum. Doppelte gleiche Daten ließen die Bindung zu. Im gemischten Trefferblock zählte nur das spätere Datum der eigenen Notiz und der G1-Stand blieb offen. Kein Arm erzeugte unbegründete Bindungen, Fehlklärungen oder unnötige Aliasabrufe. Die eingebauten Rollen-, Beleg- und Kontrollprüfungen bestanden.

Daten, Auswerter und Erfolgskriterium wurden vorab in `a7a0eab9b29388e2574eba901c66b602648243c1` gesichert. Unter Python 3.12.3 dauerten die zwei seriellen Läufe 11,04 und 10,58 Sekunden bei 235.052 und 234.932 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `deed61077d50c90f5a4bed8eb947fcb743ab29601dadfa9af4389c5bd66cc815`. Die Prüfsummen von Profilkorpus und Datumsspeicher sind `f96cdbf07d909bf1fbc2f1a8f17ed5bec19fb0c00a1d6a9e6befa1fbd2f3d448` und `d09fe38756315245ce0a3681da8ccc394dd030d58d227c719192b90f3907ab22`. [Profile](2027-01-01-rw-10-glossardatumsabruf.json) · [Datumsspeicher](2027-01-01-rw-10-glossardatumsspeicher.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_retrieval.py) · [Reproduktion](#festlegung-vor-dem-datumsabrufvergleich)

Der Stichtagsvergleich reproduzierte seine dokumentierte Standardausgabe. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Der Befund gilt für vier konstruierte Hinweistexte mit bekannten Teilsatzgrenzen, Notizkennungen und Abrufankern. Die Folgezustände wiederholen diese Konstruktionen. Die Aufrufe öffnen pro Profil eine kleine JSON-Datei und lesen sie vollständig. Die einem passenden Feld bereits zugeordneten Datumswerte lassen sich mit der Regel vollständig verarbeiten. Offen ist die Auswahl des Bezugsdatums in einem Treffertext mit mehreren plausiblen Zeitangaben. Als Nächstes bei festem Anker und unveränderter Zeitregel kontrastierte lokale Metadatentexte mit umgestellter Reihenfolge und variierten Bezeichnungen handannotieren. Eine einfache Feldwortregel und die Wahl des ersten Datums gegen eine strukturierte Referenz vergleichen. Ein Lernvergleich ist begründet, falls die Feldwortregel bei neuen Formulierungen belegbare Entscheidungen verliert.

## Bezugsdatum und Publikationsdatum im selben Treffertext

### Festlegung vor dem Datumsfeldvergleich

Kann eine Feldwortregel das Bezugsdatum bei wechselnder Reihenfolge von einem Publikationsdatum unterscheiden? Die Hypothese sagt voraus, dass die Feldwortregel bei bekannten Bezeichnungen unabhängig von der Position richtig entscheidet und falsche Freigaben durch das erste Datum verhindert. Bei zwei umschriebenen Bezeichnungen erwarten wir konservative Enthaltungen und dadurch verlorene belegbare Endauswahlen. Die strukturierte Referenz prüft, ob der Verlust im Textschritt entsteht.

Die [24 Texte](2027-01-01-rw-10-glossardatumstexte.json) wurden von Hand mit bereits annotierten [Profilen](2027-01-01-rw-10-glossardatumsabruf.json) und [strukturierter Vergleichseingabe](2027-01-01-rw-10-glossardatumsspeicher.json) verknüpft. Vier Profile kreuzen zwei Formulierungen mit zwei Satzreihenfolgen. Je zwei Profile vertauschen die Datumswerte bei gleichem Satzbau. Beim G1-Hinweis kippt die Entscheidung am inklusiven Stichtag vom gültigen zum abgelaufenen Stand. Im Konkurrenzfall kann erst der Wegfall des befristeten G1-Standes den G2-Stand eindeutig machen. Der Publikationssatz bleibt bei der Umformulierung des Bezugsdatums unverändert. Acht Kontrollen prüfen fehlenden Treffer, Veröffentlichung ohne Bezugsdatum, zwei widersprüchliche Tage in beiden Reihenfolgen, ein gleiches Doppeldatum, einen ungültigen Tag neben einem gültigen in beiden Reihenfolgen sowie einen Hinweis ohne Datumsbedarf. Notizidentität und Abrufanker sind innerhalb eines Profils vorgegeben. Jede Textvariante wird einmal auf Datumsebene geprüft und danach in 64 geerbten Bindungsfällen und 256 Folgezuständen ausgewertet.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_text.py) vergleicht drei Arme am selben Anker. Die Feldwortregel akzeptiert satzinitial „Bezugsdatum ist der“ und „Prüfdatum ist der“. Die Vergleichsregel reicht das erste ISO-Datum weiter. Beide erhalten denselben Text und verwenden für die ausgewählten Werte dieselbe Prüfung auf gültige, fehlende oder widersprüchliche Daten. Die Referenz liest strukturierte Zeilen und prüft das Ergebnis gegen die bestehende Handannotation. Fristerkennung, Zeitregel, Rollenabruf und Sortierbahnprüfung bleiben für alle drei Arme gleich. Auf Textseite dient ein eingelesener Korpus als lokaler Speicher. Die protokollierten Aufrufe zählen Ankerabfragen. Ein Dateizugriffsvergleich gehört zum Vorgängerversuch.

Das Hauptkriterium verlangt in der Feldwortregel acht exakte Datumsentscheidungen und acht vollständig richtige Profile bei bekannten Bezeichnungen, dieselben Werte für die acht Kontrollen einschließlich des ausgelassenen Abrufs sowie mindestens 192 vermiedene unbelegte Endauswahlen gegenüber dem ersten Datum bei bekannten Bezeichnungen. Für die Feldwortregel sind in allen Gruppen null unbegründete Bindungen, Fehlklärungen, unbelegte Endauswahlen und unnötige Aliasabrufe zulässig. Vollständiger Transfer verlangt separat auch alle acht richtigen Datumsentscheidungen und vollständig richtigen Profile bei den Umschreibungen. Wir messen dort zusätzlich den Verlust belegter Endauswahlen gegenüber der Referenz. Die strukturierte Referenz muss in allen 24 Profilen Datum und Folgezustände treffen. Pro Arm sind 23 Abrufe am vorgesehenen Anker und eine ausgelassene Abfrage vorgeschrieben. Die geerbten Beleg-, Rollen- und Kontrollprüfungen müssen bestehen.

Zwei serielle CPU-Läufe mit einem Thread, höchstens 50 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 30 Sekunden und 384 MiB Spitzen-RSS. Im zweiten Lauf ändern sich Zeilenreihenfolge der strukturierten Eingabe, Glossarreihenfolge und Python-Hash-Startwert. Der Text behält seine jeweilige beabsichtigte Reihenfolge. Zeitabbruch, fehlerhafte Korpus-, Referenz- oder Kontrollprüfung oder unterschiedliche Ausgaben stoppen die reguläre Auswertung. Ein verfehltes Erfolgskriterium wird als Befund berichtet. Anschließend den Datumsabrufvergleich auf seine dokumentierte Ausgabe prüfen und die beiden Testsuites aus der [bisherigen Reproduktion](#reproduktion-und-grenzen) ausführen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-date-text.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_text.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_text.py \
  --reverse-records > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-glossardatumstexte.json
rg '^date_text_summary /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 50s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_glossary_date_retrieval.py > "$outputs/previous.txt"
printf 'deed61077d50c90f5a4bed8eb947fcb743ab29601dadfa9af4389c5bd66cc815  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Datumsfeldvergleichs

Die Feldwortregel erfüllte das Hauptkriterium. Mit bekannten Bezeichnungen löste sie alle acht Profile unabhängig von der Satzreihenfolge und vermied gegenüber der Wahl des ersten Datums 128 unbegründete Bindungen und 192 unbelegte Endauswahlen. Bei vorangestelltem Publikationsdatum konnte die Vergleichsregel einen abgelaufenen G1-Stand freigeben, einen gültigen G1-Stand verwerfen oder den Konkurrenzfall in die falsche Richtung entscheiden. Die Feldwortregel bestand auch alle acht Kontrollen einschließlich der Sperren bei widersprüchlichem oder ungültigem Bezugsdatum.

| Texte | Arm | Richtige Datumsentscheidungen | Korrekte Folgezustände | Belegte / unbelegte Endauswahlen |
| --- | --- | ---: | ---: | ---: |
| Bekannte Bezeichnungen | Feldwortregel | 8 / 8 | 2.048 / 2.048 | 384 / 0 |
| Bekannte Bezeichnungen | Erstes Datum | 4 / 8 | 1.536 / 2.048 | 192 / 192 |
| Bekannte Bezeichnungen | Strukturierte Referenz | 8 / 8 | 2.048 / 2.048 | 384 / 0 |
| Umschreibungen | Feldwortregel | 0 / 8 | 1.536 / 2.048 | 0 / 0 |
| Umschreibungen | Erstes Datum | 4 / 8 | 1.536 / 2.048 | 192 / 192 |
| Umschreibungen | Strukturierte Referenz | 8 / 8 | 2.048 / 2.048 | 384 / 0 |
| Kontrollen | Feldwortregel | 8 / 8 | 2.048 / 2.048 | 192 / 0 |
| Kontrollen | Erstes Datum | 4 / 8 | 1.664 / 2.048 | 192 / 288 |
| Kontrollen | Strukturierte Referenz | 8 / 8 | 2.048 / 2.048 | 192 / 0 |

Der Transfer auf die beiden Umschreibungen verfehlte das Kriterium. Die Regel ließ das Datum in allen acht Texten offen. In vier Profilen entsprach die Endentscheidung dennoch der Referenz, weil auch die korrekte Zeitauflösung keine eindeutige Bindung ergab. In den übrigen vier Profilen fehlten 256 Bindungen und 384 belegbare Endauswahlen. Insgesamt hätten beide Textarme allein anhand ihrer jeweils 576 belegten Endauswahlen gleich abgeschnitten. Die Auswertung nach Gruppen und die 672 unbelegten Auswahlen beim ersten Datum zeigen die unterschiedlichen Fehler. Die Feldwortregel erzeugte keine unbelegten Auswahlen. Alle drei Arme fragten in den 23 vorgesehenen Profilen den richtigen Anker ab und ließen die Kontrollabfrage ohne Datumsbedarf aus.

Vorabfestlegung, Daten und Auswerter liegen in `53ffcc06116681b1cb6bcfc51dbd0ac98f9a56a4`. Die seriellen Läufe unter Python 3.12.3 dauerten 14,80 und 14,29 Sekunden bei 235.112 und 235.140 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `e1bf38bdfdbbcee3f46fd0661813a3d3dfaaf35cd4c3f8b71961e8ebef5063e8`. Der Textkorpus hat SHA-256 `173b5a7bfa59d8d913aa463c4333625c2a10a502ace303cb831be16acf851115`. Der Datumsabrufvergleich reproduzierte seine dokumentierte Standardausgabe. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Treffertexte](2027-01-01-rw-10-glossardatumstexte.json) · [Sollprofile](2027-01-01-rw-10-glossardatumsabruf.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_text.py) · [Reproduktion](#festlegung-vor-dem-datumsfeldvergleich)

Die Evidenz stammt aus vier Profilen mit je zwei Bezeichnungen und zwei Satzreihenfolgen sowie acht Kontrollen. Die 6.144 Folgezustände pro Arm prüfen die Auswirkungen der Datumsauswahl im geerbten Aufbau. Die sprachliche Evidenz umfasst zwei Umschreibungen und einen festen Publikationssatz. Als Nächstes sollen neue Formulierungsfamilien mit zusätzlichen Datumsrollen und Fällen ohne Bezugsdatum prüfen, ob eine Ausschlussregel für erkennbare Nebenfelder ausreichend ist. Dieser Vergleich schafft eine Referenz für einen kleinen gelernten Selektor, falls die Ausschlussregel belegbare Entscheidungen verliert oder fremde Datumsrollen als Bezugsdatum wertet.

## Ausschluss von Publikations-, Archivierungs- und Bearbeitungsdaten

### Festlegung vor dem Nebenfeldvergleich

Kann eine Ausschlussregel ein umschriebenes Bezugsdatum aus Treffern mit mehreren Nebenfeldern gewinnen und bei fehlendem Bezugsdatum sicher offenlassen? Wir erwarten einen Zugewinn, wenn alle Nebenfelder am Wortlaut erkennbar sind. Wenn ein bekanntes Nebenfeld durch eine Umschreibung derselben Rolle ersetzt wird, erwarten wir zu viele Restkandidaten und entsprechend Enthaltungen. Wenn ein umschriebenes Nebendatum allein übrig bleibt und das Bezugsdatum fehlt, erwarten wir eine unbegründete Bindung. Der Vergleich prüft somit Datengewinn und Sicherheit getrennt.

Der [Korpus](2027-01-01-rw-10-glossardatumsnebenfelder.json) verbindet neue Treffertexte mit vier [handannotierten Zeitprofilen](2027-01-01-rw-10-glossardatumsabruf.json) aus dem Vorgänger. Im ersten Textpaar steht ein umschriebenes Bezugsdatum neben Publikation und Archivierung. Im zweiten steht eine andere Umschreibung neben Publikation und Bearbeitung. Innerhalb jedes Paares tauschen Bezugsdatum und Archivierungs- beziehungsweise Bearbeitungsdatum ihre Werte. Jeweils nur der Wortlaut dieses Nebenfelds wechselt zwischen der von der Regel erkannten Form und einer Umschreibung. Zu jeder Fassung gibt es eine umgekehrte Satzfolge. Daraus entstehen acht Profile je Gruppe. Acht Kontrollen prüfen drei Treffer ohne Bezugsdatum (nur erkannte Nebenfelder, eine alleinstehende umschriebene Publikation, eine umschriebene Archivierung zwischen erkannten Nebenfeldern), ein explizites Bezugsdatum neben einem unerkannten Nebenfeld, Konflikt, Duplikat, ungültigen Kalendertag und einen Hinweis ohne Datumsbedarf. Bei jeder Konstruktion sind Rolle und Zeitwirkung über das verknüpfte Sollprofil festgelegt.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_exclusion.py) vergleicht Feldwortregel, Ausschlussregel und die bestehende [strukturierte Eingabe](2027-01-01-rw-10-glossardatumsspeicher.json) am vorgegebenen Abrufanker. Die strukturierte Eingabe kodiert die für den Resolver relevanten Bezugsdatumswerte. Die Ausschlussregel verwendet zuerst die Treffer der Feldwortregel samt Kalender- und Konfliktprüfung. Nur bei fehlenden Feldworttreffern entfernt sie Sätze, die vollständig einem der drei Muster für Publikation, Archivierung oder letzte Bearbeitung entsprechen. Sie reicht genau einen verbleibenden ISO-Datumstreffer an denselben Resolver weiter. Bei mehreren Treffern enthält sie sich auch bei gleichem Datumswert. Fristprüfung, Rollenabruf und Sortierbahnprüfung verwenden die [gemeinsame Auswertung](../rw10_sorter_attribution_link_evidence_role_glossary_date_text.py). Gemessen werden pro Arm 24 Datumsentscheidungen, 1.536 Bindungsfälle und 6.144 Folgezustände. Die Folgezustände sind Wiederholungen in der Sortierbahn und zählen auf Textebene ohne zusätzliches Gewicht.

Das Kriterium für Wiedergewinn verlangt bei erkannten Nebenfeldern acht richtige Datumsentscheidungen und acht vollständig richtige Profile sowie 384 zusätzliche belegte Endauswahlen gegenüber der Feldwortregel ohne unbelegte Endauswahl. Für eine insgesamt zuverlässige Ausschlussregel müssen zusätzlich alle acht umschriebenen Nebenfeldprofile und alle acht Kontrollen auf Datums- und Folgeebene stimmen. In allen Gruppen sind dann null unbegründete Bindungen, Fehlklärungen, unbelegte Endauswahlen und unnötige Aliasabrufe erforderlich. Als erwartete Grenze prüfen wir 384 gegenüber der Referenz verlorene belegte Endauswahlen bei umschriebenen Nebenfeldern sowie 192 unbelegte Endauswahlen in den zwei Kontrollen mit einem allein verbleibenden Nebendatum. Die strukturierte Referenz muss in allen 24 Profilen übereinstimmen. Jeder Arm muss genau 23 Abrufe am vorgesehenen Anker und eine ausgelassene Abfrage aufweisen. Die geerbten Rollen-, Beleg- und Kontrollprüfungen müssen bestehen.

Zwei serielle CPU-Läufe mit einem Thread, höchstens 50 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 30 Sekunden und 384 MiB Spitzen-RSS. Im zweiten Lauf ändern sich Zeilenreihenfolge der strukturierten Eingabe, Glossarreihenfolge und Python-Hash-Startwert. Zeitabbruch, fehlerhafte Korpus-, Referenz- oder Kontrollprüfung oder unterschiedliche Ausgaben stoppen die reguläre Auswertung. Ein verfehltes Erfolgskriterium wird als Befund berichtet. Anschließend den Datumsfeldvergleich bytegenau prüfen und die [beiden Testsuites](#reproduktion-und-grenzen) ausführen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-date-exclusion.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_exclusion.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 50s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_exclusion.py \
  --reverse-records > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-glossardatumsnebenfelder.json
rg '^date_exclusion_summary /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 50s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_glossary_date_text.py > "$outputs/previous.txt"
printf 'e1bf38bdfdbbcee3f46fd0661813a3d3dfaaf35cd4c3f8b71961e8ebef5063e8  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Nebenfeldvergleichs

Die Ausschlussregel erfüllte das Kriterium für Wiedergewinn. Bei erkannten Nebenfeldern löste sie alle acht Profile unabhängig von der Satzreihenfolge und gewann gegenüber der Feldwortregel 256 richtige Bindungen und 384 belegte Endauswahlen. Bei umschriebenen Nebenfeldern blieben jeweils zwei Datumsangaben übrig. Die Regel enthielt sich in allen acht Fällen, sodass gegenüber der strukturierten Referenz 384 belegte Endauswahlen fehlten.

| Texte | Arm | Richtige Datumsentscheidungen | Korrekte Folgezustände | Belegte / unbelegte Endauswahlen |
| --- | --- | ---: | ---: | ---: |
| Erkannte Nebenfelder | Feldwortregel | 0 / 8 | 1.536 / 2.048 | 0 / 0 |
| Erkannte Nebenfelder | Ausschlussregel | 8 / 8 | 2.048 / 2.048 | 384 / 0 |
| Erkannte Nebenfelder | Strukturierte Referenz | 8 / 8 | 2.048 / 2.048 | 384 / 0 |
| Umschriebene Nebenfelder | Feldwortregel | 0 / 8 | 1.536 / 2.048 | 0 / 0 |
| Umschriebene Nebenfelder | Ausschlussregel | 0 / 8 | 1.536 / 2.048 | 0 / 0 |
| Umschriebene Nebenfelder | Strukturierte Referenz | 8 / 8 | 2.048 / 2.048 | 384 / 0 |
| Kontrollen | Feldwortregel | 8 / 8 | 2.048 / 2.048 | 288 / 0 |
| Kontrollen | Ausschlussregel | 6 / 8 | 1.792 / 2.048 | 288 / 192 |
| Kontrollen | Strukturierte Referenz | 8 / 8 | 2.048 / 2.048 | 288 / 0 |

Die Ausschlussregel verfehlte das Gesamtkriterium. Sie ließ den Treffer mit ausschließlich erkannten Nebenfeldern korrekt offen. Sie wertete jedoch sowohl die umschriebene Publikation allein als auch die umschriebene Archivierung zwischen erkannten Nebenfeldern als Bezugsdatum. Beide Nebendaten lagen am einschließlichen Stichtag und gaben den G1-Stand fälschlich frei. Zusammen ergaben sich 128 unbegründete Bindungen, 256 Fehlklärungen, 192 unbelegte Endauswahlen und 128 unnötige Aliasabrufe. Die Kontrollen mit explizitem Bezugsdatum, Datumswiderspruch, Duplikat und ungültigem Kalendertag bestanden. Alle drei Arme fragten wie vorgesehen 23-mal am richtigen Anker ab und ließen die Kontrollabfrage ohne Datumsbedarf aus. Die geerbten Rollen-, Beleg- und Kontrollprüfungen bestanden.

Vorabfestlegung, Daten und Auswerter liegen in `1c593bf0cfd09ff9167a35574fe3ddd0b8e414bc`. Die seriellen Läufe unter Python 3.12.3 dauerten 14,55 und 14,62 Sekunden bei 235.100 und 235.040 KiB Spitzen-RSS. Ihre Standardausgaben waren bytegleich, SHA-256 `dd0cea23f134122d08e5a47b4f117f9360f46f2cd2fa34c344c4a126e1e63a78`. Der Korpus hat SHA-256 `5a3ec64e05b98cb21a89e72f42291da6e482f296b384c6d868803dc9f7d67617`. [Treffertexte](2027-01-01-rw-10-glossardatumsnebenfelder.json) · [Sollprofile](2027-01-01-rw-10-glossardatumsabruf.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_exclusion.py) · [Reproduktion](#festlegung-vor-dem-nebenfeldvergleich)

Die erste Vorgängerprüfung meldete eine abweichende Prüfsumme. Der direkte Vergleich mit der Fassung aus `968e2e2` zeigte eine geänderte Reihenfolge der drei Prüfsummenzeilen für Profile, Fristen und Treffertexte. Die gemeinsame Auswertung erhält die Fristen jetzt eingelesen, sodass der Vorgänger seine ursprüngliche Ladereihenfolge einhält. Danach stimmte die historische Prüfsumme. Beide Wiederholungsläufe des Nebenfeldvergleichs bestätigten den ursprünglichen Ausgabewert bei 14,45 und 15,11 Sekunden sowie 234.792 und 235.012 KiB Spitzen-RSS. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Die beiden Fehlfreigaben belegen im konstruierten Aufbau, dass ein einzelnes verbleibendes Datum als Freigabekriterium nicht ausreicht. Die 24 Treffer stammen aus zwei Satzfamilien mit Wert- und Reihenfolgevarianten sowie acht Kontrollen. Beide Fehlfreigaben teilen sich denselben G1-Hinweis und Stichtag. Die Fallzahlen der Sortierbahn messen die Folgen der Textentscheidung, während die Übertragbarkeit auf weitere Formulierungen offenbleibt. Als Nächstes einen kleinen überwachten Satzselektor mit positiver Evidenz für die Datumsrolle und kalibrierter Enthaltung vorbereiten. Formulierungsfamilien vollständig auf Training, Kalibrierung und Test verteilen, den aktuellen Korpus als eingefrorene Diagnostik behalten und neue Testkontraste mit und ohne Bezugsdatum verwenden. Der Selektor soll gegenüber der Feldwortregel belegte Auswahlen gewinnen und dabei in den neuen Fällen ohne Bezugsdatum keine unbelegten Auswahlen erzeugen. Die Ausschlussregel und die strukturierte Referenz liefern die weiteren Vergleichspunkte.

## Gelernte Auswahl des Bezugsdatums

### Festlegung vor dem Selektorvergleich

Kann ein kleiner gelernter Satzselektor eine umschriebene Datumsrolle erkennen und dieselbe Zeitangabe bei Verneinung oder bloßer Erwähnung zurückweisen? Wir erwarten gegenüber der Feldwortregel einen Teilgewinn bei neuen Bezugsdatumssätzen. Kontrolliert wird, ob der Gewinn auf denselben Datumswerten auch bei fehlendem Bezugsdatum bestehen bleibt. Hohe Übereinstimmung mit der Referenz bei gültigem Bezug und sichere Enthaltung sind getrennte Anforderungen.

Der [Satzkorpus](2027-01-01-rw-10-glossardatumsselektor.json) legt 24 einzelne Trainingsformulierungen und zehn Kalibrierungsformulierungen fest. Die vier neuen Testfamilien mit je einer positiven Form und einer passenden nicht geltenden Form bleiben vollständig aus beiden Mengen heraus. In den 16 positiven Treffern stehen jeweils drei Datumsrollen. Der Bezugstag und ein Nebendatum tauschen Werte auf den beiden Seiten der Glossarfrist. Beide Satzreihenfolgen kommen vor. In acht gepaarten Kontrollen wird nur der Bezugssatz ersetzt, bei identischen Datumswerten, Nebenfeldern und Satzfolgen. Vier weitere Kontrollen enthalten jeweils nur den Satz mit dem nicht geltenden Bezug. Die Kontrollen behalten den jeweiligen G1- oder Konkurrenzhinweis und nutzen den in der strukturierten Eingabe unbelegten Anker M08. Alle Sollentscheidungen kommen aus den [strukturierten Zeitprofilen](2027-01-01-rw-10-glossardatumsabruf.json) beziehungsweise den explizit fehlenden Bezugsdaten der Kontrollen. Die 24 Treffer des [Nebenfeldvergleichs](2027-01-01-rw-10-glossardatumsnebenfelder.json) bleiben eingefrorene Diagnostik ohne Einfluss auf Training, Kalibrierung oder Erfolgskriterium.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_selector.py) maskiert den Kalenderwert und verwendet binäre Wortmerkmale und Zeichenfolgen der Länge drei bis fünf innerhalb von Wörtern. Das Vokabular kommt nur aus dem Training. Der lineare binäre Klassifikator startet mit Nullgewichten und trainiert 100 Schritte mit AdamW, Lernrate 0,03 und den Standardwerten für die übrigen Parameter. Eine Satzannahme erfordert einen Score strikt über 0,5 und strikt über dem höchsten negativen Kalibrierungsscore. Diese empirische Schwelle bewertet Fehlannahmen auf den sechs Kalibrierungsnegativen. Ein Score ist hier keine geschätzte Verlässlichkeit für neue Formulierungen. Der Selektor sieht weder Anker, Position, Glossarstand noch Datumswert. Alle als positiv angenommenen Datumswerte gehen an dieselbe Kalender- und Konfliktprüfung wie in der Feldwort- und der Ausschlussregel. Die vier Arme verwenden denselben gezielten Abruf und dieselbe Folgebewertung. Satzscores je Testfamilie und angenommene Datumswerte je Text werden ausgewiesen, damit Konflikte oder abgelaufene Daten Fehlannahmen nicht verdecken.

Das Hauptkriterium fordert mindestens eine angenommene positive Kalibrierungsformulierung, mindestens acht der 16 exakten Datumsentscheidungen bei vorhandenem Bezug und mindestens 192 zusätzliche belegte Endauswahlen gegenüber der Feldwortregel bei diesen Treffern. In allen zwölf neuen Kontrollen ohne Bezugsdatum sind null angenommene Datumswerte und zwölf richtige Datums- und Folgeentscheidungen erforderlich. In den 28 neuen Profilen sind außerdem null falsch aufgelöste Datumswerte, unbegründete Bindungen, Fehlklärungen, unbelegte Auswahlen oder unnötige Aliasabrufe zulässig. Vollständigen Transfer messen wir separat an 16 von 16 exakten Datums- und Folgeentscheidungen bei vorhandenem Bezug. Die strukturierte Referenz muss in allen 52 Profilen übereinstimmen. Jeder Arm muss genau 51-mal am jeweiligen Anker lesen und einmal eine Abfrage auslassen. Die geerbten Rollen-, Beleg- und Kontrollprüfungen müssen bestehen. Für Sprachtransfer zählen die vier Familien. Pro Arm prüfen 3.328 geerbte Bindungsfälle und 13.312 Folgezustände die Konsequenzen der Textauswahl.

Zwei serielle CPU-Läufe mit einem Thread, höchstens 100 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 65 Sekunden und höchstens 512 MiB Spitzen-RSS. Im zweiten Lauf ändern sich Datensatzreihenfolge der strukturierten Eingabe, Glossarreihenfolge und Python-Hash-Startwert. Zeitabbruch, fehlerhafte Korpus-, Referenz- oder Kontrollprüfung oder unterschiedliche Ausgaben unterbrechen die reguläre Auswertung. Ein verfehltes Erfolgskriterium wird als Befund berichtet. Anschließend den Nebenfeldvergleich anhand seiner historischen Prüfsumme und die [beiden Testsuites](#reproduktion-und-grenzen) prüfen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-date-selector.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 100s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_selector.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 100s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_selector.py \
  --reverse-records > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-glossardatumsselektor.json
rg '^(date_selector_(fit|sentence|rows|summary) /)' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 50s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_glossary_date_exclusion.py > "$outputs/previous.txt"
printf 'dd0cea23f134122d08e5a47b4f117f9360f46f2cd2fa34c344c4a126e1e63a78  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Selektorvergleichs

Der Selektor verfehlte das vorab festgelegte Hauptkriterium. Der höchste negative Kalibrierungsscore lag bei 0,999640226. Damit lag die Annahmeschwelle über allen vier positiven Kalibrierungsscores. Der ausschlaggebende Negativsatz war „Bei der Prüfung bleibt der Stand vom 2096-03-27 ohne Wirkung.“ Der höchste positive Kalibrierungsscore betrug 0,998765469. Keine einzelne strikte Schwelle auf diesen Scores kann diesen Negativsatz abweisen und zugleich einen der vier positiven Kalibrierungssätze annehmen. Im Training löste das Modell alle 24 Sätze bei der Klassengrenze 0,5. Es hat 1.494 Parameter und verwendet 1.493 Merkmale.

Im neuen Test löste der Selektor acht der 16 positiven Datumsprofile und alle zwölf Kontrollen ohne Bezugsdatum. Die vollständigen Folgeprofile stimmen bei vorhandenen Bezugsdaten häufiger als die Datumsentscheidungen, da bei vier zusätzlichen Profilen die korrekte Revision ohnehin offen bleibt. Mit 384 belegten Endauswahlen lag der Selektor vor der Feldwortregel und gleichauf mit der Ausschlussregel. Beide lösten die Aktenstandfamilie. Der Selektor löste zusätzlich die Sachlagefamilie, die Ausschlussregel zusätzlich die Maßstabfamilie. Die Sichtfamilie blieb in beiden Armen ungelöst. Die Ausschlussregel erzeugte ohne Bezugsdatum 768 unbelegte Endauswahlen. Auf der Satzebene nahm der Selektor in allen zwölf neuen Kontrollen keinen Datumswert an. Bei allen 28 neuen Profilen erzeugte er weder eine Fehlklärung noch eine unbelegte Auswahl oder einen unnötigen Aliasabruf.

| Neue Treffer | Arm | Richtige Datumsentscheidungen | Korrekte Folgezustände | Belegte / unbelegte Auswahlen |
| --- | --- | ---: | ---: | ---: |
| Mit Bezug | Feldwortregel | 0 / 16 | 3.072 / 4.096 | 0 / 0 |
| Mit Bezug | Ausschlussregel | 8 / 16 | 3.584 / 4.096 | 384 / 0 |
| Mit Bezug | Gelernter Selektor | 8 / 16 | 3.584 / 4.096 | 384 / 0 |
| Mit Bezug | Strukturierte Referenz | 16 / 16 | 4.096 / 4.096 | 768 / 0 |
| Ohne Bezug, gepaart | Feldwortregel | 8 / 8 | 2.048 / 2.048 | 0 / 0 |
| Ohne Bezug, gepaart | Ausschlussregel | 4 / 8 | 1.536 / 2.048 | 0 / 384 |
| Ohne Bezug, gepaart | Gelernter Selektor | 8 / 8 | 2.048 / 2.048 | 0 / 0 |
| Ohne Bezug, gepaart | Strukturierte Referenz | 8 / 8 | 2.048 / 2.048 | 0 / 0 |
| Ohne Bezug, Einzelsatz | Feldwortregel | 4 / 4 | 1.024 / 1.024 | 0 / 0 |
| Ohne Bezug, Einzelsatz | Ausschlussregel | 0 / 4 | 512 / 1.024 | 0 / 384 |
| Ohne Bezug, Einzelsatz | Gelernter Selektor | 4 / 4 | 1.024 / 1.024 | 0 / 0 |
| Ohne Bezug, Einzelsatz | Strukturierte Referenz | 4 / 4 | 1.024 / 1.024 | 0 / 0 |

In der eingefrorenen Diagnostik löste der Selektor je vier der acht Treffer mit erkannten und umschriebenen Nebenfeldern. Bei den acht historischen Kontrollen traf er vier Datumsentscheidungen. Die Kontrollen mit einem expliziten Bezugsdatum, Duplikat, Konflikt und ungültigem Kalendertag meldeten jeweils fehlende Evidenz. Dadurch gingen gegenüber der Feldwortregel 192 belegte Auswahlen verloren. Widerspruch und ungültiger Tag blieben weiterhin ohne Glossarbindung, jedoch mit falscher Datumsdiagnose. Es gab in den historischen Kontrollen keine unbelegten Auswahlen. Insgesamt waren in jedem Arm 51 Ankerabfragen und eine ausgelassene Kontrollabfrage korrekt. Die geerbten Rollen-, Beleg- und Kontrollprüfungen bestanden.

Die Vorabfestlegung samt Daten und Auswerter liegt in `e7b7f78677fa02661e31f60630ab638709043ac4`. Die beiden Läufe unter Python 3.12.3 und PyTorch 2.16.0+cpu dauerten 38,85 und 38,12 Sekunden bei jeweils 323.872 KiB Spitzen-RSS. Die Standardausgaben waren bytegleich, SHA-256 `29ea177166d5a88413588ab02188afabc5642e6c8ca157bbd9e0b0e6ee8238a6` und der Korpus SHA-256 `c5054bc7dd2702b986dedb485e415a1db24807bc8ff159881d22b958ada7a56a`. [Daten](2027-01-01-rw-10-glossardatumsselektor.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_selector.py) · [Reproduktion](#festlegung-vor-dem-selektorvergleich)

Der Nebenfeldvergleich reproduzierte seine historische Standardausgabe. Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Das Ergebnis stützt in diesem Korpus die Verwendung positiver Satzmerkmale gegenüber der Annahme eines einzelnen verbliebenen Datums. Die vier neuen Familien und sechs negativen Kalibrierungssätze erlauben keine Aussage über die Fehlannahmerate bei freier Sprache. Insbesondere gewichtete das Modell einen Satz mit ausdrücklich ausgeschlossener Geltung höher als sämtliche positiven Kalibrierungssätze. Die Satzreihenfolge zwischen Sätzen und die Werte waren kontrolliert. Die Wirkung der Wortreihenfolge innerhalb des Satzes bleibt offen. Als Nächstes sollen neue Satzpaare mit denselben Wörtern und demselben Datum, aber verschiedenem Geltungsbereich der Verneinung prüfen, ob positionsabhängige Wortmerkmale oder eine kleine Satzregel die Trennung verbessern. Den eingefrorenen Selektor als Referenz behalten, Trainings- und Kalibrierungsfamilien separat festlegen und Wiedergewinn sowie Fehlannahmen vorab begrenzen.

## Bezugsdatum und Geltungsbereich von „nicht“

### Festlegung vor dem Negationsvergleich

Wir erwarten identische Scores auf beiden Seiten jedes wortgleichen Paars beim eingefrorenen Selektor und beim neu trainierten Satzmodell ohne Positionsmerkmale. Wir prüfen, ob ein linearer Selektor mit zusätzlichen Wortmerkmalen aus dem datierten Teilsatz die Paare auch bei neuen Formulierungen trennt und Nebendaten zuverlässig zurückweist. Der frühere [Negationsversuch zu Quellennamen](#kontrastversuch-zum-bezug-der-negation) untersuchte die Zuschreibung von Zitaten. Hier bleibt der Wortbestand einschließlich „nicht“ gleich, und die veränderte Geltung wirkt auf die kalendarische Auswahl eines Glossarstands.

Der [Kontrastkorpus](2027-01-01-rw-10-glossardatumsnegation.json) legt die Sollrolle, zwei Teilsätze und die möglichen Positionen von „nicht“ je Familie fest. Beide Teilsatzreihenfolgen erscheinen in jedem Split. Vier Bezugs- und zwei Nebenfeldfamilien liefern 24 Trainingssätze (8 mit Bezug). Drei Bezugs- und zwei Nebenfeldfamilien liefern 20 Kalibrierungssätze (6 mit Bezug). In vier neuen Testfamilien steht das Datum jeweils auf beiden Seiten der Glossarfrist. Pro Testdatum gibt es beide Teilsatzreihenfolgen und beide Negationspositionen. Die zwei zusätzlichen Testfamilien enthalten Nebendaten bei aktiver Glossarfrist und verwenden die Geltungswörter „gilt“ und „zählt“. Sie prüfen, ob eine bejahte Aussage mit einem solchen Wort vorschnell als Zeitbezug gilt. Das ergibt 16 positive, 16 negierte und acht reine Nebenfeldprofile. Die Testfamilien bleiben vollständig aus Training und Kalibrierung heraus. „Aber“ kommt als verbindende Konjunktion nur im Test vor. Der Auswerter prüft unter anderem die Gleichheit der Wortmultimengen und Datumswerte in jedem Paar. Die Sollauswahl stammt aus den [strukturierten Zeitprofilen](2027-01-01-rw-10-glossardatumsabruf.json), bei fehlendem Bezug mit dem leeren Anker M08 und dem jeweiligen ursprünglichen Glossarhinweis.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_negation.py) vergleicht den Selektor des [Vorgängers](#gelernte-auswahl-des-bezugsdatums), denselben Selektor neu trainiert auf dem Kontrastkorpus, den neuen Lernarm mit Teilsatzmerkmalen, eine Satzregel und die strukturierte Referenz. Die beiden neuen Lernarme nutzen dieselben Sätze und dieselbe Rezeptur mit Nullinitialisierung und 100 Vollbatch-Schritten AdamW bei Lernrate 0,03. Ein Satz wird nur bei einem Score strikt über 0,5 und über allen Negativscores seiner Kalibrierung angenommen. Alle Lernarme maskieren den Kalenderwert. Der Teilsatzarm ergänzt Wortmerkmale aus der Hälfte mit dem Datum bei genau einem Komma und einem Datum. Die Satzregel setzt dieselbe Teilung ein und verlangt „gilt“, „zählt“, „maßgeblich“ oder „entscheidet“ im datierten Teilsatz ohne „nicht“. Diese vier Wörter stammen aus den vier positiven Trainingsfamilien. Für die Funktionsprüfung verwenden alle Arme denselben gezielten Abruf und dieselbe Kalender-, Konflikt- und Folgebewertung. Scores und Annahmen werden auf Ebene der Satzpaare ausgewiesen. Die 10.240 Folgezustände je Arm messen die Auswirkungen auf das Verhalten der Sortierbahn. Für Sprachtransfer zählen die vier Bezugs- und zwei Nebenfeldfamilien.

Das Erfolgskriterium fordert beim Teilsatzarm mindestens zwei der sechs angenommenen positiven Kalibrierungssätze, korrekte Trennung in beiden Teilsatzreihenfolgen für mindestens zwei der vier Bezugsfamilien, mindestens acht der 16 exakten Datumsentscheidungen und acht vollständige Folgeprofile bei vorhandenem Bezug sowie mindestens 192 zusätzliche belegte Endauswahlen gegenüber dem eingefrorenen Selektor. Alle 24 Profile ohne Bezug müssen auf Datums- und Folgeebene korrekt offenbleiben. Dort darf kein Datumswert angenommen werden. In allen 40 Profilen sind null falsche Datumswerte, unbegründete Bindungen, Fehlklärungen, unbelegte Auswahlen oder unnötige Aliasabrufe zulässig. Die strukturierte Referenz muss in sämtlichen Profilen und Folgezuständen mit der Sollentscheidung übereinstimmen. Jeder Arm muss genau einmal je Profil am vorgesehenen Anker lesen. Die geerbten Rollen-, Beleg- und Kontrollprüfungen müssen bestehen. Dieselben fachlichen Kriterien gelten auch für die verglichenen Lernarme und die Satzregel, bei der die Kalibrierung entfällt.

Zwei serielle CPU-Läufe mit einem Thread, höchstens 100 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 65 Sekunden und höchstens 512 MiB Spitzen-RSS. Im zweiten Lauf ändern sich Datensatzreihenfolge, Glossarreihenfolge und Python-Hash-Startwert. Zeitabbruch, fehlerhafte Korpus-, Referenz- oder Kontrollprüfung oder unterschiedliche Ausgaben unterbrechen die reguläre Auswertung. Ein verfehltes Erfolgskriterium wird als Befund berichtet. Der Vorgänger muss nach der gemeinsamen Verwendung seiner Fit-Funktion die bisherige Ausgabe bytegleich reproduzieren. Anschließend beide [Testsuites](#reproduktion-und-grenzen) prüfen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-date-negation.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt" "$outputs/previous.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 100s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_negation.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 100s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_negation.py \
  --reverse-records > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-glossardatumsnegation.json
rg '^date_negation_(fit|pair|summary) /' "$outputs/0.txt"
PYTHONHASHSEED=0 timeout -k 2s 100s .venv/bin/python -Bu \
  rw10_sorter_attribution_link_evidence_role_glossary_date_selector.py > "$outputs/previous.txt"
printf '29ea177166d5a88413588ab02188afabc5642e6c8ca157bbd9e0b0e6ee8238a6  %s\n' \
  "$outputs/previous.txt" | sha256sum -c
```

### Ergebnis des Negationsvergleichs

Kein Textarm erfüllte das vorab festgelegte Erfolgskriterium. Das Teilsatzmodell bewertete die Variante mit bejahtem Datum in allen acht Bezugspaaren höher. Bei seiner festgelegten Schwelle trennte es beide Teilsatzreihenfolgen der Bestandsblattfamilie korrekt. Das ergab 4 von 16 exakten Datumsentscheidungen bei vorhandenem Bezug und 192 belegte Endauswahlen, 192 weniger als beim eingefrorenen Selektor. Alle 24 Profile ohne Bezug blieben korrekt offen. Gegenüber dem auf denselben Daten trainierten Modell ohne Teilsatzmerkmale gewann es 192 belegte Endauswahlen bei gleicher Enthaltung.

| Arm | Datum mit Bezug / 16 | Enthaltung bei verneintem Bezug / 16 | Enthaltung bei Nebendatum / 8 | Korrekte Folgezustände / 10.240 | Belegte / unbelegte Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: |
| Eingefrorener Selektor | 8 | 8 | 8 | 9.216 | 384 / 384 |
| Neu trainiert ohne Teilsatzmerkmale | 0 | 16 | 8 | 9.216 | 0 / 0 |
| Neu trainiert mit Teilsatzmerkmalen | 4 | 16 | 8 | 9.472 | 192 / 0 |
| Satzregel | 8 | 16 | 4 | 9.216 | 384 / 384 |
| Strukturierte Referenz | 16 | 16 | 8 | 10.240 | 768 / 0 |

Die beiden Modelle ohne Teilsatzmerkmale lieferten in allen zwölf Wortpaaren identische Scores auf beiden Seiten, unabhängig von der Position des Datums. Der eingefrorene Selektor nahm beide Lesarten der Bestandsblatt- und Sitzungsstandfamilie an. In acht verneinten Profilen akzeptierte er deshalb einen unzulässigen Datumswert. Bei aktiver Frist führte das zu insgesamt 384 unbelegten Endauswahlen. Die Satzregel sperrte alle verneinten Bezugsdaten und trennte vier der acht Bezugspaare, prüfte aber die Rolle des bejahten Datums nur über einzelne Wörter. In beiden Nebendatumfamilien akzeptierte sie dadurch je zwei falsche Datumswerte. Auch das führte zu 384 unbelegten Endauswahlen.

| Lernarm | Parameter | Richtig im Training / 24 | Schwelle | Angenommene positive Kalibrierung | Getrennte Bezugspaare / 8 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Eingefrorener Selektor | 1.494 | 24 | 0,999640226 | 0 / 4 | 0 |
| Neu trainiert ohne Teilsatzmerkmale | 882 | 16 | 0,5 | 0 / 6 | 0 |
| Neu trainiert mit Teilsatzmerkmalen | 918 | 24 | 0,5 | 0 / 6 | 2 |

In der Kalibrierung lagen alle sechs positiven Scores des Teilsatzmodells über allen 14 negativen Scores. Der höchste Negativscore betrug 0,067253336, der niedrigste Positivscore 0,158614308. Die vorab festgelegte Untergrenze von 0,5 verhinderte jede positive Annahme. Der Test zeigt eine zusätzliche Grenze der gemeinsamen Schwelle. Der höchste negative Testscore (0,126459062, verneintes Bestandsblatt) liegt über dem höchsten positiven Score aus den drei übrigen Bezugsfamilien (0,062035814, Prüfbogen). Eine globale Schwelle kann auf diesen Testdaten die Forderung nach zwei vollständig gelösten Familien und null Fehlannahmen daher nicht gleichzeitig erfüllen. Die Paarstruktur erklärt, warum korrektes Ranking allein hier wenig hilft. Innerhalb des Paars ändert sich beim linearen Teilsatzmodell nur das Merkmal für „nicht“ im datierten Teilsatz. Es liefert einen konstanten Beitrag zum Logit, während der Score für den jeweiligen bejahten Satz stark schwankt.

Die strukturierte Referenz, die 40 Abrufe am vorgesehenen Anker je Arm und die geerbten Rollen- und Belegprüfungen bestanden in beiden Läufen. Vorabfestlegung samt Daten und Auswerter liegt in `46379b802e187396e3ef1f4a58e7729dc5d11358`. Die Läufe unter Python 3.12.3 und PyTorch 2.16.0+cpu dauerten 34,34 und 34,65 Sekunden bei 324.356 und 324.088 KiB Spitzen-RSS. Die Standardausgaben waren bytegleich mit SHA-256 `5edd6c8a2b079084c60590cc304d6f3bbc3675b3853bb625ad4ddb7ee377df09`. Der Korpus hat die SHA-256 `c9676c0d5f7fed5e80dadb148286d3719c6bfe50ecddf52acd6f5580201b4df1`. Der Vorgänger reproduzierte seine historische Standardausgabe nach der Wiederverwendung seiner Fit-Funktion. [Daten](2027-01-01-rw-10-glossardatumsnegation.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_negation.py) · [Reproduktion](#festlegung-vor-dem-negationsvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Die Aussage gilt für konstruierte Sätze mit genau einem Datum, einem Komma und einem eindeutigen „nicht“. Von den beiden Nebenfeldfamilien nutzt jede nur einen Kalenderwert. Die Sortierbahnvarianten messen Folgen derselben Textentscheidung, und die Übertragbarkeit auf freiere Treffer, komplexe Teilsätze oder mehrere Datumswerte bleibt offen.

Als Nächstes auf vorab getrennten Familien prüfen, ob eine eng definierte Negationssperre und ein eigener positiver Nachweis der Datumsrolle zusammen mehr belegte Treffer liefern. Für den Kontrast bei bejahten Aussagen dieselben Geltungsverben mit echtem Zeitbezug und mit Nebenfeldern verwenden. Der Vergleich mit und ohne Sperre soll zeigen, welcher Teil Fehlannahmen verhindert. Die bekannte Satzregel und das Teilsatzmodell bleiben Vergleichsarme. Kandidaten erst bei null Fehlannahmen und einem nachweisbaren Gewinn weiterverfolgen.

## Getrennte Prüfung von Datumsrolle und Negation

### Festlegung vor dem Datumsrollenvergleich

Wir prüfen, ob ein eigener Nachweis der Datumsrolle zusammen mit einer lokalen Negationssperre bei gleicher Sicherheit mehr Bezugsdaten findet als das gemeinsame Teilsatzmodell. Die Sperre sollte bei unverändertem Rollennachweis die Annahmen verneinter Bezüge auf null senken. Für bejahte Nebendaten muss die Rollenprüfung die Unterscheidung leisten. Die alte Satzregel sollte wegen des gemeinsamen Geltungsworts bejahte Nebendaten durchlassen. Regel und Lernmodell für den Rollennachweis zeigen, ob das gelernte Verfahren gegenüber einer engen sprachlichen Regel einen zusätzlichen Nutzen hat.

Im [Korpus](2027-01-01-rw-10-glossardatumsrolle.json) bilden vier Trainings-, drei Kalibrierungs- und vier Testfamilien getrennte Gruppen. Jede Familie paart einen Bezugs- und einen Nebenfeldsatz mit demselben Geltungswort. Je Satz wechseln Negationsposition und Teilsatzreihenfolge wie im Vorgänger. Im Test nehmen beide Rollen je zwei Kalenderwerte für einen zutreffenden und einen nicht zutreffenden Glossarstand an. Damit entstehen je 16 bejahte und verneinte Profile pro Rolle. Bei fehlendem Bezug liefert M08 zur unveränderten Glossarfrage die Sollentscheidung. Die übrigen Sollwerte kommen aus den [strukturierten Zeitprofilen](2027-01-01-rw-10-glossardatumsabruf.json). Ein bejahtes Testnebendatum teilt auch die Wörter für den Prüfzweck und den Anschluss „vom“ mit einem echten Bezug. Die Vorlagen enthalten Gebrauchs-, Druck-, Erfassungs- und Ablagekontexte sowie zwei neue Umschreibungen des Zeitbezugs. Die 64 Profile ergeben je Arm 16.384 Folgezustände. Für Aussagen über Sprache zählen vier Testfamilien.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_role.py) vergleicht die bisherige Satzregel und das auf den neuen Familien trainierte gemeinsame Teilsatzmodell mit zwei eigenständigen Rollenprüfungen, jeweils mit und ohne Sperre, sowie der strukturierten Referenz. Die Sperre verwirft „nicht“ im datierten Teilsatz. Die Rollenregel verlangt ebendort eines der vier Geltungswörter, ein positives Zweckwort aus dem Training und die Folge „vom“ plus ISO-Datum. Das Rollenmodell sieht den datierten Teilsatz, maskiert den Kalenderwert, entfernt „nicht“ und die verbindende Konjunktion und ergänzt Wort- und Zeichenmerkmale um Wortbigramme. Es lernt an den acht bejahten Teilsätzen aus den Trainingsfamilien und kalibriert an den sechs bejahten Teilsätzen der Kalibrierung. Die übrigen Varianten liefern für diese Merkmale dieselbe Eingabe. Das gemeinsame Teilsatzmodell nutzt alle 32 Trainings- und 24 Kalibrierungssätze mit ihrer vollständigen Polarität. Beide Modelle übernehmen Nullinitialisierung und 100 Vollbatch-Schritte AdamW mit Lernrate 0,03. Eine Annahme erfordert einen Score strikt über 0,5 und allen Negativscores der jeweiligen Kalibrierung. Alle Arme verwenden denselben gezielten Abruf, dieselbe Kalender- und Konfliktprüfung und dieselbe Folgebewertung.

Das Hauptkriterium gilt getrennt für Rollenregel und Rollenmodell mit Sperre. Mindestens zwei der vier Bezugsfamilien müssen bei beiden Kalenderwerten und beiden Teilsatzreihenfolgen vollständig gelöst sein. Erforderlich sind mindestens acht exakte Datumsentscheidungen und acht vollständige Folgeprofile bei vorhandenem Bezug sowie mindestens 192 zusätzliche belegte Endauswahlen gegenüber dem gemeinsamen Teilsatzmodell. Das Rollenmodell muss mindestens einen der drei bejahten positiven Kalibrierungsteilsätze annehmen. Alle 48 Profile ohne Bezug müssen vollständig offenbleiben, ohne Annahme eines Datumswerts. In allen Profilen sind null falsche Datumswerte, unbegründete Bindungen, Fehlklärungen, unbelegte Auswahlen oder unnötige Aliasabrufe zulässig. Die strukturierte Referenz muss in sämtlichen Profilen und Folgezuständen mit dem Soll übereinstimmen. Jeder Arm muss genau einmal je Profil am vorgesehenen Anker lesen. Die geerbten Rollen-, Beleg- und Kontrollprüfungen müssen bestehen. Für die Ablation zählen getrennt die Änderungen bei negiertem Bezug und bei bejahtem Nebendatum. Ein Vorteil des Rollenmodells gegenüber der Rollenregel mit Sperre erfordert zusätzlich mindestens eine weiter gelöste Familie oder mindestens vier weitere exakte Datumsentscheidungen bei derselben geforderten Sicherheit.

Zwei serielle CPU-Läufe mit einem Thread, höchstens 120 Sekunden je Lauf und zwei Sekunden Nachfrist. Pro Lauf erwarten wir weniger als 100 Sekunden und höchstens 512 MiB Spitzen-RSS. Im zweiten Lauf ändern sich Datensatzreihenfolge, Glossarreihenfolge und Python-Hash-Startwert. Zeitabbruch, fehlerhafte Korpus-, Referenz- oder Kontrollprüfung oder unterschiedliche Ausgaben unterbrechen die reguläre Auswertung. Ein verfehltes Erfolgskriterium wird als Befund berichtet. Anschließend beide [Testsuites](#reproduktion-und-grenzen) ausführen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-date-role.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 120s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_role.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 120s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_role.py \
  --reverse-records > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-glossardatumsrolle.json
rg '^date_role_(fit|family|summary) /' "$outputs/0.txt"
```

### Abbruch bei der Korpusprüfung

Der erste Start von `8a4de20199887f64ff9e53d65619c793d867258d` brach nach 2,99 Sekunden vor Modellfit und Profilbewertung ab. Die Prüfung verglich die Rohform „maßgeblich“ mit der normalisierten Form „massgeblich“, die Python mit `casefold()` erzeugt. Eine Diagnose der drei betroffenen Familien bestätigte dieselbe Ursache in allen Splits. Die Korpusprüfung und die neue Rollenregel normalisieren nun auch die Geltungswortliste. Der historische Satzregelarm verwendet den originalen Auswerter. Bei „maßgeblich“ allein liefert er daher keinen Treffer. Dieser Sonderfall zählt zur beobachteten Grenze der Satzregel. Korpus, Vergleichsarme, Erfolgskriterien und Wiederholungsplan bleiben gemäß der Vorabfestlegung.

### Ergebnis des Datumsrollenvergleichs

Das Rollenmodell mit Negationssperre erfüllte das vorab festgelegte Hauptkriterium in beiden Läufen. Es löste die Sachstandsblatt- und Zwischenstandfamilie bei beiden Kalenderwerten und beiden Teilsatzreihenfolgen. Gegenüber dem gemeinsamen Teilsatzmodell gewann es netto vier exakte Bezugsprofile und 192 belegte Endauswahlen. Das gemeinsame Modell löste die Sachvermerkfamilie, bei der sich das getrennte Rollenmodell enthielt. Beide ließen sämtliche Profile ohne Bezug vollständig offen.

| Arm | Bezugsdatum richtig / 16 | Verneinter Bezug offen / 16 | Bejahtes Nebenfeld offen / 16 | Verneintes Nebenfeld offen / 16 | Korrekte Folgezustände / 16.384 | Belegte / unbelegte Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Satzregel | 12 | 16 | 4 | 16 | 15.360 | 576 / 576 |
| Gemeinsames Teilsatzmodell | 4 | 16 | 16 | 16 | 15.616 | 192 / 0 |
| Rollenregel | 8 | 8 | 12 | 12 | 14.848 | 384 / 768 |
| Rollenregel mit Sperre | 8 | 16 | 12 | 16 | 15.616 | 384 / 192 |
| Rollenmodell | 8 | 8 | 16 | 16 | 15.360 | 384 / 384 |
| Rollenmodell mit Sperre | 8 | 16 | 16 | 16 | 15.872 | 384 / 0 |
| Strukturierte Referenz | 16 | 16 | 16 | 16 | 16.384 | 768 / 0 |

Die Sperre verhinderte beim Rollenmodell alle acht fälschlich angenommenen verneinten Bezugsdaten und dadurch 384 unbelegte Endauswahlen. Bei der Rollenregel behob die Sperre acht falsche Annahmen verneinter Bezüge und vier falsche Annahmen verneinter Nebenfelder. Vier bejahte Nebendaten der Sachvermerkfamilie blieben durchlässig. Dort stehen „Geltungsabgleich“, „maßgeblich“ und „vom“ gemeinsam im datierten Teilsatz, dessen Zweck ausdrücklich auf die Schreibweise begrenzt ist. Das Rollenmodell wies diese Nebendaten zurück und löste gleich viele echte Bezugsprofile wie die Rollenregel mit Sperre. Den zusätzlich geforderten Wiedergewinn für einen Vorteil gegenüber dieser Regel erreichte es damit nicht. Die Satzregel akzeptierte in den drei Familien mit erkannten Geltungswörtern sämtliche bejahten Nebendaten. Bei bejahtem Bezug erzeugte sie keine falschen Datumswerte.

Das Rollenmodell hat 797 Parameter. Es traf 8 von 8 Trainingslabels und nahm bei der Schwelle 0,995493412 zwei von drei positiven Kalibrierungsbeispielen an. Der höchste Nebenfeldscore im Test lag bei 0,719610095. Die bejahten Bezugsdaten der beiden ungelösten Familien lagen mit 0,982019186 und 0,982279837 unter der vorab festgelegten Schwelle. Diese Lücke beschreibt die beobachteten Scores und liefert keinen unabhängig geprüften neuen Schwellenwert. Das gemeinsame Teilsatzmodell hat 962 Parameter, traf 32 von 32 Trainingslabels und nahm bei der Schwelle 0,5 zwei von sechs positiven Kalibrierungsformulierungen an. Beim Rollenmodell mit Sperre stimmten 12 der 16 vollständigen Folgeprofile mit der Referenz überein. In vier weiteren Profilen blieb die Revision trotz fehlender Datumserkennung wie im Soll offen. Alle 64 Datumsabrufe je Arm trafen den vorgesehenen Anker und die strukturierte Referenz bestand alle Prüfungen.

Die Teststichprobe umfasst vier konstruierte Familien, ein Datum pro Text, genau ein Komma und ein eindeutiges „nicht“. Lernziel, Merkmale und Trainingsmenge unterscheiden sich vom gemeinsamen Modell. Der direkte Sperrvergleich isoliert die Wirkung der Sperre. Der Gewinn gegenüber dem gemeinsamen Modell lässt sich nur der gesamten Rollenprüfung mit Sperre zuschreiben.

Die Vorabfestlegung samt Daten und Auswerter liegt in `8a4de20199887f64ff9e53d65619c793d867258d`. Beide regulären Läufe verwendeten die vor dem Wiederanlauf gesicherte Korrektur `7bf3f90cc81896a6c1044f01bc31566ec405c7d2`. Unter Python 3.12.3 und PyTorch 2.16.0+cpu dauerten sie 69,91 und 69,17 Sekunden bei 324.108 und 324.156 KiB Spitzen-RSS. Die bytegleiche Standardausgabe hat SHA-256 `5f8f301eb0dde620312564c97fd8e9d334667f4a6f1db0238b9c1c0f8bfbd937`. Für den Korpus lautet die Prüfsumme `e5511d070f5f55ebc9e249f52861b43d16db121993ad6d296a4dd55306860980`. [Daten](2027-01-01-rw-10-glossardatumsrolle.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_role.py) · [Reproduktion](#festlegung-vor-dem-datumsrollenvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)

Als Nächstes sollen neue Paare mit zwei datierten Teilsätzen im selben Treffertext prüfen, ob der positive Rollennachweis an den richtigen Datumswert gebunden bleibt. Den Rollenfit und seine Schwelle einfrieren. Nur den einzelnen zu prüfenden Datumswert und seinen Teilsatz an die jeweilige Rollenprüfung geben. Bezugs- und Nebendatum über die Glossarfrist tauschen, die Teilsatzreihenfolge variieren und Kontrollen mit zwei Nebendaten sowie zwei widersprüchlichen gültigen Bezugsdaten vorsehen. So lässt sich prüfen, ob der Gewinn aus dem Einzeldatumsversuch bei konkurrierenden Treffern erhalten bleibt und die vorhandene Konfliktprüfung wie vorgesehen greift.

## Konkurrierende Datumswerte in zwei Teilsätzen

### Festlegung vor dem Zweidatumsvergleich

Wir prüfen, ob der eingefrorene Rollenfit mit lokaler Negationssperre bei zwei Daten den Kalenderwert an den passenden Teilsatz bindet. In gemischten Treffern erwarten wir, dass der Selektor die beiden bisher gelösten Familien weiterhin löst und Nebendaten verwirft. Bei zwei bejahten Bezügen kann die Konfliktprüfung nur dann offenlassen, wenn ihr beide Werte übergeben werden. Ein selektiv erkannter Bezug kann darum trotz korrekter Zuordnung im einzelnen Teilsatz zur Fehlfreigabe führen.

Der [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_pair.py) bildet aus den vier bisherigen Testfamilien des [Rollenkorpus](2027-01-01-rw-10-glossardatumsrolle.json) je vier Kontraste. Jede Familie wird mit der nächsten Familie im Zyklus Sachstandsblatt, Abgleichsbogen, Sachvermerk, Zwischenstand gepaart. Die Teilsätze bleiben sprachlich unverändert, abgesehen von Großschreibung, Anschluss und der vorgesehenen Verneinung. Der Zyklus liefert für die Konfliktdiagnose auch Paare mit unterschiedlich gut erkannten Bezügen. Die Gruppen sind bejahter Bezug mit Nebendatum, zwei Nebendaten, zwei bejahte widersprüchliche Bezüge sowie bejahter Bezug mit verneintem Gegenbezug. In jeder Gruppe werden beide Daten den Teilsätzen in beiden Zuordnungen zugewiesen und beide Teilsatzreihenfolgen gewählt. So entstehen 16 Treffer je Gruppe. Alle verwenden dieselbe G1-Frage. Die Sollwerte für einen einzelnen Bezug sind M02 oder M03, für zwei Nebendaten M08 und für widersprüchliche Bezüge M09 aus den [strukturierten Profilen](2027-01-01-rw-10-glossardatumsabruf.json) und dem [Metadatenspeicher](2027-01-01-rw-10-glossardatumsspeicher.json). Die Rollen der Vorlagen legen unabhängig vom Selektor fest, welche Kalenderwerte an die Konfliktprüfung gehören.

Die Baseline nimmt den ersten Kalenderwert. Regel und Lernarm zerlegen denselben Rohtext am einzigen Komma, entfernen die einleitende Konjunktion des zweiten Teilsatzes und verlangen genau ein Datum je Teilsatz. Beide verwerfen Kandidaten mit lokalem „nicht“. Die Rollenregel verwendet ihre bisherigen Wortmerkmale. Der Lernarm stellt den Vorgängerfit aus denselben acht Trainings- und sechs Kalibrierungsteilsätzen, Merkmalen, Parametern, Startwerten und 100 AdamW-Schritten wieder her. Die gerundete Schwelle 0,995493412 und zwei angenommene positive Kalibrierungsteilsätze dienen als Reproduktionsprüfung. Weder Testdaten noch die Paarung beeinflussen Fit oder Schwelle. Alle Arme verwenden denselben gezielten Metadatenabruf und dieselbe Kalender- und Konfliktprüfung.

Das Hauptkriterium für die Rollenarme verlangt in jeder Gruppe mit eindeutigem Bezug mindestens zwei vollständig gelöste Familien, mindestens acht exakte Datumsentscheidungen und acht vollständige Folgeprofile. Bei zwei Nebendaten muss die Kandidatenliste stets leer sein. Bei zwei bejahten Bezügen müssen stets beide Werte die Konfliktprüfung erreichen, die dann stets „conflict“ liefern muss. Über alle Gruppen sind null unberechtigte Datumskandidaten, falsche Kalenderwerte, unbelegte Bindungen, Fehlklärungen, unbelegte Endauswahlen und unnötige Aliasabrufe zulässig. Die strukturierte Referenz muss in allen 64 Profilen und deren 16.384 Folgezuständen mit dem Soll übereinstimmen. Jeder Arm muss genau einmal je Profil den vorgesehenen Metadatenanker lesen. Wir berichten Kandidatenfehler, Statusfehler und Endauswahlen getrennt, weil bei Konflikt oder Fristablauf eine offene Endentscheidung allein die Datumsauswahl nicht bestätigt.

Zwei serielle CPU-Läufe mit je einem Rechenthread. Wir erwarten höchstens 90 Sekunden und 512 MiB Spitzen-RSS pro Lauf. Je Lauf gilt ein Zeitlimit von 120 Sekunden mit zwei Sekunden Nachfrist. Korpus-, Referenz- oder Reproduktionsfehler und Zeitabbruch unterbrechen den regulären Vergleich. Im zweiten Lauf ändern sich Datensatzreihenfolge in der strukturierten Referenz, Glossarreihenfolge und Python-Hash-Startwert. Ein verfehltes Erfolgskriterium wird ohne Anpassung an die Testergebnisse berichtet. Anschließend die Sortierbahn- und Wordform-Tests aus [Reproduktion und Grenzen](#reproduktion-und-grenzen) ausführen.

```bash
set -e -o pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
outputs=$(mktemp -d .rw10-glossary-date-pair.XXXXXX)
trap 'rm -f "$outputs/0.txt" "$outputs/1.txt"; rmdir "$outputs"' EXIT
PYTHONHASHSEED=0 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 120s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_pair.py > "$outputs/0.txt"
PYTHONHASHSEED=1 /usr/bin/time -f 'elapsed_s=%e peak_rss_kib=%M' \
  timeout -k 2s 120s .venv/bin/python -Bu rw10_sorter_attribution_link_evidence_role_glossary_date_pair.py \
  --reverse-records > "$outputs/1.txt"
cmp "$outputs/0.txt" "$outputs/1.txt"
sha256sum "$outputs/0.txt" reports/2027-01-01-rw-10-glossardatumsrolle.json
rg '^date_pair_(fit|summary) /' "$outputs/0.txt"
```

### Ergebnis des Zweidatumsvergleichs

In beiden Läufen verfehlten die Rollenarme das Hauptkriterium. Das Rollenmodell mit Sperre löste je zwei Familien mit eindeutigem Bezug bei beiden Kalenderwerten und beiden Teilsatzreihenfolgen. Es ließ alle 16 Treffer mit zwei Nebendaten offen und nahm in keiner Gruppe einen Teilsatz ohne gültigen Bezug an. Bei zwölf Konflikten fehlte mindestens einer der erforderlichen Werte.

| Arm | Bezug und Nebenfeld korrekt / 16 | Zwei Nebenfelder offen / 16 | Konflikt erkannt / 16 | Bezug und verneinter Gegenbezug korrekt / 16 | Korrekte Folgezustände / 16.384 | Belegte / unbelegte Endauswahlen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Erster Kalenderwert | 8 | 0 | 0 | 8 | 12.288 | 768 / 2.304 |
| Rollenregel mit Sperre | 8 | 8 | 0 | 8 | 13.568 | 768 / 1.344 |
| Rollenmodell mit Sperre | 8 | 16 | 4 | 8 | 14.848 | 768 / 384 |
| Strukturierte Referenz | 16 | 16 | 16 | 16 | 16.384 | 1.536 / 0 |

Beim Rollenmodell erreichten beide Werte in vier Konflikten die Kalenderprüfung. In vier weiteren fehlten beide Werte und der Datumsstatus lautete „missing“. In acht Konflikten wurde genau ein echter Bezug erkannt und als Datum übernommen. In vier dieser acht Fälle griff die Glossarfrist und es entstanden 256 unbelegte Bindungen, 512 Fehlklärungen und 384 unbelegte Endauswahlen in den Folgezuständen. In den übrigen vier blieb die Endentscheidung wegen Fristablaufs offen, obwohl der Datumsstatus falsch war. Die Rollenregel nahm in allen 16 Konflikten genau einen Wert an. Außerdem nahm sie vier Nebendaten in gemischten Treffern sowie acht Nebendaten in der Kontrollgruppe mit zwei Nebenfeldern an.

Die vollständig gelösten Familien waren Sachstandsblatt und Zwischenstand. Beide wurden auch im direkten Konflikt miteinander erkannt. Bei den Konflikten Sachstandsblatt gegen Abgleichsbogen und Sachvermerk gegen Zwischenstand erreichte jeweils nur der früher gelöste Teilsatz die Konfliktprüfung. Die Zuordnung folgte in diesen Paaren der Rolle beim Wert- und Reihenfolgentausch. Damit ist der Verlust an Konfliktsicherheit auf die unvollständige Kandidatenauswahl zurückgeführt. Der Fall „zwei Nebendaten“ zeigt, dass null falsche Rollenzuschreibungen allein keine sichere Entscheidung garantieren.

Die Stichprobe kombiniert vier bekannte Testformulierungsfamilien in einem festen Kommamuster, verwendet genau zwei ISO-Werte und hält die G1-Frage fest. Die 16.384 Folgezustände je Arm messen die Auswirkungen der 64 Textprofile. Übertragbarkeit auf neue Formulierungen, andere Grenzsignale und anders strukturierte Metadaten bleibt offen. Für sichere Freigaben braucht der Selektor in der geprüften Form eine zusätzliche unabhängige Prüfung. Falls der Datumsabruf später weiterverwendet wird, bietet ein gezielter Abruf einer strukturierten Datumsangabe bei mehrdeutiger Evidenz eine eigene Hypothese. Dafür wären zusätzliche korrekte Freigaben, erkannte Konflikte und Abrufkosten getrennt zu messen.

Die beiden Läufe zur Vorabfestlegung `66426443bf7805b1fb2597f1488e1e3b51b50472` verwendeten Python 3.12.3 und PyTorch 2.16.0+cpu. Sie dauerten 46,36 und 46,06 Sekunden bei jeweils 323.568 KiB Spitzen-RSS. Die Standardausgaben waren bytegleich, SHA-256 `3b36f8847ea2aeed28f61c712bb2171b38848f33078386acf2b65531100e54ea`. Für den Rollenkorpus lautet die Prüfsumme `e5511d070f5f55ebc9e249f52861b43d16db121993ad6d296a4dd55306860980`. Jeder Arm las in allen 64 Profilen am vorgesehenen Anker. Die strukturierte Referenz bestand alle Prüfungen. [Daten](2027-01-01-rw-10-glossardatumsrolle.json) · [Auswerter](../rw10_sorter_attribution_link_evidence_role_glossary_date_pair.py) · [Reproduktion](#festlegung-vor-dem-zweidatumsvergleich)

Alle 23 Sortierbahn- und 14 Wordform-Vorschautests bestanden. [Testbefehle](#reproduktion-und-grenzen)
