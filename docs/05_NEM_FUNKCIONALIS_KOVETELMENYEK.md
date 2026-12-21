# WorkDesk AI – Requisiti non funzionali

**Versione:** 2.0  
**Stato:** Requisiti e controlli da verificare per l'MVP  
**Progetto:** WorkDesk AI

## 1. Scopo

Questo documento descrive i requisiti qualitativi relativi a sicurezza, affidabilità, prestazioni, manutenibilità e gestione dei dati. Le misure indicate come raccomandazioni non devono essere considerate automaticamente implementate.

## 2. Sicurezza

### NFR-01 – Protezione delle password
- Le password non devono essere memorizzate in testo semplice.
- Il progetto utilizza le funzioni di hash di Werkzeug.

**Stato:** Implementato.

### NFR-02 – Autenticazione e sessioni
- Le pagine protette richiedono autenticazione.
- Flask-Login gestisce l'utente autenticato.
- La disconnessione termina la sessione.

**Stato:** Implementato.

### NFR-03 – Autorizzazioni
- I ruoli devono essere verificati lato server.
- La registrazione pubblica assegna il ruolo `member`.
- Un utente non può modificare autonomamente il proprio ruolo.
- L'administrator non può assegnare ruoli di livello superiore.

**Stato:** Implementato nei flussi applicativi verificati.

### NFR-04 – Protezione CSRF
Le richieste che modificano dati dovrebbero essere protette da token CSRF verificati lato server.

**Stato:** Da verificare. La presenza di questa misura non è confermata dalla configurazione e dalle dipendenze documentate dell'MVP.

### NFR-05 – Header HTTP di sicurezza
È raccomandato configurare header come `X-Content-Type-Options: nosniff`, `X-Frame-Options` e una Content Security Policy compatibile con le risorse utilizzate.

**Stato:** Da verificare nel codice e nelle risposte HTTP. Non considerare questi header implementati senza una verifica.

## 3. Protezione e isolamento dei dati

### NFR-06 – Isolamento degli utenti
- Il member può consultare solo le proprie segnalazioni.
- I controlli di accesso vengono eseguiti lato server.
- Gli identificativi inviati dal browser non sostituiscono le verifiche di autorizzazione.

**Stato:** Implementato nei flussi verificati; la copertura completa richiede test aggiuntivi.

### NFR-07 – Sicurezza del database
- Le query devono utilizzare parametri SQL.
- Le connessioni devono essere gestite correttamente.
- Le relazioni tra tabelle devono rispettare lo schema SQLite.

**Stato:** Le query del repository sono parametrizzate e il database è gestito da un modulo dedicato. Le verifiche complete dell'integrità richiedono test specifici.

### NFR-08 – Tracciabilità
- Gli eventi delle segnalazioni sono memorizzati in `ticket_events`.
- Le operazioni amministrative hanno una tabella separata `audit_logs`.

**Stato:** Le tabelle e i repository sono presenti. La registrazione di ogni possibile operazione amministrativa non è garantita.

## 4. Affidabilità dell'integrazione AI

### NFR-09 – Gestione degli errori AI
- Gli errori del provider non devono interrompere inutilmente il flusso di creazione della segnalazione.
- Le risposte AI devono essere controllate prima dell'utilizzo.
- Una risposta non valida non deve essere utilizzata come dato attendibile.

**Stato:** Implementato per il flusso di analisi e creazione della segnalazione.

### NFR-10 – Separazione tra AI e regole applicative
- L'AI fornisce suggerimenti.
- Le autorizzazioni e le operazioni sui dati restano sotto il controllo dell'applicazione.
- L'AIService è separato dalle route.

**Stato:** Implementato.

### NFR-11 – Protezione delle credenziali
- Le chiavi e i segreti non devono essere inseriti nel codice.
- Il file `.env` deve essere escluso dal repository.
- Il repository può contenere solo valori di esempio non segreti.

**Stato:** Il file locale `.env` e il database sono esclusi dal controllo versione secondo la verifica Git eseguita durante il progetto.

## 5. Prestazioni e risorse

### NFR-12 – Tempi di risposta
Le operazioni ordinarie dovrebbero mantenere tempi di risposta adeguati in un ambiente di utilizzo limitato. Le chiamate AI possono avere tempi più lunghi rispetto alle operazioni SQLite.

**Stato:** Requisito qualitativo; non è stata documentata una misurazione formale delle prestazioni.

### NFR-13 – Dipendenze esterne
L'applicazione deve gestire gli errori di connessione e le risposte non valide del provider AI.

**Stato:** Gestione degli errori AI presente; non è documentato un sistema completo di monitoraggio del provider.

## 6. Manutenibilità e qualità del codice

### NFR-14 – Struttura modulare
Il codice separa Blueprint, servizi, repository e accesso al database.

**Stato:** Implementato.

### NFR-15 – Controlli automatici
Il progetto utilizza pytest, Ruff e Black.

Comandi:
```powershell
python -m pytest -v
ruff check .
black --check .
```

**Stato verificato:** 5 test pytest superati; Ruff e Black hanno superato i controlli nell'ultima verifica registrata. La suite non rappresenta una copertura completa.

### NFR-16 – Documentazione
README e documentazione devono descrivere lo stato effettivo dell'MVP e le sue limitazioni.

**Stato:** In aggiornamento per la presentazione del progetto.

## 7. Configurazione e distribuzione

L'applicazione viene avviata tramite il server di sviluppo Flask usando `python run.py`.

Questa configurazione è destinata allo sviluppo e alla dimostrazione locale, non a un deployment di produzione.

## 8. Limitazioni note

- La suite automatizzata contiene 5 test.
- La copertura dei flussi applicativi non è completa.
- La protezione CSRF e gli header HTTP di sicurezza richiedono verifica specifica.
- Non è documentata una misurazione formale delle prestazioni.
- Il server Flask integrato non è una configurazione di produzione.

---

**Fine del documento**
