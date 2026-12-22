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
| Il progetto è sviluppato con Python, Flask e SQLite. Le funzioni AI utilizzano un'API compatibile con OpenAI; nell'ambiente attuale il provider configurato è Ollama. | A projekt Python, Flask és SQLite használatával készült. Az AI-funkciók OpenAI-kompatibilis API-n keresztül működnek; a jelenlegi környezetben az Ollama a beállított szolgáltató. |

## 2. Registrazione e accesso / Regisztráció és bejelentkezés

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| 1. Aprire la pagina di registrazione.<br>2. Creare un account.<br>3. Accedere dalla pagina di login.<br>4. Utilizzare logout per terminare la sessione. | 1. Nyisd meg a regisztrációs oldalt.<br>2. Hozz létre egy felhasználói fiókot.<br>3. Jelentkezz be a login oldalon.<br>4. A munkamenet lezárásához használd a kijelentkezést. |
| La registrazione pubblica assegna automaticamente il ruolo `member`. L'utente non può scegliere un ruolo amministrativo. | A nyilvános regisztráció automatikusan a `member` szerepkört állítja be. A felhasználó nem választhat magának adminisztrátori jogosultságot. |

## 3. Ruoli e autorizzazioni / Szerepkörök és jogosultságok

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| **`member`** – crea ticket e consulta le proprie segnalazioni.<br><br>**`operator`** – gestisce i ticket assegnati e ne aggiorna lo stato.<br><br>**`administrator`** – accede alle funzioni amministrative disponibili.<br><br>**`master_administrator`** – dispone delle autorizzazioni amministrative più ampie previste dall'applicazione. | **`member`** – ticketet hoz létre, és megtekinti a saját bejelentéseit.<br><br>**`operator`** – kezeli a hozzá rendelt ticketeket, és módosítja azok állapotát.<br><br>**`administrator`** – eléri az alkalmazásban rendelkezésre álló adminisztrációs funkciókat.<br><br>**`master_administrator`** – az alkalmazásban meghatározott legmagasabb adminisztrátori jogosultságokkal rendelkezik. |
| Le autorizzazioni vengono verificate dall'applicazione sul server. | A jogosultságokat az alkalmazás szerveroldalon ellenőrzi. |

## 4. Creazione e classificazione dei ticket / Ticket létrehozása és kategorizálása

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Un utente autenticato crea una segnalazione inserendo il titolo e la descrizione del problema. | A bejelentkezett felhasználó a probléma címének és leírásának megadásával hozhat létre hibabejelentést. |
| L'AI può proporre una categoria: `hardware`, `software`, `network`, `maintenance`, `administration`, `other`. | Az AI kategóriát javasolhat: `hardware`, `software`, `network`, `maintenance`, `administration`, `other`. |
| L'AI può proporre una priorità: `low`, `normal`, `high`, `urgent`. | Az AI prioritást javasolhat: `low`, `normal`, `high`, `urgent`. |
| Se il servizio AI non è disponibile, l'applicazione prevede un comportamento alternativo per non dipendere esclusivamente dal modello. | Ha az AI-szolgáltatás nem érhető el, az alkalmazás tartalék működést használ, így a ticketkezelés nem függ kizárólag a modelltől. |

## 5. Assegnazione automatica / Automatikus operátorkiosztás

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Il sistema assegna il ticket all'operatore con il minor numero di ticket attivi. In caso di parità, preferisce quello assegnato meno recentemente. | A rendszer annak az operátornak osztja ki a ticketet, akinek a legkevesebb aktív ticketje van. Egyenlőség esetén az kapja, akinek régebben volt az utolsó kiosztása. |
| Se non ci sono operatori disponibili, il ticket rimane senza assegnatario. | Ha nincs elérhető operátor, a ticket kiosztás nélkül marad. |

## 6. Stati e cronologia / Állapotok és eseménytörténet

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| `open` – ticket aperto.<br>`in_progress` – ticket in lavorazione.<br>`closed` – ticket chiuso. | `open` – nyitott ticket.<br>`in_progress` – folyamatban lévő ticket.<br>`closed` – lezárt ticket. |
| Gli eventi principali, come la creazione, l'assegnazione e i cambiamenti di stato supportati, vengono registrati nella cronologia del ticket. | A rendszer rögzíti a fontos eseményeket, például a létrehozást, a kiosztást és a támogatott állapotváltozásokat. |

## 7. Ricerca e filtri / Keresés és szűrés

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Le pagine di consultazione offrono la ricerca e i filtri disponibili per individuare più facilmente i ticket. | A listázó oldalak keresési és szűrési lehetőségeket biztosítanak, hogy a ticketek könnyebben megtalálhatók legyenek. |

## 8. Dashboard e report / Dashboard és riportok

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| La dashboard mostra le statistiche disponibili: totale ticket, aperti, in lavorazione, chiusi, urgenti e ad alta priorità. | A dashboard megjeleníti az elérhető statisztikákat: összes ticket, nyitott, folyamatban lévő, lezárt, sürgős és magas prioritású ticketek. |
| Gli utenti autorizzati possono usare **Scarica il report gestionale** per scaricare un riepilogo in formato Markdown generato dall'applicazione. | A megfelelő jogosultsággal rendelkező felhasználók a **Scarica il report gestionale** gombbal tölthetik le az alkalmazás által készített Markdown-összesítést. |

## 9. Report AI personale / Személyes AI-riport

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Il pulsante **Genera report AI personale** crea un report Markdown basato esclusivamente sui ticket dell'utente autenticato. | A **Genera report AI personale** gomb Markdown-riportot készít, kizárólag a bejelentkezett felhasználó saját ticketjeiből. |
| Il report elabora al massimo 20 ticket, riassume i problemi ricorrenti, le priorità e gli stati e viene scaricato come `ai_ticket_report.md`. | A riport legfeljebb 20 ticketet dolgoz fel, összefoglalja a visszatérő problémákat, prioritásokat és állapotokat, majd `ai_ticket_report.md` néven töltődik le. |
| Durante la generazione il pulsante mostra che l'elaborazione è in corso e viene temporaneamente disabilitato. | A generálás közben a gomb jelzi a feldolgozást, és átmenetileg letiltja az újabb kattintást. |

## 10. Audit amministrativo / Adminisztrátori auditnapló

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Le operazioni amministrative supportate vengono registrate nell'audit log per consentire di consultare le modifiche rilevanti. | A támogatott adminisztratív műveletek bekerülnek az auditnaplóba, így a fontos módosítások visszakövethetők. |

---

# NOTE TECNICHE / TECHNIKAI ÁTTEKINTÉS

## 11. Struttura dell'applicazione / Az alkalmazás felépítése

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Il progetto utilizza **Application Factory** e **Blueprint Flask** per organizzare le diverse aree dell'applicazione. Il codice è suddiviso in moduli con responsabilità distinte, ad esempio autenticazione, ticket, servizi, accesso ai dati, template e test. | A projekt **Application Factory** mintát és **Flask Blueprint** modulokat használ az alkalmazás különböző részeinek rendezésére. A kód elkülönített feladatú modulokra oszlik, például hitelesítésre, ticketkezelésre, szolgáltatásokra, adatelérésre, sablonokra és tesztekre. |
| Tecnologie principali: Python, Flask, SQLite, Flask-Login, Flask-WTF, pytest, Ruff e Black. Per le funzioni AI viene utilizzata un'API compatibile con OpenAI. | Főbb technológiák: Python, Flask, SQLite, Flask-Login, Flask-WTF, pytest, Ruff és Black. Az AI-funkciók OpenAI-kompatibilis API-t használnak. |

## 12. Avvio in ambiente di sviluppo / Indítás fejlesztői környezetben

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Aprire PowerShell nella cartella del progetto, attivare l'ambiente virtuale ed eseguire `python run.py`. | Nyiss PowerShellt a projekt könyvtárában, aktiváld a virtuális környezetet, majd futtasd a `python run.py` parancsot. |
| Per attivare l'ambiente virtuale in PowerShell: `.venv\\Scripts\\Activate.ps1`. | A virtuális környezet aktiválása PowerShellben: `.venv\\Scripts\\Activate.ps1`. |
| Aprire nel browser l'indirizzo locale indicato da Flask. Per arrestare il server: `Ctrl+C`. | Nyisd meg a böngészőben a Flask által jelzett helyi címet. A szerver leállítása: `Ctrl+C`. |

## 13. Configurazione / Konfiguráció

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| La configurazione utilizza variabili d'ambiente e un file locale `.env`. Il file `.env` contiene valori riservati e non deve essere caricato su GitHub. Il repository include un file di esempio. | A konfiguráció környezeti változókat és egy helyi `.env` fájlt használ. A `.env` bizalmas értékeket tartalmaz, ezért nem szabad GitHubra feltölteni. A repository tartalmaz egy mintafájlt. |
| Non inserire nel codice o nei documenti chiavi API, password o token reali. | Ne helyezz el a kódban vagy a dokumentációban valódi API-kulcsokat, jelszavakat vagy tokeneket. |

## 14. Sicurezza e protezione dei dati / Biztonság és adatvédelem

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| L'applicazione utilizza password protette tramite hash, autenticazione, controlli dei ruoli, query SQL parametrizzate e protezione CSRF dei moduli. Gli utenti possono accedere soltanto ai ticket consentiti dal proprio account e ruolo. | Az alkalmazás hash-elt jelszavakat, hitelesítést, szerepkör-ellenőrzést, paraméterezett SQL-lekérdezéseket és CSRF-védelmet használ. A felhasználók csak a fiókjuk és szerepkörük szerint engedélyezett ticketekhez férhetnek hozzá. |
| Sono inoltre configurati header HTTP di sicurezza e la registrazione delle operazioni amministrative supportate. | Az alkalmazás biztonsági HTTP-headereket is beállít, és naplózza a támogatott adminisztratív műveleteket. |

## 15. Test e qualità del codice / Tesztelés és kódminőség

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Per eseguire i test e i controlli dalla cartella principale del progetto: | A tesztek és ellenőrzések futtatása a projekt gyökérkönyvtárából: |
| `python -m pytest -v`<br>`ruff check .`<br>`black --check .` | `python -m pytest -v`<br>`ruff check .`<br>`black --check .` |
| Ultimo controllo locale registrato il 22/12/2026: **46 test superati**; Ruff: **All checks passed**; Black: **33 file invariati**. | A 2026.12.22-én rögzített legutóbbi helyi ellenőrzés: **46 sikeres teszt**; Ruff: **All checks passed**; Black: **33 fájl változatlan**. |
| I risultati indicano lo stato dei controlli eseguiti localmente in quella data. | Az eredmények az adott napon helyben lefuttatott ellenőrzések állapotát mutatják. |

---

# FUNZIONI DA COMPLETARE / KÉSŐBBI FEJLESZTÉSEK

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| Alcune funzioni possono essere ampliate in una versione successiva: modifica ed eliminazione complete dei ticket, gestione amministrativa dei reparti e ulteriori miglioramenti della classificazione AI. | Néhány funkció egy későbbi verzióban bővíthető: a ticketek teljes körű módosítása és törlése, a részlegek adminisztratív kezelése, valamint az AI-kategorizálás további fejlesztése. |
| La tabella `departments`, il modello e il repository sono già presenti, ma la gestione completa dei reparti non è ancora disponibile nell'interfaccia. La struttura viene conservata per sviluppi futuri. | A `departments` tábla, modell és repository már létezik, de a részlegek teljes körű kezelése még nem érhető el a felületen. Az adatbázisstruktúrát megtartjuk későbbi fejlesztéshez. |
| Le notifiche e i flussi email non fanno parte della versione attuale. | Az e-mailes értesítések és folyamatok nem részei a jelenlegi verziónak. |

---

# SINTESI PER LA PRESENTAZIONE / BEMUTATÓI ÖSSZEFOGLALÓ

| Italiano 🇮🇹 | Magyar 🇭🇺 |
|---|---|
| WorkDesk AI è un'applicazione web Flask per la gestione dei ticket di supporto interno. Include registrazione e accesso, ruoli utente, creazione e assegnazione dei ticket, classificazione assistita dall'AI, cronologia degli eventi, ricerca, dashboard e report. Il progetto utilizza una struttura modulare, un database SQLite e test automatici. | A WorkDesk AI egy Flask-alapú webalkalmazás belső támogatási ticketek kezelésére. Tartalmaz regisztrációt és bejelentkezést, felhasználói szerepköröket, ticketlétrehozást és -kiosztást, AI-alapú kategorizálást, eseménytörténetet, keresést, dashboardot és riportokat. A projekt moduláris felépítést, SQLite-adatbázist és automatizált teszteket használ. |

---

**Fine del documento / A dokumentum vége**
