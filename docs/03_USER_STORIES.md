# WorkDesk AI – Storie utente

**Versione:** 2.0  
**Stato:** Documento di requisiti aggiornato all'MVP  
**Progetto:** WorkDesk AI

## 1. Scopo

Questo documento descrive le principali esigenze degli utenti di WorkDesk AI dal punto di vista dei ruoli applicativi.

Le storie sono accompagnate da una nota sullo stato: **Implementata nell'MVP** indica una funzionalità presente nel progetto; **Parziale / da verificare** indica che non è corretto considerare completato l'intero requisito.

I ruoli applicativi sono `member`, `operator`, `administrator` e `master_administrator`.

## 2. Registrazione e autenticazione

### US-01 – Registrazione pubblica

**Come visitatore**, voglio registrarmi autonomamente per poter utilizzare l'applicazione.

Criteri:
- La registrazione è pubblica.
- Sono richiesti nome utente, indirizzo e-mail e password.
- Nome utente ed e-mail devono essere univoci.
- La password viene memorizzata come hash.
- Il nuovo account riceve automaticamente il ruolo `member`.
- Il modulo non permette di scegliere un ruolo privilegiato.

**Stato:** Implementata nell'MVP.

### US-02 – Accesso

**Come utente registrato**, voglio accedere con le mie credenziali per utilizzare le funzioni consentite dal mio ruolo.

Criteri:
- L'accesso avviene tramite e-mail e password.
- Le credenziali vengono verificate lato server.
- Le credenziali errate non consentono l'accesso.
- La sessione autenticata è gestita tramite Flask-Login.

**Stato:** Implementata nell'MVP.

### US-03 – Disconnessione

**Come utente autenticato**, voglio disconnettermi per terminare la mia sessione.

Criteri:
- La disconnessione termina la sessione autenticata.
- Le pagine protette richiedono nuovamente l'accesso.

**Stato:** Implementata nell'MVP.

## 3. Member – Utente standard

### US-04 – Creazione di una segnalazione

**Come member**, voglio inviare una nuova segnalazione per comunicare un problema o una richiesta.

Criteri:
- La segnalazione contiene un titolo e una descrizione.
- La segnalazione viene collegata all'utente autenticato.
- Il sistema registra la data e lo stato iniziale.
- Il servizio AI può suggerire categoria, priorità e motivazione.
- Se l'analisi AI non è disponibile, la creazione può proseguire con i valori predefiniti.

**Stato:** Implementata nell'MVP.

### US-05 – Consultazione delle proprie segnalazioni

**Come member**, voglio visualizzare le mie segnalazioni per controllarne lo stato.

Criteri:
- Il member può consultare solo le proprie segnalazioni.
- L'elenco mostra titolo, stato, priorità e data di creazione.
- È possibile aprire la pagina di dettaglio.
- L'accesso a segnalazioni di altri utenti viene impedito lato server.

**Stato:** Implementata nell'MVP.

### US-06 – Consultazione dello stato

**Come member**, voglio conoscere lo stato della mia segnalazione.

Criteri:
- La pagina di dettaglio mostra lo stato corrente.
- Gli eventi disponibili della segnalazione sono visualizzati nella pagina di dettaglio.

**Stato:** Implementata nell'MVP per lo stato e gli eventi disponibili. Un riepilogo AI di chiusura non è previsto nella versione attuale.

## 4. Operator – Operatore

### US-07 – Gestione operativa delle segnalazioni

**Come operator**, voglio consultare l'interfaccia operativa per seguire le segnalazioni e intervenire su quelle autorizzate.

Criteri:
- L'interfaccia operativa consente di consultare le segnalazioni secondo le regole applicative.
- Sono disponibili ricerca per titolo e filtro per stato.
- Sono visibili le informazioni principali della segnalazione.

**Stato:** Implementata nell'MVP. La verifica di tutti i possibili scenari di accesso resta parte del controllo manuale finale.

### US-08 – Modifica dello stato

**Come operatore autorizzato**, voglio modificare lo stato di una segnalazione per indicare l'avanzamento del lavoro.

Criteri:
- Le modifiche sono consentite solo ai ruoli autorizzati.
- Gli stati applicativi sono `open`, `in_progress` e `closed`.
- Ogni modifica genera un evento `status_changed`.
- La data di chiusura viene aggiornata quando la segnalazione viene chiusa e azzerata quando viene riaperta.

**Stato:** Implementata nell'MVP.

## 5. Administrator – Amministratore

### US-09 – Consultazione e gestione dei ruoli utente

**Come administrator**, voglio consultare gli utenti e assegnare il ruolo operator agli utenti member.

Criteri:
- L'elenco utenti non espone gli hash delle password.
- L'administrator può promuovere un `member` a `operator`.
- Non può assegnare i ruoli `administrator` o `master_administrator`.
- Non può modificare il proprio ruolo.
- Le operazioni amministrative previste vengono registrate secondo la logica applicativa.

**Stato:** Implementata nell'MVP per le regole di modifica dei ruoli verificate.

### US-10 – Consultazione gestionale

**Come utente con ruolo gestionale autorizzato**, voglio consultare le statistiche e scaricare un report per avere una panoramica delle segnalazioni.

Criteri:
- La dashboard mostra statistiche sulle segnalazioni.
- È disponibile un report in formato Markdown.
- Il download del report è limitato ai ruoli autorizzati.

**Stato:** Implementata nell'MVP.

## 6. Master Administrator – Amministratore principale

### US-11 – Assegnazione del ruolo administrator

**Come master_administrator**, voglio poter assegnare il ruolo administrator a un utente autorizzato.

Criteri:
- Solo il master administrator può assegnare il ruolo `administrator`.
- La registrazione pubblica non consente di creare account amministrativi.
- Un utente non può modificare autonomamente il proprio ruolo.

**Stato:** Implementata nell'MVP per la modifica del ruolo tramite l'interfaccia amministrativa. La creazione iniziale dell'account master è predisposta nell'ambiente dimostrativo e non avviene tramite registrazione pubblica.

## 7. Funzionalità AI

### US-12 – Analisi automatica della segnalazione

**Come utente**, voglio che il contenuto della segnalazione venga analizzato dall'AI per ricevere suggerimenti utili alla classificazione.

Criteri:
- L'AI analizza titolo e descrizione.
- Propone una categoria.
- Propone una priorità.
- Restituisce una breve motivazione in italiano.
- La risposta viene verificata prima di essere utilizzata.
- L'AI non assegna ruoli e non può sostituire i controlli di autorizzazione del server.
- In caso di errore AI, la segnalazione può essere creata con i valori predefiniti.

**Stato:** Implementata nell'MVP. Il provider di riferimento è Ollama tramite endpoint compatibile con le API OpenAI.

## 8. Assegnazione automatica

### US-13 – Selezione dell'operatore

**Come sistema**, voglio assegnare una nuova segnalazione a un operatore disponibile con carico di lavoro ridotto.

Criteri:
- Vengono considerati gli operatori attivi.
- Viene preferito l'operatore con il minor numero di segnalazioni attive.
- In caso di parità viene considerata la data dell'ultima assegnazione.
- L'operatore selezionato viene memorizzato nella segnalazione.
- L'assegnazione viene registrata come evento.

**Stato:** Implementata nell'MVP.

## 9. Obiettivo temporale ed eventi

### US-14 – Obiettivo di gestione

**Come utente**, voglio che una nuova segnalazione abbia un obiettivo temporale predefinito.

Criteri:
- L'obiettivo predefinito è di 8 ore.
- Il valore viene utilizzato per calcolare il campo `target_at`.

**Stato:** Implementata nell'MVP.

### US-15 – Tracciamento degli eventi

**Come utente autorizzato**, voglio consultare gli eventi della segnalazione per ricostruirne la storia.

Criteri:
- La creazione della segnalazione viene registrata.
- L'assegnazione dell'operatore viene registrata.
- Le modifiche dello stato vengono registrate.
- Gli eventi sono collegati alla segnalazione e, quando disponibile, all'utente che ha eseguito l'operazione.

**Stato:** Implementata nell'MVP per gli eventi attualmente generati dall'applicazione.

## 10. Requisiti di sicurezza comuni

Tutte le funzionalità devono rispettare i seguenti principi:

- Le pagine protette richiedono autenticazione.
- Le autorizzazioni vengono verificate lato server.
- Il member può consultare solo le proprie segnalazioni.
- I dati inviati dal browser non sono una fonte attendibile per determinare i permessi.
- Le query SQL utilizzano parametri.
- Le password sono memorizzate come hash.
- Le chiavi e le configurazioni riservate sono mantenute fuori dal repository.

## 11. Funzionalità non incluse nell'MVP

Le seguenti idee erano presenti nelle bozze iniziali, ma non fanno parte delle funzionalità attuali documentate:

- generazione AI di un riepilogo alla chiusura;
- commenti e conversazioni tra utenti;
- notifiche e-mail;
- routing AI verso reparti o responsabili;
- gestione completa dei reparti tramite interfaccia;
- pannello completo per la consultazione dei log amministrativi;
- integrazioni con sistemi aziendali esterni.

Queste funzionalità possono essere considerate per sviluppi futuri, ma non devono essere presentate come già implementate.

---

**Fine del documento**
