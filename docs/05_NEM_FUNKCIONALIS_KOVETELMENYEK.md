# WorkDesk AI – Requisiti non funzionali

## 1. Sicurezza degli account

- Le password non vengono memorizzate in testo semplice; viene utilizzato Werkzeug per generare e verificare gli hash. **Implementato.**
- Flask-Login gestisce autenticazione e sessioni. **Implementato.**
- SECRET_KEY è obbligatoria e deve contenere almeno 32 caratteri. **Implementato.**
- La registrazione pubblica assegna il ruolo member; i permessi vengono verificati lato server. **Implementato.**

## 2. Protezione delle richieste

- CSRFProtect è inizializzato nella Application Factory.
- I moduli POST di login, registrazione, creazione segnalazione, modifica ruolo, aggiornamento stato e logout includono un token CSRF.
- La suite contiene test dedicati al rifiuto delle richieste senza token e all'accettazione di richieste con token valido.
**Stato: implementato e testato.**

## 3. Header HTTP

Sono configurati:
- X-Content-Type-Options: nosniff
- X-Frame-Options: DENY
- Referrer-Policy: strict-origin-when-cross-origin
- Permissions-Policy: camera=(), microphone=(), geolocation=()

Non è configurata una Content Security Policy. Non dichiarare una CSP attiva.

## 4. Isolamento dei dati

Il member visualizza le proprie segnalazioni nell'elenco personale e non può aprire il dettaglio di segnalazioni altrui. Il controllo viene eseguito lato server. Le query del repository utilizzano parametri SQL.

Gli utenti con ruolo operator, administrator e master_administrator possono utilizzare la gestione operativa che mostra tutte le segnalazioni. Il codice non limita gli operatori alle sole segnalazioni assegnate.

## 5. Sicurezza dell'integrazione AI

- Le chiamate AI sono separate dalle route tramite AIService.
- La risposta di classificazione è validata con Pydantic.
- Titolo e descrizione inviati al modello sono normalizzati e limitati in lunghezza.
- I prompt chiedono di trattare i testi delle segnalazioni come dati non attendibili.
- In caso di errore di classificazione il flusso di creazione usa valori predefiniti.

Queste misure non garantiscono una protezione completa contro prompt injection. Il testo pulito per l'AI non sostituisce la validazione applicativa e non modifica il testo originale del ticket.

## 6. Tracciabilità

ticket_events registra gli eventi created, assigned e status_changed.

audit_logs registra attualmente le modifiche riuscite dei ruoli utente. La tabella e la pagina di consultazione sono presenti, ma non viene registrata ogni possibile azione amministrativa. **Audit parziale.**

## 7. Affidabilità e invio dei moduli

Il pulsante di invio del ticket viene disabilitato via JavaScript dopo il primo invio e mostra un indicatore di elaborazione. È una misura lato client. Non è implementato un token di idempotenza o un controllo server-side contro richieste duplicate.

## 8. Configurazione e dati locali

Le impostazioni sono caricate da variabili d'ambiente. .env, .venv e il database locale devono restare esclusi dal repository. Il database SQLite usa chiavi esterne abilitate nella connessione.

## 9. Prestazioni

Le chiamate AI possono essere più lente delle operazioni SQLite. Non è documentata una misurazione formale delle prestazioni né un sistema completo di monitoraggio del provider.

## 10. Manutenibilità e qualità

Il progetto separa Blueprint, servizi, repository e accesso al database. Usa pytest, Ruff e Black. Il workflow GitHub Actions esegue questi controlli su push e pull request verso main.

Ultima verifica locale comunicata il 22 dicembre 2026:
- 52 test superati;
- Ruff senza errori;
- Black: 36 file invariati;
- git diff --check senza errori.

La percentuale di coverage non è stata ricalcolata dopo l'aggiunta degli ultimi test.

## 11. Limitazioni note

- target_at non viene calcolato né salvato dal flusso corrente, nonostante la configurazione delle 8 ore.
- Gestione dei reparti incompleta.
- Audit amministrativo parziale.
- Nessuna Content Security Policy.
- Nessuna idempotenza server-side per la creazione dei ticket.
- Nessuna misurazione formale delle prestazioni.
- Il server di sviluppo Flask è destinato allo sviluppo; la verifica locale con Waitress non costituisce un deployment di produzione.
