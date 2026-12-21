# WorkDesk AI – Architettura del progetto

**Versione:** 2.0  
**Stato:** Descrizione dell'architettura implementata nell'MVP  
**Tecnologie principali:** Python, Flask, SQLite, Ollama tramite API compatibile OpenAI

## 1. Scopo

Questo documento descrive l'organizzazione tecnica del progetto WorkDesk AI e la responsabilità dei suoi principali moduli.

L'applicazione è organizzata in modo modulare per separare le richieste HTTP, la logica applicativa e l'accesso ai dati.

## 2. Tecnologie

| Tecnologia | Utilizzo |
|---|---|
| Python 3.12 | Linguaggio backend |
| Flask | Framework web |
| Flask-Login | Autenticazione e sessioni |
| SQLite | Database relazionale |
| Jinja2 | Template HTML |
| Bootstrap e CSS | Presentazione dell'interfaccia |
| JavaScript | Interazioni lato client |
| Werkzeug | Hash delle password |
| python-dotenv | Caricamento delle variabili d'ambiente |
| OpenAI Python SDK | Comunicazione con endpoint compatibili con le API OpenAI |
| Ollama | Provider AI locale nella configurazione attuale |
| pytest | Test automatizzati |
| Ruff | Controllo statico del codice |
| Black | Formattazione del codice |
| Git e GitHub | Controllo versione |

## 3. Struttura a livelli

L'applicazione separa le seguenti responsabilità:

1. **Interfaccia:** template Jinja2, CSS e JavaScript.
2. **Route e Blueprint:** ricezione delle richieste HTTP e restituzione delle risposte.
3. **Service:** coordinamento della logica applicativa.
4. **Repository:** esecuzione delle query e accesso ai dati.
5. **Database:** connessione SQLite e inizializzazione dello schema.

Schema semplificato:

```text
Browser
   |
   v
Flask / Blueprints / Routes
   |
   v
Services
   |
   +--------------------+
   |                    |
   v                    v
Repository          AIService
   |                    |
   v                    v
SQLite             API compatibile OpenAI
```

## 4. Application Factory

La funzione `create_app()`, definita in `app/__init__.py`, crea e configura l'applicazione Flask.

Le sue responsabilità principali sono:

- creare l'istanza Flask;
- caricare la configurazione;
- inizializzare il database;
- inizializzare Flask-Login;
- registrare i Blueprint dell'applicazione.

L'utilizzo dell'Application Factory consente di separare la creazione dell'applicazione dalla sua configurazione e facilita l'utilizzo di configurazioni differenti nei test.

## 5. Blueprint e route

Il progetto contiene quattro Blueprint.

### 5.1. Auth Blueprint

Directory: `app/auth/`

Gestisce:
- registrazione;
- accesso;
- disconnessione.

Prefisso URL: `/auth`.

### 5.2. Main Blueprint

Directory: `app/main/`

Gestisce:
- pagina iniziale;
- dashboard;
- report gestionale Markdown.

La dashboard è disponibile su `/dashboard`; il report è disponibile su `/dashboard/report`.

### 5.3. Tickets Blueprint

Directory: `app/tickets/`

Gestisce:
- creazione delle segnalazioni;
- elenco delle proprie segnalazioni;
- pagina di dettaglio;
- interfaccia operativa;
- modifica dello stato.

Prefisso URL: `/tickets`.

### 5.4. Admin Blueprint

Directory: `app/admin/`

Gestisce le funzioni amministrative, tra cui la consultazione degli utenti e la modifica dei ruoli consentita all'utente autenticato.

Prefisso URL: `/admin`.

Le autorizzazioni vengono verificate lato server; la presenza di un collegamento nell'interfaccia non sostituisce il controllo delle autorizzazioni nelle route.

## 6. Database

Il modulo `app/database.py` gestisce la connessione SQLite e l'inizializzazione dello schema.

La definizione delle tabelle è in `app/schema.sql`.

Le cinque tabelle sono:
- `users`;
- `departments`;
- `tickets`;
- `ticket_events`;
- `audit_logs`.

Il percorso del database è configurabile tramite `DATABASE_PATH`; il valore predefinito è `data/workdesk.db`.

## 7. Repository

Il modulo `app/repository.py` contiene la classe `UserRepository` e le operazioni di accesso ai dati utilizzate dai servizi applicativi.

Le query devono essere parametrizzate. Il livello Repository mantiene separata la comunicazione con SQLite dalla gestione delle richieste HTTP.

## 8. Servizi applicativi

I servizi si trovano nella directory `app/services/`.

### 8.1. AuthService

File: `auth_service.py`

Gestisce la logica applicativa relativa alla registrazione e all'autenticazione, inclusa la verifica delle credenziali e la gestione sicura delle password.

### 8.2. AdminService

File: `admin_service.py`

Gestisce le operazioni amministrative sugli utenti e le regole per la modifica dei ruoli.

### 8.3. TicketService

File: `ticket_service.py`

Coordina la creazione delle segnalazioni, la gestione dei dati del ticket, le verifiche di accesso e la registrazione degli eventi relativi alle segnalazioni.

### 8.4. AssignmentService

File: `assignment_service.py`

Seleziona automaticamente un operatore considerando il numero di segnalazioni attive assegnate. In caso di parità, considera la data dell'ultima assegnazione.

### 8.5. AIService

File: `ai_service.py`

Invia titolo e descrizione al modello AI configurato e gestisce il risultato dell'analisi.

L'MVP utilizza l'AI per proporre:
- categoria;
- priorità;
- breve motivazione in italiano.

La risposta viene controllata prima di essere utilizzata. L'AI non decide le autorizzazioni e non sostituisce le regole applicative.

Il provider, l'endpoint e il modello sono configurabili tramite variabili d'ambiente. La configurazione di riferimento usa Ollama in locale attraverso un endpoint compatibile con le API OpenAI.

## 9. Modello utente e autenticazione

Il modulo `app/models.py` contiene il modello utente utilizzato da Flask-Login.

Flask-Login gestisce lo stato di autenticazione e il caricamento dell'utente. Il callback di caricamento recupera i dati tramite `UserRepository`.

Le password vengono memorizzate sotto forma di hash generato con Werkzeug.

## 10. Autorizzazioni

I controlli di ruolo sono supportati da `app/decorators.py` e dalle verifiche eseguite nelle route e nei servizi.

Ruoli previsti:
- `member`;
- `operator`;
- `administrator`;
- `master_administrator`.

Le regole principali sono:
- il member può consultare le proprie segnalazioni;
- le funzioni operative richiedono un ruolo autorizzato;
- l'administrator può gestire i ruoli entro i limiti previsti;
- solo il master administrator può assegnare il ruolo administrator;
- un utente non può modificare autonomamente il proprio ruolo.

I controlli devono essere eseguiti sul server, indipendentemente dai dati inviati dal browser.

## 11. Configurazione

Il modulo `app/config.py` legge le impostazioni dalle variabili d'ambiente.

Le principali variabili sono:
- `SECRET_KEY`;
- `DATABASE_PATH`;
- `AI_BASE_URL`;
- `AI_MODEL`;
- `AI_API_KEY`.

Il file locale `.env` non deve essere caricato nel repository.

## 12. Struttura effettiva del progetto

La struttura principale del codice è:

```text
workdesk-ai/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── decorators.py
│   ├── models.py
│   ├── repository.py
│   ├── schema.sql
│   ├── admin/
│   ├── auth/
│   ├── main/
│   ├── tickets/
│   ├── services/
│   ├── templates/
│   └── static/
├── data/
├── docs/
├── tests/
├── requirements.txt
├── run.py
└── README.md
```

I dettagli dei file e delle tabelle devono essere verificati nel repository: questo schema mostra solo l'organizzazione principale.

## 13. Gestione degli errori

Le route e i servizi gestiscono gli errori applicativi e quelli derivanti dall'integrazione AI.

I messaggi mostrati all'utente devono essere comprensibili e non devono esporre password, hash, chiavi API o dettagli interni non necessari.

Se l'analisi AI non è disponibile o la risposta non è valida, la creazione della segnalazione può proseguire utilizzando i valori predefiniti previsti dall'applicazione.

## 14. Test

I test si trovano nella directory `tests/` e utilizzano pytest.

L'ambiente di test utilizza un database temporaneo, distinto dal database locale di sviluppo.

La suite attuale contiene 5 test automatizzati. Non copre ancora tutte le route, i servizi e i casi di autorizzazione: per questo motivo è necessaria anche una verifica manuale dei flussi principali.

## 15. Limiti dell'MVP

L'architettura attuale è volutamente contenuta e adatta a un MVP didattico.

Non sono presenti, come funzionalità complete:
- integrazioni con sistemi aziendali esterni;
- notifiche e-mail;
- un motore visuale di workflow;
- generazione AI di un riepilogo di chiusura;
- una suite di test con copertura completa.

Eventuali estensioni dovranno mantenere la separazione tra route, servizi, repository e controlli di autorizzazione.

---

**Fine del documento**
