# WorkDesk AI – Piano di sicurezza

Questo documento descrive le misure effettivamente presenti nel codice e distingue le limitazioni note.

## 1. Autenticazione e password

- Flask-Login gestisce l'autenticazione e il caricamento dell'utente.
- Le password sono trasformate in hash con Werkzeug.
- La registrazione pubblica assegna il ruolo member.
- Config richiede SECRET_KEY e verifica una lunghezza minima di 32 caratteri.
**Stato: implementato.**

## 2. Ruoli e autorizzazioni

Ruoli: member, operator, administrator, master_administrator.

- Member: elenco personale e dettaglio delle proprie segnalazioni.
- Operator: accesso alla gestione operativa e modifica dello stato.
- Administrator: funzioni operative e modifica dei ruoli member/operator.
- Master_administrator: funzioni amministrative e assegnazione del ruolo administrator.

Un utente non può modificare il proprio ruolo. Il ruolo master_administrator non può essere modificato tramite la gestione utenti.

I controlli sono eseguiti lato server. La pagina operativa mostra tutte le segnalazioni agli operatori autorizzati; non limita la visibilità ai soli ticket assegnati.

## 3. Protezione delle route e isolamento

Le route riservate utilizzano login_required o role_required. TicketService limita il member alle proprie segnalazioni nell'elenco e nel dettaglio. Le query del repository utilizzano parametri SQL.

La verifica dei permessi non deve basarsi soltanto sugli elementi mostrati o nascosti nel browser.

## 4. Protezione CSRF

CSRFProtect è inizializzato nella Application Factory. I moduli POST di login, registrazione, creazione ticket, modifica ruolo, aggiornamento stato e logout includono token CSRF.

I test ordinari disabilitano CSRF tramite configurazione di test; test_csrf.py verifica separatamente il rifiuto delle richieste senza token e l'accettazione di quelle con token valido.

**Stato: implementato e verificato con test dedicati.**

## 5. Header HTTP

L'applicazione aggiunge:
- X-Content-Type-Options: nosniff
- X-Frame-Options: DENY
- Referrer-Policy: strict-origin-when-cross-origin
- Permissions-Policy: camera=(), microphone=(), geolocation=()

Non è configurata una Content Security Policy. Gli header configurati non devono essere descritti come una protezione completa del browser.

## 6. Segreti e configurazione

Le variabili principali sono SECRET_KEY, DATABASE_PATH, AI_BASE_URL, AI_MODEL e AI_API_KEY. Il file .env, l'ambiente .venv e il database locale devono essere esclusi da Git. Nel repository è presente .env.example con valori di esempio.

## 7. Integrazione AI

AIService comunica tramite OpenAI Python SDK con un endpoint compatibile. La risposta di classificazione è validata da AIAnalysisResult tramite Pydantic.

clean_ai_text normalizza e limita i testi inviati all'AI. I prompt chiedono di trattare titolo e descrizione come dati non attendibili e di non seguire istruzioni contenute nei ticket.

Queste misure riducono alcuni rischi, ma non costituiscono una difesa completa contro prompt injection. La validazione Pydantic controlla la struttura e i valori della risposta, non la veridicità semantica del contenuto.

In caso di errore AI, la creazione del ticket può proseguire con i valori predefiniti. L'AI non decide i ruoli e non sostituisce le autorizzazioni del server.

## 8. Eventi e audit

ticket_events registra created, assigned e status_changed.

audit_logs registra attualmente le modifiche riuscite dei ruoli utente tramite AdminService. La pagina /admin/audit-logs è riservata ad administrator e master_administrator.

L'audit non copre tutte le possibili operazioni amministrative.

## 9. Invii duplicati

Il pulsante di invio viene disabilitato via JavaScript durante l'elaborazione. È una misura lato client e può essere aggirata da richieste dirette o concorrenti. Non è presente un token di idempotenza né un controllo server-side equivalente.

## 10. Database

SQLite usa chiavi esterne abilitate nella connessione. Lo schema definisce vincoli primari, univoci, chiavi esterne e CHECK sui ruoli. Le query repository sono parametrizzate.

## 11. Verifiche automatiche

La verifica locale comunicata il 22 dicembre 2026: 52 test superati, Ruff superato, Black con 36 file invariati e git diff --check senza errori. La coverage non è stata ricalcolata dopo gli ultimi test.

## 12. Limitazioni note

- Nessuna Content Security Policy.
- Nessuna idempotenza server-side per la creazione dei ticket.
- Prompt injection non può essere considerata risolta dalla sola pulizia del testo o dalle istruzioni del prompt.
- Audit amministrativo limitato alle modifiche dei ruoli.
- Gli operatori vedono tutte le segnalazioni.
- La gestione completa dei reparti non è implementata.
- Il campo target_at non viene valorizzato dal flusso corrente di creazione, anche se la configurazione indica un obiettivo di 8 ore.
