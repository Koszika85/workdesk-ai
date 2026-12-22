# WorkDesk AI

**MVP per la gestione delle segnalazioni e delle attività aziendali con supporto dell'intelligenza artificiale**

WorkDesk AI è un'applicazione web sviluppata con Flask e SQLite che consente agli utenti aziendali di segnalare problemi e richieste interne.

Il sistema utilizza l'intelligenza artificiale per classificare le segnalazioni, suggerire una priorità e facilitare l'assegnazione agli operatori e il monitoraggio delle attività.

> **Stato del progetto:** le principali funzionalità dell'MVP sono implementate e verificate manualmente. Il progetto è ancora in fase di sviluppo e verifica.

## Funzionalità principali

- **Gestione degli utenti:** registrazione, accesso e disconnessione.
- **Registro delle attività amministrative:** tracciamento delle modifiche ai ruoli e consultazione riservata agli amministratori.
- **Ruoli e autorizzazioni:** `member`, `operator`, `administrator`, `master_administrator`.
- **Gestione delle segnalazioni:** creazione, elenco e visualizzazione dei dettagli.
- **Analisi AI:** suggerimento di categoria, priorità e motivazione tramite API compatibili con OpenAI.
- **Assegnazione automatica:** selezione dell'operatore in base al numero di attività attive e alla data dell'ultima assegnazione.
- **Gestione degli stati:** `open`, `in_progress`, `closed`.
- **Registro degli eventi:** registrazione degli eventi di creazione, assegnazione e modifica dello stato.
- **Interfaccia operativa:** ricerca delle segnalazioni per titolo e filtro per stato.
- **Dashboard gestionale:** statistiche aggregate per stato e priorità, accessibili in base al ruolo.
- **Esportazione dei report:** generazione e download di un report gestionale in formato Markdown.
- **Protezione dell'invio:** disabilitazione del pulsante dopo il primo invio tramite JavaScript.
- **Protezione CSRF:** verifica dei token nei moduli che inviano richieste POST.

## Tecnologie utilizzate

- Python 3.12
- Flask 3
- Flask-Login
- Flask-WTF e WTForms per la protezione CSRF
- SQLite
- OpenAI Python SDK
- Ollama tramite API compatibile con OpenAI
- HTML, CSS e JavaScript
- pytest
- Ruff
- Black

## Installazione e avvio

### 1. Clonare il repository

```powershell
git clone https://github.com/Koszika85/workdesk-ai.git
cd workdesk-ai
```

### 2. Creare e attivare l'ambiente virtuale

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Installare le dipendenze

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configurare le variabili d'ambiente

Creare un file `.env` nella directory principale del progetto.

Esempio di configurazione per Ollama:

```env
SECRET_KEY=replace-with-a-long-random-secret
DATABASE_PATH=data/workdesk.db
AI_BASE_URL=http://localhost:11434/v1
AI_MODEL=gemma3:4b
AI_API_KEY=ollama
```

Ollama deve essere in esecuzione e il modello indicato nella configurazione deve essere disponibile.

L'endpoint API e il modello possono essere modificati tramite le variabili d'ambiente.

**Sicurezza:** non pubblicare mai le chiavi segrete o il file `.env` su GitHub. Anche il database locale e le relative copie di sicurezza sono esclusi dal repository.

### 5. Avviare l'applicazione

```powershell
python run.py
```

Aprire nel browser l'indirizzo locale indicato nel terminale.

## Test e controllo della qualità del codice

L'ultima verifica registrata (22 dicembre 2026) ha prodotto i seguenti risultati:

- **45 test automatici superati**.
- **86% di copertura del codice** (coverage), superiore all'obiettivo minimo dell'80%.
- Test dedicati al flusso E2E, alla protezione Anti-IDOR, alla gestione degli errori del servizio AI e alla protezione CSRF.
- Controlli Ruff e Black superati.

Eseguire i test automatici:

```powershell
python -m pytest -v
```

Verificare la copertura del codice:

```powershell
python -m pytest --cov=app --cov-report=term-missing
```

Controllare il codice con Ruff:

```powershell
ruff check .
```

Verificare la formattazione con Black:

```powershell
black --check .
```

Il repository utilizza **GitHub Actions** per eseguire automaticamente i test, il controllo Ruff e la verifica Black a ogni push e pull request verso il branch `main`. L'esecuzione CI verificata dopo l'integrazione della protezione CSRF è terminata correttamente.

La copertura automatica non sostituisce la verifica manuale delle funzionalità e dell'ambiente di distribuzione.

## Prossimo sviluppo

La prossima attività di sviluppo prevista è l'integrazione completa della gestione dei reparti. La tabella `departments`, il modello `Department` e `DepartmentRepository` sono già presenti, ma la funzionalità non dispone ancora di un'interfaccia amministrativa né di un flusso completo per associare gli utenti e gestire i reparti. L'integrazione comprenderà la gestione dei reparti e l'utilizzo coerente di `department_id` nella gestione delle segnalazioni.

## Documentazione

La documentazione del progetto e il registro delle attività di sviluppo sono disponibili nella cartella `docs/`.