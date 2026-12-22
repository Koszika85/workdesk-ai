# WorkDesk AI – Descrizione del progetto

## 1. Obiettivo

WorkDesk AI è un'applicazione web per la gestione delle segnalazioni interne aziendali. Centralizza la creazione, l'assegnazione e il monitoraggio delle richieste. L'intelligenza artificiale propone categoria, priorità e motivazione; le decisioni applicative e i controlli di accesso restano nel backend.

## 2. Funzionalità dell'MVP

- Registrazione pubblica, accesso e disconnessione.
- Gestione dei ruoli e delle autorizzazioni lato server.
- Creazione, elenco personale e dettaglio delle segnalazioni.
- Analisi AI del titolo e della descrizione.
- Validazione Pydantic della risposta di classificazione.
- Pulizia del testo prima dell'invio al provider AI.
- Assegnazione automatica agli operatori attivi.
- Gestione degli stati e cronologia degli eventi.
- Interfaccia operativa con ricerca e filtri.
- Dashboard con statistiche aggregate.
- Report gestionale statico e report AI personale in Markdown.
- Gestione utenti e ruoli.
- Registro amministrativo delle modifiche dei ruoli.
- Protezione CSRF dei moduli POST e header HTTP di sicurezza.

## 3. Ruoli

| Ruolo | Funzioni principali |
|---|---|
| member | Crea segnalazioni e consulta esclusivamente le proprie |
| operator | Accede all'interfaccia operativa, consulta tutte le segnalazioni e può modificarne lo stato |
| administrator | Funzioni operative e gestione dei ruoli member/operator |
| master_administrator | Funzioni amministrative e assegnazione del ruolo administrator |

La registrazione pubblica assegna sempre member. Non è possibile modificare il proprio ruolo né modificare il ruolo master_administrator. L'administrator non può assegnare ruoli amministrativi superiori.

## 4. Segnalazioni e assegnazione

Una segnalazione contiene titolo, descrizione, creatore, stato, priorità, categoria, motivazione AI, assegnatario e date. La creazione registra un evento; l'assegnazione automatica registra un evento assigned; le modifiche dello stato registrano status_changed.

L'assegnazione considera gli operatori attivi e preferisce quello con il minor numero di segnalazioni attive. In caso di parità viene considerata la data dell'ultima assegnazione. Se non esistono operatori attivi, la segnalazione resta senza assegnatario.

Gli operatori autorizzati possono consultare tutte le segnalazioni nella pagina di gestione: il codice attuale non applica un filtro limitato alle sole segnalazioni assegnate all'operatore.

Gli stati sono open, in_progress e closed. La chiusura valorizza closed_at; la riapertura lo azzera.

## 5. Analisi AI

AIService comunica tramite OpenAI Python SDK con un endpoint compatibile con le API OpenAI. Il provider e il modello sono configurabili tramite AI_BASE_URL, AI_MODEL e AI_API_KEY; la configurazione di riferimento usa Ollama in locale.

La classificazione propone:
- categoria: hardware, software, network, maintenance, administration, other;
- priorità: low, normal, high, urgent;
- motivazione in italiano, massimo 30 parole.

AIAnalysisResult usa Pydantic per validare i campi e i valori ammessi. clean_ai_text normalizza e limita i testi inviati all'AI: titolo fino a 200 caratteri e descrizione fino a 5000. Il testo salvato nel ticket non viene riscritto dalla funzione di pulizia. Le istruzioni nei prompt chiedono al modello di trattare il contenuto delle segnalazioni come dati non attendibili; ciò non costituisce una difesa completa contro prompt injection.

Se la classificazione fallisce o la risposta non è valida, la creazione può proseguire con categoria non definita, priorità normal e motivazione assente.

Sono disponibili due report distinti:
- report gestionale statico con statistiche aggregate, accessibile ai ruoli operativi e amministrativi;
- report AI personale, basato sulle segnalazioni dell'utente autenticato.

## 6. Database e reparti

Il database SQLite contiene cinque tabelle: users, departments, tickets, ticket_events e audit_logs.

La tabella departments, il modello Department e DepartmentRepository sono presenti. La gestione completa dei reparti non è integrata nell'interfaccia amministrativa né nei flussi di assegnazione. La route di creazione passa il department_id associato all'utente, se presente, ma non offre una selezione del reparto.

Il valore DEFAULT_TICKET_TARGET_HOURS è configurato a 8, ma il servizio di creazione attuale non calcola e non salva target_at. Il campo esiste nello schema, ma non deve essere presentato come scadenza applicata.

## 7. Sicurezza

- Password hash tramite Werkzeug.
- Sessioni gestite da Flask-Login.
- Controlli di ruolo e proprietà delle segnalazioni lato server.
- Query parametrizzate nel livello Repository.
- CSRFProtect globale e token nei moduli POST.
- Header configurati: X-Content-Type-Options, X-Frame-Options, Referrer-Policy e Permissions-Policy.
- SECRET_KEY obbligatoria e lunga almeno 32 caratteri.
- .env e database locale esclusi dal repository.

Non è configurata una Content Security Policy. Il pulsante di invio disabilitato via JavaScript è una misura lato client, non una protezione server-side contro richieste duplicate.

audit_logs registra attualmente le modifiche riuscite dei ruoli utente; non è un audit completo di tutte le azioni amministrative.

## 8. Struttura tecnica

Application Factory in app/__init__.py; Blueprint auth, main, tickets e admin; servizi in app/services; repository in app/repository.py; database in app/database.py e schema in app/schema.sql. L'interfaccia usa template Jinja2, Bootstrap, CSS e JavaScript.

## 9. Test e stato

La verifica locale comunicata il 22 dicembre 2026 ha riportato 52 test superati, Ruff senza errori, Black con 36 file invariati e git diff --check senza errori. La coverage non è stata ricalcolata dopo gli ultimi test.

GitHub Actions è configurato per eseguire pytest, Ruff e Black su push e pull request verso main.

## 10. Limitazioni e sviluppi futuri

- Applicare il calcolo del target temporale di 8 ore e salvare target_at.
- Completare la gestione dei reparti.
- Estendere audit_logs alle altre operazioni amministrative.
- Valutare protezione server-side contro invii duplicati.
- Valutare una Content Security Policy.
- Aggiungere modifica/eliminazione delle segnalazioni se richiesto.
- Aggiungere notifiche e-mail e integrazioni esterne, se necessarie.

Queste attività non sono funzionalità completate dell'MVP.

## Nota della revisione del codice

- Il report AI personale elabora al massimo le 20 segnalazioni più recenti.
- I limiti di 200 caratteri per il titolo e 5000 per la descrizione sono applicati alla copia inviata all'AI; il backend non impone attualmente gli stessi limiti ai valori originali salvati nel database.
- AIService non verifica esplicitamente che il contenuto della risposta AI sia una stringa prima di chiamare strip(). Un contenuto nullo può quindi generare un errore non gestito dal fallback di TicketService.
- tests/test_models.py non contiene ancora un docstring a livello di modulo.
- La pulizia del testo e le istruzioni dei prompt non garantiscono una protezione completa contro prompt injection.
