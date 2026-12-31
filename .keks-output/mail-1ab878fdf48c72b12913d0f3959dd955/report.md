# GPT-Prüfbericht für KEKS

28. Dezember 2026 · Repository-Stand `8c10d5c`

Das aktuelle GPT-Modul `rw7_model.py`, das auch RW-8 nutzt, hat alle vier vorhandenen Tests bestanden. Auf der CPU lief der Trainingsbenchmark bis 1.024 Tokens und die Inferenz bis zum vollständigen Kontext von 8.192 Tokens. Der GPU-Speicherbedarf bleibt offen, da der KEKS-Prozess keine GPU sieht.

## Speicherprüfung vor dem Lauf

| Ressource | Befund |
| --- | --- |
| Datenträger | 107 GiB frei. Die vorhandene `.venv` belegte rund 1.006 MiB. |
| Arbeitsspeicher | 3,7 GiB insgesamt, davon rund 2,3 GiB verfügbar. Kein Swap. |
| Laufzeitumgebung | Python 3.12.3 und PyTorch `2.16.0+cpu` in `.venv`, ein PyTorch-Rechenthread je Messlauf. |
| GPU | PyTorch meldete jeweils 0 CUDA- und XPU-Geräte. `nvidia-smi` war nicht verfügbar und die Umgebung hatte keine sichtbaren GPU-Gerätedateien. |

Die Läufe nutzten synthetische Eingaben und speicherten keine Modellgewichte auf dem Datenträger. Ein RW-8-Modell mit 3.000 Vokabeleinträgen hat 16.093.368 Parameter. Seine FP32-Gewichte belegen 61,4 MiB. Der Notebook-Checkpoint mit den Modellgewichten benötigt rund 62 MiB, beim atomaren Ersetzen mit temporärer Kopie rund 123 MiB. Gewichte, Gradienten und die zwei AdamW-Momente benötigen zusammen rund 246 MiB RAM oder VRAM vor Aktivierungen und temporären Puffern.

## Was funktioniert hat

- **Vier Unit-Tests** prüfen kausale Attention, die Umwandlung von Gewichten aus dem alten Attention-Format, Trainingsgradienten am Kontextlimit, maskierte Zielpositionen sowie die Abbruchregeln bei der Generierung.
- **Kleiner Trainingslauf.** Ein Modell mit 60.992 Parametern hat in 25 AdamW-Schritten eine wiederholte synthetische Sequenz gelernt. Der Loss auf dieser Sequenz sank von 3,5572 auf 0,0511. Das Modell erzeugte die sieben erwarteten Folgetokens und das Endsignal. Nach dem Speichern und Laden eines Checkpoints im RAM waren die Logits identisch. Der Prozess brauchte maximal rund 305 MiB RAM. Der Versuch prüft die Trainingsmechanik auf bekannten Eingaben.
- **Syntaxprüfung.** Alle 284 Python-Codezellen in den 16 versionierten Notebooks und alle vier versionierten Python-Dateien ließen sich kompilieren.
- **Älteres `gpt.py`.** In einem isolierten Test seiner Modellklassen funktionierten Vorwärtsrechnung, Rückwärtsrechnung, ein AdamW-Schritt und die Generierung mit gleitendem Kontext. Die angelegte finale LayerNorm `ln_f` wird in `forward()` nicht aufgerufen. Beide Parameter dieser Schicht blieben ohne Gradienten.

## CPU-Messwerte

Der vorhandene Benchmark lief in FP32 mit Batchgröße 1, 718 Vokabeleinträgen, sechs Schichten und der eingebauten Dropout-Rate von 0,2. Der RAM-Wert ist der höchste Belegungsstand des Benchmark-Prozesses bis zur jeweiligen Zeile. Die Zeiten sind Einzelmessungen.

| Kontext | Vorwärts | Rückwärts | Prozess-RAM bis dahin |
| ---: | ---: | ---: | ---: |
| 256 Tokens | 0,193 s | 0,225 s | 383 MiB |
| 512 Tokens | 0,394 s | 0,380 s | 515 MiB |
| 1.024 Tokens | 0,961 s | 0,764 s | 963 MiB |

Alle Loss-Werte waren endlich. Aus einem Prompt mit 1.021 Tokens erzeugte das Modell vier Tokens in 1,239 s.

In einem separaten **RW-8-Inferenztest** mit 3.000 Vokabeleinträgen, Batchgröße 1, FP32 und vorgegebenem CPU-Flash-SDPA lieferte das Modell für 8.192 Eingabetokens in 6,329 s durchgehend endliche Logits. Ein einzelnes Folgetoken aus einem vollständig gefüllten Kontext dauerte 6,297 s. Der Spitzenbedarf des Prozesses lag bei rund **568 MiB RAM**.

Der CPU-Trainingsmodus mit Dropout verwendete im Profil den mathematischen SDPA-Kernel. Bei 8.192 Tokens und sechs Köpfen benötigt darin bereits eine einzige dichte FP32-Attention-Matrix 1,5 GiB pro Sequenz. Bei Batchgröße 32 und Padding auf die volle Kontextlänge wären es 48 GiB für diese Matrix allein. Das volle 8.192-Token-Training wurde aus Speichergründen ausgelassen. Der Bedarf auf einer einzelnen GPU hängt vom tatsächlich verwendeten Attention-Kernel, dem Datentyp und den Längen im Batch ab.

## Blockierte Prüfungen

| Prüfung | Grund |
| --- | --- |
| GPU-Lauf und VRAM-Messung | In KEKS war kein GPU-Gerät verfügbar, und der PyTorch-Build unterstützt hier nur die CPU. |
| Vollständiger Lauf der World-v1-Notebooks RW-7 und RW-8 | Beide brachen beim Laden von `world_v1/dataset_batches/full_hybrid_v2_high/dataset.jsonl` mit `FileNotFoundError` ab. Auch der gespeicherte RW-7-Checkpoint `best_model.pt` fehlt im Checkout. |
| Standalone-Start von `gpt.py` | `tiktoken` fehlt. Die Abfrage des öffentlichen Paketindex scheiterte an der DNS-Auflösung von `pypi.org`. Für die vollständige Notebook-Pipeline fehlen außerdem `tokenizers`, NumPy und Matplotlib. |

## Benchmark und Unit-Tests wiederholen

```bash
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m unittest discover -v
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python benchmark_rw7_context.py --device cpu --lengths 256 512 1024 --generate 4
```
