# Phase 00 - Setup and Tooling

Appunti operativi del corso **AI Engineering from Scratch**. Le sezioni documentano concetti riutilizzabili, comandi e verifiche realmente effettuate. Il materiale originale resta in `phases/`.

## Indice
- [Stato delle lezioni](#stato-delle-lezioni)
- [Lesson 07 - Docker for AI](#lesson-07---docker-for-ai)
- [Lesson 08 - Editor Setup](#lesson-08---editor-setup)
- [Lesson 09 - Data Management](#lesson-09---data-management)
- [Lesson 10 - Terminal & Shell](#lesson-10---terminal--shell)

## Stato delle lezioni

| Lezione | Stato pratico noto | Stato documentazione |
|---|---|---|
| 01-06 | Da ricostruire da materiali e artefatti | Da redigere |
| 07 - Docker for AI | Test WSL2/Docker eseguiti | Da consolidare |
| 08 - Editor Setup | Configurazione VS Code verificata | Riferimenti rapidi aggiunti; da completare |
| 09 - Data Management | Utility e quattro esercizi validati | Da consolidare |
| 10 - Terminal & Shell | Bash, redirect, processi, tmux, rsync verificati | **Documentata** |
| 11-13 | Non ancora affrontate in questa sequenza | Da redigere dopo gli esercizi |

> Gli stati si riferiscono alle evidenze disponibili nelle conversazioni; non sostituiscono una verifica diretta dei file locali.

## Lesson 07 - Docker for AI

Documentazione tecnica da ricostruire a partire dai file e dai test già effettuati.

## Lesson 08 - Editor Setup

### Key Takeaways
- VS Code è utilizzato con WSL2/Ubuntu; le impostazioni condivise del progetto risiedono in `.vscode/settings.json` e le raccomandazioni delle estensioni in `.vscode/extensions.json`.
- Per leggere Markdown è sufficiente il supporto nativo di VS Code; non sono necessarie estensioni aggiuntive.
- Le guide verticali nell'editor derivano da `editor.rulers`: ad esempio `[88, 120]`; `[]` le nasconde.
- `editor.formatOnSave` abilita la formattazione, ma per Python è utile selezionare esplicitamente `ms-python.black-formatter`.
- La proprietà `notebook.cellToolbarLocation` richiede un oggetto, ad esempio `{"default": "right"}`.

### VS Code Shortcuts & Configuration Cheat Sheet

| Scorciatoia (Windows/WSL) | Azione |
|---|---|
| `Ctrl+Shift+P` | Command Palette |
| `Ctrl+Shift+G` | Source Control |
| `Ctrl+Shift+F` | Ricerca in tutto il workspace |
| `Ctrl+F` | Ricerca nel file aperto |
| `Ctrl+Shift+V` | Markdown Preview |
| `Ctrl+K`, poi `V` | Markdown Preview affiancata |
| `Ctrl+K`, poi `Ctrl+S` | Keyboard Shortcuts |
| `Ctrl+Shift+E` | Explorer |
| `Ctrl+Shift+Backtick` | Nuovo terminale integrato |
| `Ctrl+Backtick` | Mostra/nasconde il terminale integrato |

> Le scorciatoie possono variare con layout della tastiera e keybinding personalizzati. `Ctrl+K`, poi `V` è una sequenza, non una pressione simultanea.

Configurazione di riferimento (estratto, **non** sostituire indiscriminatamente il file già esistente):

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
- Errore `Incorrect type. Expected object` su `notebook.cellToolbarLocation`: usare un oggetto con `default` anziché la stringa `"right"`.
- I file `.vscode/` erano ignorati da Git; sono state introdotte eccezioni per versionare soltanto `settings.json` ed `extensions.json`.

### Riferimenti
- [Lezione Editor Setup](https://aiengineeringfromscratch.com/learn/setup-and-tooling/editor-setup)
- Configurazione locale: `../../.vscode/settings.json` e `../../.vscode/extensions.json` (percorsi relativi a questo documento).

## Lesson 09 - Data Management

Esercizi verificati: GLUE/MRPC, C4 streaming, CSV vs Parquet, split 70/15/15. Documentazione di dettaglio da integrare.

## Lesson 10 - Terminal & Shell

### Obiettivo
Usare Bash per analizzare log, gestire processi e sessioni persistenti e sincronizzare file. Test svolti nel terminale WSL2/Ubuntu integrato in VS Code.

### Key Takeaways
- `|` passa lo standard output del comando a sinistra allo standard input di quello a destra.
- `>` sovrascrive un file; `>>` aggiunge; `2>` reindirizza gli errori; `2>&1` unisce stderr alla destinazione corrente di stdout.
- `&` avvia un processo in background; `jobs` elenca i job della shell; `ps` ispeziona i processi.
- `nohup` fa ignorare `SIGHUP`, ma la sola presenza del processo non prova che sopravviva alla chiusura del terminale.
- `tmux` conserva sessioni e processi dopo il detach e permette più pannelli nella stessa finestra.
- `rsync` supporta sincronizzazione incrementale, simulazione con `-n`, mirroring con `--delete` ed esclusioni con `--exclude`.
- Per il monitoraggio CPU/RAM locale è stato installato e provato `htop`. `nvtop` e `nvidia-smi` non erano disponibili nell'ambiente WSL2 esaminato.

### Command Cheat Sheet: shell e log

| Comando | Funzione |
|---|---|
| `echo "$SHELL"` | Shell configurata |
| `pwd` / `ls -la` | Directory corrente / elenco dettagliato |
| `grep "ERROR" train.log` | Righe contenenti errori |
| `grep "epoch=" train.log \| wc -l` | Conta le righe delle epoche |
| `grep "loss=" train.log \| awk '{print $5}'` | Estrae il quinto campo |
| `tail -f train.log` | Segue gli aggiornamenti del log |
| `grep "loss=" train.log > losses.txt` | Salva sovrascrivendo |
| `echo "nuova riga" >> losses.txt` | Aggiunge una riga |
| `python script.py > output.log 2> errors.log` | Separa stdout e stderr |
| `python script.py > combined.log 2>&1` | Unifica stdout e stderr |

> I comandi con `train.log` presuppongono un file di log nella directory corrente. Nell'esercizio il file era **sintetico**, non prodotto da un training reale.

### Command Cheat Sheet: processi

```bash
sleep 120 &                     # Avvia in background
jobs -l                         # Job della shell corrente
ps -p PID -o pid,ppid,stat,cmd  # Sostituire PID con quello osservato
kill PID                        # Termina il processo identificato
nohup sleep 120 > nohup.log 2>&1 &
```

- `S` nella colonna `STAT` di `ps` significa *interruptible sleep*.
- `$!` rappresenta il PID dell'ultimo processo avviato in background dalla shell corrente.
- `kill %1` indirizza il job numero 1 della shell corrente, non un PID globale.

### Command Cheat Sheet: tmux

| Comando / sequenza | Funzione |
|---|---|
| `tmux new -s ai-training` | Crea una sessione nominata |
| `tmux ls` | Elenca sessioni |
| `tmux attach -t ai-training` | Ricollega la sessione |
| `tmux display-message -p '#S'` | Nome della sessione corrente |
| `Ctrl+B`, poi `%` | Divide in pannelli affiancati |
| `Ctrl+B`, poi `"` | Divide in pannelli sovrapposti |
| `Ctrl+B`, poi freccia | Cambia pannello |
| `Ctrl+B`, poi `D` | Detach senza interrompere i processi |
| `exit` | Chiude la shell e il relativo pane/window |
| `tmux kill-session -t ai-training` | Termina l'intera sessione |

**Test verificato:** simulazione con un messaggio ogni cinque secondi in un pannello e `htop` nell'altro; dopo detach e reattach, entrambi risultavano ancora attivi.

### Command Cheat Sheet: rsync

I seguenti esempi presuppongono le directory di laboratorio `rsync-lab/source/` e `rsync-lab/backup/` create durante l'esercizio.

```bash
rsync -avhn rsync-lab/source/ rsync-lab/backup/              # Dry run
rsync -avh rsync-lab/source/ rsync-lab/backup/               # Copia effettiva
rsync -avhn --delete rsync-lab/source/ rsync-lab/backup/     # Simula mirroring
rsync -avhn --exclude='__pycache__/' --exclude='*.log'   rsync-lab/source/ rsync-lab/backup/                        # Simula esclusioni
```

| Opzione | Significato |
|---|---|
| `-a` | Archive: preserva struttura e attributi supportati |
| `-v` | Output dettagliato |
| `-h` | Dimensioni leggibili |
| `-n` | Dry run, nessuna modifica |
| `--delete` | Rimuove dalla destinazione i file assenti nella sorgente; usare con cautela |
| `--exclude` | Esclude pattern dal trasferimento |

**Test verificati:**
- Primo trasferimento: tre file; secondo passaggio: nessun file da aggiornare.
- Dopo la modifica di `results.txt`, il dry run ha elencato soltanto `results.txt`.
- Con `--delete -n`, il dry run ha segnalato `deleting old_checkpoint.txt`, senza cancellarlo.
- Con `--exclude='__pycache__/' --exclude='*.log'`, non sono stati proposti trasferimenti di cache o log.

**Attenzione:** lo slash finale in `source/` indica di sincronizzare il **contenuto** della directory; senza slash finale il comportamento del percorso di destinazione cambia.

### Troubleshooting e note operative
- `nohup` non è un sistema di supervisione: per training lunghi è utile `tmux` o un servizio dedicato.
- Un `rsync --dry-run` con `./` nell'elenco non significa che tutti i file siano stati trasferiti.
- Evitare di versionare log, cache e copie temporanee del laboratorio; conservare comandi e risultati nel documento.
- SSH e SCP erano installati, ma non sono stati eseguiti trasferimenti verso un host remoto in questa lezione.

### Riferimenti
- [Lezione Terminal & Shell](https://aiengineeringfromscratch.com/learn/setup-and-tooling/terminal-and-shell)
- Materiale originale: `../../phases/00-setup-and-tooling/10-terminal-and-shell/`
- Esercizi locali: `10-terminal-and-shell/` (eventuali file di laboratorio possono essere stati rimossi dopo i test).
