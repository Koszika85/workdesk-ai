# WorkDesk AI – Strategia di test

**Versione:** 2.0  
**Stato:** Strategia aggiornata all'MVP  
**Progetto:** WorkDesk AI

## 1. Scopo

La strategia di test definisce come verificare le funzioni principali di WorkDesk AI, con particolare attenzione ad autenticazione, autorizzazioni, isolamento dei dati, gestione delle segnalazioni e integrazione AI.

## 2. Strumenti

| Strumento | Utilizzo |
|---|---|
| pytest | Esecuzione dei test automatizzati |
| Flask test client | Simulazione delle richieste HTTP |
| SQLite | Database di test |
| unittest.mock | Sostituzione delle chiamate a servizi esterni |
| Ruff | Controllo statico del codice |
| Black | Verifica della formattazione |

## 3. Ambiente di test

I test utilizzano una configurazione Flask separata e un database SQLite temporaneo. Il database temporaneo è distinto da `data/workdesk.db`, il database locale di sviluppo.

La fixture comune si trova in `tests/conftest.py`. L'applicazione viene creata tramite `create_app()` con una configurazione di test.

## 4. Organizzazione dei test

La directory `tests/` contiene i file dedicati ai diversi ambiti:

- `test_auth.py`: autenticazione;
- `test_permissions.py`: autorizzazioni;
- `test_repository.py`: accesso ai dati;
- `test_tickets.py`: gestione delle segnalazioni;
- `test_ai_service.py`: analisi AI;
- `test_audit_logs.py`: registrazione amministrativa.

Alcuni file sono predisposti per estensioni future e non contengono ancora casi di test effettivi.

## 5. Test automatizzati attualmente presenti

La suite attuale contiene **5 test automatizzati**. I casi verificati includono:

- registrazione e assegnazione automatica del ruolo `member`;
- memorizzazione della password come hash;
- accesso con credenziali corrette;
- rifiuto di una password errata;
- protezione della dashboard per utenti non autenticati;
- rifiuto dell'accesso amministrativo da parte di un member.

L'elenco dei comportamenti verificati è riportato qui per descrivere l'ambito dei test, non per affermare che ogni singolo flusso dell'applicazione sia coperto.

## 6. Verifiche manuali raccomandate

Poiché la copertura automatizzata è limitata, prima della dimostrazione è opportuno verificare manualmente:

### Autenticazione e ruoli
- registrazione di un nuovo account;
- accesso e disconnessione;
- assegnazione del ruolo predefinito `member`;
- modifica dei ruoli con account administrator e master administrator;
- rifiuto dei tentativi di modifica del proprio ruolo.

### Segnalazioni
- creazione di una segnalazione;
- consultazione dell'elenco personale;
- apertura del dettaglio;
- controllo della categoria, priorità e motivazione AI;
- verifica degli eventi di creazione e assegnazione.

### Interfaccia operativa
- accesso alla pagina di gestione;
- ricerca per titolo;
- filtro per stato;
- modifica dello stato;
- verifica della registrazione dell'evento.

### Dashboard e report
- consultazione delle statistiche;
- download del report Markdown con un ruolo autorizzato;
- verifica che il member non possa scaricare il report.

## 7. Test dell'integrazione AI

I test automatici dell'AI dovrebbero utilizzare mock, evitando dipendenze dalla rete, dal modello locale o da servizi a pagamento.

Casi raccomandati:
- risposta JSON valida;
- categoria non ammessa;
- priorità non ammessa;
- risposta malformata;
- errore di connessione;
- indisponibilità del provider.

Questi casi sono raccomandazioni per ampliare la suite e non devono essere considerati tutti già implementati.

## 8. Test di sicurezza e isolamento

Casi raccomandati:
- accesso senza autenticazione a una pagina protetta;
- member che tenta di consultare una segnalazione altrui;
- member che tenta di accedere alle funzioni amministrative;
- administrator che tenta di assegnare un ruolo non consentito;
- utente che tenta di modificare il proprio ruolo;
- verifica delle query parametrizzate.

La suite attuale non copre in modo completo tutti questi scenari.

## 9. Esecuzione dei controlli

Dalla directory principale del progetto, con l'ambiente virtuale attivo:

```powershell
python -m pytest -v
ruff check .
black --check .
```

L'ultima verifica registrata ha riportato:
- 5 test pytest superati;
- Ruff senza errori;
- Black senza modifiche richieste (28 file invariati).

Questi risultati si riferiscono alla verifica registrata e devono essere ripetuti dopo ulteriori modifiche al codice.

## 10. Criteri di accettazione

Per la presentazione dell'MVP:
- l'applicazione deve avviarsi;
- i flussi principali devono essere verificati manualmente;
- i 5 test automatizzati devono superare;
- Ruff e Black devono terminare senza errori;
- eventuali limitazioni devono essere dichiarate con chiarezza.

---

**Fine del documento**
