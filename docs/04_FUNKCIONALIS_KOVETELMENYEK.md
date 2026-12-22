# WorkDesk AI – Requisiti funzionali

Questo documento distingue i comportamenti presenti nell'MVP dalle funzionalità non ancora realizzate.

## 1. Autenticazione e ruoli

- Registrazione pubblica con username, e-mail e password; ruolo iniziale member. **Implementato.**
- Login tramite e-mail e password con Flask-Login. **Implementato.**
- Logout tramite POST con protezione CSRF. **Implementato.**
- Hash password tramite Werkzeug. **Implementato.**
- Ruoli member, operator, administrator e master_administrator. **Implementato.**
- Administrator può modificare member/operator; master_administrator può assegnare anche administrator. **Implementato.**
- Un utente non può modificare il proprio ruolo; il ruolo master_administrator non è modificabile tramite la gestione utenti. **Implementato.**

## 2. Segnalazioni

- Creazione con titolo e descrizione; il creatore deriva dalla sessione. **Implementato.**
- Elenco personale e dettaglio; il member può accedere soltanto alle proprie segnalazioni. **Implementato.**
- Interfaccia operativa per operator, administrator e master_administrator. **Implementato.**
- L'interfaccia operativa mostra tutte le segnalazioni; non applica un vincolo alle sole segnalazioni assegnate all'operatore. **Comportamento attuale.**
- Filtri per titolo, stato, priorità, creatore, operatore assegnato e date. **Implementato.**
- Stati open, in_progress e closed. **Implementato.**
- Chiusura con valorizzazione di closed_at e riapertura con azzeramento. **Implementato.**
- Modifica ed eliminazione complete delle segnalazioni. **Non implementate.**

## 3. Assegnazione ed eventi

- Assegnazione automatica tra operatori attivi in base al minor carico. **Implementato.**
- In caso di parità viene considerata la data dell'ultima assegnazione. **Implementato.**
- Registrazione degli eventi created, assigned e status_changed. **Implementato.**
- Se non esistono operatori attivi, la segnalazione resta senza assegnatario. **Implementato.**

## 4. Integrazione AI

- Chiamate AI centralizzate in AIService. **Implementato.**
- Configurazione tramite AI_BASE_URL, AI_MODEL e AI_API_KEY. **Implementato.**
- Provider locale di riferimento Ollama tramite endpoint compatibile OpenAI. **Configurato.**
- Suggerimento di categoria hardware/software/network/maintenance/administration/other. **Implementato.**
- Suggerimento di priorità low/normal/high/urgent. **Implementato.**
- Motivazione in italiano, massimo 30 parole. **Implementato.**
- Validazione della risposta tramite AIAnalysisResult e Pydantic. **Implementato.**
- Pulizia del testo prima dell'invio al modello: titolo massimo 200 caratteri e descrizione massimo 5000. **Implementato per il payload AI; questi limiti non sono applicati ai valori originali salvati dal backend.**
- In caso di errore AI, creazione con categoria non definita, priorità normal e motivazione assente. **Implementato.**
- Report AI personale in Markdown, basato al massimo sulle 20 segnalazioni più recenti dell'utente. **Implementato.**
- Riepilogo AI alla chiusura e routing AI verso reparti/responsabili. **Non implementati.**

## 5. Dashboard e report

- Dashboard con statistiche aggregate per ruoli operativi e amministrativi. **Implementato.**
- Report gestionale statico in Markdown. **Implementato.**
- Report AI personale sulle segnalazioni dell'utente autenticato. **Implementato.**

## 6. Amministrazione

- Elenco utenti senza esposizione di password_hash. **Implementato.**
- Modifica dei ruoli secondo la gerarchia prevista. **Implementato.**
- Pagina /admin/audit-logs. **Implementato.**
- Registrazione in audit_logs delle modifiche riuscite dei ruoli. **Implementato.**
- Audit completo di tutte le operazioni amministrative. **Non implementato.**
- Gestione completa dei reparti tramite interfaccia. **Non implementata.**

## 7. Database e architettura

- SQLite con tabelle users, departments, tickets, ticket_events e audit_logs. **Implementato.**
- Query parametrizzate nel livello Repository. **Implementato.**
- Application Factory create_app(). **Implementato.**
- Blueprint auth, main, tickets e admin. **Implementato.**
- Separazione tra route, servizi, repository e database. **Implementato.**

## 8. Obiettivo temporale

La configurazione definisce DEFAULT_TICKET_TARGET_HOURS = 8 e lo schema contiene target_at. Tuttavia TicketService.create_ticket() non calcola né salva tale valore. **Il target di 8 ore non è ancora applicato nel flusso corrente.**

## 9. Sicurezza

- CSRFProtect globale e token nei moduli POST. **Implementato.**
- Header X-Content-Type-Options, X-Frame-Options, Referrer-Policy e Permissions-Policy. **Implementato.**
- Content Security Policy. **Non configurata.**
- Disabilitazione del pulsante di invio via JavaScript. **Implementata lato client; non è idempotenza server-side.**
- Pulizia dei testi e istruzioni anti-prompt-injection. **Misure di riduzione del rischio, non protezione completa.**

## 10. Test

La verifica locale comunicata il 22 dicembre 2026 ha riportato 52 test superati, Ruff superato, Black con 36 file invariati e git diff --check senza errori. La coverage non è stata ricalcolata dopo gli ultimi test.
