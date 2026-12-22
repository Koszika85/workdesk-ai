# WorkDesk AI – Passaggio di consegne

**Data di aggiornamento:** 22 dicembre 2026  
**Repository:** https://github.com/Koszika85/workdesk-ai  
**Branch:** main  
**Registro attività:** docs/DIARIO_DI_SVILUPPO.md

## 1. Stato sintetico

WorkDesk AI è un MVP Flask/SQLite per la gestione delle segnalazioni interne. Il repository remoto main include il commit applicativo aea13a8, che integra Pydantic e la pulizia dei testi inviati all'AI.

L'interfaccia e la documentazione di presentazione sono in italiano. Le spiegazioni di sviluppo per il proprietario del progetto sono in ungherese.

## 2. Funzioni presenti

- Registrazione pubblica, login e logout.
- Ruoli member, operator, administrator e master_administrator.
- Creazione, elenco personale e dettaglio ticket.
- Analisi AI di categoria, priorità e motivazione con validazione Pydantic.
- Pulizia del testo inviato all'AI.
- Assegnazione automatica agli operatori attivi con carico minore.
- Stati open, in_progress e closed e cronologia eventi.
- Gestione operativa con filtri per titolo, stato, priorità, creatore, operatore e date.
- Dashboard e report gestionale statico in Markdown.
- Report AI personale in Markdown.
- Gestione utenti e ruoli.
- Audit log per le modifiche riuscite dei ruoli.
- Protezione CSRF dei moduli POST.
- Header X-Content-Type-Options, X-Frame-Options, Referrer-Policy e Permissions-Policy.
- Workflow GitHub Actions per pytest, Ruff e Black.

## 3. Regole di accesso

Il member consulta esclusivamente le proprie segnalazioni. Operator, administrator e master_administrator accedono alla pagina di gestione e vedono tutte le segnalazioni; il codice non limita gli operatori ai soli ticket assegnati.

Administrator può modificare i ruoli member/operator. Master_administrator può assegnare anche administrator. Nessun utente può modificare il proprio ruolo tramite questa funzione; il ruolo master_administrator non è modificabile.

## 4. Limitazioni da non presentare come funzioni completate

- DEFAULT_TICKET_TARGET_HOURS è 8, ma TicketService non calcola né salva target_at.
- departments, Department e DepartmentRepository esistono, ma non è presente una gestione completa dei reparti nell'interfaccia.
- audit_logs registra le modifiche riuscite dei ruoli, non tutte le operazioni amministrative.
- La disabilitazione del pulsante di invio è soltanto lato client; manca idempotenza server-side.
- La pulizia del testo e le istruzioni dei prompt non garantiscono protezione completa contro prompt injection.
- I limiti 200/5000 sono applicati soltanto al testo inviato all'AI; il backend non limita allo stesso modo i valori salvati.
- AIService non controlla esplicitamente un contenuto nullo della risposta prima di strip(), possibile caso di errore non gestito dal fallback.
- Il modulo tests/test_models.py è privo di docstring a livello di modulo.
- Non è configurata una Content Security Policy.
- Non sono implementate notifiche e-mail, integrazioni aziendali esterne, riepilogo AI di chiusura o routing AI verso reparti.
- Non esiste un CRUD completo di modifica ed eliminazione dei ticket.

## 5. Verifiche locali registrate

Il proprietario del progetto ha comunicato il 22 dicembre 2026:
- python -m pytest -v: 52 test superati;
- ruff check .: superato;
- black --check .: 36 file invariati;
- git diff --check: superato.

La coverage non è stata ricalcolata dopo gli ultimi test. Il workflow CI è configurato, ma non si dichiara qui un esito CI specifico per l'ultimo commit.

## 6. Configurazione locale

- Percorso: C:\\src\\Progetti_python\\workdesk-ai
- Python: 3.12.10
- Ambiente virtuale: .venv
- Database locale: data/workdesk.db
- File segreti: .env, escluso da Git
- AI di riferimento: Ollama tramite endpoint compatibile OpenAI

Non eliminare o sostituire il database locale durante la sincronizzazione Git.

## 7. Sincronizzazione dopo gli aggiornamenti documentali

Quando le modifiche documentali saranno completate e pubblicate su main, aggiornare la copia locale soltanto dopo aver controllato:

    git status

Se la working tree è pulita:

    git pull --ff-only origin main

Quindi ripetere i controlli locali:

    python -m pytest -v
    ruff check .
    black --check .
    git diff --check

## 8. Metodo di lavoro

- Spiegazioni in ungherese.
- Un passaggio piccolo e verificabile alla volta.
- Controllare il codice esistente prima di modificarlo.
- Docstring brevi in italiano per moduli, classi, funzioni e metodi.
- Identificatori tecnici e nomi dei campi in inglese.
- Aggiornare la documentazione soltanto con comportamenti verificati.
