# AI Engineering from Scratch - Documentation Guidelines

## Scopo
Questa specifica definisce le regole permanenti per costruire una knowledge base operativa personale durante il corso AI Engineering from Scratch. Vale anche quando il lavoro riprende in una nuova conversazione Copilot.

## Fonti e affidabilità
1. Materiale didattico ufficiale: https://aiengineeringfromscratch.com/ e https://github.com/rohitg00/ai-engineering-from-scratch
2. Materiale originale locale: `phases/` (non modificare).
3. Lavoro personale: `esercizi/`, configurazioni e output di test effettivamente osservati.
4. Distinguere sempre **verificato**, **documentato dal corso**, **proposto/non testato**. Non attribuire risultati non osservati all'utente.
5. In caso di discrepanza tra lezione e versione attuale di librerie o strumenti, riportare la correzione e la motivazione.

## Organizzazione e nomi
- `esercizi/AI-Engineering-Knowledge-Base.md`: indice generale navigabile.
- `esercizi/AI-Engineering-Documentation-Guidelines.md`: questa specifica.
- `esercizi/NN-nome-fase/NN-nome-fase-notes.md`: **un solo documento per fase**, suddiviso per lezioni.
- `esercizi/NN-nome-fase/NN-nome-lezione/`: script, notebook e artefatti della singola lezione.
- Nomi file e titoli delle lezioni in inglese, spiegazioni in italiano, sintassi e nomi tecnici originali.
- Non creare README per ogni lezione salvo necessità concreta e motivata.

## Template del documento di fase
1. Titolo e scopo della fase.
2. Indice delle lezioni con link interni.
3. Tabella di avanzamento: lezione, stato pratico, stato documentazione, evidenze.
4. Per ciascuna lezione documentata:
   - **Obiettivo**: poche righe.
   - **Key Takeaways**: concetti essenziali, non trascrizione del corso.
   - **Command & Code Cheat Sheet**: comandi e sintassi immediatamente riutilizzabili.
   - **Esempi pratici**: esempi minimi o link relativi agli script completi.
   - **Troubleshooting**: problema, causa, soluzione verificata o ipotizzata, stato.
   - **Riferimenti**: URL ufficiale e percorsi locali.
5. Eventuali note trasversali solo quando evitano duplicazioni.

## Qualità tecnica
- Comandi Bash e script Python completi, copiabili, senza markup spurio o placeholder ambigui.
- Precisare directory di esecuzione, ambiente (`WSL2`, `.venv`, Docker, Colab) e prerequisiti quando rilevanti.
- Non includere token, password, `.env`, dati privati o grandi dataset generati.
- Preferire esempi riproducibili e comandi read-only per le verifiche; per operazioni distruttive descrivere ambito ed effetti.
- Distinguere output atteso da output osservato; non dichiarare superato un test senza evidenza.
- Mantenere collegamenti relativi agli esercizi e collegamenti esterni alle fonti.

## Aggiornamento incrementale
1. Consultare queste linee guida, indice generale e note della fase.
2. Esaminare la lezione ufficiale, il materiale `phases/` e gli artefatti locali disponibili.
3. Eseguire e validare la pratica per checkpoint, senza modificare il materiale originale.
4. Aggiornare **solo** la sezione della lezione interessata nel file di fase, preservando le altre.
5. Aggiornare stato e indice; controllare link, comandi e formattazione Markdown.
6. Versionare tramite Source Control di VS Code dopo la verifica; evitare log/cache/credenziali.

## Recupero retroattivo
- Ricostruire lezioni precedenti da fonti ufficiali, artefatti locali e risultati osservati.
- Se mancano evidenze, segnare **da verificare** invece di simulare l'esecuzione.
- Non richiedere di ripetere esercizi già validati senza una ragione tecnica.

## Istruzioni per una nuova conversazione Copilot
> Sto seguendo AI Engineering from Scratch nel repository `~/ai-engineering-from-scratch`, con VS Code + WSL2/Ubuntu, Python `.venv` gestito con `uv`, Docker e GitHub. Prima di proporre modifiche leggi `esercizi/AI-Engineering-Documentation-Guidelines.md`, `esercizi/AI-Engineering-Knowledge-Base.md` e il file `*-notes.md` della fase corrente. Conserva `phases/` intatto. Procedi un checkpoint alla volta, verifica gli output, fornisci blocchi completi copiabili e aggiorna la documentazione della fase incrementalmente senza inventare test eseguiti.

## Gestione dei documenti preesistenti
- Non cancellare né rinominare automaticamente `esercizi/appunti.md` senza averne letto il contenuto e averne verificato l'integrazione.
