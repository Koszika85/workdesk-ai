# WorkDesk AI – Guida utente e guida tecnica / Felhasználói és technikai útmutató

**Versione:** 22 dicembre 2026  
**Repository:** [Koszika85/workdesk-ai](https://github.com/Koszika85/workdesk-ai)  
**Branch:** `main`

Questo documento è bilingue: ogni sezione è presentata prima in italiano e poi in ungherese. Descrive lo stato effettivo del progetto al 22/12/2026. Le funzionalità non ancora implementate sono indicate esplicitamente.

Ez a dokumentum kétnyelvű: minden fejezet először olaszul, majd magyarul olvasható. A projekt 2026.12.22-i tényleges állapotát írja le. A még el nem készült funkciókat külön jelöli.

---

# PARTE I – GUIDA UTENTE (ITALIANO)

## 1. Che cos'è WorkDesk AI?

WorkDesk AI è un'applicazione web per la gestione delle segnalazioni e delle richieste di supporto interno. Gli utenti possono creare ticket, consultare lo stato delle proprie segnalazioni e ricevere una classificazione assistita dall'intelligenza artificiale. Gli operatori gestiscono i ticket assegnati; gli amministratori dispongono di funzioni di supervisione.

L'applicazione è realizzata con Python, Flask e SQLite. Le funzioni AI utilizzano un servizio compatibile con l'API OpenAI; nella configurazione di sviluppo corrente il provider è Ollama.

## 2. Registrazione e accesso

1. Aprire la pagina di registrazione.
2. Creare un account con le credenziali richieste.
3. Accedere dalla pagina di login.
4. Per terminare la sessione, utilizzare il comando di logout.

La registrazione pubblica assegna il ruolo predefinito `member`. L'utente non può scegliere autonomamente un ruolo privilegiato.

## 3. Ruoli e autorizzazioni

| Ruolo | Funzioni principali |
|---|---|
| `member` | Crea ticket e consulta le proprie segnalazioni e i relativi dettagli. |
| `operator` | Gestisce i ticket assegnati e aggiorna il loro stato. |
| `administrator` | Accede alle funzioni amministrative e alla supervisione previste dall'applicazione. |
| `master_administrator` | Gestisce anche le assegnazioni di ruolo di livello amministrativo superiore, secondo le regole applicative. |

Le autorizzazioni sono verificate sul server. Nascondere un pulsante nell'interfaccia non è considerato un controllo di sicurezza.

## 4. Creazione di un ticket

Un utente autenticato può inviare una segnalazione indicando un titolo e una descrizione del problema.

L'AI può proporre:
- una categoria: `hardware`, `software`, `network`, `maintenance`, `administration`, `other`;
- una priorità: `low`, `normal`, `high`, `urgent`.

Se il servizio AI non è disponibile o restituisce un errore gestibile, l'applicazione prevede un comportamento di fallback: la creazione del ticket non deve dipendere esclusivamente dalla disponibilità del modello.

## 5. Assegnazione automatica

Quando sono disponibili operatori, il sistema assegna il ticket secondo il criterio del carico di lavoro:
1. viene preferito l'operatore con il minor numero di ticket attivi;
2. in caso di parità, viene considerato il momento dell'ultima assegnazione, favorendo quello assegnato meno recentemente.

Se non ci sono operatori disponibili, il ticket rimane senza assegnatario.

## 6. Stati e cronologia

Gli stati utilizzati sono:
- `open`: ticket aperto;
- `in_progress`: ticket in lavorazione;
- `closed`: ticket chiuso.

Gli eventi del ticket vengono registrati nella cronologia, in modo da poter seguire le principali operazioni, come la creazione e l'assegnazione, oltre agli aggiornamenti di stato previsti.

## 7. Ricerca e filtri

Le pagine di consultazione supportano la ricerca e i filtri disponibili nell'interfaccia, per facilitare l'individuazione dei ticket in base ai criteri selezionati.

## 8. Dashboard e report

La dashboard presenta le statistiche disponibili, tra cui:
- numero totale dei ticket;
- ticket aperti;
- ticket in lavorazione;
- ticket chiusi;
- ticket urgenti;
- ticket ad alta priorità.

Gli utenti autorizzati possono utilizzare **Scarica il report gestionale** per scaricare un riepilogo gestionale in Markdown. Questo report è generato dall'applicazione a partire dai dati disponibili: non è il report AI personale.

## 9. Report AI personale

Il pulsante **Genera report AI personale** genera un report Markdown basato sulle segnalazioni dell'utente autenticato.

Il report:
- utilizza esclusivamente i ticket dell'utente corrente;
- considera al massimo 20 ticket;
- riassume problemi ricorrenti, priorità e stati;
- viene scaricato con il nome `ai_ticket_report.md`.

La generazione può richiedere del tempo, perché il testo viene elaborato dal servizio AI. Dopo il primo clic il pulsante mostra un messaggio di elaborazione e viene disabilitato lato browser per evitare clic ripetuti. Questa è una protezione dell'interfaccia, non un sistema server-side di idempotenza o di controllo della concorrenza.

## 10. Audit amministrativo

Le operazioni amministrative supportate vengono registrate nell'audit log, per mantenere una traccia delle modifiche rilevanti.

---

# PARTE II – FELHASZNÁLÓI ÚTMUTATÓ (MAGYAR)

## 1. Mi a WorkDesk AI?

A WorkDesk AI egy belső hibabejelentések és támogatási kérések kezelésére szolgáló webalkalmazás. A felhasználók ticketeket hozhatnak létre, követhetik azok állapotát, és mesterséges intelligenciával támogatott kategorizálást kaphatnak. Az operátorok a hozzájuk rendelt bejelentéseket kezelik, az adminisztrátorok pedig felügyeleti funkciókat érnek el.

Az alkalmazás Python, Flask és SQLite technológiákat használ. Az AI-funkciók OpenAI API-kompatibilis szolgáltatáson keresztül működnek; a jelenlegi fejlesztői konfigurációban az Ollama a szolgáltató.

## 2. Regisztráció és bejelentkezés

1. Nyisd meg a regisztrációs oldalt.
2. Hozz létre egy felhasználói fiókot a kért adatokkal.
3. Jelentkezz be a login oldalon.
4. A munkamenet lezárásához használd a kijelentkezés funkciót.

A nyilvános regisztráció automatikusan a `member` szerepkört állítja be. A felhasználó nem választhat magának magasabb jogosultságot.

## 3. Szerepkörök és jogosultságok

| Szerepkör | Főbb funkciók |
|---|---|
| `member` | Ticketet hoz létre, és megtekinti a saját bejelentéseit, azok részleteit. |
| `operator` | Kezeli a hozzá rendelt ticketeket, és módosítja azok állapotát. |
| `administrator` | Eléri az alkalmazás adminisztrációs és felügyeleti funkcióit. |
| `master_administrator` | Az alkalmazás szabályai szerint magasabb szintű adminisztrátori szerepköröket is kezelhet. |

A jogosultságokat a szerver ellenőrzi. Egy gomb elrejtése a felületen önmagában nem jelent biztonsági védelmet.

## 4. Új ticket létrehozása

A bejelentkezett felhasználó címmel és leírással küldhet be hibabejelentést.

Az AI javaslatot tehet:
- kategóriára: `hardware`, `software`, `network`, `maintenance`, `administration`, `other`;
- prioritásra: `low`, `normal`, `high`, `urgent`.

Ha az AI-szolgáltatás nem érhető el, vagy kezelhető hibát ad vissza, az alkalmazás tartalék működést használ. A ticket létrehozása nem függhet kizárólag a modell elérhetőségétől.

## 5. Automatikus operátorkiosztás

Ha vannak elérhető operátorok, a rendszer a munkaterhelés alapján osztja ki a ticketet:
1. elsőként a legkevesebb aktív ticketet kezelő operátort választja;
2. egyenlőség esetén az utolsó kiosztás időpontját veszi figyelembe, így a régebben kiosztott operátor kerül előnybe.

Ha nincs elérhető operátor, a ticket kiosztás nélkül marad.

## 6. Állapotok és eseménytörténet

A használt állapotok:
- `open`: nyitott;
- `in_progress`: folyamatban;
- `closed`: lezárt.

A rendszer eseménytörténetet vezet a ticket fontos műveleteiről, például a létrehozásról, a kiosztásról és a támogatott állapotváltozásokról.

## 7. Keresés és szűrés

A listázó oldalak az elérhető keresési és szűrési lehetőségeket biztosítják, hogy a ticketek könnyebben megtalálhatók legyenek.

## 8. Dashboard és riportok

A dashboard többek között az alábbi statisztikákat jeleníti meg:
- összes ticket;
- nyitott ticketek;
- folyamatban lévő ticketek;
- lezárt ticketek;
- sürgős ticketek;
- magas prioritású ticketek.

A megfelelő jogosultsággal rendelkező felhasználók a **Scarica il report gestionale** gombbal Markdown formátumú vezetői összesítést tölthetnek le. Ezt a riportot maga az alkalmazás állítja elő az elérhető adatokból; nem azonos a személyes AI-riporttal.

## 9. Személyes AI-riport

A **Genera report AI personale** gomb a bejelentkezett felhasználó saját ticketjeiből készít Markdown-riportot.

A riport:
- kizárólag az aktuális felhasználó ticketjeit használja;
- legfeljebb 20 ticketet dolgoz fel;
- összefoglalja a visszatérő problémákat, prioritásokat és állapotokat;
- `ai_ticket_report.md` néven töltődik le.

A generálás eltarthat egy ideig, mert az AI-szolgáltatásnak fel kell dolgoznia a szöveget. Az első kattintás után a gomb feldolgozási állapotot jelez, és a böngészőben letiltódik az ismételt kattintás elkerülésére. Ez csak felületi védelem, nem szerveroldali idempotencia- vagy párhuzamosság-kezelés.

## 10. Adminisztrátori auditnapló

A támogatott adminisztratív műveletek bekerülnek az auditnaplóba, így a fontos módosítások visszakövethetők.

---

# PARTE III – GUIDA TECNICA (ITALIANO)

## 11. Architettura

Il progetto utilizza il pattern Application Factory e Blueprint Flask per separare le aree funzionali. La struttura comprende i moduli applicativi per autenticazione, pagine principali e gestione AI/ticket, oltre a servizi, repository, modelli, template e test.

Componenti principali:
- Flask: applicazione web;
- SQLite: persistenza dei dati;
- Flask-Login: gestione della sessione autenticata;
- Flask-WTF / CSRFProtect: protezione CSRF dei form;
- servizio AI compatibile con OpenAI: classificazione e generazione del report;
- pytest: test automatici;
- Ruff e Black: qualità e formattazione del codice;
- GitHub Actions: pipeline CI.

## 12. Avvio in ambiente di sviluppo

Aprire PowerShell nella cartella del progetto e attivare l'ambiente virtuale:

```powershell
.venv\Scripts\Activate.ps1
python run.py
```

Aprire nel browser l'indirizzo locale mostrato dal server Flask.

Per arrestare il server, tornare al terminale e premere `Ctrl+C`.

Se si modificano template o codice e il browser mostra una versione precedente, riavviare il server e aggiornare la pagina con `Ctrl+F5`.

## 13. Avvio con Waitress

Per una prova locale con un server WSGI:

```powershell
waitress-serve --host=127.0.0.1 --port=8080 wsgi:app
```

Questa configurazione è destinata a una prova locale. Per un'esposizione pubblica servono anche configurazione di rete, HTTPS, gestione dei segreti e hardening dell'ambiente.

## 14. Configurazione e segreti

Le variabili di configurazione sono gestite tramite ambiente e file `.env` locale. Il file `.env` non deve essere caricato su GitHub. Il repository contiene un file di esempio per documentare le variabili necessarie.

Non inserire mai nel codice o nei documenti:
- chiavi API;
- password;
- SECRET_KEY effettiva;
- token o altri segreti.

La configurazione verifica la presenza di una chiave segreta valida all'avvio.

## 15. Sicurezza

Le misure implementate comprendono:
- hash delle password tramite le funzioni di sicurezza di Werkzeug;
- autenticazione e protezione delle route con Flask-Login;
- autorizzazioni verificate lato server;
- query SQL parametrizzate;
- isolamento dei ticket in base all'utente autenticato e controlli Anti-IDOR;
- protezione CSRF sui form;
- header HTTP di sicurezza;
- audit log per le operazioni amministrative supportate.

La sicurezza deve essere verificata anche tramite test e non soltanto osservando l'interfaccia.

## 16. Test e controlli di qualità

Eseguire dalla root del progetto:

```powershell
python -m pytest -v
ruff check .
black --check .
git diff --check
```

Ultimo controllo locale registrato il 22/12/2026:
- pytest: **46 test superati**;
- Ruff: **All checks passed**;
- Black: **33 file lasciati invariati**;
- `git diff --check`: nessun errore.

Questi risultati descrivono l'esecuzione locale registrata. Non costituiscono una conferma automatica dell'esito GitHub Actions per ogni commit.

## 17. Stato GitHub

Il commit `c3bbed3` con il messaggio `feat: add personal AI ticket report and security headers` è stato caricato sul branch `main`.

La presenza del commit sul repository remoto è stata verificata. L'esito del workflow GitHub Actions relativo a questo specifico commit non è stato confermato al momento della redazione.

---

# PARTE IV – TECHNIKAI ÚTMUTATÓ (MAGYAR)

## 11. Architektúra

A projekt Application Factory mintát és Flask Blueprint-eket használ a funkciók szétválasztására. Az alkalmazás külön modulokban kezeli a hitelesítést, a főoldalakat, az AI/ticket funkciókat, továbbá service, repository, model, template és teszt rétegeket tartalmaz.

Főbb technológiák:
- Flask: webalkalmazás;
- SQLite: adattárolás;
- Flask-Login: bejelentkezett munkamenetek kezelése;
- Flask-WTF / CSRFProtect: CSRF-védelem az űrlapokon;
- OpenAI-kompatibilis AI-szolgáltatás: kategorizálás és riportgenerálás;
- pytest: automatizált tesztek;
- Ruff és Black: kódminőség és formázás;
- GitHub Actions: CI-folyamat.

## 12. Fejlesztői indítás

PowerShellben lépj a projekt könyvtárába, majd aktiváld a virtuális környezetet:

```powershell
.venv\Scripts\Activate.ps1
python run.py
```

A böngészőben nyisd meg a Flask szerver által jelzett helyi címet.

A szerver leállítása: a terminálban `Ctrl+C`.

Ha a kód vagy a template módosítása után a böngésző a régi változatot mutatja, indítsd újra a szervert, majd frissítsd az oldalt `Ctrl+F5` billentyűkkel.

## 13. Indítás Waitress szerverrel

Helyi WSGI-próbához:

```powershell
waitress-serve --host=127.0.0.1 --port=8080 wsgi:app
```

Ez a beállítás helyi tesztelésre szolgál. Nyilvános eléréshez hálózati konfiguráció, HTTPS, titokkezelés és további szerverhardening is szükséges.

## 14. Konfiguráció és titkok

A konfigurációs változók környezeti változókból és a helyi `.env` fájlból érkeznek. A `.env` fájlt nem szabad feltölteni GitHubra. A repository tartalmaz mintafájlt a szükséges változók dokumentálására.

Soha ne tegyél a forráskódba vagy dokumentációba:
- API-kulcsot;
- jelszót;
- tényleges SECRET_KEY értéket;
- tokent vagy más titkot.

Az alkalmazás induláskor ellenőrzi, hogy rendelkezésre áll-e megfelelő titkos kulcs.

## 15. Biztonság

A megvalósított védelmi intézkedések:
- jelszavak hash-elése a Werkzeug biztonsági függvényeivel;
- hitelesítés és route-védelem Flask-Login segítségével;
- szerveroldali jogosultság-ellenőrzés;
- paraméterezett SQL-lekérdezések;
- felhasználónkénti ticket-adatelkülönítés és Anti-IDOR ellenőrzések;
- CSRF-védelem az űrlapokon;
- HTTP biztonsági headerek;
- auditnapló a támogatott adminisztratív műveletekhez.

A biztonságot tesztekkel is ellenőrizni kell, nem elég csak a felületet megvizsgálni.

## 16. Tesztek és minőségellenőrzés

A projekt gyökérkönyvtárából futtasd:

```powershell
python -m pytest -v
ruff check .
black --check .
git diff --check
```

A 2026.12.22-én rögzített legutóbbi helyi ellenőrzés eredménye:
- pytest: **46 sikeres teszt**;
- Ruff: **All checks passed**;
- Black: **33 fájl változatlan**;
- `git diff --check`: nincs hiba.

Ezek a helyi futtatás eredményei. Nem jelentik automatikusan azt, hogy minden commit GitHub Actions folyamata is sikeres volt.

## 17. GitHub-állapot

A `c3bbed3` commit – `feat: add personal AI ticket report and security headers` – felkerült a távoli `main` ágra.

A commit távoli jelenlétét ellenőriztük. A dokumentum készítésekor az ehhez a konkrét commithez tartozó GitHub Actions futás eredményét nem erősítettük meg.

---

# PARTE V – LIMITI E SVILUPPI FUTURI / KORLÁTOK ÉS KÉSŐBBI FEJLESZTÉSEK

## 18. Funzionalità non ancora complete – Italiano

Le seguenti aree non devono essere presentate come funzionalità già completate:
- **Modifica ed eliminazione dei ticket:** il flusso CRUD completo di update/delete non è ancora implementato in tutte le parti richieste.
- **Risposta JSON strutturata dell'AI:** l'integrazione esplicita con `response_format={"type":"json_object"}` per la classificazione non è ancora stata completata.
- **Gestione completa dei reparti:** la tabella `departments`, il modello e il repository sono presenti, ma il flusso amministrativo completo per gestire i reparti non è ancora integrato. La struttura è mantenuta per uno sviluppo futuro.
- **Email:** notifiche e flussi basati su email non fanno parte dell'MVP corrente.
- **Idempotenza server-side del report:** il pulsante limita i clic ripetuti nel browser, ma non è stato aggiunto un meccanismo server-side dedicato.

## 19. Még nem teljes funkciók – Magyarul

Az alábbiakat nem szabad elkészült funkcióként bemutatni:
- **Ticket módosítása és törlése:** a teljes CRUD update/delete folyamat még nincs minden szükséges ponton megvalósítva.
- **Strukturált JSON AI-válasz:** a kategorizálásnál a `response_format={"type":"json_object"}` explicit integrációja még nem készült el.
- **Teljes részlegkezelés:** a `departments` tábla, modell és repository létezik, de a teljes adminisztrációs részlegkezelő folyamat még nincs integrálva. Az adatbázisstruktúrát megtartjuk későbbi fejlesztéshez.
- **E-mail:** az e-mailes értesítések és folyamatok nem részei a jelenlegi MVP-nek.
- **Szerveroldali idempotencia az AI-riporthoz:** a gomb a böngészőben akadályozza az ismételt kattintást, de külön szerveroldali védelem nem készült.

---

# SINTESI PER LA PRESENTAZIONE / BEMUTATÓI ÖSSZEFOGLALÓ

## Italiano

WorkDesk AI è un'applicazione web Flask per la gestione dei ticket di supporto interno. Include autenticazione e ruoli, gestione e assegnazione dei ticket, classificazione assistita dall'AI, cronologia degli eventi, ricerca e filtri, dashboard e report Markdown. È stata sviluppata con attenzione alla separazione dei componenti, alla sicurezza, ai test automatici e alla qualità del codice. Il report AI personale analizza esclusivamente i ticket dell'utente autenticato. Alcune funzionalità avanzate, come il CRUD completo di modifica/eliminazione, la gestione completa dei reparti e il formato JSON strutturato per la classificazione AI, restano sviluppi futuri.

## Magyarul

A WorkDesk AI egy Flask-alapú webalkalmazás belső támogatási ticketek kezelésére. Tartalmaz hitelesítést és szerepköröket, ticketkezelést és automatikus kiosztást, AI-alapú kategorizálást, eseménytörténetet, keresést és szűrést, dashboardot és Markdown-riportokat. A fejlesztés során fontos szempont volt a moduláris felépítés, a biztonság, az automatizált tesztelés és a kódminőség. A személyes AI-riport kizárólag a bejelentkezett felhasználó saját ticketjeit elemzi. Néhány haladó funkció – például a teljes módosítás/törlés CRUD, a részlegkezelés teljes folyamata és a strukturált JSON AI-válasz – későbbi fejlesztés marad.

---

**Fine del documento / A dokumentum vége**
