# WorkDesk AI – Guida / Útmutató

**Versione / Verzió:** 22 dicembre 2026 / 2026. december 22.  
**Repository:** [Koszika85/workdesk-ai](https://github.com/Koszika85/workdesk-ai) · **Branch:** `main`

> **Documento bilingue:** italiano e ungherese sono affiancati nella stessa tabella, sezione per sezione.  
> **Kétnyelvű dokumentum:** az olasz és a magyar szöveg ugyanabban a táblázatban, közvetlenül egymás mellett található.

---

## 1. Che cos'è WorkDesk AI? / Mi a WorkDesk AI?

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| WorkDesk AI è un'applicazione web per gestire segnalazioni e richieste di supporto interno. Gli utenti creano ticket e ne seguono lo stato; gli operatori gestiscono i ticket assegnati; gli amministratori svolgono attività di supervisione. | A WorkDesk AI belső hibabejelentések és támogatási kérések kezelésére szolgáló webalkalmazás. A felhasználók ticketeket hoznak létre és követik azok állapotát; az operátorok kezelik a hozzájuk rendelt ticketeket; az adminisztrátorok felügyeleti feladatokat látnak el. |
| Il progetto utilizza Python, Flask e SQLite. Le funzioni AI comunicano tramite un'API compatibile con OpenAI; nell'ambiente di sviluppo corrente viene utilizzato Ollama. | A projekt Python, Flask és SQLite technológiákat használ. Az AI-funkciók OpenAI-kompatibilis API-n keresztül működnek; a jelenlegi fejlesztői környezetben az Ollama szolgáltatást használjuk. |

## 2. Registrazione e accesso / Regisztráció és bejelentkezés

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| 1. Aprire la pagina di registrazione.<br>2. Creare un account.<br>3. Accedere dalla pagina di login.<br>4. Utilizzare logout per terminare la sessione. | 1. Nyisd meg a regisztrációs oldalt.<br>2. Hozz létre egy felhasználói fiókot.<br>3. Jelentkezz be a login oldalon.<br>4. A munkamenet lezárásához használd a kijelentkezést. |
| La registrazione pubblica assegna automaticamente il ruolo `member`. L'utente non può scegliere un ruolo privilegiato. | A nyilvános regisztráció automatikusan a `member` szerepkört állítja be. A felhasználó nem választhat magának magasabb jogosultságot. |

## 3. Ruoli e autorizzazioni / Szerepkörök és jogosultságok

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| **`member`** – crea ticket e consulta le proprie segnalazioni.<br><br>**`operator`** – gestisce i ticket assegnati e ne aggiorna lo stato.<br><br>**`administrator`** – accede alle funzioni amministrative e di supervisione.<br><br>**`master_administrator`** – può gestire anche ruoli amministrativi superiori secondo le regole applicative. | **`member`** – ticketet hoz létre, és megtekinti a saját bejelentéseit.<br><br>**`operator`** – kezeli a hozzá rendelt ticketeket, és módosítja azok állapotát.<br><br>**`administrator`** – eléri az adminisztrációs és felügyeleti funkciókat.<br><br>**`master_administrator`** – az alkalmazás szabályai szerint magasabb szintű adminisztrátori szerepköröket is kezelhet. |
| Le autorizzazioni vengono controllate sul server. Nascondere un pulsante nell'interfaccia non è una misura di sicurezza sufficiente. | A jogosultságokat a szerver ellenőrzi. Egy gomb elrejtése a felületen önmagában nem jelent megfelelő biztonsági védelmet. |

## 4. Creazione e classificazione dei ticket / Ticket létrehozása és kategorizálása

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Un utente autenticato crea una segnalazione inserendo titolo e descrizione del problema. | A bejelentkezett felhasználó a probléma címének és leírásának megadásával hozhat létre hibabejelentést. |
| L'AI può proporre una categoria: `hardware`, `software`, `network`, `maintenance`, `administration`, `other`. | Az AI kategóriát javasolhat: `hardware`, `software`, `network`, `maintenance`, `administration`, `other`. |
| L'AI può proporre una priorità: `low`, `normal`, `high`, `urgent`. | Az AI prioritást javasolhat: `low`, `normal`, `high`, `urgent`. |
| Se il servizio AI non è disponibile o restituisce un errore gestibile, è previsto un comportamento di fallback: la creazione del ticket non dipende esclusivamente dal modello. | Ha az AI-szolgáltatás nem érhető el vagy kezelhető hibát ad, az alkalmazás tartalék működésre vált. A ticket létrehozása nem függhet kizárólag az AI-modell elérhetőségétől. |

## 5. Assegnazione automatica / Automatikus operátorkiosztás

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Il sistema preferisce l'operatore con il minor numero di ticket attivi. In caso di parità, favorisce quello assegnato meno recentemente. | A rendszer azt az operátort részesíti előnyben, akinek a legkevesebb aktív ticketje van. Egyenlőség esetén az kapja a ticketet, akinek régebben volt az utolsó kiosztása. |
| Se non ci sono operatori disponibili, il ticket rimane senza assegnatario. | Ha nincs elérhető operátor, a ticket kiosztás nélkül marad. |

## 6. Stati e cronologia / Állapotok és eseménytörténet

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| `open` – ticket aperto.<br>`in_progress` – ticket in lavorazione.<br>`closed` – ticket chiuso. | `open` – nyitott ticket.<br>`in_progress` – folyamatban lévő ticket.<br>`closed` – lezárt ticket. |
| Gli eventi principali, come creazione, assegnazione e aggiornamenti di stato supportati, vengono registrati nella cronologia del ticket. | A rendszer rögzíti a fontos eseményeket, például a létrehozást, a kiosztást és a támogatott állapotváltozásokat. |

## 7. Ricerca e filtri / Keresés és szűrés

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Le pagine di consultazione offrono la ricerca e i filtri disponibili nell'interfaccia per individuare più facilmente i ticket. | A listázó oldalak keresési és szűrési lehetőségeket biztosítanak, hogy a ticketek könnyebben megtalálhatók legyenek. |

## 8. Dashboard e report / Dashboard és riportok

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| La dashboard mostra le statistiche disponibili: totale ticket, aperti, in lavorazione, chiusi, urgenti e ad alta priorità. | A dashboard megjeleníti az elérhető statisztikákat: összes ticket, nyitott, folyamatban lévő, lezárt, sürgős és magas prioritású ticketek. |
| Gli utenti autorizzati possono usare **Scarica il report gestionale** per scaricare un riepilogo Markdown generato dall'applicazione. Non è il report AI personale. | A megfelelő jogosultsággal rendelkező felhasználók a **Scarica il report gestionale** gombbal tölthetik le az alkalmazás által készített Markdown vezetői összesítést. Ez nem azonos a személyes AI-riporttal. |

## 9. Report AI personale / Személyes AI-riport

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Il pulsante **Genera report AI personale** crea un report Markdown basato esclusivamente sui ticket dell'utente autenticato. | A **Genera report AI personale** gomb Markdown-riportot készít, kizárólag a bejelentkezett felhasználó saját ticketjeiből. |
| Il report elabora al massimo 20 ticket, riassume problemi ricorrenti, priorità e stati e viene scaricato come `ai_ticket_report.md`. | A riport legfeljebb 20 ticketet dolgoz fel, összefoglalja a visszatérő problémákat, prioritásokat és állapotokat, majd `ai_ticket_report.md` néven töltődik le. |
| La generazione può richiedere tempo. Dopo il clic il pulsante mostra lo stato di elaborazione e viene disabilitato nel browser per evitare clic ripetuti. È una protezione dell'interfaccia, non un meccanismo server-side di idempotenza o concorrenza. | A generálás időt vehet igénybe. Kattintás után a gomb feldolgozási állapotot jelez, és a böngészőben letiltja az ismételt kattintást. Ez csak felületi védelem, nem szerveroldali idempotencia- vagy párhuzamosság-kezelés. |

## 10. Audit amministrativo / Adminisztrátori auditnapló

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Le operazioni amministrative supportate vengono registrate nell'audit log per mantenere una traccia delle modifiche rilevanti. | A támogatott adminisztratív műveletek bekerülnek az auditnaplóba, így a fontos módosítások visszakövethetők. |

---

# GUIDA TECNICA / TECHNIKAI ÚTMUTATÓ

## 11. Architettura / Architektúra

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Il progetto utilizza il pattern **Application Factory** e i **Blueprint Flask** per separare le aree funzionali. La struttura comprende autenticazione, pagine principali, funzioni AI/ticket, servizi, repository, modelli, template e test. | A projekt az **Application Factory** mintát és a **Flask Blueprint** modulokat használja a funkciók szétválasztására. A struktúra hitelesítési, főoldali, AI/ticket modulokat, service, repository, model, template és teszt rétegeket tartalmaz. |
| Tecnologie principali: Flask, SQLite, Flask-Login, Flask-WTF/CSRFProtect, API AI compatibile con OpenAI, pytest, Ruff, Black e GitHub Actions. | Főbb technológiák: Flask, SQLite, Flask-Login, Flask-WTF/CSRFProtect, OpenAI-kompatibilis AI API, pytest, Ruff, Black és GitHub Actions. |

## 12. Avvio in sviluppo / Fejlesztői indítás

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Aprire PowerShell nella cartella del progetto, attivare l'ambiente virtuale ed eseguire: | Nyiss PowerShellt a projekt könyvtárában, aktiváld a virtuális környezetet, majd futtasd: |
| ` .venv\\Scripts\\Activate.ps1 `<br>`python run.py` | ` .venv\\Scripts\\Activate.ps1 `<br>`python run.py` |
| Aprire nel browser l'indirizzo locale indicato da Flask. Per arrestare il server: `Ctrl+C`. Se il browser mostra una versione precedente, riavviare il server e aggiornare con `Ctrl+F5`. | Nyisd meg a böngészőben a Flask által jelzett helyi címet. A szerver leállítása: `Ctrl+C`. Ha a böngésző a régi változatot mutatja, indítsd újra a szervert, majd frissíts `Ctrl+F5`-tel. |

## 13. Waitress / Waitress indítása

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Per una prova locale con un server WSGI: | Helyi WSGI-próbához: |
| `waitress-serve --host=127.0.0.1 --port=8080 wsgi:app` | `waitress-serve --host=127.0.0.1 --port=8080 wsgi:app` |
| È una configurazione di prova locale. Per la pubblicazione servono anche HTTPS, configurazione di rete, gestione dei segreti e hardening. | Ez helyi tesztelésre szolgál. Nyilvános üzemeltetéshez HTTPS, hálózati konfiguráció, titokkezelés és további szerverhardening szükséges. |

## 14. Configurazione e segreti / Konfiguráció és titkok

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| La configurazione usa variabili d'ambiente e il file locale `.env`. Il file `.env` non deve essere caricato su GitHub; il repository contiene un file di esempio. | A konfiguráció környezeti változókat és a helyi `.env` fájlt használja. A `.env` fájlt nem szabad GitHubra feltölteni; a repository tartalmaz mintafájlt. |
| Non inserire nel codice o nei documenti chiavi API, password, SECRET_KEY effettiva o token. La configurazione controlla la presenza di una chiave segreta valida all'avvio. | Ne tegyél a kódba vagy dokumentációba API-kulcsot, jelszót, tényleges SECRET_KEY értéket vagy tokent. Az alkalmazás induláskor ellenőrzi a titkos kulcs meglétét. |

## 15. Sicurezza / Biztonság

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Misure implementate: hash delle password con Werkzeug; autenticazione e protezione delle route con Flask-Login; autorizzazioni lato server; query SQL parametrizzate; isolamento dei ticket per utente e controlli Anti-IDOR; protezione CSRF dei form; header HTTP di sicurezza; audit log delle operazioni amministrative supportate. | Megvalósított védelmek: jelszóhash-elés Werkzeug segítségével; hitelesítés és route-védelem Flask-Login használatával; szerveroldali jogosultság-ellenőrzés; paraméterezett SQL; felhasználónkénti ticket-adatelkülönítés és Anti-IDOR ellenőrzés; CSRF-védelem; HTTP biztonsági headerek; auditnapló a támogatott adminisztratív műveletekhez. |
| La sicurezza viene verificata anche tramite test automatici, non soltanto tramite l'interfaccia. | A biztonságot automatizált tesztekkel is ellenőrizzük, nem csak a felhasználói felület alapján. |

## 16. Test e qualità / Tesztek és kódminőség

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Eseguire dalla cartella principale del progetto: | A projekt gyökérkönyvtárából futtasd: |
| `python -m pytest -v`<br>`ruff check .`<br>`black --check .`<br>`git diff --check` | `python -m pytest -v`<br>`ruff check .`<br>`black --check .`<br>`git diff --check` |
| Ultimo controllo locale registrato il 22/12/2026: **46 test superati**; Ruff: **All checks passed**; Black: **33 file invariati**; `git diff --check`: nessun errore. | A 2026.12.22-én rögzített legutóbbi helyi ellenőrzés: **46 sikeres teszt**; Ruff: **All checks passed**; Black: **33 fájl változatlan**; `git diff --check`: nincs hiba. |
| Questi sono risultati locali. Non confermano automaticamente il risultato di GitHub Actions per ogni commit. | Ezek helyi futtatási eredmények. Nem bizonyítják automatikusan, hogy minden commit GitHub Actions folyamata is sikeres volt. |

## 17. Stato GitHub / GitHub-állapot

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Il commit `c3bbed3` (`feat: add personal AI ticket report and security headers`) è stato caricato sul branch remoto `main`. Il workflow GitHub Actions relativo a quel commit non è stato confermato al momento della redazione. | A `c3bbed3` commit (`feat: add personal AI ticket report and security headers`) felkerült a távoli `main` ágra. A dokumentum készítésekor az ehhez a commithez tartozó GitHub Actions futás eredményét nem erősítettük meg. |
| Questa guida è stata aggiornata con un commit separato sullo stesso branch. | Ez az útmutató külön dokumentációs commitként került fel ugyanarra az ágra. |

---

# LIMITI E SVILUPPI FUTURI / KORLÁTOK ÉS KÉSŐBBI FEJLESZTÉSEK

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| **Modifica ed eliminazione dei ticket:** il flusso CRUD completo di update/delete non è ancora implementato in tutte le parti richieste. | **Ticket módosítása és törlése:** a teljes CRUD update/delete folyamat még nincs minden szükséges ponton megvalósítva. |
| **JSON strutturato per l'AI:** l'integrazione esplicita di `response_format={"type":"json_object"}` per la classificazione non è ancora completata. | **Strukturált JSON AI-válasz:** a kategorizálásnál a `response_format={"type":"json_object"}` explicit integrációja még nem készült el. |
| **Gestione dei reparti:** la tabella `departments`, il modello e il repository esistono, ma il flusso amministrativo completo non è integrato. La struttura viene mantenuta per sviluppi futuri. | **Részlegkezelés:** a `departments` tábla, modell és repository létezik, de a teljes adminisztrációs folyamat még nincs integrálva. Az adatbázisstruktúrát megtartjuk későbbi fejlesztéshez. |
| **Email:** notifiche e flussi email non fanno parte dell'MVP corrente. | **E-mail:** az e-mailes értesítések és folyamatok nem részei a jelenlegi MVP-nek. |
| **Idempotenza del report:** il pulsante limita i clic ripetuti nel browser, ma non esiste un controllo server-side dedicato. | **A riport idempotenciája:** a gomb a böngészőben akadályozza az ismételt kattintást, de külön szerveroldali védelem nem készült. |

---

# SINTESI PER LA PRESENTAZIONE / BEMUTATÓI ÖSSZEFOGLALÓ

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| WorkDesk AI è un'applicazione web Flask per la gestione dei ticket di supporto interno. Include autenticazione e ruoli, gestione e assegnazione dei ticket, classificazione assistita dall'AI, cronologia degli eventi, ricerca e filtri, dashboard e report Markdown. Il progetto presta attenzione alla modularità, alla sicurezza, ai test automatici e alla qualità del codice. Il report AI personale analizza esclusivamente i ticket dell'utente autenticato. Il CRUD completo di modifica/eliminazione, la gestione completa dei reparti e il JSON strutturato per la classificazione AI restano sviluppi futuri. | A WorkDesk AI egy Flask-alapú webalkalmazás belső támogatási ticketek kezelésére. Tartalmaz hitelesítést és szerepköröket, ticketkezelést és automatikus kiosztást, AI-alapú kategorizálást, eseménytörténetet, keresést és szűrést, dashboardot és Markdown-riportokat. A projekt a modularitásra, biztonságra, automatizált tesztelésre és kódminőségre épít. A személyes AI-riport kizárólag a bejelentkezett felhasználó saját ticketjeit elemzi. A teljes módosítás/törlés CRUD, a részlegkezelés és a strukturált JSON AI-válasz későbbi fejlesztés marad. |

---

**Fine del documento / A dokumentum vége**
