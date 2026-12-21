# WorkDesk AI – Passaggio di consegne

**Data di aggiornamento:** 21 dicembre 2026  
**Repository:** [Koszika85/workdesk-ai](https://github.com/Koszika85/workdesk-ai)  
**Branch:** `main`  
**Registro attività:** `docs/FEJLESZTESI_NAPLO.md`

Questo documento riassume lo stato del progetto e le verifiche registrate. Distingue le funzionalità implementate da quelle che richiedono ancora un controllo.

## 1. Obiettivo e architettura

WorkDesk AI è un MVP web per la gestione delle segnalazioni interne aziendali con supporto dell'intelligenza artificiale.

Tecnologie principali: Python 3.12, Flask, Flask-Login, SQLite, OpenAI Python SDK e Ollama.

Struttura: Application Factory, Blueprint, Repository e servizi applicativi.

## 2. Funzionalità implementate

### Autenticazione e utenti
- Registrazione pubblica, accesso e disconnessione.
- Flask-Login e hash delle password tramite Werkzeug.
- Ruoli: `member`, `operator`, `administrator`, `master_administrator`.
- I nuovi account ricevono automaticamente il ruolo `member`.
- L'elenco amministrativo non mostra gli hash delle password.
- L'administrator può promuovere un member a operator.
- Il master administrator può assegnare il ruolo administrator.
- Un utente non può modificare il proprio ruolo tramite la normale gestione utenti.

### Segnalazioni
- Creazione con titolo e descrizione.
- Elenco personale e pagina di dettaglio.
- Il member può consultare solo le proprie segnalazioni nei flussi verificati.
- Interfaccia operativa disponibile tramite `/tickets/manage`.
- Registrazione degli eventi di creazione, assegnazione e modifica dello stato.

### Analisi AI
- Integrazione con Ollama tramite endpoint compatibile con le API OpenAI.
- Suggerimento di categoria, priorità e breve motivazione in italiano.
- Gestione degli errori AI senza bloccare automaticamente la creazione della segnalazione.

### Assegnazione e stati
- Assegnazione automatica agli operatori attivi.
- Priorità all'operatore con il minor numero di segnalazioni attive.
- In caso di parità viene considerata la data dell'ultima assegnazione.
- Stati: `open`, `in_progress`, `closed`.
- La modifica dello stato viene registrata in `ticket_events`.

### Dashboard e report
- Dashboard con statistiche.
- Report gestionale scaricabile in formato Markdown da `/dashboard/report`.
- Il download è limitato ai ruoli autorizzati.

### Invio del modulo
- Dopo l'invio il pulsante viene disabilitato e viene mostrato un indicatore di elaborazione.
- È una protezione lato client; non è stata implementata una protezione server-side tramite idempotency token.

## 3. Dati di test

L'ambiente locale di sviluppo contiene account di test per i diversi ruoli. Le credenziali non vengono riportate nella documentazione versionata.

Il database di test pytest è separato dal database locale di sviluppo.

## 4. Controlli automatici registrati

| Controllo | Ultimo risultato registrato |
|---|---|
| `ruff check .` | Superato |
| `black --check .` | Superato, 28 file invariati |
| `python -m pytest -v` | 5 test superati |

I test verificano alcuni flussi di registrazione, password, accesso e autorizzazioni. Non coprono tutte le funzionalità dell'applicazione.

## 5. Punti ancora da verificare

1. Eseguire il test manuale completo dei flussi prima della presentazione.
2. Verificare ulteriormente i casi di accesso alle segnalazioni e i permessi degli operatori.
3. Verificare separatamente CSRF e header HTTP di sicurezza: non considerarli implementati senza una prova.
4. Verificare la configurazione effettiva di GitHub Actions, se richiesta.
5. Ripetere Ruff, Black e pytest dopo aver scaricato gli ultimi aggiornamenti.

## 6. Database e file locali

Il database di sviluppo è `data/workdesk.db` e non viene caricato su GitHub.

Anche `.env`, `.venv/`, cache, bytecode e copie locali del database sono esclusi dal controllo versione. Non eliminare né sostituire il database locale durante il normale aggiornamento.

## 7. Stato della documentazione su GitHub

La documentazione di progetto è stata aggiornata in italiano e allineata, dove necessario, allo schema e alle funzionalità effettive dell'MVP.

I documenti di pianificazione sono identificati come tali; le funzionalità non implementate sono indicate esplicitamente come future o da verificare.

Le modifiche documentali e i docstring aggiornati si trovano sul branch remoto `main`. Il repository locale deve essere aggiornato con un pull prima di riprendere lo sviluppo.

## 8. Metodo di lavoro

- Spiegazioni in ungherese.
- Un piccolo passaggio verificabile alla volta.
- Prima di modificare un file, controllare il contenuto esistente.
- Docstring brevi in ungherese per moduli, classi e funzioni Python.
- Nomi di variabili, funzioni e campi tecnici in inglese.
- Evitare astrazioni e funzionalità non necessarie per l'MVP.
