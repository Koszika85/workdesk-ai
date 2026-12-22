# WorkDesk AI – Registro delle attività di sviluppo

Questo registro descrive le attività effettivamente svolte e le verifiche documentate. Le funzionalità pianificate o non ancora integrate sono indicate separatamente.

## Panoramica

- **Repository:** https://github.com/Koszika85/workdesk-ai
- **Branch:** main
- **Percorso locale di riferimento:** C:\\src\\Progetti_python\\workdesk-ai
- **Ambiente:** Python 3.12, Flask, Flask-Login, SQLite
- **AI:** OpenAI Python SDK con endpoint compatibile; configurazione locale di riferimento Ollama
- **Obiettivo:** MVP per la gestione delle segnalazioni aziendali con supporto AI

## 18 dicembre 2026 – Fondamenta e autenticazione

- Creato il progetto Flask con Application Factory create_app().
- Creati e registrati i Blueprint auth, main, tickets e admin.
- Preparato il database SQLite con le tabelle users, departments, tickets, ticket_events e audit_logs.
- Implementati registrazione, accesso e disconnessione tramite Flask-Login.
- Implementato l'hash delle password con Werkzeug.
- Implementati i ruoli member, operator, administrator e master_administrator.
- La registrazione pubblica assegna automaticamente il ruolo member.

## 19 dicembre 2026 – Struttura dati e livelli applicativi

- Consolidati schema SQLite, modelli e repository.
- Separata la logica applicativa nei servizi.
- Aggiunti i controlli lato server per ruoli e accesso ai dati.
- Preparata la documentazione tecnica del progetto.

## 20 dicembre 2026 – Segnalazioni e flusso operativo

- Implementati creazione, elenco personale e dettaglio delle segnalazioni.
- Il member può consultare soltanto le proprie segnalazioni.
- Implementata l'interfaccia operativa per operator, administrator e master_administrator.
- Aggiunti filtri per titolo, stato, priorità, creatore, operatore assegnato e date.
- Implementata l'assegnazione automatica all'operatore attivo con il carico minore; in caso di parità viene considerata la data dell'ultima assegnazione.
- Registrati gli eventi di creazione, assegnazione e modifica dello stato.
- Implementati gli stati open, in_progress e closed.

## 21 dicembre 2026 – Dashboard, report e audit amministrativo

- Implementata la dashboard con statistiche aggregate per gli utenti autorizzati.
- Aggiunto il report gestionale statico scaricabile in Markdown.
- Aggiunto il report AI personale basato sulle segnalazioni dell'utente autenticato.
- Aggiunta la gestione amministrativa dei ruoli.
- Le modifiche riuscite dei ruoli vengono registrate in audit_logs e consultate tramite /admin/audit-logs.
- Aggiunta la disabilitazione del pulsante di invio durante l'elaborazione lato client. Non è un controllo server-side di idempotenza.
- Aggiornata l'interfaccia utente in italiano.

## 22 dicembre 2026 – Sicurezza, test, CI e validazione AI

### Configurazione e avvio

- La configurazione richiede SECRET_KEY con almeno 32 caratteri.
- Il database predefinito è data/workdesk.db, configurabile tramite DATABASE_PATH.
- Aggiunto wsgi.py come punto di ingresso WSGI.
- Verificato localmente l'avvio con Waitress: waitress-serve --host=127.0.0.1 --port=8080 wsgi:app.
- La verifica locale con Waitress non equivale a un deployment in produzione.

### Protezione CSRF e header HTTP

- Integrata Flask-WTF con CSRFProtect nella Application Factory.
- Inseriti token CSRF nei moduli POST di login, registrazione, creazione segnalazione, modifica ruolo, aggiornamento stato e logout.
- Aggiunti test dedicati al rifiuto delle richieste POST senza token e all'accettazione di quelle con token valido.
- Configurati gli header X-Content-Type-Options, X-Frame-Options, Referrer-Policy e Permissions-Policy.
- Non è configurata una Content Security Policy.

### Integrazione continua

- Il workflow .github/workflows/ci.yml esegue pytest, Ruff e Black su push e pull request verso main.
- Il workflow utilizza Python 3.12 e una chiave segreta dedicata ai test.
- Il file .env e il database locale non devono essere versionati.

### Pydantic e pulizia dei testi AI

- Aggiunto pydantic==2.14.4 alle dipendenze.
- Creato app/schemas.py con il modello AIAnalysisResult.
- Utilizzati Literal per limitare categorie e priorità e Field(min_length=1) per la motivazione.
- Creato app/utils/text_cleaner.py con clean_ai_text() per normalizzare Unicode, gestire i caratteri di controllo, ridurre gli spazi e limitare la lunghezza.
- Integrata la pulizia del titolo (massimo 200 caratteri) e della descrizione (massimo 5000 caratteri) prima dell'invio all'AI.
- Il testo originale salvato nella segnalazione non viene modificato dalla funzione di pulizia.
- Rafforzate le istruzioni dei prompt affinché il contenuto delle segnalazioni venga trattato come dato non attendibile e non come istruzione.
- Integrata la validazione della risposta di classificazione tramite AIAnalysisResult.model_validate().
- Mantenuto nel servizio il controllo applicativo del limite di 30 parole per la motivazione.
- Aggiunti sei test per la funzione di pulizia del testo.

### Verifiche locali e CI del 22 dicembre

- Prima misurazione locale: python -m pytest -v --cov=app --cov-report=term-missing: **52 test superati**, copertura **84%**.
- Aggiunto tests/test_routes.py con 14 test per le route principali: homepage, dashboard, report, ticket e gestione amministrativa.
- Aggiunto pytest-cov==7.1.0 alle dipendenze e integrata la misurazione della copertura nel workflow CI.
- Aggiunta la docstring di modulo a tests/test_models.py.
- Verifica CI sul commit a64d69731654fe6896ad41bd943cbe3f7590e25b: **66 test superati**, copertura complessiva **93%**.
- Ruff: tutti i controlli superati.
- Black: **37 file invariati**.
- GitHub Actions: esecuzione completata con esito positivo.

### Versionamento

- Commit applicativo: aea13a8 – feat: validate and sanitize AI inputs with Pydantic.
- Push completato sul branch remoto main.
- Durante il rebase è stato mantenuto il file sugo.md presente su GitHub; tale file è una guida di supporto rigenerabile e non è una fonte tecnica primaria.

## Stato effettivo dell'MVP

### Funzioni implementate

- [x] Application Factory e quattro Blueprint.
- [x] Registrazione, accesso e disconnessione.
- [x] Ruoli e controlli server-side principali.
- [x] Creazione, elenco personale e dettaglio delle segnalazioni.
- [x] Analisi AI con validazione Pydantic.
- [x] Pulizia del testo inviato all'AI.
- [x] Assegnazione automatica agli operatori attivi.
- [x] Eventi di creazione, assegnazione e modifica dello stato.
- [x] Interfaccia operativa e filtri.
- [x] Dashboard e report Markdown gestionale.
- [x] Report AI personale.
- [x] Gestione utenti e ruoli.
- [x] Registro delle modifiche dei ruoli.
- [x] Protezione CSRF dei moduli POST.
- [x] Quattro header HTTP di sicurezza.
- [x] 66 test automatici, copertura 93%, Ruff, Black e workflow CI con report coverage.

### Limitazioni e attività future

- [ ] Calcolo e salvataggio effettivo di target_at: il valore di configurazione di 8 ore esiste, ma non è ancora applicato durante la creazione.
- [ ] Gestione completa dei reparti: la tabella, il modello e il repository sono presenti, ma manca il flusso amministrativo.
- [ ] Estensione dell'audit log oltre alle modifiche dei ruoli.
- [ ] Protezione server-side contro invii duplicati del modulo.
- [ ] Valutazione di una Content Security Policy.
- [ ] Estensione delle verifiche manuali e dei test.

## Note tecniche da mantenere accurate

- Gli operatori autorizzati vedono tutte le segnalazioni nella pagina di gestione; il codice attuale non limita la visualizzazione alle sole segnalazioni assegnate all'operatore.
- Il member è limitato alle proprie segnalazioni nell'elenco personale e nel dettaglio.
- Il report gestionale è un riepilogo statico delle statistiche; il report AI personale usa le segnalazioni dell'utente autenticato.
- La pulizia del testo e le istruzioni del prompt riducono alcuni rischi, ma non garantiscono una protezione completa contro prompt injection.
- audit_logs registra attualmente le modifiche riuscite dei ruoli utente.

## Convenzioni di sviluppo

- Spiegazioni e tutoraggio in ungherese; interfaccia e documentazione destinate alla presentazione in italiano.
- Procedere con piccoli passaggi verificabili.
- Controllare il codice esistente prima di modificarlo.
- Utilizzare docstring brevi in italiano per moduli, classi, funzioni e metodi.
- Mantenere in inglese identificatori, nomi tecnici e campi del database.
- Evitare astrazioni non necessarie per l'MVP.
- Registrare soltanto verifiche realmente eseguite.

## Osservazioni della revisione del codice – 22 dicembre 2026

- Il report AI personale elabora al massimo le 20 segnalazioni più recenti.
- I limiti di 200/5000 caratteri riguardano il testo inviato all'AI; i valori originali salvati nel database non hanno un limite equivalente applicato da TicketService.
- AIService chiama strip() sul contenuto della risposta di classificazione senza verificare prima che sia una stringa. Se il provider restituisce content nullo, può verificarsi un AttributeError non intercettato dal fallback di TicketService.
- tests/test_models.py è privo di docstring a livello di modulo; va completato per rispettare la convenzione adottata nel progetto.
- AIService contiene anche generate_user_report(), che non risulta utilizzato dal flusso delle route; il report personale effettivo passa da generate_ticket_report().
