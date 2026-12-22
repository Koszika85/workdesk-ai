# WorkDesk AI – Architettura del progetto

**Stack:** Python 3.12, Flask, Flask-Login, SQLite, OpenAI Python SDK, Pydantic, Ollama (configurazione locale di riferimento).

## 1. Architettura a livelli

Il progetto separa le responsabilità in:
1. Interfaccia: template Jinja2, Bootstrap, CSS e JavaScript.
2. Route: Blueprint Flask e gestione delle richieste HTTP.
3. Servizi: regole applicative e coordinamento dei flussi.
4. Repository: query parametrizzate e accesso ai dati.
5. Database: connessioni SQLite e schema SQL.
6. Integrazione AI: AIService, client OpenAI-compatible e schema Pydantic.

## 2. Application Factory

app/__init__.py contiene create_app(), che:
- crea l'istanza Flask e carica Config;
- inizializza CSRFProtect;
- inizializza il database e lo schema;
- inizializza Flask-Login e il callback user_loader;
- registra i Blueprint;
- aggiunge gli header HTTP di sicurezza.

Config richiede SECRET_KEY con almeno 32 caratteri. DATABASE_PATH configura il percorso del database; AI_BASE_URL, AI_MODEL e AI_API_KEY configurano il provider.

## 3. Blueprint e route

| Blueprint | Prefisso | Responsabilità |
|---|---|---|
| auth | /auth | Registrazione, login e logout |
| main | / | Pagina iniziale, dashboard e report |
| tickets | /tickets | Creazione, elenco, dettaglio, gestione e stato |
| admin | /admin | Elenco utenti, modifica ruoli e audit log |

Route principali:
- /auth/register, /auth/login, /auth/logout
- /dashboard, /dashboard/report, /dashboard/ai-report
- /tickets/create, /tickets/, /tickets/<id>, /tickets/manage
- /tickets/<id>/status
- /admin/users, /admin/users/<id>/role, /admin/audit-logs

La route /admin-test è una route protetta di verifica.

## 4. Servizi

| Servizio | Responsabilità |
|---|---|
| AuthService | Registrazione, verifica credenziali, hash password |
| AdminService | Regole di modifica ruoli e registrazione audit |
| TicketService | Creazione, accesso, stato, eventi, statistiche e report personale |
| AssignmentService | Scelta dell'operatore attivo con carico minore |
| AIService | Classificazione AI e generazione report personale |

AIService usa OpenAI Python SDK con endpoint compatibile. AIAnalysisResult in app/schemas.py valida category, priority e reason. clean_ai_text in app/utils/text_cleaner.py normalizza e limita i testi inviati al modello.

La pulizia e le istruzioni del prompt sono misure di riduzione del rischio, non una garanzia contro prompt injection. La risposta di classificazione viene validata; se l'analisi fallisce, TicketService prosegue con i valori predefiniti.

## 5. Repository e database

app/repository.py contiene UserRepository, DepartmentRepository, TicketRepository, TicketEventRepository e AuditLogRepository.

app/database.py gestisce connessioni SQLite per contesto Flask e inizializza app/schema.sql. Lo schema contiene users, departments, tickets, ticket_events e audit_logs.

DepartmentRepository è disponibile, ma non è collegato a un'interfaccia amministrativa completa.

## 6. Autenticazione e autorizzazioni

Flask-Login gestisce sessioni e caricamento dell'utente. role_required protegge le route riservate. Le regole di ruolo sono inoltre applicate in AdminService.

Il member consulta esclusivamente le proprie segnalazioni. Gli utenti con ruolo operator, administrator e master_administrator accedono alla gestione operativa e possono vedere tutte le segnalazioni; il codice attuale non filtra per assegnatario.

## 7. Sicurezza HTTP

CSRFProtect è inizializzato globalmente e i moduli POST includono token CSRF. Sono configurati gli header X-Content-Type-Options, X-Frame-Options, Referrer-Policy e Permissions-Policy. Non è configurata una Content Security Policy.

## 8. Report

- /dashboard/report genera un report gestionale statico basato su statistiche aggregate; accesso riservato ai ruoli operativi e amministrativi.
- /dashboard/ai-report genera un report AI basato sulle segnalazioni dell'utente autenticato e scarica Markdown.

Il report AI personale usa i dati recuperati tramite TicketService per l'ID dell'utente autenticato e include al massimo le 20 segnalazioni più recenti.

## 9. Test e qualità

La suite pytest è nella directory tests e utilizza un database temporaneo. La verifica locale comunicata il 22 dicembre 2026: 52 test superati; Ruff superato; Black: 36 file invariati. GitHub Actions esegue pytest, Ruff e Black su push e pull request verso main.

## 10. Limitazioni architetturali note

- DEFAULT_TICKET_TARGET_HOURS è configurato a 8, ma TicketService non calcola né salva target_at.
- audit_logs registra attualmente le modifiche riuscite dei ruoli, non tutte le azioni amministrative.
- Il flusso dei reparti è incompleto.
- La disabilitazione del pulsante di invio è lato client; manca un controllo server-side di idempotenza.
- Non è configurata una Content Security Policy.
- Non sono implementate notifiche e-mail, integrazioni esterne o workflow visuali.
