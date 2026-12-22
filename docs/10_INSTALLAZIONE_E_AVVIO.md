# WorkDesk AI – Installazione ed esecuzione

**Ambiente di riferimento:** Windows, Python 3.12, Flask e SQLite.

## 1. Prerequisiti

- Windows 10/11.
- Python 3.12.
- Git.
- PowerShell.
- Ollama avviato, se si utilizza il provider AI locale.

## 2. Clonare il repository

    git clone https://github.com/Koszika85/workdesk-ai.git
    cd workdesk-ai

## 3. Ambiente virtuale

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1

Verificare che il terminale mostri il prefisso (.venv).

## 4. Dipendenze

    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt

Le dipendenze comprendono Flask, Flask-Login, Flask-WTF, WTForms, OpenAI Python SDK, Pydantic, pytest, Ruff, Black e Waitress.

## 5. Configurazione

Creare .env nella directory principale. Esempio Ollama:

    SECRET_KEY=replace-with-a-random-secret-at-least-32-characters
    DATABASE_PATH=data/workdesk.db
    AI_BASE_URL=http://localhost:11434/v1
    AI_MODEL=gemma3:4b
    AI_API_KEY=ollama

SECRET_KEY deve essere casuale e contenere almeno 32 caratteri. Ollama deve essere avviato e il modello configurato deve essere disponibile.

Per un provider cloud compatibile con OpenAI, configurare AI_BASE_URL, AI_MODEL e AI_API_KEY. La chiave reale deve restare soltanto nel file .env locale.

## 6. Database

Il database predefinito è data/workdesk.db. Il percorso può essere modificato con DATABASE_PATH.

Lo schema in app/schema.sql viene inizializzato durante create_app(). Le tabelle sono users, departments, tickets, ticket_events e audit_logs.

Non eliminare o sostituire il database locale durante un normale aggiornamento Git. Il database di sviluppo non deve essere caricato su GitHub.

Nota: DEFAULT_TICKET_TARGET_HOURS è configurato a 8, ma il flusso attuale non calcola né salva target_at alla creazione del ticket.

## 7. Avvio per sviluppo

    python run.py

Aprire nel browser l'indirizzo locale mostrato nel terminale. Il server di sviluppo Flask è destinato allo sviluppo e alla dimostrazione, non alla produzione.

## 8. Avvio WSGI locale

È disponibile wsgi.py. Per avviare Waitress:

    waitress-serve --host=127.0.0.1 --port=8080 wsgi:app

Questo comando è stato verificato localmente. Non rappresenta da solo un deployment di produzione completo.

## 9. Test e qualità

Con .venv attivo:

    python -m pytest -v
    ruff check .
    black --check .
    git diff --check

Ultima verifica locale comunicata il 22 dicembre 2026: 52 test superati, Ruff senza errori, Black con 36 file invariati e git diff --check senza errori. La coverage non è stata ricalcolata dopo gli ultimi test.

## 10. Aggiornare una copia locale esistente

Prima di aggiornare:

    git status

Se la working tree è pulita e il branch è main:

    git pull --ff-only origin main

Se ci sono modifiche locali non committate, non procedere con il pull finché non sono state controllate e salvate in modo appropriato. Non utilizzare push --force per sincronizzare il progetto.

## 11. File da non versionare

Non caricare:
- .env;
- .venv/;
- data/workdesk.db e copie di backup;
- cache e file bytecode.

Controllare sempre git status prima di aggiungere file al commit.

## 12. Problemi comuni

### Modulo Python mancante
Verificare che .venv sia attivo e reinstallare requirements.txt.

### Errore SECRET_KEY
Verificare che .env esista e che SECRET_KEY abbia almeno 32 caratteri.

### Database non disponibile
Verificare DATABASE_PATH e i permessi di scrittura della directory data.

### Analisi AI non disponibile
Verificare che il provider sia avviato, che il modello esista e che AI_BASE_URL, AI_MODEL e AI_API_KEY siano corretti.

Se l'analisi AI fallisce, la creazione del ticket può proseguire con i valori predefiniti.
