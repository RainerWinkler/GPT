# GPT-Nachprüfung auf KEKS

28. Dezember 2026 · Python 3.12.3 · PyTorch `2.16.0+cpu`

Alle vier Modelltests sind erneut bestanden. Die Notebook-Pipeline von RW-7 und RW-8 lief mit synthetischen Testdaten und `tokenizers` 0.23.3 durch. Die Abhängigkeiten und Eingabedateien pro Einstiegspunkt stehen in der `README.md`.

## Abhängigkeiten

| Paket | Nachprüfung |
| --- | --- |
| `tiktoken` 0.14.0 | Import und Text-Roundtrip mit `r50k_base` erfolgreich. Der direkte Abruf der Encoding-Datei scheiterte zunächst an der DNS-Auflösung in der Sandbox. Über die freigegebene Netzwerkverbindung ließ sich die öffentliche Datei in einen temporären Repository-Cache laden. |
| `tokenizers` 1.0.1 | Import erfolgreich. `tokenizers.trainers.BpeTrainer` und `Tokenizer.train_from_iterator` fehlen. Die vorhandenen JSON-Dateien ließen sich laden, das von den Notebooks erwartete `.encode()` war auf dem geladenen Objekt nicht verfügbar. |
| `tokenizers` 0.23.3 | Die im Repository festgelegte Version wurde vom öffentlichen Paketindex bezogen und isoliert für die Tests geladen. BPE-Training, Kodieren und Dekodieren funktionierten. |
| NumPy 2.6.0 und Matplotlib 3.11.2 | Imports, eine NumPy-Berechnung und die Ausgabe einer PNG-Grafik funktionierten. |
| `ipykernel` | Fehlt in `.venv`. Die Codezellen der Notebooks wurden direkt mit `.venv/bin/python` ausgeführt. |

Die Paketversionen in `.venv` wurden für die Tests beibehalten. Die kompatible Tokenizer-Version und der Encoding-Cache waren nur für die Nachprüfung eingebunden.

## Wiederholte Prüfungen

| Prüfung | Ergebnis |
| --- | --- |
| RW-7 und RW-8 mit kleinen Testdaten | Pro Notebook vier Trainingsdialoge, zwei Validierungsdialoge, zwei Testdialoge und zwei Optimierungsschritte auf der CPU. Datenprüfung, eigenes BPE-Vokabular, Training, Validierung, Speichern und Laden eines neuen Checkpoints, Loss-Grafik und zwei Testgenerierungen liefen durch. Der Prozess-RAM lag bei rund 370 MiB für RW-7 und 373 MiB für RW-8. Die Testdaten erlauben keine Aussage zur Antwortqualität auf World v1. |
| Vollständige World-v1-Läufe und historischer RW-7-Checkpoint | Beide Notebooks stoppen mit der Standardkonfiguration weiterhin bei der fehlenden Datei `world_v1/dataset_batches/full_hybrid_v2_high/dataset.jsonl`. Auch `training_runs/RW-7_20261225T203756_674637Z/best_model.pt` fehlt. |
| Älteres `gpt.py` | Mit `r50k_base` und `E001.txt` waren zwei Trainingsschritte möglich. Bei bewusst frühem zeitgesteuertem Checkpoint funktionierten außerdem Validierung, Checkpoint-Ausgabe und Textgenerierung. Wenn vor dem Trainingsende kein solcher Checkpoint geschrieben wird, schlägt die abschließende Generierung wegen des undefinierten `current_time` fehl. Die Kurzlaufparameter wurden für den Test im Speicher gesetzt. |
| GPU und VRAM | PyTorch sah null CUDA- und XPU-Geräte. Der explizite CUDA-Benchmark meldete, dass er kein CUDA-Gerät öffnen kann. GPU-Lauf und VRAM-Messung bleiben blockiert. |
