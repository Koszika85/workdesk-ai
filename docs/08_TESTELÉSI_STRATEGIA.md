# WorkDesk AI – Strategia di test

**Ambiente:** Python 3.12, pytest, Flask test client e SQLite temporaneo.

## 1. Obiettivo

Verificare autenticazione, autorizzazioni, isolamento dei dati, gestione delle segnalazioni, assegnazione, audit, protezione CSRF e integrazione AI senza dipendere da chiamate reali al provider durante i test automatici.

## 2. Strumenti

| Strumento | Utilizzo |
|---|---|
| pytest | Test automatici |
| Flask test client | Simulazione richieste HTTP |
| SQLite | Database temporaneo |
| unittest.mock | Simulazione servizi esterni |
| Ruff | Analisi statica |
| Black | Verifica formattazione |

## 3. Ambiente isolato

tests/conftest.py crea un'applicazione tramite create_app() e usa un database temporaneo nella directory tmp_path. Il database di test è separato da data/workdesk.db.

La fixture comune disabilita CSRF per i test applicativi ordinari. tests/test_csrf.py verifica separatamente il comportamento della protezione CSRF reale.

## 4. Organizzazione

La directory tests contiene:
- test_auth.py: registrazione e accesso;
- test_permissions.py: accesso alle route protette;
- test_repository.py: operazioni SQLite e query;
- test_tickets.py: creazione, fallback AI e isolamento ticket;
- test_ai_service.py: validazione e gestione delle risposte AI simulate;
- test_assignment_service.py: assegnazione automatica;
- test_audit_logs.py: registrazioni e accessi amministrativi;
- test_csrf.py: token CSRF;
- test_e2e.py: flusso end-to-end;
- test_models.py: modelli;
- test_text_cleaner.py: pulizia dei testi.

## 5. Ultima verifica disponibile

La verifica locale comunicata il 22 dicembre 2026 ha prodotto:
- python -m pytest -v: **52 test superati**;
- ruff check .: nessun errore;
- black --check .: 36 file invariati;
- git diff --check: nessun errore.

La coverage non è stata ricalcolata dopo l'aggiunta dei sei test di pulizia del testo. Non riportare la precedente percentuale dell'86% come misurazione aggiornata.

## 6. Aree coperte

La suite comprende verifiche per:
- registrazione con ruolo member e password hash;
- login e credenziali errate;
- route protette e autorizzazioni;
- isolamento del dettaglio delle segnalazioni tra member;
- query e operazioni repository;
- creazione ticket e fallback quando AI non è disponibile;
- validazione di categoria, priorità, motivazione e JSON AI;
- assegnazione automatica;
- audit delle modifiche di ruolo;
- protezione CSRF;
- flusso E2E;
- normalizzazione, rimozione caratteri di controllo, limite lunghezza e input non testuali.

La presenza di test su un'area non dimostra copertura esaustiva di ogni combinazione o scenario.

## 7. Esecuzione locale

Dalla directory principale, con .venv attivo:

    python -m pytest -v
    ruff check .
    black --check .
    git diff --check

Per misurare nuovamente la coverage:

    python -m pytest --cov=app --cov-report=term-missing

La nuova misurazione deve essere eseguita dopo gli ultimi cambiamenti e il risultato va registrato con la data.

## 8. CI

.github/workflows/ci.yml esegue pytest, Ruff e Black su push e pull request verso main, usando Python 3.12 e una chiave segreta dedicata ai test.

La configurazione del workflow è presente nel repository. Non dichiarare una specifica esecuzione CI riuscita senza controllarne il risultato su GitHub.

## 9. Verifiche manuali ancora raccomandate

- Registrazione, login e logout nell'interfaccia.
- Modifica dei ruoli con account administrator e master_administrator.
- Creazione ticket con provider AI disponibile e non disponibile.
- Visibilità dei ticket per i diversi ruoli.
- Filtri della pagina operativa.
- Modifica dello stato e cronologia.
- Report gestionale e report AI personale.
- Header HTTP restituiti dall'applicazione.
- Configurazione Ollama o del provider cloud scelto.

## 10. Limiti della suite

I test automatici non sostituiscono le verifiche manuali. Non è documentata una coverage aggiornata dopo gli ultimi test; non sono inoltre coperti in modo esaustivo tutti i casi di concorrenza, invio duplicato, prompt injection e deployment.
