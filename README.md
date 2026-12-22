# WorkDesk AI

**MVP per la gestione delle segnalazioni aziendali con supporto dell'intelligenza artificiale**

WorkDesk AI è un'applicazione web realizzata con Python, Flask e SQLite. Consente agli utenti di creare segnalazioni interne, seguirne lo stato e consultare la relativa cronologia. L'AI propone categoria, priorità e motivazione; le assegnazioni e le autorizzazioni restano gestite dalla logica applicativa.

> **Stato:** le funzionalità principali dell'MVP sono implementate. La documentazione distingue le funzioni presenti dalle limitazioni ancora aperte.

## Funzionalità

- Registrazione pubblica, accesso e disconnessione.
- Ruoli: member, operator, administrator, master_administrator.
- Creazione, elenco personale e dettaglio delle segnalazioni.
- Analisi AI di titolo e descrizione con categoria, priorità e motivazione.
- Validazione della risposta AI tramite Pydantic.
- Pulizia del testo inviato all'AI, senza modificare il testo originale salvato.
- Assegnazione automatica all'operatore attivo con il minor carico; in caso di parità viene considerata l'ultima assegnazione.
- Stati open, in_progress e closed, con cronologia degli eventi.
- Interfaccia operativa con filtri per titolo, stato, priorità, creatore, operatore e intervallo di date.
- Dashboard con statistiche aggregate per gli utenti autorizzati.
- Report gestionale statico in Markdown e report AI personale in Markdown, basato al massimo sulle 20 segnalazioni più recenti dell'utente.
- Gestione utenti e ruoli; registro amministrativo delle modifiche ai ruoli.
- Protezione CSRF dei moduli POST.
- Header HTTP: X-Content-Type-Options, X-Frame-Options, Referrer-Policy e Permissions-Policy.

## Ruoli e accessi

La registrazione pubblica assegna sempre il ruolo member. L'administrator può modificare i ruoli tra member e operator; il master_administrator può assegnare anche administrator. Non è consentito modificare il proprio ruolo né modificare il ruolo master_administrator.

Gli operatori, gli administrator e i master_administrator possono utilizzare l'interfaccia operativa che mostra tutte le segnalazioni. Il member può consultare esclusivamente le proprie segnalazioni.

## Tecnologie

- Python 3.12, Flask 3, Flask-Login
- Flask-WTF, WTForms, Werkzeug
- SQLite
- OpenAI Python SDK e endpoint compatibili con le API OpenAI
- Ollama come configurazione AI locale di riferimento
- Pydantic 2
- Jinja2, Bootstrap, HTML, CSS e JavaScript
- pytest, Ruff, Black
- Waitress per l'avvio WSGI locale

## Installazione

Clonare il repository e creare l'ambiente virtuale:

    git clone https://github.com/Koszika85/workdesk-ai.git
    cd workdesk-ai
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt

Creare un file locale .env nella directory principale:

    SECRET_KEY=replace-with-a-long-random-secret-at-least-32-characters
    DATABASE_PATH=data/workdesk.db
    AI_BASE_URL=http://localhost:11434/v1
    AI_MODEL=gemma3:4b
    AI_API_KEY=ollama

Ollama deve essere in esecuzione e il modello configurato deve essere disponibile. Per un provider cloud compatibile con OpenAI, modificare endpoint, modello e chiave API nel file locale .env. Non inserire mai segreti nel repository.

Avvio per sviluppo:

    python run.py

Avvio WSGI locale con Waitress:

    waitress-serve --host=127.0.0.1 --port=8080 wsgi:app

Il comando Waitress è stato verificato localmente; non costituisce una distribuzione di produzione completa.

## Database

Lo schema in app/schema.sql definisce cinque tabelle: users, departments, tickets, ticket_events e audit_logs. La tabella e il repository dei reparti sono presenti, ma non esiste ancora un flusso amministrativo completo per gestirli. Il database locale predefinito è data/workdesk.db.

## Test e qualità

Ultima verifica locale comunicata il 22 dicembre 2026:

- python -m pytest -v: **52 test superati**.
- ruff check .: nessun errore.
- black --check .: 36 file invariati.
- git diff --check: nessun errore.

La copertura percentuale non è stata ricalcolata dopo l'aggiunta degli ultimi test e quindi non viene indicata come dato aggiornato.

GitHub Actions esegue pytest, Ruff e Black su push e pull request verso main.

## Limitazioni note e sviluppi futuri

- Il valore predefinito DEFAULT_TICKET_TARGET_HOURS = 8 è configurato, ma il flusso attuale di creazione non calcola né salva target_at.
- La gestione completa dei reparti non è implementata nell'interfaccia.
- L'audit log registra attualmente le modifiche riuscite dei ruoli, non tutte le operazioni amministrative.
- La protezione dell'invio del modulo tramite JavaScript è lato client; non è presente un token di idempotenza server-side.
- La pulizia del testo e le istruzioni nei prompt non costituiscono una protezione completa contro prompt injection.
- I limiti di 200/5000 caratteri riguardano il testo inviato all'AI; il backend non applica attualmente gli stessi limiti ai testi salvati nel database.
- Una risposta AI con contenuto nullo/non testuale non viene controllata esplicitamente prima della chiamata a strip() e può interrompere la creazione della segnalazione.
- Non è configurata una Content Security Policy.
- Non sono incluse notifiche e-mail, integrazioni aziendali esterne o un workflow visuale.
- Non sono implementate funzioni complete di modifica ed eliminazione delle segnalazioni.

Per i dettagli tecnici e lo stato delle verifiche consultare la directory docs/, in particolare DIARIO_DI_SVILUPPO.md.
