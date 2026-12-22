# WorkDesk AI – Storie utente

**Stato:** descrizione delle funzioni presenti nell'MVP e delle limitazioni note.

## 1. Ruoli

I ruoli applicativi sono member, operator, administrator e master_administrator. La registrazione pubblica assegna sempre member.

## 2. Registrazione e autenticazione

### US-01 – Registrazione pubblica
Come visitatore voglio creare un account con username, e-mail e password.
- Username ed e-mail sono univoci.
- La password viene salvata come hash Werkzeug.
- Il ruolo iniziale è member e non è selezionabile nel modulo.
**Stato:** implementata.

### US-02 – Accesso
Come utente registrato voglio accedere con e-mail e password.
- Le credenziali sono verificate lato server.
- Flask-Login gestisce la sessione.
**Stato:** implementata.

### US-03 – Disconnessione
Come utente autenticato voglio terminare la sessione.
- Il logout avviene tramite POST protetta da CSRF.
**Stato:** implementata.

## 3. Member

### US-04 – Creazione di una segnalazione
- Inserimento di titolo e descrizione.
- Il creatore è ricavato dalla sessione autenticata.
- Il sistema registra l'evento di creazione.
- L'AI può proporre categoria, priorità e motivazione.
- Se l'AI fallisce, la segnalazione viene creata con categoria e motivazione non definite e priorità normal.
**Stato:** implementata.

### US-05 – Consultazione delle proprie segnalazioni
- Il member visualizza l'elenco delle proprie segnalazioni.
- Il server impedisce l'accesso al dettaglio di segnalazioni appartenenti ad altri utenti.
**Stato:** implementata.

### US-06 – Consultazione dello stato e della cronologia
- Il dettaglio mostra stato, dati AI e cronologia disponibile.
- Gli stati sono open, in_progress e closed.
**Stato:** implementata.

## 4. Operator

### US-07 – Gestione operativa
- L'operatore accede a /tickets/manage.
- Sono disponibili filtri per titolo, stato, priorità, creatore, operatore e date.
- L'interfaccia attuale mostra tutte le segnalazioni, non soltanto quelle assegnate all'operatore.
**Stato:** implementata; il filtro per assegnatario è disponibile come criterio di ricerca.

### US-08 – Modifica dello stato
- Operator, administrator e master_administrator possono modificare lo stato.
- Ogni modifica genera un evento status_changed.
- closed_at viene valorizzato alla chiusura e azzerato alla riapertura.
**Stato:** implementata.

## 5. Administrator e master administrator

### US-09 – Gestione utenti e ruoli
- Administrator può modificare i ruoli member e operator.
- Master_administrator può assegnare member, operator e administrator.
- Non è possibile modificare il proprio ruolo.
- Il ruolo master_administrator non può essere modificato tramite questa funzione.
- L'elenco utenti non espone password_hash.
**Stato:** implementata.

### US-10 – Consultazione audit
- Administrator e master_administrator possono consultare /admin/audit-logs.
- Attualmente vengono registrate le modifiche riuscite dei ruoli utente.
**Stato:** implementata con ambito limitato; non è un audit completo di tutte le azioni amministrative.

## 6. Funzioni AI e report

### US-11 – Classificazione AI
- AIService analizza titolo e descrizione.
- Propone categoria e priorità tra i valori ammessi e una motivazione in italiano di massimo 30 parole.
- Pydantic valida la struttura e i valori.
- clean_ai_text normalizza e limita i testi inviati all'AI.
- In caso di errore il flusso di creazione usa i valori predefiniti.
**Stato:** implementata.

### US-12 – Report
- Il report gestionale statico mostra statistiche aggregate ed è riservato ai ruoli operativi e amministrativi.
- Il report AI personale usa le segnalazioni dell'utente autenticato.
**Stato:** implementata.

## 7. Assegnazione ed eventi

### US-13 – Assegnazione automatica
- Vengono considerati gli operatori attivi.
- Viene scelto l'operatore con il minor numero di segnalazioni attive.
- In caso di parità viene considerata l'ultima assegnazione.
- Se non esistono operatori attivi, la segnalazione resta senza assegnatario.
**Stato:** implementata.

### US-14 – Obiettivo temporale
La configurazione contiene DEFAULT_TICKET_TARGET_HOURS = 8, ma TicketService non calcola né salva target_at durante la creazione.
**Stato:** configurazione presente, comportamento non implementato.

### US-15 – Cronologia
Sono registrati gli eventi created, assigned e status_changed.
**Stato:** implementata per gli eventi attualmente generati.

## 8. Funzioni non completate

- Gestione completa dei reparti nell'interfaccia.
- Calcolo e salvataggio del target_at di 8 ore.
- Audit completo di tutte le operazioni amministrative.
- Modifica ed eliminazione complete delle segnalazioni.
- Notifiche e-mail e integrazioni aziendali esterne.
- Riepilogo AI di chiusura e routing AI per reparto.

Queste funzioni non devono essere presentate come implementate.
