# WorkDesk AI – Progettazione del database

**Versione:** 2.0  
**Stato:** Descrizione dello schema SQLite attualmente presente nel progetto  
**Progetto:** WorkDesk AI

## 1. Scopo del documento

Questo documento descrive la struttura effettiva del database SQLite utilizzato da WorkDesk AI, incluse le tabelle, i campi e le relazioni definite in `app/schema.sql`.

Il database memorizza:
- account e ruoli degli utenti;
- reparti aziendali;
- segnalazioni;
- eventi associati alle segnalazioni;
- registrazioni delle operazioni amministrative.

## 2. Tecnologia e posizione

Il progetto utilizza SQLite. Il percorso predefinito è:

```text
data/workdesk.db
```

Il percorso può essere modificato tramite la variabile d'ambiente `DATABASE_PATH`.

Lo schema viene inizializzato dall'applicazione durante la creazione dell'istanza Flask. Il file di definizione è `app/schema.sql`.

Le query applicative devono utilizzare parametri SQL, evitando di concatenare direttamente i valori forniti dagli utenti.

## 3. Tabelle

Lo schema attuale definisce cinque tabelle:

1. `departments`
2. `users`
3. `tickets`
4. `ticket_events`
5. `audit_logs`

## 4. Tabella `departments`

Contiene i reparti aziendali.

| Campo | Tipo | Descrizione |
|---|---|---|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT | Identificativo univoco |
| `name` | TEXT NOT NULL UNIQUE | Nome del reparto |
| `description` | TEXT | Descrizione facoltativa |

## 5. Tabella `users`

Contiene gli account degli utenti.

| Campo | Tipo | Descrizione |
|---|---|---|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT | Identificativo univoco |
| `username` | TEXT NOT NULL UNIQUE | Nome utente |
| `email` | TEXT NOT NULL UNIQUE | Indirizzo e-mail |
| `password_hash` | TEXT NOT NULL | Hash della password |
| `role` | TEXT NOT NULL | Ruolo dell'utente |
| `department_id` | INTEGER | Reparto associato, se presente |
| `is_active` | INTEGER NOT NULL DEFAULT 1 | Indicatore di account attivo |
| `created_at` | TIMESTAMP DEFAULT CURRENT_TIMESTAMP | Data di creazione |

I ruoli ammessi dallo schema sono:

- `member`
- `operator`
- `administrator`
- `master_administrator`

Il ruolo predefinito è `member`. La registrazione pubblica assegna questo ruolo automaticamente.

La colonna `department_id` fa riferimento a `departments.id`.

## 6. Tabella `tickets`

Contiene le segnalazioni create dagli utenti.

| Campo | Tipo | Descrizione |
|---|---|---|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT | Identificativo univoco |
| `title` | TEXT NOT NULL | Titolo della segnalazione |
| `description` | TEXT NOT NULL | Descrizione dettagliata |
| `status` | TEXT NOT NULL DEFAULT 'open' | Stato della segnalazione |
| `priority` | TEXT NOT NULL DEFAULT 'normal' | Priorità |
| `category` | TEXT | Categoria suggerita |
| `ai_reason` | TEXT | Motivazione sintetica generata dall'AI |
| `created_by` | INTEGER NOT NULL | Utente che ha creato la segnalazione |
| `assigned_to` | INTEGER | Operatore assegnato, se presente |
| `department_id` | INTEGER | Reparto associato, se presente |
| `created_at` | TIMESTAMP DEFAULT CURRENT_TIMESTAMP | Data di creazione |
| `target_at` | TIMESTAMP | Data/ora obiettivo |
| `closed_at` | TIMESTAMP | Data/ora di chiusura |

Relazioni definite:

- `created_by` → `users.id`
- `assigned_to` → `users.id`
- `department_id` → `departments.id`

Gli stati utilizzati dall'applicazione sono `open`, `in_progress` e `closed`.

Le priorità utilizzate dall'applicazione sono `low`, `normal`, `high` e `urgent`.

Le categorie gestite dall'analisi AI sono `hardware`, `software`, `network`, `maintenance`, `administration` e `other`.

I valori tecnici rimangono in inglese nel database; l'interfaccia li visualizza con etichette italiane.

Il valore predefinito per l'obiettivo di gestione è di 8 ore. La motivazione AI è memorizzata in `ai_reason`. Lo schema attuale non contiene una colonna `closing_summary` o `updated_at`.

## 7. Tabella `ticket_events`

Memorizza gli eventi relativi alle segnalazioni.

| Campo | Tipo | Descrizione |
|---|---|---|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT | Identificativo univoco |
| `ticket_id` | INTEGER NOT NULL | Segnalazione associata |
| `user_id` | INTEGER | Utente che ha generato l'evento, se presente |
| `event_type` | TEXT NOT NULL | Codice dell'evento |
| `description` | TEXT NOT NULL | Descrizione dell'evento |
| `created_at` | TIMESTAMP DEFAULT CURRENT_TIMESTAMP | Data/ora dell'evento |

Relazioni:

- `ticket_id` → `tickets.id`
- `user_id` → `users.id`

Tra gli eventi utilizzati dall'applicazione figurano la creazione della segnalazione, l'assegnazione e la modifica dello stato.

## 8. Tabella `audit_logs`

Memorizza le operazioni amministrative.

| Campo | Tipo | Descrizione |
|---|---|---|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT | Identificativo univoco |
| `user_id` | INTEGER | Utente che ha eseguito l'operazione, se presente |
| `action` | TEXT NOT NULL | Codice dell'operazione |
| `target_type` | TEXT | Tipo dell'elemento interessato |
| `target_id` | INTEGER | Identificativo dell'elemento interessato |
| `details` | TEXT | Dettagli facoltativi |
| `created_at` | TIMESTAMP DEFAULT CURRENT_TIMESTAMP | Data/ora dell'operazione |

La colonna `user_id` fa riferimento a `users.id`.

Questa tabella è distinta da `ticket_events`: la prima riguarda le operazioni amministrative, la seconda gli eventi del ciclo di vita delle segnalazioni.

## 9. Relazioni tra le tabelle

Le relazioni definite nello schema sono:

- un reparto può essere associato a più utenti;
- un reparto può essere associato a più segnalazioni;
- un utente può creare più segnalazioni;
- un utente può essere assegnatario di più segnalazioni;
- una segnalazione può avere più eventi;
- un utente può essere associato a più registrazioni amministrative.

Schema concettuale:

```text
departments ──< users
      │           │
      │           ├──< tickets (created_by)
      │           ├──< tickets (assigned_to)
      │           └──< audit_logs
      │
      └──< tickets ──< ticket_events
```

## 10. Integrità e sicurezza dei dati

Lo schema utilizza:
- chiavi primarie per identificare i record;
- vincoli UNIQUE per nome utente, e-mail e nome del reparto;
- chiavi esterne per collegare le tabelle;
- un vincolo CHECK per limitare i ruoli ammessi;
- valori predefiniti per ruolo, stato, priorità e date di creazione.

Le password vengono memorizzate come hash, mai in testo semplice.

Le autorizzazioni e l'isolamento dei dati vengono applicati dalla logica server-side. Le query devono essere parametrizzate.

## 11. Test del database

I test automatici utilizzano un database temporaneo separato da quello di sviluppo.

La suite attuale contiene 5 test automatizzati. Non copre ancora tutte le relazioni e tutte le operazioni descritte in questo documento; le verifiche manuali restano necessarie per i flussi non coperti.

## 12. Nota sulle differenze rispetto ai piani iniziali

Questo documento riflette `app/schema.sql` attualmente presente nel repository. Alcuni nomi e campi dei vecchi documenti di progettazione erano ipotesi e non corrispondono allo schema implementato.

In particolare, lo schema attuale usa `username`, `created_by`, `assigned_to`, `ai_reason` e i campi effettivi di `audit_logs`; non utilizza i nomi ipotizzati `name`, `user_id`, `operator_id`, `closing_summary`, `actor_id` o `target_user_id` nella tabella delle segnalazioni e nel registro amministrativo.

---

**Fine del documento**
