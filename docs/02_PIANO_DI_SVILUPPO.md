# WorkDesk AI – Piano di sviluppo

**Tipo di documento:** piano iniziale e riferimento storico del lavoro.  
**Nota:** questo documento conserva la pianificazione originaria. Non è una dichiarazione dello stato corrente. Per lo stato implementato consultare README.md, 01_DESCRIZIONE_DEL_PROGETTO.md e DIARIO_DI_SVILUPPO.md.

## 1. Obiettivo iniziale

Realizzare un MVP didattico per la gestione delle segnalazioni aziendali, applicando le tecnologie del corso: Python, Flask, SQLite, autenticazione, separazione in moduli, test automatici e integrazione AI.

## 2. Principi architetturali

- Application Factory tramite create_app().
- Flask Blueprint per separare auth, main, tickets e admin.
- Repository per le query SQLite.
- Servizi separati per autenticazione, amministrazione, ticket, assegnazione e AI.
- Query SQL parametrizzate.
- Autorizzazioni verificate lato server.
- Password salvate esclusivamente come hash.
- Configurazione e segreti tramite variabili d'ambiente.
- Test con database separato e servizi esterni simulati.

## 3. Pianificazione iniziale

### Fase 1 – Fondamenta e autenticazione
- Ambiente virtuale Python e requirements.txt.
- Struttura Flask e Application Factory.
- Blueprint e configurazione.
- Database SQLite e repository.
- Registrazione, login, logout e hash password.
- Ruoli e route protette.

### Fase 2 – Segnalazioni e autorizzazioni
- Tabelle users, departments, tickets, ticket_events e audit_logs.
- Creazione, elenco e dettaglio delle segnalazioni.
- Controlli di accesso e isolamento per utente.
- Gestione degli stati.
- Registrazione degli eventi.

### Fase 3 – AI e flusso operativo
- Servizio AI separato.
- Classificazione di categoria e priorità.
- Gestione degli errori del provider.
- Assegnazione automatica agli operatori.
- Dashboard e interfaccia operativa.
- Report e consultazione amministrativa.

### Fase 4 – Verifica e presentazione
- Test automatici con pytest.
- Mock delle chiamate AI.
- Ruff e Black.
- GitHub Actions.
- README e documentazione tecnica.
- Interfaccia e documentazione in italiano per la presentazione.

## 4. Scelte aggiornate rispetto al piano iniziale

- Il provider AI di riferimento è Ollama in locale tramite endpoint compatibile OpenAI; endpoint, modello e chiave sono configurabili.
- L'AI suggerisce categoria, priorità e motivazione. L'assegnazione dell'operatore è gestita da regole applicative, non dall'AI.
- La risposta di classificazione viene validata con Pydantic.
- I testi inviati all'AI vengono normalizzati e limitati; il testo originale del ticket resta invariato da questa pulizia.
- Il report gestionale è statico e basato su statistiche aggregate; esiste anche un report AI personale.
- Il registro audit attualmente traccia le modifiche riuscite dei ruoli utente.
- La gestione completa dei reparti non è stata completata.
- La configurazione prevede un obiettivo di 8 ore, ma il flusso attuale non calcola né salva target_at.
- Non sono implementati notifiche e-mail, workflow visuale, riepilogo AI di chiusura o routing AI verso reparti.

## 5. Stato consuntivo verificato

Alla verifica locale comunicata il 22 dicembre 2026:
- 52 test pytest superati;
- Ruff senza errori;
- Black: 36 file invariati;
- git diff --check senza errori.

La coverage non è stata ricalcolata dopo gli ultimi test. Il workflow GitHub Actions è configurato per eseguire pytest, Ruff e Black su push e pull request verso main.

## 6. Riferimenti

- Descrizione e funzioni correnti: 01_DESCRIZIONE_DEL_PROGETTO.md.
- Architettura: 07_ARCHITETTURA_DEL_PROGETTO.md.
- Requisiti funzionali: 04_REQUISITI_FUNZIONALI.md.
- Strategia test: 08_STRATEGIA_DI_TEST.md.
- Sicurezza: 09_PIANO_DI_SICUREZZA.md.
- Installazione: 10_INSTALLAZIONE_E_AVVIO.md.
- Registro cronologico: DIARIO_DI_SVILUPPO.md.
