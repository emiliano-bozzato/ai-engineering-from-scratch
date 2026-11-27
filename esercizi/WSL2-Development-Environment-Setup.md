# WSL2 Development Environment Setup

> Appendice indipendente dal corso **AI Engineering from Scratch**. Guida per replicare l'ambiente Windows + WSL2/Ubuntu + VS Code + Python/uv + Docker Desktop + GitHub su un altro PC.
>
> **Legenda:** **Verificato** = emerso dai test sul PC originale; **Da rilevare** = dato non ancora raccolto; **Procedura di replica** = istruzione per un nuovo PC, non necessariamente eseguita sulla macchina attuale.

## Indice

1. [Architettura e inventario](#1-architettura-e-inventario)
2. [Installazione WSL2](#2-installazione-wsl2)
3. [Preparazione Ubuntu](#3-preparazione-ubuntu)
4. [VS Code e WSL](#4-vs-code-e-wsl)
5. [Git e repository](#5-git-e-repository)
6. [Python e uv](#6-python-e-uv)
7. [Docker Desktop e WSL](#7-docker-desktop-e-wsl)
8. [Validazione](#8-validazione)
9. [Backup e migrazione](#9-backup-e-migrazione)
10. [Troubleshooting](#10-troubleshooting)
11. [Checklist](#11-checklist)
12. [Fonti](#12-fonti)

## 1. Architettura e inventario

```text
Windows PC
|-- PowerShell / Windows Terminal
|-- VS Code (installazione Windows, estensione WSL)
|-- Docker Desktop (WSL 2 backend)
`-- WSL2 / Ubuntu
    |-- ~/ai-engineering-from-scratch/
    |   |-- phases/       (materiale originale)
    |   |-- esercizi/     (esercizi e knowledge base)
    |   |-- .vscode/      (settings.json, extensions.json)
    |   |-- .venv/        (ambiente Python, escluso da Git)
    |   `-- .env          (segreti, escluso da Git)
    `-- ~/.cache/huggingface/ (cache dataset e modelli)
```

| Componente | Stato del PC originale (rilevato il 27/11/2026) |
|---|---|
| Windows | Build **26200.9911**, release **25H2**; `Get-ComputerInfo` e registro riportano `Windows 10 Pro` come ProductName, dato incongruente con la build (vedere nota) |
| WSL | **3.0.5.0** |
| Kernel WSL (riportato da `wsl --version`) | **6.18.58.1-1** |
| Kernel effettivo in Ubuntu (`uname -r`) | **6.18.58.1-microsoft-standard-WSL2** |
| WSLg | **1.0.79** |
| MSRDC | **1.2.7391** |
| Direct3D | **1.611.1-81528511** |
| DXCore | **10.0.26100.1-240331-1435.ge-release** |
| Distribuzione predefinita | **Ubuntu-24.04**, WSL **2**, `Running` al momento del controllo |
| Distribuzione Docker | **docker-desktop**, WSL **2**, `Stopped` al momento del controllo |
| Sistema Ubuntu | **Ubuntu 24.04.5 LTS (Noble Numbat)** |
| Shell | `/bin/bash`, verificata |
| Python | **3.12**, ambiente `.venv` nella root del repository: verificato |
| uv | **0.13.6** (`x86_64-unknown-linux-gnu`) |
| Docker Compose | **v5.7.0** |
| VS Code | Workspace WSL, terminale integrato e Source Control: verificati |
| Docker Desktop | Integrazione WSL e Compose utilizzati; versione Docker Desktop da rilevare |
| PyTorch in container CPU | **2.6.0+cpu**; CUDA non disponibile: verificato |
| GitHub | Fork, commit e sincronizzazione: verificati |
| GPU locale | `nvidia-smi` non trovato nel test; GPU non verificata |

**Nota sull'identificazione Windows:** il valore `Windows 10 Pro` compare sia in `WindowsProductName` sia in `ProductName` del registro, mentre `DisplayVersion=25H2`, `CurrentBuild=26200` e `UBR=9911` indicano una build della famiglia Windows 11. Per la replica considerare **build 26200.9911 / 25H2** come dati misurati; verificare l'edizione visualizzata da `winver` prima di registrare definitivamente il nome commerciale. Non interpretare il campo legacy `ProductName` come prova che il PC esegua Windows 10.

**Nota Docker:** `docker-desktop` in stato `Stopped` descrive solo l'istante del controllo, non un malfunzionamento dimostrato.

### Inventario read-only sul PC originale

**PowerShell (Windows):**

```powershell
Get-ComputerInfo | Select-Object WindowsProductName, WindowsVersion, OsBuildNumber
wsl --version
wsl --status
wsl --list --verbose
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' |
    Select-Object ProductName, DisplayVersion, CurrentBuild, UBR
```

**Bash (Ubuntu):**

```bash
cat /etc/os-release
uname -r
id
python --version
uv --version
docker version
docker compose version
git --version
```

Trascrivere nel documento soltanto le versioni utili; non inserire credenziali o identificativi sensibili.

## 2. Installazione WSL2

**Prerequisiti:** Windows 11 o Windows 10 versione 2004/build 19041 o successiva, privilegi adeguati, virtualizzazione hardware disponibile e spazio disco. Su PC aziendali verificare le policy IT.

**PowerShell come amministratore, PC non ancora configurato:**

```powershell
wsl --install
```

Riavviare se richiesto; al primo avvio di Ubuntu creare utente e password Linux. Per scegliere una distribuzione specifica:

```powershell
wsl --list --online
wsl --install -d Ubuntu
```

**Verifica:**

```powershell
wsl --version
wsl --status
wsl --list --verbose
```

La distribuzione deve comparire con **VERSION 2**. Solo se necessario, usando il nome esatto mostrato da `wsl --list --verbose`:

```powershell
wsl --set-version Ubuntu-24.04 2
wsl --set-default-version 2
```

Non ripetere installazioni o conversioni su una distro esistente senza averne controllato stato e backup. Il nome Linux `emiliano` e i percorsi sotto `/home/emiliano` sono specifici del PC originale.

## 3. Preparazione Ubuntu

**Bash:**

```bash
sudo apt update
sudo apt upgrade
sudo apt install -y git curl ca-certificates build-essential openssh-client rsync tmux htop
```

Verificare:

```bash
echo "$SHELL"
cat /etc/os-release
git --version
ssh -V
rsync --version | head -n 1
tmux -V
htop --version
```

**Best practice:** mantenere repository e virtual environment nel filesystem Linux (`~/...`), anziche' in `/mnt/c/...`, per il lavoro Linux e i bind mount Docker. `nvtop` e `nvidia-smi` non sono prerequisiti del percorso CPU/Google Colab.

## 4. VS Code e WSL

1. Installare **VS Code su Windows**.
2. Installare l'estensione ufficiale **WSL** (`ms-vscode-remote.remote-wsl`).
3. Aprire il repository dal terminale Ubuntu:

```bash
cd ~/ai-engineering-from-scratch
code .
```

4. Controllare che VS Code mostri la connessione WSL e che il terminale integrato utilizzi Bash di Ubuntu.
5. Installare le estensioni Python/Pylance/Jupyter/Black/Ruff/GitLens nell'ambiente appropriato.

Le configurazioni condivise sono versionate nel fork:

```text
.vscode/settings.json
.vscode/extensions.json
```

Non sovrascrivere questi file con impostazioni generiche. Per i dettagli consultare [Setup and Tooling Notes](00-setup-and-tooling/00-setup-and-tooling-notes.md).

| Shortcut | Funzione |
|---|---|
| `Ctrl+Shift+P` | Command Palette |
| `Ctrl+Shift+G` | Source Control |
| `Ctrl+Shift+V` | Markdown Preview |
| `Ctrl+K`, poi `V` | Markdown Preview affiancata |

## 5. Git e repository

**Ubuntu, prima di clonare:**

```bash
git --version
git config --global --get user.name
git config --global --get user.email
```

Se mancanti, impostare nome ed email personali effettivi:

```bash
git config --global user.name "NOME COGNOME"
git config --global user.email "EMAIL_GIT"
```

Clonare il **proprio fork** GitHub nel filesystem Linux (sostituire il segnaposto con il vero URL):

```bash
cd ~
git clone URL_DEL_PROPRIO_FORK ai-engineering-from-scratch
cd ai-engineering-from-scratch
git remote -v
git branch --show-current
```

Non eseguire `git clone` se la directory esiste gia'. Utilizzare Source Control VS Code per **Stage -> Commit -> Sync Changes** e controllare sempre il branch.

**Sicurezza:** `.env`, `.venv/`, cache e dati generati non devono essere versionati. La directory `.vscode/` puo' essere ignorata con eccezioni per i due file JSON condivisi. Non includere token o chiavi GitHub nei file Markdown.

## 6. Python e uv

Per una replica pulita, installare `uv` seguendo la [documentazione ufficiale](https://docs.astral.sh/uv/getting-started/installation/). L'installer Linux ufficiale usa:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Nota di sicurezza:** il comando esegue uno script remoto; verificare provenienza e contenuto prima di utilizzarlo, soprattutto su dispositivi aziendali.

Nel repository, **solo se `.venv` non esiste**:

```bash
cd ~/ai-engineering-from-scratch
uv python install 3.12
uv venv --python 3.12 .venv
source .venv/bin/activate
python --version
uv pip list
```

Per gli esercizi Data Management erano state installate e verificate:

```bash
uv pip install datasets huggingface_hub pyarrow
uv pip show datasets huggingface_hub pyarrow
```

Versioni osservate nel laboratorio: `datasets 5.2.0`, `huggingface-hub 2.5.0`, `pyarrow 26.0.1`. Per una replica esatta dell'ambiente occorre un inventario/lock delle dipendenze, non semplicemente installare le ultime versioni.

Con `uv` il virtual environment puo' non contenere `pip`: usare `uv pip` anziche' presumere che `python -m pip` sia disponibile.

Il file `.env` della root contiene configurazioni/segreti locali. **Non pubblicarlo né copiarlo in backup condivisi in chiaro.** Su un nuovo PC ricreare i valori da un gestore di segreti.

## 7. Docker Desktop e WSL

1. Installare Docker Desktop **su Windows**.
2. In **Settings -> General**, usare il motore **WSL 2 based engine** (se l'opzione e' visibile).
3. In **Settings -> Resources -> WSL Integration**, abilitare la distribuzione Ubuntu corretta.
4. Applicare e riavviare Docker Desktop/VS Code se richiesto.
5. Evitare un secondo Docker Engine installato separatamente in Ubuntu quando si usa Docker Desktop.

**Verifica in Ubuntu:**

```bash
docker version
docker compose version
docker info --format '{{.ServerVersion}}'
```

**Test opzionale (scarica un'immagine se non presente):**

```bash
docker run --rm hello-world
```

### Problema realmente incontrato: socket Docker

Errore:

```text
permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
```

Diagnostica:

```bash
id
ls -l /var/run/docker.sock
groups
```

Nel laboratorio, dopo la correzione dell'appartenenza ai gruppi, un terminale VS Code manteneva i gruppi della vecchia sessione. **Riavviare VS Code** ha permesso a Docker Compose di funzionare. Non usare `chmod 666 /var/run/docker.sock` come workaround; il gruppo `docker` comporta privilegi elevati e va gestito consapevolmente.

### Laboratorio Docker del corso

Sono stati verificati:

- Build e run di un'immagine CPU con PyTorch 2.6.0+cpu (`CUDA: False`).
- Compose CPU con servizi `ai-dev` e Qdrant.
- Workspace esercizi e materiale originale accessibili nel container.
- `.env` non presente nel workspace montato.
- Directory modelli e dataset accessibili dopo la configurazione dei volumi.
- Jupyter utilizzabile dal browser interno VS Code tramite token ottenuto dal container.

Per ricostruire porte, volumi e comandi esatti, consultare **i file reali** nelle directory:

```text
phases/00-setup-and-tooling/07-docker-for-ai/
esercizi/00-setup-and-tooling/07-docker-for-ai/
```

Non inventare mapping di porte, mount o credenziali che non siano presenti nei file effettivi.

## 8. Validazione

| Controllo | Verifica | Risultato richiesto |
|---|---|---|
| WSL2 | `wsl --list --verbose` (PowerShell) | Ubuntu con VERSION 2 |
| Ubuntu | `cat /etc/os-release` | Distro attesa |
| VS Code | `code .` da Ubuntu | Workspace collegato a WSL |
| Python | `python --version` in `.venv` | Python 3.12.x |
| uv | `uv --version` | Comando disponibile |
| Git | `git status --short` | Repository accessibile |
| Docker | `docker version` | Client e server raggiungibili |
| Compose | `docker compose version` | Plugin disponibile |
| Data Management | Esecuzione di `data_utils.py` | Pipeline valida, se rete disponibile |

Non serve installare GPU driver o avviare container non necessari per validare il percorso CPU.

## 9. Backup e migrazione

**Strategia consigliata per un PC nuovo:** ricostruzione pulita di WSL2, Ubuntu, VS Code, `uv` e Docker Desktop; clonazione del fork; ricreazione di `.venv` e segreti. Per trasferire l'intera distro, usare export/import WSL con backup protetto.

**PowerShell sul PC sorgente, dopo aver chiuso applicazioni che scrivono nella distro:**

```powershell
wsl --list --verbose
wsl --shutdown
wsl --export Ubuntu-24.04 "D:\Backup\ubuntu-wsl.tar"
```

Sostituire il nome della distribuzione con quello effettivo e creare prima una directory di backup sicura. **Su un altro PC:**

```powershell
wsl --import Ubuntu-Migrated "D:\WSL\Ubuntu-Migrated" "D:\Backup\ubuntu-wsl.tar" --version 2
wsl --list --verbose
```

Una distro importata puo' avviarsi con utente predefinito `root`: riconfigurare l'utente Linux, verificare permessi, home e integrazione Docker. Non eseguire `wsl --unregister` senza backup verificato: rimuove i dati della distro registrata. Gli archivi WSL possono contenere segreti, quindi **non caricarli su GitHub**.

## 10. Troubleshooting

| Sintomo | Diagnosi / rimedio |
|---|---|
| `code: command not found` in WSL | Controllare VS Code Windows, PATH, estensione WSL e riaprire il terminale |
| Docker funziona su Windows ma non in Ubuntu | Controllare WSL Integration per la distro corretta |
| `permission denied` sul socket Docker | Verificare `id`, gruppi e socket; riaprire VS Code dopo cambi di gruppo |
| `python -m pip` non disponibile | Usare `uv pip` nel virtual environment corretto |
| `.env` visibile in Git | Fermarsi e verificare `.gitignore`; se gia' pubblicato, revocare/ruotare le credenziali |
| `nvidia-smi` assente | Non implica necessariamente un problema WSL; non richiesto per il percorso CPU |
| Dataset Hugging Face con ID abbreviato non caricato | Usare un ID namespaced, per esempio `nyu-mll/glue` con configurazione `mrpc` |

## 11. Checklist

- [x] Inventario principale Windows/WSL/Ubuntu raccolto senza segreti (restano da rilevare edizione da `winver` e versione Docker Desktop)
- [ ] WSL2 installato e Ubuntu verificato in VERSION 2
- [ ] Ubuntu aggiornato e strumenti di base disponibili
- [ ] VS Code Windows + estensione WSL funzionanti
- [ ] Fork GitHub clonato nel filesystem Linux
- [ ] `.vscode/settings.json` ed `extensions.json` disponibili
- [ ] Python 3.12 e uv verificati; `.venv` ricreato
- [ ] Segreti locali ricreati fuori da Git
- [ ] Docker Desktop WSL2 backend e integrazione Ubuntu attivi
- [ ] Docker e Compose validati
- [ ] Laboratorio Docker/Jupyter validato solo se necessario
- [ ] Strategia backup/export WSL definita e protetta
- [ ] `git status` controllato prima del commit

## 12. Fonti

- [Microsoft Learn: installare WSL](https://learn.microsoft.com/it-it/windows/wsl/install)
- [Microsoft Learn: comandi WSL](https://learn.microsoft.com/it-it/windows/wsl/basic-commands)
- [VS Code: Developing in WSL](https://code.visualstudio.com/docs/remote/wsl)
- [Docker: WSL 2 backend](https://docs.docker.com/desktop/features/wsl/)
- [uv: installazione](https://docs.astral.sh/uv/getting-started/installation/)
- [AI Engineering from Scratch](https://aiengineeringfromscratch.com/)
- [Repository originale del corso](https://github.com/rohitg00/ai-engineering-from-scratch)

---

**Manutenzione:** aggiornare questa appendice quando cambia il setup del PC. Gli appunti sulle lezioni rimangono nel documento `00-setup-and-tooling-notes.md` della fase 00. In caso di nuovo PC, rilevare nuovamente le versioni invece di presumere che coincidano con quelle del sistema originale.
