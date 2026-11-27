# Phase 00 - Setup and Tooling

> Knowledge base personale di AI Engineering from Scratch. Aggiornamento retroattivo del 27/11/2026. **Verificato** indica output/test effettivamente osservati; **dal corso** indica concetti o procedure ufficiali non necessariamente eseguiti; **da verificare** indica un punto aperto. Le directory `phases/` non vanno modificate.

## Indice

- [Stato delle lezioni](#stato-delle-lezioni)
- [Lesson 01 - Dev Environment](#lesson-01---dev-environment)
- [Lesson 02 - Python Environments](#lesson-02---python-environments)
- [Lesson 03 - GPU Setup & Cloud](#lesson-03---gpu-setup--cloud)
- [Lesson 04 - APIs & Keys](#lesson-04---apis--keys)
- [Lesson 05 - Jupyter Notebooks](#lesson-05---jupyter-notebooks)
- [Lesson 06 - Git & Collaboration](#lesson-06---git--collaboration)
- [Lesson 07 - Docker for AI](#lesson-07---docker-for-ai)
- [Lesson 08 - Editor Setup](#lesson-08---editor-setup)
- [Lesson 09 - Data Management](#lesson-09---data-management)
- [Lesson 10 - Terminal & Shell](#lesson-10---terminal--shell)
- [Note trasversali](#note-trasversali)

## Stato delle lezioni

| Lezione | Evidenze pratiche | Stato documentazione |
|---|---|---|
| 01 - Dev Environment | Python/uv, Node/fnm/pnpm, Rust/Cargo verificati; test Node eseguito | Consolidata; compilazione Rust non testata |
| 02 - Python Environments | `.venv` e `uv pip` utilizzati; nessun lockfile verificato | Consolidata, parti teoriche distinte |
| 03 - GPU Setup & Cloud | Notebook Colab T4, benchmark 25x salvato | Consolidata |
| 04 - APIs & Keys | Tre script Gemini; precedenti test API riportati | Consolidata; non rieseguiti ora |
| 05 - Jupyter Notebooks | Notebook con output e due errori didattici | Consolidata con troubleshooting |
| 06 - Git & Collaboration | Fork, branch `my-progress`, commit e sync verificati | Consolidata; merge non verificato |
| 07 - Docker for AI | Build CPU, Compose, Jupyter, Qdrant e PyTorch CPU | Consolidata; percorso GPU non testato |
| 08 - Editor Setup | Settings ed estensioni verificati | Conservata e integrata |
| 09 - Data Management | Utility e quattro esercizi con output verificati | Consolidata |
| 10 - Terminal & Shell | Test Bash, tmux, rsync verificati | Conservata integralmente |
| 11-13 | Non ancora affrontate in questa sequenza | Da documentare successivamente |

## Lesson 01 - Dev Environment

### Obiettivo e Key Takeaways

Il corso propone uno stack a quattro livelli: **sistema operativo e driver → package manager → runtime → librerie AI**. Un problema di import o compatibilità va diagnosticato dal livello più basso. Per questo progetto l'ambiente è Windows/WSL2 con Ubuntu 24.04.5, VS Code, Python 3.12 e `uv`; per TypeScript si usano Node.js e pnpm, per Rust `rustc` e Cargo.

### Command & Code Cheat Sheet

```bash
python --version
uv --version
uv python list
uv pip list
node --version
npm --version
pnpm --version
fnm --version
rustc --version
cargo --version
```

Verifica JavaScript **eseguita con successo**:

```bash
node -e "console.log('Node.js OK:', process.version, '| Result:', 2 + 3)"
# Node.js OK: v22.23.4 | Result: 5
```

Controllo target Rust **eseguito** (non è una compilazione):

```bash
rustc --print target-list | grep -x 'x86_64-unknown-linux-gnu'
# x86_64-unknown-linux-gnu
```

### Esempi pratici e versioni osservate

| Strumento | Versione osservata |
|---|---|
| Python | 3.12 (nel notebook anche 3.12.16) |
| uv | 0.13.6 |
| Node.js | 22.23.4 |
| npm | 12.2.1 |
| pnpm | 12.15.0 |
| fnm | 1.39.0 |
| rustc | 1.99.1 |
| cargo | 1.99.1 |

Il file personale `01-dev-environment/venv_config.txt` contiene la sequenza `uv python install 3.12`, `uv venv`, attivazione e installazione di pacchetti. La configurazione dettagliata di WSL è nell'appendice [WSL2 Development Environment Setup](../WSL2-Development-Environment-Setup.md).

### Troubleshooting

- Non confondere la disponibilità del compilatore Rust con un test di compilazione riuscito.
- `uv pip` può funzionare anche se `python -m pip` non è installato nel venv.
- Il runtime Node viene gestito tramite `fnm` (`~/.local/share/fnm`), quindi il percorso di `node` può cambiare tra sessioni.

### Riferimenti

- [Lezione Dev Environment](https://aiengineeringfromscratch.com/learn/setup-and-tooling/dev-environment)
- [Appunti ambiente](01-dev-environment/venv_config.txt)

## Lesson 02 - Python Environments

### Obiettivo e Key Takeaways

- **Isolamento:** ogni progetto può avere versioni diverse delle dipendenze senza modificare Python di sistema.
- **Ambiente vs specifica:** `.venv/` contiene gli eseguibili e i pacchetti locali; `pyproject.toml` descrive il progetto; un lockfile registra versioni risolte per una replica controllata.
- `uv` è lo strumento adottato; `venv` standard e Conda sono alternative descritte dal corso, non necessarie nel setup attuale.
- Evitare installazioni globali e la commistione non pianificata di gestori di pacchetti.

### Command & Code Cheat Sheet

```bash
# Da root del progetto, soltanto se .venv non esiste:
uv python install 3.12
uv venv --python 3.12 .venv
source .venv/bin/activate
which python
python --version
uv pip list
uv pip show datasets huggingface_hub pyarrow
deactivate
```

Per un progetto `uv` gestito con `pyproject.toml` (esempio concettuale, **non eseguito qui**):

```bash
uv init esempio-progetto
cd esempio-progetto
uv add numpy
uv lock
uv sync
```

Non eseguire `uv init` nella root del repository del corso senza aver valutato l'impatto sui file esistenti.

### Esempi pratici e troubleshooting

**Verificato:** `.venv` in `~/ai-engineering-from-scratch/.venv`, librerie `datasets`, `huggingface-hub` e `pyarrow` installate con `uv pip`. `python -m pip` non funzionava nel venv: `uv pip` è la modalità utilizzata. **Non verificato:** un lockfile completo e una strategia di ambienti separati per fase.

### Riferimenti

- [Lezione Python Environments](https://aiengineeringfromscratch.com/learn/setup-and-tooling/python-environments)
- [Appunti ambiente](01-dev-environment/venv_config.txt)

## Lesson 03 - GPU Setup & Cloud

### Obiettivo e Key Takeaways

- CPU adatta ai test di base; GPU utile per operazioni matriciali parallele e training.
- `torch.cuda.is_available()` indica la disponibilità CUDA nel runtime corrente, non in ogni ambiente collegato.
- `torch.cuda.synchronize()` è importante per misurare il tempo effettivo delle operazioni GPU asincrone.
- Il confronto CPU/GPU dipende da hardware, dimensione della matrice, warm-up e trasferimenti: non è un benchmark universale.

### Command & Code Cheat Sheet

```python
import torch
print('CUDA disponibile:', torch.cuda.is_available())
if torch.cuda.is_available():
    print('GPU:', torch.cuda.get_device_name(0))
```

```bash
# Solo in ambienti NVIDIA configurati:
nvidia-smi
```

### Esempi pratici e risultati

Il notebook [GPUvsCPUbenchmark.ipynb](03-gpu-setup-and-cloud/GPUvsCPUbenchmark.ipynb) è stato eseguito in Google Colab con GPU **Tesla T4**. Moltiplicazione di due matrici casuali `5000 x 5000`:

| CPU | GPU | Speedup riportato |
|---:|---:|---:|
| 2,185 s | 0,088 s | 25x |

**Verificato dagli output salvati.** Il test non include una metodologia completa di warm-up e misurazioni ripetute; non va interpretato come confronto scientifico generale. Nel container Docker CPU `torch.cuda.is_available()` risultava `False`.

### Troubleshooting

- Se CUDA non è disponibile, verificare il runtime selezionato in Colab (T4 GPU) prima di cambiare codice.
- L'assenza di `nvidia-smi` in WSL non invalida il benchmark eseguito su Colab: sono ambienti diversi.

### Riferimenti

- [Lezione GPU Setup & Cloud](https://aiengineeringfromscratch.com/learn/setup-and-tooling/gpu-setup-and-cloud)
- [Notebook benchmark](03-gpu-setup-and-cloud/GPUvsCPUbenchmark.ipynb)

## Lesson 04 - APIs & Keys

### Obiettivo e Key Takeaways

- Ogni chiamata API coinvolge endpoint, autenticazione, payload, risposta e gestione degli errori.
- Le API key sono segreti: mai hardcodarle o committarle. Nel progetto viene utilizzata `GEMINI_API_KEY` tramite `.env` ignorato da Git.
- Lo stesso servizio può essere chiamato tramite **SDK** o HTTP diretto; il secondo aiuta a comprendere header, body e status code.
- La scelta personale per i test iniziali è Gemini, anziché provider a pagamento; non equivale a garanzia permanente di disponibilità o quota gratuita.

### Command & Code Cheat Sheet

```bash
# Solo verifica del fatto che .env sia ignorato da Git:
git check-ignore -v .env
# Dipendenze utilizzate negli script:
uv pip show google-genai python-dotenv
```

Esempio essenziale SDK, **da eseguire soltanto con una chiave valida**:

```python
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
key = os.getenv('GEMINI_API_KEY')
if not key:
    raise RuntimeError('GEMINI_API_KEY non configurata')
client = genai.Client(api_key=key)
# Impostare un model ID disponibile nel proprio account prima della chiamata.
```

HTTP diretto: header `Content-Type: application/json` e `x-goog-api-key`, richiesta POST verso l'endpoint `generateContent`; verificare status e JSON di risposta. Non stampare mai la chiave.

### Esempi pratici e troubleshooting

| Artefatto | Scopo |
|---|---|
| [first_gemini_api_call.py](04-apis-and-keys/first_gemini_api_call.py) | Chiamata con SDK `google-genai` e token usage |
| [first_gemini_http_call.py](04-apis-and-keys/first_gemini_http_call.py) | Chiamata HTTP con `urllib.request` |
| [test_gemini_auth_error.py](04-apis-and-keys/test_gemini_auth_error.py) | Gestione di errori 400/401/403 con chiave intenzionalmente invalida |

Gli script riportano il modello `gemini-3.6-flash`: **verificarne disponibilità e correttezza al momento del riuso**; il documento non certifica che sia attualmente disponibile. Nei test precedenti erano state osservate chiamate API riuscite; l'export degli script non contiene i log completi delle risposte.

**Sicurezza:** il file esportato maschera la chiave fittizia del test di errore. Non riportare mai valori reali di `GEMINI_API_KEY` nella knowledge base.

### Riferimenti

- [Lezione APIs & Keys](https://aiengineeringfromscratch.com/learn/setup-and-tooling/apis-and-keys)
- [Google Gemini API](https://ai.google.dev/gemini-api/docs)

## Lesson 05 - Jupyter Notebooks

### Obiettivo e Key Takeaways

- Un notebook combina celle di codice, Markdown e output; il **kernel** mantiene lo stato tra le celle.
- Eseguire celle fuori ordine può produrre risultati non riproducibili: usare **Restart Kernel & Run All** per la verifica.
- `%timeit` misura un'espressione ripetutamente; `%%time` misura una cella; `%matplotlib inline` controlla la visualizzazione dei grafici.
- Il notebook è utile per esplorazione e prototipazione; codice riutilizzabile e pipeline stabili vanno spostati in script/moduli.

### Command & Code Cheat Sheet

```python
import numpy as np
sample = np.random.randn(1000)
print(sample.mean(), sample.std())
```

```python
%timeit np.random.randn(10000)
```

```python
%matplotlib inline
import matplotlib.pyplot as plt
plt.plot([1, 2, 3], [1, 4, 2])
plt.show()
```

**Nota:** le magic `%`/`%%` funzionano nel kernel IPython/Jupyter, non in uno script Python standard. In VS Code scegliere il kernel del `.venv` corretto.

### Esempi pratici e troubleshooting

Nel notebook [jupiter_notebook_test.ipynb](05-jupyter-notebooks/jupiter_notebook_test.ipynb) sono salvati:

- Calcolo NumPy su 1.000 valori casuali (media e deviazione standard).
- `%timeit np.random.randn(10000)`: circa **116 µs** per loop nell'output storico.
- Installazione di `scikit-learn` e `pandas` tramite `!uv pip install`.
- DataFrame di tre modelli con accuracy e tempi di training dimostrativi.
- Grafico Matplotlib inline.

**Errori realmente presenti negli output:**

1. `NameError: name 'model' is not defined` nella cella `%%time model.fit(...)`: il notebook non aveva definito `model`, `X_train` e `y_train`; era un esempio di magic command, **non** un training completato.
2. `UsageError: Environment does not have key: CUDA_VISIBLE_DEVICES`: `%env CUDA_VISIBLE_DEVICES` tenta di leggere una variabile non impostata; non prova da solo l'assenza di una GPU.

L'output notebook contiene sequenze ANSI di installazione; non copiarle nella documentazione.

### Riferimenti

- [Lezione Jupyter Notebooks](https://aiengineeringfromscratch.com/learn/setup-and-tooling/jupyter-notebooks)
- [Notebook di test](05-jupyter-notebooks/jupiter_notebook_test.ipynb)

## Lesson 06 - Git & Collaboration

### Obiettivo e Key Takeaways

- Git traccia versioni locali; GitHub ospita il repository remoto.
- Workflow: **working tree → stage → commit → push/sync**.
- Il fork personale permette di versionare gli esercizi senza modificare il repository upstream del corso.
- Usare branch per separare esperimenti; non assumere che il branch corrente sia sempre `main`.
- `.gitignore` impedisce il tracking di file non ancora tracciati; non rimuove automaticamente file già committati.

### Command Cheat Sheet

```bash
git status --short
git branch --show-current
git remote -v
git log --oneline -n 10
git check-ignore -v .env
git diff --stat
# Esempio informativo: non eseguire commit/push senza controllare i file.
git add percorso/file
git commit -m "Describe completed exercise"
git push
```

In VS Code: `Ctrl+Shift+G` → **Stage Changes** → **Commit** → **Sync Changes**.

### Esempi pratici e troubleshooting

**Verificato nelle conversazioni:** fork GitHub e branch `my-progress`, commit/push funzionanti, `main` utilizzato in precedenza, gestione di `.env` con `.gitignore`, versionamento selettivo di `.vscode/settings.json` e `.vscode/extensions.json`. Lo stato del branch va sempre controllato, perché è cambiato durante il percorso.

**Da verificare, non dichiarato eseguito:** merge di branch e uso di `git log --oneline -- phases/00-setup-and-tooling` come esercizio specifico.

Esempio di esclusioni utili (verificare prima il `.gitignore` già presente):

```gitignore
.env
.venv/
__pycache__/
.ipynb_checkpoints/
*.pyc
*.pt
*.pth
*.safetensors
```

### Riferimenti

- [Lezione Git & Collaboration](https://aiengineeringfromscratch.com/learn/setup-and-tooling/git-and-collaboration)
- [Repository originale](https://github.com/rohitg00/ai-engineering-from-scratch)

## Lesson 07 - Docker for AI

### Obiettivo e Key Takeaways

- **Dockerfile** definisce un'immagine; un **container** è un'istanza in esecuzione; **Compose** orchestra servizi e volumi.
- I bind mount rendono disponibili file host nel container; i named volume conservano dati persistenti gestiti da Docker.
- Il laboratorio personale usa una variante **CPU** della lezione: non prova supporto GPU locale o NVIDIA Container Toolkit.
- Evitare di montare `.env` e segreti nel container senza necessità; limitare l'esposizione delle porte.

### Configurazione effettiva

| Componente | Impostazione nel materiale personale |
|---|---|
| Base image | `python:3.12-slim` |
| PyTorch | `torch==2.6.0` da indice CPU; torchvision 0.21.0, torchaudio 2.6.0 |
| Immagine | `ai-engineering:cpu` |
| Servizio principale | `ai-dev` con Jupyter Notebook |
| Secondo servizio | `qdrant` versione `v1.12.5` |
| Workspace | `../../../esercizi:/workspace` (lettura/scrittura) |
| Corso originale | `../../../phases:/course/phases:ro` |
| Persistenza modelli/dataset | `${HOME}/models:/models`, `${HOME}/datasets:/data` |
| Porte Jupyter | `127.0.0.1:8888:8888` |
| Porte Qdrant | `127.0.0.1:6333:6333` e `127.0.0.1:6334:6334` |
| Dati Qdrant | Named volume `qdrant_data` |

### Command Cheat Sheet

Dalla directory `esercizi/00-setup-and-tooling/07-docker-for-ai`:

```bash
docker build -f Dockerfile.cpu -t ai-engineering:cpu .
docker run --rm ai-engineering:cpu python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
docker compose -f docker-compose.cpu.yml config
docker compose -f docker-compose.cpu.yml up --build -d
docker compose -f docker-compose.cpu.yml ps
docker compose -f docker-compose.cpu.yml logs --tail=50 ai-dev
docker compose -f docker-compose.cpu.yml down
```

**Attenzione:** `up --build -d` crea/avvia servizi e `down` li ferma; usarli soltanto quando necessario. `down` senza `-v` non elimina i named volume. Per avviare Jupyter, ottenere il token dal container secondo i log effettivi; non inserirlo nella documentazione.

### Esempi pratici e troubleshooting

Il notebook [docker_pytorch_cpu_test.ipynb](07-docker-for-ai/docker_pytorch_cpu_test.ipynb) mostra **Python 3.12.16, PyTorch 2.6.0+cpu, CUDA False**, tensor `[1., 2., 3.]` sul device `cpu`. La build dell'immagine e l'avvio di Compose sono stati verificati nelle conversazioni precedenti.

- `permission denied` sul socket `/var/run/docker.sock`: verificare `id` e permessi; dopo aggiornamenti dei gruppi, **riavviare VS Code** ha risolto la sessione con gruppi obsoleti. Non usare `chmod 666` come soluzione.
- Directory `~/models` e `~/datasets` inizialmente assenti: create/configurate per i mount persistenti.
- Con Docker Desktop + WSL Integration evitare un Docker Engine Linux parallelo non necessario.
- Il file Compose imposta l'utente `1000:1000` e directory Jupyter in `/tmp/jupyter-home` per ridurre problemi di permessi.

### Riferimenti

- [Lezione Docker for AI](https://aiengineeringfromscratch.com/learn/setup-and-tooling/docker-for-ai)
- [Dockerfile CPU](07-docker-for-ai/Dockerfile.cpu)
- [Compose CPU](07-docker-for-ai/docker-compose.cpu.yml)
- [Notebook test](07-docker-for-ai/docker_pytorch_cpu_test.ipynb)
- [Appendice setup WSL2](../WSL2-Development-Environment-Setup.md)

## Lesson 08 - Editor Setup

### Obiettivo e Key Takeaways

- VS Code Windows con workspace WSL2/Ubuntu; impostazioni condivise in `.vscode/settings.json` e raccomandazioni estensioni in `.vscode/extensions.json`.
- Python, Pylance, Jupyter, Black Formatter, Ruff, GitLens e Remote SSH sono le estensioni consigliate dal corso.
- `editor.formatOnSave` abilita la formattazione; Black deve essere selezionato come formatter Python.
- Le guide verticali sono `editor.rulers`: `[88, 120]` le mostra; `[]` le nasconde.
- Il supporto Markdown nativo di VS Code è sufficiente per questa knowledge base.

### VS Code Shortcuts & Configuration Cheat Sheet

| Shortcut Windows/WSL | Azione |
|---|---|
| `Ctrl+Shift+P` | Command Palette |
| `Ctrl+Shift+G` | Source Control |
| `Ctrl+Shift+F` | Ricerca nel workspace |
| `Ctrl+F` | Ricerca nel file |
| `Ctrl+Shift+V` | Markdown Preview |
| `Ctrl+K`, poi `V` | Preview Markdown affiancata |
| `Ctrl+K`, poi `Ctrl+S` | Keyboard Shortcuts |
| `Ctrl+Shift+E` | Explorer |
| `Ctrl+Backtick` | Mostra/nasconde terminale |

Configurazione di riferimento, **estratto, non sovrascrivere il file esistente**:

```json
{
  "python.analysis.typeCheckingMode": "basic",
  "editor.rulers": [88, 120],
  "files.autoSave": "afterDelay",
  "notebook.output.scrolling": true,
  "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter",
    "editor.formatOnSave": true
  },
  "notebook.cellToolbarLocation": {"default": "right"}
}
```

### Troubleshooting

- `notebook.cellToolbarLocation: "right"` generava `Incorrect type. Expected object`: corretto con `{ "default": "right" }`.
- `.vscode/` era ignorata da Git: introdotte eccezioni per versionare soltanto `settings.json` ed `extensions.json`.
- La proprietà `source.organizeImports: explicit` richiede che un'estensione fornisca l'azione di organizzazione import.

### Riferimenti

- [Lezione Editor Setup](https://aiengineeringfromscratch.com/learn/setup-and-tooling/editor-setup)
- Workspace: `../../.vscode/settings.json` e `../../.vscode/extensions.json`

## Lesson 09 - Data Management

### Obiettivo e Key Takeaways

- `datasets.load_dataset` carica dataset da Hugging Face; `streaming=True` restituisce un `IterableDataset` senza scaricare preventivamente l'intero corpus.
- Arrow è il formato interno; CSV è semplice da scambiare, JSON supporta strutture flessibili, Parquet è colonnare e compresso.
- Gli split train/validation/test separano apprendimento, tuning e valutazione finale; un seed fisso favorisce riproducibilità.
- Non versionare dataset scaricati, cache e file temporanei; la cache Hugging Face risiede sotto `~/.cache/huggingface/`.

### Command & Code Cheat Sheet

```bash
uv pip show datasets huggingface_hub pyarrow
python esercizi/00-setup-and-tooling/09-data-management/data_utils.py
```

```python
from datasets import load_dataset

ds = load_dataset('nyu-mll/glue', 'mrpc')
print(ds['train'].select(range(5)))

stream = load_dataset('allenai/c4', 'en', split='train', streaming=True)
first = next(iter(stream))
print(first.keys())
```

Per split 70/15/15: primo `train_test_split(test_size=0.30, seed=42)`, poi divisione 50/50 del restante 30% con lo stesso seed. Verificare somma dei record, fingerprint e disgiunzione degli identificativi di origine.

### Esercizi e risultati verificati

| Script | Risultato osservato |
|---|---|
| [data_utils.py](09-data-management/data_utils.py) | Caricamento, streaming, conversione, split 80/10/10, reload Parquet, download file modello, fingerprint e cache: tutti i controlli passati |
| [exercise_01_glue_mrpc.py](09-data-management/exercise_01_glue_mrpc.py) | GLUE/MRPC: train 3.668, validation 408, test 1.725; primi 5 esempi visualizzati |
| [exercise_02_c4_streaming.py](09-data-management/exercise_02_c4_streaming.py) | C4 streaming: 50.511 esempi in 10,75 s, throughput 4.697,32 esempi/s |
| [exercise_03_csv_vs_parquet.py](09-data-management/exercise_03_csv_vs_parquet.py) | 8.530 righe; CSV 1.008.607 B, Parquet 679.129 B, risparmio 32,67%; conteggi/colonne verificati |
| [exercise_04_dataset_splitting.py](09-data-management/exercise_04_dataset_splitting.py) | Train 5.971, val 1.279, test 1.280; fingerprint identici e nessuna sovrapposizione di source ID |

Il throughput C4 comprende lettura e attese di rete; **non** misura velocità di training. Il test CSV/Parquet ha verificato conteggi e colonne, **non** uguaglianza valore-per-valore. I fingerprint verificano la ripetibilità della procedura con lo stesso input e ambiente, non garantiscono invariabilità assoluta tra versioni diverse delle librerie.

### Troubleshooting

- `load_dataset('glue', 'mrpc')` ha generato `HfUriError` con le versioni installate: usare `load_dataset('nyu-mll/glue', 'mrpc')`.
- Il prompt originale [prompt-data-helper.md](09-data-management/prompt-data-helper.md) contiene ancora l'ID abbreviato `glue` in un esempio: considerarlo un riferimento storico da aggiornare quando si riutilizza il prompt.
- Il warning per richieste Hugging Face non autenticate non ha impedito i test. Un token può essere utile per rate limit o risorse riservate, ma non è necessario per i dataset pubblici provati.
- Versioni osservate: `datasets 5.2.0`, `huggingface-hub 2.5.0`, `pyarrow 26.0.1`.

### Riferimenti

- [Lezione Data Management](https://aiengineeringfromscratch.com/learn/setup-and-tooling/data-management)
- [Dataset GLUE/MRPC](https://huggingface.co/datasets/nyu-mll/glue)
- [Prompt data helper](09-data-management/prompt-data-helper.md)

## Lesson 10 - Terminal & Shell

### Obiettivo e Key Takeaways

- Bash e pipe permettono di filtrare i log con `grep`, `awk`, `wc`, `tail`.
- `>` sovrascrive stdout, `>>` aggiunge, `2>` separa stderr, `2>&1` lo reindirizza verso la destinazione corrente di stdout.
- `&` avvia in background, `jobs` mostra i job della shell, `ps` i processi; `nohup` fa ignorare SIGHUP.
- `tmux` mantiene sessioni e processi dopo il detach; `rsync` sincronizza in modo incrementale.
- `htop` installato e provato; `nvtop` e `nvidia-smi` non disponibili nel test WSL2.

### Command Cheat Sheet: Bash e log

```bash
echo "$SHELL"
pwd
ls -la
grep "ERROR" train.log
grep "epoch=" train.log | wc -l
grep "loss=" train.log | awk '{print $5}'
grep "loss=" train.log > losses.txt
echo "loss=0.300" >> losses.txt
python script.py > output.log 2> errors.log
python script.py > combined.log 2>&1
tail -f train.log
```

I comandi che leggono `train.log` richiedono il log nella directory corrente. Nell'esercizio è stato generato un log **sintetico**.

### Command Cheat Sheet: processi

```bash
sleep 120 &
jobs -l
ps -p PID -o pid,ppid,stat,cmd
kill PID
nohup sleep 120 > nohup.log 2>&1 &
```

`$!` contiene il PID dell'ultimo processo avviato in background dalla shell corrente. `kill %1` termina il job 1; `S` in `ps STAT` significa *interruptible sleep*. Nel test il processo `sleep` è stato avviato e terminato correttamente. La sopravvivenza di `nohup` alla chiusura del terminale **non è stata verificata direttamente**.

### Command Cheat Sheet: tmux

| Comando | Funzione |
|---|---|
| `tmux new -s ai-training` | Nuova sessione |
| `tmux ls` | Elenca sessioni |
| `tmux attach -t ai-training` | Reattach |
| `tmux display-message -p '#S'` | Nome sessione |
| `Ctrl+B`, poi `%` | Due pannelli affiancati |
| `Ctrl+B`, poi `"` | Due pannelli sovrapposti |
| `Ctrl+B`, poi freccia | Cambia pannello |
| `Ctrl+B`, poi `D` | Detach |
| `exit` | Chiude pane/window corrente |
| `tmux kill-session -t ai-training` | Termina sessione |

**Verificato:** due pannelli con simulazione di training ogni cinque secondi e `htop`, detach e reattach con entrambi i processi ancora attivi.

### Command Cheat Sheet: rsync

Dalla directory `esercizi/00-setup-and-tooling/10-terminal-and-shell/` con il laboratorio `rsync-lab/` presente:

```bash
rsync -avhn rsync-lab/source/ rsync-lab/backup/
rsync -avh rsync-lab/source/ rsync-lab/backup/
rsync -avhn --delete rsync-lab/source/ rsync-lab/backup/
rsync -avhn --exclude='__pycache__/' --exclude='*.log'   rsync-lab/source/ rsync-lab/backup/
```

| Opzione | Significato |
|---|---|
| `-a` | Archive |
| `-v` | Verbose |
| `-h` | Human-readable |
| `-n` | Dry run, nessuna modifica |
| `--delete` | Elimina file assenti nella sorgente: attenzione |
| `--exclude` | Esclude pattern |

**Verificato:** prima sincronizzazione di tre file; secondo passaggio senza trasferimenti; dopo modifica `results.txt`, dry run con solo quel file; `--delete -n` ha identificato `old_checkpoint.txt` senza eliminarlo; esclusioni cache e log corrette. Lo slash finale in `source/` indica di sincronizzare il contenuto della directory.

### Troubleshooting e riferimenti

- `./` nel dry run rsync non significa trasferimento di tutti i file.
- `--exclude` impedisce il trasferimento, ma non cancella file già presenti nella destinazione.
- SSH/SCP erano installati, ma non è stato verificato un trasferimento remoto.
- I log e la directory del laboratorio sono temporanei e non vanno versionati come artefatti necessari.

[Lezione Terminal & Shell](https://aiengineeringfromscratch.com/learn/setup-and-tooling/terminal-and-shell)


## Note trasversali

- **Ambiente principale:** VS Code su Windows collegato a WSL2/Ubuntu; `.venv` Python nella root del fork; Docker Desktop con backend WSL2; Colab T4 per benchmark GPU.
- **Organizzazione:** `phases/` materiale originale immutato, `esercizi/` lavoro personale, note aggregate per fase.
- **Sicurezza:** `.env` e token fuori da Git; non inserire credenziali negli script o nei notebook condivisi.
- **Riproducibilità:** preferire seed fissati, versioni dichiarate, script separati e risultati di test verificabili; i file `.venv` e le cache non vanno committati.
- **Continuità tra chat:** leggere [Documentation Guidelines](../AI-Engineering-Documentation-Guidelines.md), [Knowledge Base](../AI-Engineering-Knowledge-Base.md) e questo documento prima di aggiornare la fase.
