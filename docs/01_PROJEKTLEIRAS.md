# WorkDesk AI – Descrizione del progetto

## 1. Obiettivo del progetto

WorkDesk AI è un'applicazione web per la gestione delle segnalazioni e delle richieste interne di un'azienda.

L'obiettivo è centralizzare in un'unica piattaforma la creazione, l'assegnazione e il monitoraggio delle segnalazioni. L'applicazione utilizza un servizio di intelligenza artificiale per analizzare il contenuto delle richieste e suggerire una categoria e una priorità. L'assegnazione agli operatori viene invece gestita dalla logica applicativa.

L'AI fornisce suggerimenti: le autorizzazioni e le operazioni sui dati restano sotto il controllo del server.

## 2. Funzionalità implementate nell'MVP

La versione attuale comprende:

- Registrazione pubblica degli utenti, accesso e disconnessione.
- Gestione degli accessi basata sui ruoli.
- Creazione delle segnalazioni e visualizzazione dei relativi dettagli.
- Elenco delle proprie segnalazioni per gli utenti standard.
- Analisi AI con suggerimento di categoria, priorità e breve motivazione.
- Assegnazione automatica delle segnalazioni agli operatori.
- Gestione dello stato delle segnalazioni.
- Registro degli eventi relativi a creazione, assegnazione e modifica dello stato.
- Ricerca per titolo e filtro per stato nell'interfaccia operativa.
- Dashboard con statistiche sulle segnalazioni.
- Esportazione di un report gestionale in formato Markdown.
- Gestione amministrativa degli utenti e dei ruoli.
- Registro delle operazioni amministrative: le modifiche ai ruoli vengono registrate e consultabili dagli amministratori autorizzati.

L'MVP non include l'invio di e-mail, l'integrazione con sistemi aziendali esterni o un editor visuale di workflow.

## 3. Ruoli e autorizzazioni

L'applicazione prevede quattro ruoli.

### 3.1. Member

- Può registrarsi autonomamente.
- Può creare nuove segnalazioni.
- Può visualizzare le proprie segnalazioni e i relativi dettagli.
- Non può accedere alle segnalazioni di altri utenti.

### 3.2. Operator

- Può accedere all'interfaccia di gestione delle segnalazioni.
- Può consultare le segnalazioni assegnate e gestirne lo stato secondo le autorizzazioni previste dall'applicazione.

### 3.3. Administrator

- Può accedere alle funzioni amministrative.
- Può consultare l'elenco degli utenti.
- Può promuovere un utente con ruolo `member` al ruolo `operator`.
- Può consultare il registro delle attività amministrative.
- Non può assegnare i ruoli `administrator` o `master_administrator`.

### 3.4. Master Administrator

- Dispone delle autorizzazioni amministrative di livello più elevato.
- Può assegnare il ruolo `administrator` agli utenti autorizzati.
- Può consultare il registro delle attività amministrative.
- Non può modificare il proprio ruolo attraverso la normale gestione degli utenti.

### 3.5. Regole di registrazione e sicurezza dei ruoli

- La registrazione è pubblica.
- Ogni nuovo account riceve automaticamente il ruolo `member`.
- Il modulo di registrazione non consente di scegliere un ruolo.
- Un utente non può modificare autonomamente le proprie autorizzazioni.
- Le verifiche dei ruoli vengono eseguite lato server.
- L'accesso al registro delle attività è limitato ai ruoli `administrator` e `master_administrator`.

## 4. Gestione delle segnalazioni

Gli utenti possono inviare una segnalazione indicando un titolo e una descrizione dettagliata.

Una segnalazione contiene, tra gli altri, i seguenti dati:

- Utente che ha creato la segnalazione.
- Titolo e descrizione.
- Categoria suggerita dall'AI.
- Priorità suggerita dall'AI.
- Motivazione sintetica generata dall'AI.
- Operatore assegnato, se disponibile.
- Stato della segnalazione.
- Data di creazione e scadenza prevista.

L'obiettivo predefinito per la gestione è di 8 ore.

Gli stati utilizzati internamente sono `open`, `in_progress` e `closed`; nell'interfaccia vengono mostrati con le rispettive etichette in italiano.

## 5. Assegnazione automatica

Il sistema seleziona un operatore tra quelli disponibili. La scelta considera:

1. Il numero di segnalazioni attive assegnate a ciascun operatore: viene preferito quello con il carico minore.
2. In caso di parità, viene considerata la data dell'ultima assegnazione, dando precedenza all'operatore che ha ricevuto un'assegnazione meno recentemente.

Se non sono disponibili operatori, la segnalazione rimane senza assegnatario.

## 6. Integrazione con l'intelligenza artificiale

La logica AI è separata nella classe `AIService`.

Durante la creazione di una segnalazione, il servizio AI:

- analizza il titolo e la descrizione;
- propone una categoria tra `hardware`, `software`, `network`, `maintenance`, `administration` e `other`;
- propone una priorità tra `low`, `normal`, `high` e `urgent`;
- restituisce una breve motivazione in italiano.

La risposta deve rispettare una struttura JSON e viene verificata prima di essere utilizzata. Se l'analisi AI non riesce o restituisce dati non validi, la creazione della segnalazione prosegue con i valori predefiniti previsti dall'applicazione.

Il client utilizza l'SDK Python OpenAI tramite un endpoint compatibile con le API OpenAI. Il provider e il modello sono configurabili tramite variabili d'ambiente; la configurazione attuale del progetto utilizza Ollama in locale.

Le credenziali e le chiavi API devono essere conservate nel file locale `.env`, che non deve essere caricato nel repository.

## 7. Sicurezza e protezione dei dati

L'applicazione applica le seguenti misure:

- Le password vengono memorizzate sotto forma di hash sicuro tramite le funzioni di Werkzeug.
- L'autenticazione e la gestione della sessione sono affidate a Flask-Login.
- Le pagine e le operazioni riservate richiedono le autorizzazioni appropriate.
- Le autorizzazioni vengono verificate lato server.
- I moduli che inviano richieste POST sono protetti tramite token CSRF con Flask-WTF; le richieste prive di un token valido vengono rifiutate.
- Gli utenti standard possono consultare esclusivamente le proprie segnalazioni.
- Le query SQL utilizzano parametri, evitando la concatenazione diretta dei dati inseriti dagli utenti.
- I dati sensibili di configurazione non vengono inseriti nel repository.
- Il file `.env`, il database locale e l'ambiente virtuale sono esclusi dal controllo versione.

## 8. Tecnologie e struttura

Il progetto utilizza:

- **Python 3.12** per la logica applicativa.
- **Flask** come framework web.
- **Flask-Login** per autenticazione e sessioni utente.
- **Flask-WTF e WTForms** per la protezione CSRF dei moduli.
- **SQLite** come database relazionale.
- **OpenAI Python SDK** per comunicare con endpoint compatibili con le API OpenAI.
- **Ollama** come provider AI locale nella configurazione attuale.
- **HTML, CSS, Bootstrap e JavaScript** per l'interfaccia.
- **Jinja2** per i template.
- **pytest** per i test automatici.
- **Ruff e Black** per il controllo e la formattazione del codice.
- **Waitress** come server WSGI utilizzato per la verifica locale dell'avvio dell'applicazione.
- **Git e GitHub** per il controllo versione.

L'applicazione è organizzata in moduli Flask e separa le route, l'accesso ai dati e i servizi applicativi. La logica AI e quella di assegnazione sono implementate in servizi dedicati.

## 9. Database

Il database SQLite comprende cinque tabelle principali:

- `users`: account, credenziali hash, ruoli e riferimento opzionale al reparto.
- `departments`: reparti aziendali, con nome e descrizione.
- `tickets`: segnalazioni create dagli utenti, con riferimento opzionale al reparto.
- `ticket_events`: eventi associati alle segnalazioni.
- `audit_logs`: registrazioni delle operazioni amministrative.

Le relazioni tra le tabelle sono definite nello schema SQL. Gli eventi relativi alle segnalazioni e le registrazioni amministrative hanno responsabilità distinte.

### 9.1. Stato della gestione dei reparti

La gestione dei reparti è predisposta solo parzialmente a livello di database e repository:

- la tabella `departments` è definita in `app/schema.sql`;
- il modello `Department` è presente in `app/models.py`;
- `DepartmentRepository`, in `app/repository.py`, permette di elencare, cercare e creare reparti tramite query SQL parametrizzate;
- i campi `department_id` sono già presenti nelle tabelle `users` e `tickets`.

La gestione dei reparti non è ancora integrata nell'interfaccia amministrativa e non esiste ancora un flusso completo per assegnare e modificare il reparto degli utenti o per gestire le segnalazioni in base al reparto. La route di creazione delle segnalazioni passa attualmente il `department_id` dell'utente autenticato, ma non offre una selezione del reparto nell'interfaccia.

Questa parte non deve quindi essere considerata una funzionalità completata dell'MVP.

## 10. Test e qualità del codice

Il progetto include test automatici eseguiti con pytest. Nell'ultima verifica registrata il 22 dicembre 2026, la suite comprende **45 test superati** e raggiunge una copertura del codice (coverage) pari all'**86%**, superiore all'obiettivo minimo dell'80%.

La suite include:
- test dei servizi AI con risposte simulate;
- test delle autorizzazioni e della protezione Anti-IDOR;
- test del comportamento di fallback quando il servizio AI non è disponibile;
- un test E2E del flusso completo di una segnalazione;
- test CSRF che verificano il rifiuto delle richieste senza token e l'accettazione di quelle con token valido.

I controlli di qualità sono:

```powershell
python -m pytest -v
python -m pytest --cov=app --cov-report=term-missing
ruff check .
black --check .
```

GitHub Actions esegue automaticamente pytest, Ruff e Black a ogni push e pull request verso `main`. L'ultima esecuzione CI verificata dopo l'integrazione CSRF è terminata correttamente.

La copertura automatica non rappresenta una verifica completa di tutte le funzionalità: restano necessarie le verifiche manuali e la valutazione dell'ambiente di distribuzione.

## 11. Stato attuale e sviluppi futuri

L'MVP implementa il flusso principale: registrazione e accesso, creazione delle segnalazioni, analisi AI, assegnazione automatica, gestione degli stati, consultazione delle statistiche e report Markdown. Include inoltre la registrazione delle modifiche ai ruoli nel registro amministrativo, consultabile dagli amministratori tramite l'interfaccia dedicata.

### Prossima attività di sviluppo: integrazione dei reparti

La prossima priorità è completare l'integrazione della gestione dei reparti nell'applicazione. Le strutture di base sono già presenti nel database e nel livello repository, ma devono ancora essere collegate ai flussi applicativi e all'interfaccia.

Le attività previste sono:

- realizzare le funzioni amministrative per creare e consultare i reparti;
- permettere agli amministratori di associare e modificare il reparto degli utenti;
- integrare il reparto nella creazione e nella gestione delle segnalazioni;
- definire e verificare le regole di accesso e di visibilità delle segnalazioni in base al reparto, se richieste dal flusso aziendale.

Queste attività sono pianificate e non fanno ancora parte delle funzionalità completate dell'MVP.

Altri sviluppi futuri possibili sono:

- notifiche via e-mail;
- integrazione con sistemi aziendali esterni;
- report e statistiche aggiuntivi;
- ampliamento della suite di test automatici.
