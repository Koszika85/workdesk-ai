# WorkDesk AI – Guida / Útmutató

**Versione / Verzió:** 22 dicembre 2026 / 2026. december 22.  
**Repository:** [Koszika85/workdesk-ai](https://github.com/Koszika85/workdesk-ai) · **Branch:** `main`

> **Documento bilingue:** italiano e ungherese sono affiancati nella stessa tabella, sezione per sezione.  
> **Kétnyelvű dokumentum:** az olasz és a magyar szöveg ugyanabban a táblázatban, közvetlenül egymás mellett található.

---

## 1. Che cos'è WorkDesk AI? / Mi a WorkDesk AI?

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| WorkDesk AI è un'applicazione web per gestire segnalazioni e richieste di supporto interno. Gli utenti creano ticket e ne seguono lo stato; gli operatori gestiscono le segnalazioni; gli amministratori svolgono attività di supervisione. | A WorkDesk AI belső hibabejelentések és támogatási kérések kezelésére szolgáló webalkalmazás. A felhasználók ticketeket hoznak létre és követik azok állapotát; az operátorok kezelik a bejelentéseket; az adminisztrátorok felügyeleti feladatokat látnak el. |
| Il progetto è sviluppato con Python, Flask e SQLite. Le funzioni AI utilizzano un'API compatibile con OpenAI; nell'ambiente locale di riferimento il provider configurato è Ollama. | A projekt Python, Flask és SQLite használatával készült. Az AI-funkciók OpenAI-kompatibilis API-n keresztül működnek; a helyi referencia-környezetben az Ollama a beállított szolgáltató. |

## 2. Registrazione e accesso / Regisztráció és bejelentkezés

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| 1. Aprire la pagina di registrazione.<br>2. Creare un account.<br>3. Accedere dalla pagina di login.<br>4. Utilizzare logout per terminare la sessione. | 1. Nyisd meg a regisztrációs oldalt.<br>2. Hozz létre egy felhasználói fiókot.<br>3. Jelentkezz be a login oldalon.<br>4. A munkamenet lezárásához használd a kijelentkezést. |
| La registrazione pubblica assegna automaticamente il ruolo `member`. L'utente non può scegliere un ruolo amministrativo. | A nyilvános regisztráció automatikusan a `member` szerepkört állítja be. A felhasználó nem választhat magának adminisztrátori jogosultságot. |

## 3. Ruoli e autorizzazioni / Szerepkörök és jogosultságok

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| **`member`** – crea ticket e consulta le proprie segnalazioni.<br><br>**`operator`** – accede alla pagina di gestione e può consultare e aggiornare le segnalazioni disponibili.<br><br>**`administrator`** – accede alle funzioni amministrative disponibili e alla gestione dei ticket.<br><br>**`master_administrator`** – dispone delle autorizzazioni amministrative più ampie previste dall'applicazione. | **`member`** – ticketet hoz létre, és megtekinti a saját bejelentéseit.<br><br>**`operator`** – eléri a kezelőoldalt, ahol megtekintheti és módosíthatja a rendelkezésre álló bejelentéseket.<br><br>**`administrator`** – eléri a rendelkezésre álló adminisztrációs funkciókat és a ticketkezelést.<br><br>**`master_administrator`** – az alkalmazásban meghatározott legmagasabb adminisztrátori jogosultságokkal rendelkezik. |
| Gli operatori e gli amministratori autorizzati visualizzano tutti i ticket nella pagina `/tickets/manage`; la versione attuale non limita gli operatori ai soli ticket assegnati personalmente. | A jogosult operátorok és adminisztrátorok a `/tickets/manage` oldalon az összes ticketet látják; a jelenlegi verzió nem korlátozza az operátorokat kizárólag a saját magukhoz rendelt ticketekre. |
| Un administrator può modificare i ruoli member e operator. Il master_administrator può gestire anche il ruolo administrator, ma non può modificare il ruolo master_administrator. Nessun utente può modificare il proprio ruolo. | Az administrator a member és operator szerepköröket módosíthatja. A master_administrator az administrator szerepkört is kezelheti, de a master_administrator szerepkört nem módosíthatja. Egyik felhasználó sem módosíthatja a saját szerepkörét. |

## 4. Creazione e classificazione dei ticket / Ticket létrehozása és kategorizálása

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Un utente autenticato crea una segnalazione inserendo il titolo e la descrizione del problema. | A bejelentkezett felhasználó a probléma címének és leírásának megadásával hozhat létre hibabejelentést. |
| L'AI può proporre una categoria: `hardware`, `software`, `network`, `maintenance`, `administration` oppure `other`. | Az AI kategóriát javasolhat: `hardware`, `software`, `network`, `maintenance`, `administration` vagy `other`. |
| L'AI può proporre una priorità: `low`, `normal`, `high` oppure `urgent`. La spiegazione generata è limitata a 30 parole. | Az AI prioritást javasolhat: `low`, `normal`, `high` vagy `urgent`. A generált indoklás legfeljebb 30 szóból állhat. |
| Prima dell'invio al modello, il testo viene normalizzato e ripulito. Il titolo inviato all'AI è limitato a 200 caratteri e la descrizione a 5000 caratteri. Il testo originale salvato nel database non viene modificato da questa pulizia. | A modellnek küldés előtt a szöveg normalizáláson és tisztításon megy keresztül. Az AI-nak küldött cím legfeljebb 200, a leírás legfeljebb 5000 karakter. Az adatbázisban tárolt eredeti szöveget ez a tisztítás nem módosítja. |
| La risposta di classificazione viene verificata con Pydantic: categorie e priorità devono appartenere ai valori consentiti e la spiegazione deve essere valida. Se l'AI non è disponibile o restituisce dati non validi, il ticket può essere creato con priorità normale e senza categoria AI. | A kategorizálási választ a Pydantic ellenőrzi: a kategóriának és a prioritásnak az engedélyezett értékek közé kell tartoznia, az indoklásnak pedig érvényesnek kell lennie. Ha az AI nem érhető el vagy érvénytelen adatot ad vissza, a ticket normál prioritással, AI-kategória nélkül is létrejöhet. |

## 5. Assegnazione automatica / Automatikus operátorkiosztás

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Il sistema assegna il ticket all'operatore attivo con il minor numero di ticket non chiusi. In caso di parità, preferisce quello con l'assegnazione meno recente. | A rendszer annak az aktív operátornak osztja ki a ticketet, akinek a legkevesebb le nem zárt ticketje van. Egyenlőség esetén az kapja, akinek régebben volt az utolsó kiosztása. |
| Se non ci sono operatori attivi disponibili, il ticket rimane senza assegnatario. | Ha nincs elérhető aktív operátor, a ticket kiosztás nélkül marad. |

## 6. Stati e cronologia / Állapotok és eseménytörténet

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| `open` – ticket aperto.<br>`in_progress` – ticket in lavorazione.<br>`closed` – ticket chiuso. | `open` – nyitott ticket.<br>`in_progress` – folyamatban lévő ticket.<br>`closed` – lezárt ticket. |
| Gli eventi principali, come la creazione, l'assegnazione e i cambiamenti di stato, vengono registrati nella cronologia del ticket. | A rendszer rögzíti a fontos eseményeket, például a létrehozást, a kiosztást és az állapotváltozásokat. |

## 7. Ricerca e filtri / Keresés és szűrés

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| La pagina di gestione consente di filtrare i ticket per testo del titolo, stato, priorità, creatore, operatore assegnato e intervallo di date. | A kezelőoldalon a ticketek címszöveg, állapot, prioritás, létrehozó, kijelölt operátor és dátumtartomány szerint szűrhetők. |

## 8. Dashboard e report / Dashboard és riportok

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| La dashboard degli utenti autorizzati mostra le statistiche disponibili: totale ticket, aperti, in lavorazione, chiusi, urgenti e ad alta priorità. | A jogosult felhasználók dashboardja megjeleníti az elérhető statisztikákat: összes ticket, nyitott, folyamatban lévő, lezárt, sürgős és magas prioritású ticketek. |
| Gli operatori e gli amministratori possono usare **Scarica il report gestionale** per scaricare un riepilogo statico in formato Markdown. | Az operátorok és adminisztrátorok a **Scarica il report gestionale** gombbal tölthetnek le egy statikus Markdown-összesítést. |

## 9. Report AI personale / Személyes AI-riport

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Il pulsante **Genera report AI personale** crea un report Markdown basato esclusivamente sui ticket dell'utente autenticato. | A **Genera report AI personale** gomb Markdown-riportot készít, kizárólag a bejelentkezett felhasználó saját ticketjeiből. |
| Il report elabora al massimo i 20 ticket più recenti, riassume problemi ricorrenti, priorità e stati e viene scaricato come `ai_ticket_report.md`. | A riport legfeljebb a 20 legutóbbi ticketet dolgozza fel, összefoglalja a visszatérő problémákat, prioritásokat és állapotokat, majd `ai_ticket_report.md` néven tölthető le. |
| Durante la generazione il pulsante indica che l'elaborazione è in corso e viene temporaneamente disabilitato. Questo comportamento è gestito dal browser e non costituisce una protezione server-side contro richieste duplicate. | A generálás közben a gomb jelzi a feldolgozást, és átmenetileg letiltja az újabb kattintást. Ez böngészőoldali működés, nem jelent szerveroldali védelmet az ismételt kérések ellen. |

## 10. Audit amministrativo / Adminisztrátori auditnapló

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Le modifiche riuscite dei ruoli utente vengono registrate nell'audit log e possono essere consultate dagli amministratori autorizzati. | A sikeres felhasználói szerepkör-módosítások bekerülnek az auditnaplóba, amelyet a jogosult adminisztrátorok megtekinthetnek. |
| L'audit log attuale non registra ancora tutte le operazioni amministrative dell'applicazione. | A jelenlegi auditnapló még nem rögzíti az alkalmazás összes adminisztratív műveletét. |

---

# NOTE TECNICHE / TECHNIKAI ÁTTEKINTÉS

## 11. Struttura dell'applicazione / Az alkalmazás felépítése

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Il progetto utilizza **Application Factory** e quattro **Blueprint Flask**: auth, main, tickets e admin. La logica è suddivisa tra route, servizi, repository, modelli, template e test. | A projekt **Application Factory** mintát és négy **Flask Blueprintet** használ: auth, main, tickets és admin. A logika route-okra, service-ekre, repository-kra, modellekre, sablonokra és tesztekre oszlik. |
| Tecnologie principali: Python 3.12, Flask, SQLite, Flask-Login, Flask-WTF, Pydantic, pytest, pytest-cov, Ruff e Black. Le funzioni AI utilizzano un'API compatibile con OpenAI. | Főbb technológiák: Python 3.12, Flask, SQLite, Flask-Login, Flask-WTF, Pydantic, pytest, pytest-cov, Ruff és Black. Az AI-funkciók OpenAI-kompatibilis API-t használnak. |

## 12. Installazione e avvio / Telepítés és indítás

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Creare e attivare un ambiente virtuale nella cartella del progetto, quindi installare le dipendenze con `python -m pip install -r requirements.txt`. | Hozz létre és aktiválj virtuális környezetet a projekt könyvtárában, majd telepítsd a függőségeket a `python -m pip install -r requirements.txt` paranccsal. |
| In PowerShell, attivare l'ambiente con `.venv\\Scripts\\Activate.ps1`. Per l'avvio di sviluppo eseguire `python run.py`. | PowerShellben a környezet aktiválása: `.venv\\Scripts\\Activate.ps1`. Fejlesztői indításhoz futtasd a `python run.py` parancsot. |
| Per avviare tramite Waitress: `waitress-serve --host=127.0.0.1 --port=8080 wsgi:app`. La verifica locale con Waitress non equivale a un deployment in produzione. | Waitress használatával történő indítás: `waitress-serve --host=127.0.0.1 --port=8080 wsgi:app`. A helyi Waitress-indítás ellenőrzése önmagában nem jelent éles üzemi telepítést. |
| Aprire nel browser l'indirizzo locale configurato. Per arrestare il server: `Ctrl+C`. | Nyisd meg a böngészőben a beállított helyi címet. A szerver leállítása: `Ctrl+C`. |

## 13. Configurazione / Konfiguráció

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| La configurazione utilizza variabili d'ambiente e un file locale `.env`. `SECRET_KEY` è obbligatoria e deve contenere almeno 32 caratteri. Il database predefinito è `data/workdesk.db`; il percorso può essere modificato tramite `DATABASE_PATH`. | A konfiguráció környezeti változókat és egy helyi `.env` fájlt használ. A `SECRET_KEY` kötelező, és legalább 32 karakterből kell állnia. Az alapértelmezett adatbázis a `data/workdesk.db`; az útvonal a `DATABASE_PATH` változóval módosítható. |
| I parametri AI principali sono `AI_BASE_URL`, `AI_MODEL` e `AI_API_KEY`. Il file `.env` contiene valori riservati e non deve essere caricato su GitHub. | A fő AI-beállítások: `AI_BASE_URL`, `AI_MODEL` és `AI_API_KEY`. A `.env` bizalmas értékeket tartalmaz, ezért nem szabad GitHubra feltölteni. |
| Non inserire nel codice o nei documenti chiavi API, password o token reali. | Ne helyezz el a kódban vagy a dokumentációban valódi API-kulcsokat, jelszavakat vagy tokeneket. |

## 14. Sicurezza e protezione dei dati / Biztonság és adatvédelem

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| L'applicazione utilizza hash delle password, autenticazione, controlli dei ruoli lato server, query SQL parametrizzate e protezione CSRF dei moduli POST. | Az alkalmazás hash-elt jelszavakat, hitelesítést, szerveroldali szerepkör-ellenőrzést, paraméterezett SQL-lekérdezéseket és CSRF-védelmet használ a POST űrlapokon. |
| I membri possono consultare soltanto i propri ticket nell'elenco personale e nel dettaglio. Gli operatori autorizzati e gli amministratori possono consultare la pagina generale di gestione. | A member felhasználók a saját listájukban és a részleteknél csak a saját ticketjeiket tekinthetik meg. A jogosult operátorok és adminisztrátorok az általános kezelőoldalt is elérhetik. |
| Sono configurati gli header HTTP X-Content-Type-Options, X-Frame-Options, Referrer-Policy e Permissions-Policy. Non è ancora configurata una Content Security Policy (CSP). | Be vannak állítva az X-Content-Type-Options, X-Frame-Options, Referrer-Policy és Permissions-Policy HTTP-headerek. Content Security Policy (CSP) még nincs beállítva. |
| La pulizia del testo e le istruzioni dei prompt riducono alcuni rischi, ma non garantiscono una protezione completa contro prompt injection. | A szövegtisztítás és a promptok utasításai csökkentenek bizonyos kockázatokat, de nem garantálnak teljes védelmet a prompt injection ellen. |

## 15. Test e qualità del codice / Tesztelés és kódminőség

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Eseguire i comandi dalla cartella principale del progetto: | A parancsokat a projekt gyökérkönyvtárából futtasd: |
| `python -m pytest -v --cov=app --cov-report=term-missing`<br>`ruff check .`<br>`black --check .` | `python -m pytest -v --cov=app --cov-report=term-missing`<br>`ruff check .`<br>`black --check .` |
| Verifica CI del 22/12/2026: **66 test superati**, copertura complessiva **93%**; Ruff: **All checks passed**; Black: **37 file invariati**. La pipeline GitHub Actions è terminata con esito positivo. | A 2026.12.22-i CI-ellenőrzés eredménye: **66 sikeres teszt**, összesített lefedettség **93%**; Ruff: **All checks passed**; Black: **37 fájl változatlan**. A GitHub Actions folyamat sikeresen befejeződött. |
| La copertura viene calcolata automaticamente dalla pipeline CI tramite pytest-cov. Il 100% non è un obiettivo obbligatorio: è più importante verificare i flussi e i controlli di sicurezza rilevanti. | A coverage mérése automatikusan történik a CI-folyamatban, pytest-cov segítségével. A 100% nem kötelező cél; fontosabb a lényeges működési folyamatok és biztonsági ellenőrzések tesztelése. |

---

# FUNZIONI DA COMPLETARE / KÉSŐBBI FEJLESZTÉSEK

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| La modifica e l'eliminazione complete dei ticket non fanno ancora parte della versione attuale. | A ticketek teljes körű módosítása és törlése még nem része a jelenlegi verziónak. |
| La tabella `departments`, il modello e il repository sono presenti, ma manca un'interfaccia amministrativa completa per gestire i reparti. La struttura viene conservata per sviluppi futuri. | A `departments` tábla, a modell és a repository már létezik, de a részlegek teljes körű adminisztratív kezelésére szolgáló felület még hiányzik. Az adatbázisstruktúrát megtartjuk későbbi fejlesztéshez. |
| Il valore di configurazione `DEFAULT_TICKET_TARGET_HOURS = 8` è presente, ma il servizio di creazione non calcola e non salva ancora `target_at`. | A `DEFAULT_TICKET_TARGET_HOURS = 8` konfigurációs érték létezik, de a létrehozási szolgáltatás még nem számolja ki és nem menti a `target_at` mezőt. |
| L'audit log può essere esteso ad altre operazioni amministrative. Sono inoltre possibili una protezione server-side contro richieste duplicate e una Content Security Policy. | Az auditnapló további adminisztratív műveletekkel bővíthető. További fejlesztés lehet a szerveroldali védelem az ismételt kérések ellen, valamint a Content Security Policy beállítása. |
| Le notifiche e i flussi email, le integrazioni esterne e l'instradamento AI basato sui reparti non fanno parte dell'MVP attuale. | Az e-mailes értesítések és folyamatok, a külső integrációk, valamint a részlegek alapján történő AI-irányítás nem részei a jelenlegi MVP-nek. |

---

# SINTESI PER LA PRESENTAZIONE / BEMUTATÓI ÖSSZEFOGLALÓ

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| WorkDesk AI è un'applicazione web Flask per la gestione dei ticket di supporto interno. Include registrazione e accesso, ruoli utente, creazione e assegnazione automatica dei ticket, classificazione assistita dall'AI con validazione Pydantic, cronologia degli eventi, ricerca e filtri, dashboard e report. Il progetto utilizza una struttura modulare, un database SQLite e una suite di 66 test automatici con copertura del 93%. | A WorkDesk AI egy Flask-alapú webalkalmazás belső támogatási ticketek kezelésére. Tartalmaz regisztrációt és bejelentkezést, felhasználói szerepköröket, ticketlétrehozást és automatikus kiosztást, Pydantic-validálással támogatott AI-kategorizálást, eseménytörténetet, keresést és szűrést, dashboardot és riportokat. A projekt moduláris felépítést, SQLite-adatbázist és 66 automatizált tesztet használ, 93%-os lefedettséggel. |

---

**Fine del documento / A dokumentum vége**
