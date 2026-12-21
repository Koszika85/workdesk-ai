# WorkDesk AI – Installazione ed esecuzione

**Versione:** 2.0  
**Stato:** Guida aggiornata all'MVP  
**Progetto:** WorkDesk AI  
**Ambiente di riferimento:** Windows, Python 3.12, Flask e SQLite

## 1. Scopo del documento

Questa guida descrive come scaricare, configurare, installare e avviare WorkDesk AI in un ambiente di sviluppo.

## 2. Prerequisiti

Sono necessari:

- Windows 10 o Windows 11;
- Python 3.12;
- Git;
- Visual Studio Code o un editor equivalente;
- connessione Internet per scaricare il repository e le dipendenze;
- Ollama installato e avviato, se si desidera utilizzare il provider AI locale configurato attualmente.

## 3. Clonare il repository

Aprire PowerShell nella cartella in cui si desidera salvare il progetto ed eseguire:

```powershell
git clone https://github.com/Koszika85/workdesk-ai.git
cd workdesk-ai
```

## 4. Creare e attivare l'ambiente virtuale

Ogni progetto utilizza il proprio ambiente virtuale Python.

Creazione:

```powershell
python -m venv .venv
```

Attivazione in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Dopo l'attivazione, il prompt del terminale mostra il prefisso `(.venv)`.

Se PowerShell impedisce l'esecuzione dello script di attivazione, verificare la Execution Policy applicata al proprio account Windows. Non è necessario modificare le impostazioni globali del sistema.

## 5. Installare le dipendenze

Con l'ambiente virtuale attivo, eseguire:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Le dipendenze effettive e le relative versioni sono elencate in `requirements.txt`. Tra i componenti principali sono inclusi Flask, Flask-Login, python-dotenv, OpenAI Python SDK, pytest, Ruff e Black.

## 6. Configurare le variabili d'ambiente

Creare un file denominato `.env` nella directory principale del progetto.

Configurazione di esempio per Ollama:

```env
SECRET_KEY=replace-with-a-long-random-secret
DATABASE_PATH=data/workdesk.db
AI_BASE_URL=http://localhost:11434/v1
AI_MODEL=gemma3:4b
AI_API_KEY=ollama
```

Note:

- Sostituire `SECRET_KEY` con un valore casuale lungo e non prevedibile.
- Ollama deve essere in esecuzione e il modello indicato in `AI_MODEL` deve essere già disponibile.
- `AI_BASE_URL`, `AI_MODEL` e `AI_API_KEY` permettono di configurare un endpoint compatibile con le API OpenAI.
- Il file `.env` contiene configurazioni locali e non deve essere caricato su GitHub.

## 7. Inizializzazione del database

L'applicazione utilizza SQLite. Il percorso predefinito del database è:

```text
data/workdesk.db
```

Il database viene inizializzato automaticamente durante la creazione dell'applicazione, tramite la funzione `create_app()` e il modulo `app/database.py`. Lo schema SQL si trova in `app/schema.sql`.

Lo schema definisce cinque tabelle:

- `users`: account, credenziali hash e ruoli;
- `departments`: reparti aziendali;
- `tickets`: segnalazioni;
- `ticket_events`: eventi associati alle segnalazioni;
- `audit_logs`: registrazioni delle operazioni amministrative.

Non è necessario eseguire un comando di inizializzazione separato. Non eliminare o sostituire il database locale durante la normale installazione o l'aggiornamento del progetto.

## 8. Account e ruoli

La registrazione pubblica crea automaticamente account con ruolo `member`. Il modulo di registrazione non permette di selezionare ruoli amministrativi.

Per la dimostrazione sono disponibili account di test già predisposti nell'ambiente di sviluppo. Le credenziali devono essere fornite separatamente e non devono essere inserite nel repository o in questa guida.

Non è previsto in questa versione un comando pubblico di creazione del primo account `master_administrator`.

## 9. Avviare l'applicazione

Dalla directory principale del progetto, con l'ambiente virtuale attivo, eseguire:

```powershell
python run.py
```

Il file `run.py` avvia il server di sviluppo Flask. Aprire nel browser l'indirizzo locale mostrato nel terminale.

**Nota:** il server integrato e la modalità debug sono destinati allo sviluppo e alla dimostrazione locale. Non utilizzare questa configurazione direttamente in produzione.

## 10. Eseguire i test

Dalla directory principale del progetto:

```powershell
python -m pytest -v
```

I test utilizzano un database temporaneo separato da quello di sviluppo.

La suite attuale contiene 5 test automatizzati e non copre ancora tutte le funzionalità. È quindi necessario affiancare ai test le verifiche manuali dei principali flussi applicativi.

## 11. Controllare la qualità del codice

Controllo con Ruff:

```powershell
ruff check .
```

Verifica della formattazione con Black:

```powershell
black --check .
```

Per applicare la formattazione Black, se necessario:

```powershell
black .
```

## 12. Utilizzo di Git

Per controllare le modifiche locali:

```powershell
git status
```

Per aggiungere le modifiche, creare un commit e inviarlo al repository remoto:

```powershell
git add -A
git commit -m "Describe the changes"
git push origin main
```

Prima del commit verificare che i file locali e sensibili siano esclusi dal controllo versione. In particolare non devono essere caricati:

- `.env`;
- il database locale e le sue copie;
- la directory `.venv`.

## 13. Risoluzione dei problemi comuni

### Il comando Python non viene riconosciuto

Verificare che Python 3.12 sia installato e disponibile nel PATH. In Windows è possibile controllare le versioni installate con:

```powershell
py --list
```

### L'ambiente virtuale non si attiva

Verificare che la directory `.venv` esista e che il comando venga eseguito dalla cartella principale del progetto. In caso di blocco da parte di PowerShell, controllare la Execution Policy dell'utente.

### Manca un modulo Python

Verificare che `.venv` sia attivo e reinstallare le dipendenze:

```powershell
python -m pip install -r requirements.txt
```

### Il database non viene aperto

Verificare il valore di `DATABASE_PATH` nel file `.env` e che la directory di destinazione sia accessibile in scrittura. L'applicazione inizializza lo schema all'avvio.

### L'analisi AI non funziona

Verificare che:

- Ollama sia avviato;
- il modello configurato sia disponibile;
- `AI_BASE_URL` punti all'endpoint corretto;
- `AI_MODEL` corrisponda al nome del modello installato;
- la configurazione di `AI_API_KEY` sia corretta per il provider utilizzato.

Se il servizio AI non riesce a completare l'analisi, l'applicazione può comunque creare la segnalazione utilizzando i valori predefiniti previsti.

## 14. Criteri di verifica dell'installazione

L'installazione può considerarsi completata quando:

- l'ambiente virtuale è stato creato e attivato;
- le dipendenze sono state installate;
- il file `.env` è configurato;
- l'applicazione si avvia senza errori;
- il database SQLite viene inizializzato automaticamente;
- è possibile registrare un nuovo utente e accedere;
- i test automatici vengono eseguiti;
- i controlli Ruff e Black terminano senza errori.

---

**Fine del documento**
