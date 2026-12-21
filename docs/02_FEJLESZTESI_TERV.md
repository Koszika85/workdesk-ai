# WorkDesk AI – Piano di sviluppo

**Tipo di documento:** piano di pianificazione iniziale  
**Nota sullo stato:** questo documento descrive il piano originario di sviluppo dell'MVP. Non costituisce una specifica di funzionalità future né una dichiarazione che tutte le attività pianificate siano state realizzate. Per lo stato effettivo del progetto fare riferimento a `01_PROJEKTLEIRAS.md` e al registro delle attività.

## 1. Obiettivo dello sviluppo

L'obiettivo iniziale era realizzare una versione MVP funzionante di WorkDesk AI in quattro giornate di lavoro.

Durante lo sviluppo, la priorità è stata applicare le tecnologie e le soluzioni architetturali studiate nel corso.

Il progetto doveva essere modulare, sicuro e verificabile. La priorità non era il numero di funzionalità, ma la corretta implementazione dei requisiti essenziali.

## 2. Principi di sviluppo

I principi di riferimento erano:

- Dare priorità ai requisiti del corso.
- Utilizzare il pattern Application Factory.
- Separare i moduli funzionali tramite Flask Blueprint.
- Gestire l'accesso ai dati attraverso il livello Repository.
- Separare l'integrazione AI nella classe `AIService`.
- Memorizzare le password esclusivamente sotto forma di hash.
- Verificare sempre le autorizzazioni lato server.
- Isolare i dati degli utenti tramite filtri basati su `user_id`.
- Utilizzare query SQL parametrizzate.
- Conservare i dati segreti nelle variabili d'ambiente.
- Utilizzare Git regolarmente per il controllo delle versioni.
- Verificare le funzionalità importanti con test.
- Mantenere il codice coerente con le convenzioni PEP 8.

## 3. Prima giornata – Fondamenta del progetto e autenticazione

### 3.1. Preparazione dell'ambiente

Attività previste:

- Creazione dell'ambiente virtuale Python.
- Installazione dei pacchetti necessari.
- Preparazione di `requirements.txt`.
- Configurazione di `.gitignore`.
- Creazione della struttura delle directory.

### 3.2. Architettura dell'applicazione

Attività previste:

- Implementazione della funzione `create_app()` secondo il pattern Application Factory.
- Creazione dei Flask Blueprint.
- Configurazione centralizzata.
- Inizializzazione del database SQLite.
- Gestione delle connessioni al database.
- Preparazione del livello Repository.

### 3.3. Gestione degli utenti

Attività previste:

- Creazione del modello utente.
- Registrazione pubblica.
- Assegnazione automatica del ruolo `member` ai nuovi utenti.
- Validazione lato server dei dati di registrazione.
- Hash sicuro delle password.
- Accesso e disconnessione.
- Gestione delle sessioni.
- Protezione delle route tramite `@login_required`.

### 3.4. Criteri di verifica della prima giornata

- L'applicazione si avvia.
- Un utente può registrarsi.
- Un utente può accedere e disconnettersi.
- La password viene salvata come hash.
- Il nuovo utente riceve automaticamente il ruolo `member`.
- Le pagine protette non sono accessibili senza autenticazione.

## 4. Seconda giornata – Segnalazioni e autorizzazioni

### 4.1. Database e relazioni

Attività previste:

- Definizione delle tabelle `users`, `departments`, `tickets`, `ticket_events` e `audit_logs`.
- Definizione delle chiavi esterne e delle relazioni.
- Utilizzo di query SQL parametrizzate.

### 4.2. Gestione delle segnalazioni

Attività previste:

- Creazione di una nuova segnalazione.
- Elenco delle segnalazioni.
- Visualizzazione dei dettagli.
- Modifica dello stato.
- Gestione della priorità e della scadenza prevista.
- Ricerca e filtri.

### 4.3. Gestione dei ruoli

Ruoli previsti:

- `member`
- `operator`
- `administrator`
- `master_administrator`

Regole pianificate:

- Un administrator può promuovere un member al ruolo operator.
- Solo un master administrator può assegnare il ruolo administrator.
- Le autorizzazioni devono essere verificate lato server.

### 4.4. Isolamento dei dati e registrazione degli eventi

Attività previste:

- Filtraggio lato server basato su `user_id`.
- Accesso degli utenti alle proprie segnalazioni.
- Controllo degli accessi alle segnalazioni assegnate agli operatori.
- Verifica degli accessi amministrativi.
- Registrazione delle operazioni relative alle segnalazioni in `ticket_events`.
- Registrazione separata delle operazioni amministrative in `audit_logs`.

### 4.5. Criteri di verifica della seconda giornata

- Gli utenti possono creare segnalazioni.
- Le segnalazioni possono essere consultate e aggiornate secondo i permessi.
- I ruoli applicano le autorizzazioni previste.
- Gli utenti non possono consultare dati altrui senza autorizzazione.
- Le operazioni importanti vengono registrate.

## 5. Terza giornata – Integrazione AI e flusso di lavoro

### 5.1. Preparazione di AIService

Attività previste:

- Creazione della classe dedicata `AIService`.
- Integrazione inizialmente pianificata con OpenRouter.
- Caricamento della chiave API da una variabile d'ambiente.
- Gestione degli errori e verifica delle risposte.
- Elaborazione dei risultati AI.

**Stato attuale:** il progetto utilizza un endpoint compatibile con le API OpenAI e la configurazione di riferimento usa Ollama in locale. Il provider e il modello sono configurabili tramite variabili d'ambiente.

### 5.2. Funzionalità AI pianificate

Il piano iniziale prevedeva:

- Analisi del contenuto delle segnalazioni.
- Suggerimento della categoria.
- Suggerimento della priorità.
- Supporto alla scelta del reparto o del responsabile.
- Generazione di un riepilogo alla chiusura.

**Stato attuale:** l'MVP implementa l'analisi del titolo e della descrizione con suggerimento di categoria, priorità e breve motivazione in italiano. La selezione dell'operatore è gestita dal servizio applicativo di assegnazione. La generazione AI di un riepilogo alla chiusura non fa parte delle funzionalità attuali.

### 5.3. Assegnazione automatica

Attività previste e implementate:

- Individuazione degli operatori disponibili.
- Conteggio delle segnalazioni attive assegnate a ciascun operatore.
- Preferenza per l'operatore con il carico attivo minore.
- In caso di parità, considerazione della data dell'ultima assegnazione.
- Assegnazione dell'operatore selezionato alla segnalazione.

### 5.4. Interfaccia amministrativa e gestionale

Il piano iniziale prevedeva:

- Consultazione degli utenti.
- Gestione dei ruoli.
- Consultazione delle segnalazioni.
- Consultazione del registro degli eventi.
- Una semplice panoramica gestionale.

**Stato attuale:** sono disponibili la gestione amministrativa degli utenti e dei ruoli, l'interfaccia operativa per le segnalazioni, la dashboard con statistiche e il report gestionale Markdown. Non si deve presumere che ogni funzione ipotizzata nel piano iniziale sia stata realizzata.

## 6. Quarta giornata – Test e presentazione

### 6.1. Test automatizzati

Attività inizialmente previste:

- Configurazione di pytest.
- Creazione di fixture e database di test.
- Test separati per gli eventi delle segnalazioni e per i log amministrativi.
- Test di registrazione e accesso.
- Test delle autorizzazioni e dell'isolamento dei dati.
- Test delle operazioni sul database.
- Test di AIService.

Il piano richiedeva almeno cinque test automatizzati funzionanti. Per i test AI non era necessario effettuare sempre chiamate reali a servizi esterni: le risposte potevano essere simulate.

**Stato attuale:** il repository contiene 5 test automatizzati. Essi verificano alcuni flussi di autenticazione e autorizzazione, ma non costituiscono una copertura completa di tutte le funzionalità.

### 6.2. Qualità del codice

Controlli previsti:

- Esecuzione di Ruff.
- Verifica della formattazione con Black.
- Controllo delle convenzioni PEP 8.
- Rimozione del codice inutilizzato.
- Verifica della gestione degli errori.
- Verifica delle impostazioni di sicurezza.

### 6.3. Integrazione continua e controllo versione

Il piano iniziale includeva:

- Creazione di un workflow GitHub Actions.
- Configurazione dell'esecuzione automatica dei test.
- Installazione delle dipendenze nell'ambiente CI.
- Verifica dei risultati.
- Gestione delle versioni tramite Git.

**Nota:** il funzionamento di GitHub Actions non è confermato dalla documentazione di stato disponibile.

### 6.4. Documentazione e presentazione

Attività previste:

- Aggiornamento del README.
- Preparazione della guida di installazione.
- Descrizione delle funzionalità.
- Documentazione delle variabili d'ambiente.
- Descrizione della struttura del database.
- Presentazione dell'integrazione AI.
- Documentazione delle limitazioni note.

### 6.5. Criteri di presentabilità

I criteri di riferimento sono:

- Installazione in un ambiente pulito.
- Registrazione e accesso funzionanti.
- Ruoli e autorizzazioni applicati correttamente.
- Isolamento dei dati degli utenti.
- Gestione delle segnalazioni.
- Almeno una funzionalità AI operativa.
- Assegnazione automatica funzionante.
- Test automatizzati eseguibili.
- Documentazione adatta alla presentazione.

## 7. Priorità e semplificazioni

### 7.1. Requisiti essenziali del progetto

- Application Factory.
- Flask Blueprint.
- SQLite e tabelle correlate.
- Livello Repository.
- Registrazione pubblica.
- Autenticazione sicura.
- Autorizzazioni basate sui ruoli.
- Isolamento dei dati lato server.
- Query SQL parametrizzate.
- AIService con almeno una funzionalità AI.
- Test automatizzati.

### 7.2. Funzionalità semplificabili

Per rispettare i tempi dell'MVP, il piano prevedeva:

- Interfaccia semplice e leggibile.
- Dashboard limitata alle informazioni principali.
- Report in formato Markdown.
- AI utilizzata per suggerimenti.
- Funzioni amministrative essenziali.
- Esclusione delle integrazioni aziendali future.

## 8. Registro dello sviluppo e verifiche

Durante lo sviluppo il file `docs/FEJLESZTESI_NAPLO.md` è stato utilizzato per registrare le attività effettivamente svolte.

Il registro deve distinguere chiaramente:

- Attività completate e verificate.
- Modifiche ai file.
- Problemi incontrati e relative soluzioni.
- Risultati dei test.
- Attività ancora da verificare.

Il registro delle attività rappresenta la fonte per ricostruire lo stato effettivo del progetto.

## 9. Obiettivo finale

L'obiettivo del piano era realizzare un MVP WorkDesk AI funzionante, modulare, sicuro e verificabile, dimostrando l'applicazione pratica delle conoscenze Python, Flask, database, sicurezza web, test automatizzati e integrazione dell'intelligenza artificiale.
