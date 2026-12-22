# WorkDesk AI – Progettazione del database

**Fonte tecnica:** app/schema.sql  
**Database:** SQLite  
**Percorso predefinito:** data/workdesk.db  
**Configurazione alternativa:** DATABASE_PATH

## 1. Inizializzazione

La funzione create_app() inizializza il database tramite app/database.py. Lo schema viene letto da app/schema.sql. Le connessioni sono associate al contesto Flask e chiuse al termine del contesto applicativo.

## 2. Tabelle effettive

Lo schema definisce cinque tabelle: departments, users, tickets, ticket_events e audit_logs.

### departments

| Campo | Tipo | Descrizione |
|---|---|---|
| id | INTEGER PRIMARY KEY AUTOINCREMENT | Identificativo |
| name | TEXT NOT NULL UNIQUE | Nome univoco |
| description | TEXT | Descrizione facoltativa |

La tabella è presente e DepartmentRepository consente lettura, ricerca per ID e creazione. Non esiste un flusso amministrativo completo nell'interfaccia.

### users

| Campo | Tipo | Descrizione |
|---|---|---|
| id | INTEGER PRIMARY KEY AUTOINCREMENT | Identificativo |
| username | TEXT NOT NULL UNIQUE | Nome utente |
| email | TEXT NOT NULL UNIQUE | E-mail |
| password_hash | TEXT NOT NULL | Hash password |
| role | TEXT NOT NULL | Ruolo con vincolo CHECK |
| department_id | INTEGER | Reparto facoltativo |
| is_active | INTEGER NOT NULL DEFAULT 1 | Stato account |
| created_at | TIMESTAMP | Data di creazione |

Ruoli ammessi: member, operator, administrator, master_administrator. Il ruolo predefinito è member.

### tickets

| Campo | Tipo | Descrizione |
|---|---|---|
| id | INTEGER PRIMARY KEY AUTOINCREMENT | Identificativo |
| title | TEXT NOT NULL | Titolo |
| description | TEXT NOT NULL | Descrizione |
| status | TEXT NOT NULL DEFAULT 'open' | Stato |
| priority | TEXT NOT NULL DEFAULT 'normal' | Priorità |
| category | TEXT | Categoria suggerita |
| ai_reason | TEXT | Motivazione AI |
| created_by | INTEGER NOT NULL | Creatore, riferimento a users.id |
| assigned_to | INTEGER | Operatore assegnato, riferimento a users.id |
| department_id | INTEGER | Reparto facoltativo |
| created_at | TIMESTAMP | Data di creazione |
| target_at | TIMESTAMP | Data obiettivo facoltativa |
| closed_at | TIMESTAMP | Data di chiusura |

Stati applicativi: open, in_progress, closed. Priorità previste dal servizio AI: low, normal, high, urgent. Categorie: hardware, software, network, maintenance, administration, other.

**Nota sul target temporale:** la configurazione contiene DEFAULT_TICKET_TARGET_HOURS = 8, ma TicketService.create_ticket() non calcola né passa target_at al repository. Il campo è quindi normalmente NULL per le nuove segnalazioni create dal flusso attuale. Non si deve descrivere l'obiettivo di 8 ore come già applicato.

### ticket_events

| Campo | Tipo | Descrizione |
|---|---|---|
| id | INTEGER PRIMARY KEY AUTOINCREMENT | Identificativo |
| ticket_id | INTEGER NOT NULL | Segnalazione |
| user_id | INTEGER | Utente associato all'evento |
| event_type | TEXT NOT NULL | Tipo evento |
| description | TEXT NOT NULL | Descrizione |
| created_at | TIMESTAMP | Data evento |

Eventi generati attualmente: created, assigned e status_changed.

### audit_logs

| Campo | Tipo | Descrizione |
|---|---|---|
| id | INTEGER PRIMARY KEY AUTOINCREMENT | Identificativo |
| user_id | INTEGER | Attore |
| action | TEXT NOT NULL | Azione |
| target_type | TEXT | Tipo oggetto |
| target_id | INTEGER | ID oggetto |
| details | TEXT | Dettagli |
| created_at | TIMESTAMP | Data evento |

Attualmente AdminService registra le modifiche riuscite dei ruoli utente con action user_role_updated. La tabella non rappresenta un audit completo di tutte le azioni amministrative.

## 3. Relazioni

- departments.id è referenziato da users.department_id e tickets.department_id.
- users.id è referenziato da tickets.created_by e tickets.assigned_to.
- tickets.id è referenziato da ticket_events.ticket_id.
- users.id è referenziato da ticket_events.user_id e audit_logs.user_id.

## 4. Integrità e accesso ai dati

Lo schema usa chiavi primarie, vincoli UNIQUE, chiavi esterne e un vincolo CHECK sui ruoli. database.py abilita PRAGMA foreign_keys = ON per la connessione.

Le query del repository usano parametri SQL. L'isolamento tra utenti è applicato dalla logica server-side: l'elenco personale filtra per created_by e il dettaglio rifiuta l'accesso del member alle segnalazioni altrui.

## 5. Repository

app/repository.py contiene:
- UserRepository
- DepartmentRepository
- TicketRepository
- TicketEventRepository
- AuditLogRepository

Il repository gestisce le query e le operazioni SQLite; le regole applicative sono nei servizi.

## 6. Test

I test utilizzano un database SQLite temporaneo separato dal database locale. La verifica locale comunicata il 22 dicembre 2026 ha riportato 52 test superati. Non è stata eseguita una nuova misurazione della coverage dopo gli ultimi test.
