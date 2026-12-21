# WorkDesk AI – Piano di sicurezza

**Versione:** 2.0  
**Stato:** Misure di sicurezza e punti da verificare nell'MVP  
**Progetto:** WorkDesk AI

## 1. Scopo

Questo documento descrive i principi di sicurezza applicati a WorkDesk AI e distingue le misure presenti nel codice dai controlli che richiedono ulteriori verifiche.

Obiettivi principali:
- proteggere gli account;
- impedire accessi non autorizzati;
- isolare i dati degli utenti;
- verificare i ruoli lato server;
- proteggere le password;
- gestire in modo prudente l'integrazione AI;
- mantenere le credenziali fuori dal repository.

## 2. Autenticazione

### 2.1 Registrazione
La registrazione pubblica richiede nome utente, e-mail e password. Il sistema assegna automaticamente il ruolo `member`; il modulo non permette di scegliere un ruolo privilegiato.

### 2.2 Password
Le password non vengono memorizzate in testo semplice. Il progetto utilizza le funzioni Werkzeug `generate_password_hash()` e `check_password_hash()`.

### 2.3 Sessioni
Flask-Login gestisce l'autenticazione e il caricamento dell'utente. La chiave di sessione è configurata tramite `SECRET_KEY`. Il valore predefinito di sviluppo non deve essere utilizzato in un ambiente esposto.

**Stato:** autenticazione, hash delle password e gestione delle sessioni sono implementati.

## 3. Ruoli e autorizzazioni

I ruoli applicativi sono:

| Ruolo | Ambito |
|---|---|
| `member` | Creazione e consultazione delle proprie segnalazioni |
| `operator` | Funzioni operative autorizzate |
| `administrator` | Gestione utenti e ruoli entro i limiti previsti |
| `master_administrator` | Assegnazione del ruolo administrator |

Regole:
- il member non può consultare le segnalazioni private di altri utenti;
- l'administrator può promuovere un member a operator;
- l'administrator non può assegnare ruoli amministrativi superiori;
- solo il master administrator può assegnare il ruolo administrator;
- un utente non può modificare il proprio ruolo tramite la normale gestione utenti.

I controlli devono essere eseguiti sul server, non soltanto nascondendo elementi dell'interfaccia.

**Stato:** le regole principali sono implementate. La suite automatizzata non copre tutti i possibili scenari.

## 4. Protezione delle route

Le pagine che richiedono autenticazione utilizzano Flask-Login. Le funzioni riservate verificano inoltre il ruolo dell'utente e, dove necessario, il rapporto tra utente e segnalazione.

Un identificativo inviato dal browser non costituisce da solo una prova di autorizzazione.

**Stato:** implementato nei flussi applicativi verificati; si raccomanda un controllo manuale completo prima della dimostrazione.

## 5. Isolamento dei dati

Il member può consultare le segnalazioni create dal proprio account. Il controllo viene effettuato nella logica server-side e nelle query applicative.

Il repository utilizza query parametrizzate per i valori variabili.

**Stato:** implementato nei flussi verificati. La copertura dei test deve essere ampliata per dimostrare tutti i casi limite.

## 6. Protezione da SQL injection

Le query SQL devono utilizzare parametri e non devono incorporare direttamente valori forniti dall'utente tramite concatenazione di stringhe.

Le operazioni di accesso ai dati sono organizzate nel modulo Repository.

**Stato:** le query presenti nel repository utilizzano parametri SQL.

## 7. Protezione CSRF

Le richieste che modificano dati dovrebbero essere protette da token CSRF verificati lato server.

**Stato:** non confermato nella configurazione MVP attualmente documentata. Prima di dichiarare la protezione CSRF implementata è necessario verificarne la presenza nel codice e provarne il comportamento.

## 8. Segreti e configurazione

Le principali variabili di configurazione sono:
- `SECRET_KEY`;
- `DATABASE_PATH`;
- `AI_BASE_URL`;
- `AI_MODEL`;
- `AI_API_KEY`.

Il file locale `.env`, il database di sviluppo e l'ambiente virtuale sono esclusi dal controllo versione secondo la verifica Git effettuata durante il progetto.

Non inserire password, token o chiavi API nei file versionati.

## 9. Sicurezza dell'integrazione AI

L'integrazione AI utilizza `AIService` e un endpoint compatibile con le API OpenAI. La configurazione attuale utilizza Ollama in locale.

Principi:
- la chiave API è letta dalla configurazione;
- il risultato AI viene verificato prima dell'utilizzo;
- l'AI suggerisce categoria, priorità e motivazione;
- l'AI non assegna ruoli;
- l'AI non sostituisce le verifiche di autorizzazione;
- un errore AI non deve impedire la creazione della segnalazione con i valori predefiniti previsti.

## 10. Gestione degli errori

I messaggi mostrati agli utenti non devono esporre:
- password o hash;
- chiavi segrete;
- dettagli interni non necessari;
- stack trace completi;
- informazioni sensibili sulla configurazione.

Gli errori tecnici devono essere gestiti senza divulgare dati riservati.

## 11. Registrazione degli eventi e audit

### 11.1 Eventi delle segnalazioni
La tabella `ticket_events` registra gli eventi collegati alle segnalazioni, come creazione, assegnazione e modifica dello stato.

### 11.2 Operazioni amministrative
La tabella `audit_logs` è separata e contiene i campi effettivi:
- `id`;
- `user_id`;
- `action`;
- `target_type`;
- `target_id`;
- `details`;
- `created_at`.

Non utilizzare i nomi `actor_id` e `target_user_id`: non corrispondono allo schema SQLite attuale.

La presenza della tabella e del repository non dimostra che ogni possibile operazione amministrativa venga già registrata.

## 12. Header HTTP di sicurezza

Header come `X-Content-Type-Options: nosniff`, `X-Frame-Options` e una Content Security Policy possono migliorare la protezione del browser.

**Stato:** da verificare nelle risposte HTTP effettive. Non dichiarare questi header attivi senza un controllo.

## 13. Sicurezza del database

Il database SQLite è conservato nella directory locale `data/` e non viene caricato nel repository.

Le tabelle utilizzano chiavi primarie, vincoli univoci e chiavi esterne come definite in `app/schema.sql`. Le query applicative devono restare parametrizzate.

## 14. Verifiche di sicurezza raccomandate

Prima della presentazione è opportuno verificare manualmente:
- accesso alle pagine protette senza autenticazione;
- accesso amministrativo con ruolo member;
- modifica dei ruoli con administrator e master administrator;
- tentativo di modificare il proprio ruolo;
- accesso di un member alla segnalazione di un altro utente;
- comportamento dei form rispetto a richieste CSRF;
- header HTTP restituiti dall'applicazione;
- assenza di segreti nel repository Git.

## 15. Stato e limitazioni

Le password hash, Flask-Login, i controlli di ruolo, le query parametrizzate e la separazione tra AI e logica applicativa sono presenti nel progetto.

La suite automatizzata attuale contiene 5 test e non dimostra la copertura completa di tutte le misure di sicurezza. CSRF, header HTTP e alcuni scenari di isolamento richiedono verifiche specifiche.

---

**Fine del documento**
