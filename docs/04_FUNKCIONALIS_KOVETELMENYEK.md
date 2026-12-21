# WorkDesk AI – Requisiti funzionali

**Versione:** 2.0  
**Stato:** Requisiti aggiornati con indicazione delle funzionalità MVP  
**Progetto:** WorkDesk AI

## 1. Scopo

Questo documento descrive le funzionalità previste per WorkDesk AI e distingue quelle presenti nell'MVP dalle idee iniziali non ancora implementate.

## 2. Registrazione e autenticazione

### FR-01 – Registrazione pubblica
- Il visitatore può creare un account tramite nome utente, e-mail e password.
- Nome utente ed e-mail devono essere univoci.
- La password viene memorizzata come hash.
- Il nuovo account riceve automaticamente il ruolo `member`.
- Il modulo non consente di scegliere un ruolo.

**Stato:** Implementato.

### FR-02 – Accesso
- L'utente può autenticarsi con e-mail e password.
- Le credenziali vengono verificate lato server.
- Un accesso non valido viene rifiutato.
- La sessione è gestita tramite Flask-Login.

**Stato:** Implementato.

### FR-03 – Disconnessione
- L'utente autenticato può terminare la propria sessione.
- Le pagine protette richiedono una nuova autenticazione.

**Stato:** Implementato.

### FR-04 – Protezione delle password
- Le password non vengono memorizzate in testo semplice.
- Il progetto utilizza le funzioni di hash di Werkzeug.

**Stato:** Implementato.

## 3. Ruoli e autorizzazioni

### FR-05 – Ruoli applicativi
Il sistema prevede:
- `member`;
- `operator`;
- `administrator`;
- `master_administrator`.

Le autorizzazioni sono verificate lato server.

**Stato:** Implementato.

### FR-06 – Permessi del member
- Può creare segnalazioni.
- Può consultare le proprie segnalazioni.
- Non può consultare le segnalazioni private di altri utenti.

**Stato:** Implementato.

### FR-07 – Permessi dell'operator
- Può utilizzare l'interfaccia operativa.
- Può modificare lo stato delle segnalazioni secondo le regole applicative.

**Stato:** Implementato nell'ambito delle funzioni MVP. La verifica completa di tutti gli scenari di accesso resta un controllo manuale necessario.

### FR-08 – Permessi dell'administrator
- Può consultare l'elenco degli utenti.
- Può promuovere un `member` a `operator`.
- Non può assegnare i ruoli `administrator` o `master_administrator`.
- Non può modificare il proprio ruolo.

**Stato:** Implementato.

### FR-09 – Permessi del master administrator
- Può assegnare il ruolo `administrator`.
- Non può modificare autonomamente il proprio ruolo tramite la normale gestione utenti.

**Stato:** Implementato nell'interfaccia amministrativa. L'account master utilizzato per la dimostrazione è predisposto nell'ambiente locale.

### FR-10 – Controllo lato server
Le operazioni protette devono verificare autenticazione, ruolo e accesso alla risorsa lato server. Nascondere un pulsante nel browser non è sufficiente.

**Stato:** Implementato nelle route e nei servizi applicativi; i casi non coperti dai test devono essere verificati manualmente.

## 4. Gestione delle segnalazioni

### FR-11 – Creazione
Una nuova segnalazione contiene:
- titolo;
- descrizione;
- utente creatore determinato dalla sessione autenticata;
- stato iniziale;
- priorità e categoria, eventualmente suggerite dall'AI;
- data di creazione e obiettivo temporale.

**Stato:** Implementato.

### FR-12 – Elenco
- Il member visualizza le proprie segnalazioni.
- L'interfaccia operativa consente di cercare per titolo e filtrare per stato.

**Stato:** Implementato. Le autorizzazioni sono applicate lato server.

### FR-13 – Dettaglio
La pagina di dettaglio mostra le informazioni della segnalazione, i risultati dell'analisi AI e gli eventi disponibili. Prima della visualizzazione viene verificato l'accesso dell'utente.

**Stato:** Implementato.

### FR-14 – Stato
Gli stati tecnici utilizzati dall'applicazione sono:
- `open`;
- `in_progress`;
- `closed`.

L'interfaccia mostra le etichette in italiano. Le modifiche autorizzate vengono registrate in `ticket_events`.

**Stato:** Implementato.

### FR-15 – Priorità
Le priorità tecniche utilizzate dall'applicazione sono:
- `low`;
- `normal`;
- `high`;
- `urgent`.

L'AI può proporre una priorità; il servizio applicativo verifica e utilizza il risultato.

**Stato:** Implementato.

### FR-16 – Chiusura
La chiusura è gestita tramite la modifica dello stato a `closed`. La data `closed_at` viene valorizzata; quando la segnalazione viene riaperta, viene azzerata.

**Stato:** Implementato. Non è prevista la generazione AI di un riepilogo di chiusura.

## 5. Assegnazione automatica

### FR-17 – Selezione dell'operatore
- Il sistema considera gli operatori attivi.
- Preferisce l'operatore con il minor numero di segnalazioni attive.
- In caso di parità considera la data dell'ultima assegnazione.
- L'assegnazione viene salvata e registrata come evento.

**Stato:** Implementato tramite `AssignmentService`; la scelta non è delegata all'AI.

## 6. Integrazione AI

### FR-18 – Servizio AI separato
Le chiamate AI sono gestite da `AIService`, non direttamente dalle route.

**Stato:** Implementato.

### FR-19 – Categoria
L'AI propone una categoria tra `hardware`, `software`, `network`, `maintenance`, `administration` e `other`.

**Stato:** Implementato.

### FR-20 – Priorità e motivazione
L'AI propone una priorità tra `low`, `normal`, `high` e `urgent` e restituisce una breve motivazione in italiano. La risposta viene validata.

**Stato:** Implementato.

### FR-21 – Provider AI
Il provider, l'endpoint e il modello sono configurabili tramite `AI_BASE_URL`, `AI_MODEL` e `AI_API_KEY`. La configurazione di riferimento usa Ollama locale tramite API compatibile OpenAI.

**Stato:** Implementato.

### FR-22 – Riepilogo di chiusura e routing AI
La generazione AI di un riepilogo alla chiusura e la scelta AI del reparto o del responsabile erano idee presenti nel piano iniziale.

**Stato:** Non implementato nell'MVP. L'assegnazione dell'operatore è gestita dalle regole applicative.

### FR-23 – Gestione degli errori AI
Se l'analisi AI fallisce o la risposta non è valida, la segnalazione può essere creata utilizzando i valori predefiniti previsti dall'applicazione.

**Stato:** Implementato.

## 7. Obiettivo temporale

### FR-24 – Obiettivo predefinito
Il progetto utilizza un obiettivo predefinito di 8 ore e memorizza la data obiettivo nel campo `target_at`.

**Stato:** Implementato.

## 8. Registrazione degli eventi

### FR-25 – Eventi delle segnalazioni
La tabella `ticket_events` registra gli eventi generati dall'applicazione, tra cui creazione, assegnazione e modifica dello stato.

**Stato:** Implementato per gli eventi attualmente previsti.

### FR-26 – Operazioni amministrative
La tabella `audit_logs` è destinata alle registrazioni amministrative. I campi effettivi sono `user_id`, `action`, `target_type`, `target_id`, `details` e `created_at`.

**Stato:** La tabella e il repository sono presenti. Non si deve presumere che ogni possibile operazione amministrativa sia già registrata.

### FR-27 – Consultazione dei log
Le bozze iniziali prevedevano una pagina dedicata alla consultazione dei log amministrativi.

**Stato:** Non inclusa nell'interfaccia MVP attuale.

## 9. Database e architettura

### FR-28 – SQLite
Il progetto utilizza SQLite con cinque tabelle: `users`, `departments`, `tickets`, `ticket_events` e `audit_logs`.

**Stato:** Implementato.

### FR-29 – Query parametrizzate
Le query del repository utilizzano parametri SQL per i valori forniti dall'utente.

**Stato:** Implementato nel codice del repository.

### FR-30 – Isolamento dei dati
Il member può consultare solo le proprie segnalazioni. I controlli di accesso sono eseguiti lato server.

**Stato:** Implementato per i flussi verificati; gli scenari non coperti dai test richiedono verifica manuale.

### FR-31 – Application Factory
L'applicazione viene creata tramite `create_app()`.

**Stato:** Implementato.

### FR-32 – Blueprint
Le funzioni sono separate nei Blueprint `auth`, `main`, `tickets` e `admin`.

**Stato:** Implementato.

### FR-33 – Configurazione
La configurazione utilizza variabili d'ambiente, tra cui `SECRET_KEY`, `DATABASE_PATH`, `AI_BASE_URL`, `AI_MODEL` e `AI_API_KEY`.

**Stato:** Implementato.

## 10. Funzionalità fuori dall'MVP

Non fanno parte della versione attuale:
- notifiche e-mail;
- integrazioni aziendali esterne;
- commenti tra utenti;
- routing AI verso reparti o responsabili;
- riepilogo AI alla chiusura;
- interfaccia completa per la consultazione dei log amministrativi.

---

**Fine del documento**
