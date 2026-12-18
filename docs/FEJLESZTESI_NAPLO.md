# WorkDesk AI – Fejlesztési napló

Ez a dokumentum a projekt tényleges fejlesztési állapotának központi naplója. Minden munkamenet végén frissíteni kell az elkészült feladatokkal, az ellenőrzések eredményével, az ismert hibákkal és a következő konkrét lépésekkel.

A dokumentum célja, hogy a fejlesztés új munkamenetben vagy új beszélgetésben pontosan innen folytatható legyen.

---

## Projekt áttekintése

- **Repository:** `Koszika85/workdesk-ai`
- **Helyi projektmappa:** `C:\src\Progetti_python\workdesk-ai`
- **Fejlesztési terv:** 4 napos MVP
- **Aktuális állapot:** az 1. fejlesztési nap fő feladatai nagyrészt elkészültek; a következő feladat a ticketkezelés.

## Fejlesztési napló

### 2026-12-18 – 1. fejlesztési nap: alapok, autentikáció és felhasználókezelés

#### Elkészült

- A projekt Windows környezetének és Python 3.12-es virtuális környezetének beállítása.
- A szükséges függőségek telepítése és a `requirements.txt` létrehozása.
- A projekt mappastruktúrájának kialakítása.
- Flask Application Factory alapú alkalmazásindítás (`create_app()`).
- A négy Blueprint létrehozása és regisztrálása:
  - `auth`
  - `main`
  - `tickets`
  - `admin`
- SQLite adatbázis-kapcsolat és az öt tervezett tábla inicializálása:
  - `users`
  - `departments`
  - `tickets`
  - `ticket_events`
  - `audit_logs`
- Repository réteg alapműveletei, köztük a felhasználók lekérdezése és szerepkörének módosítása.
- AuthService és az autentikációs útvonalak:
  - regisztráció
  - bejelentkezés
  - kijelentkezés
- Flask-Login integráció és felhasználóbetöltés.
- Jelszavak biztonságos hash-elése Werkzeug segítségével.
- Főoldal és védett Dashboard.
- Szerepkör-ellenőrző dekorátor a védett adminisztrációs útvonalakhoz.
- Admin felhasználólista a jelszóhash megjelenítése nélkül.
- Adminisztrációs Service és POST útvonal a szerepkörök módosításához.
- A felhasználókezelő sablon szerepkörfüggő műveleti űrlapjai.
- Flash üzenetek megjelenítése a közös `base.html` sablonban.

#### Ellenőrzött működés

- Regisztráció, bejelentkezés és kijelentkezés.
- A jelszó hash formában kerül tárolásra.
- A Dashboard bejelentkezés nélkül nem érhető el.
- A nem megfelelő szerepkörű felhasználó nem fér hozzá a védett admin útvonalhoz.
- Az administrator `member` felhasználót `operator` szerepkörbe emelhet.
- Az administrator nem adhat `administrator` szerepkört.
- A master administrator `member` felhasználót `administrator` szerepkörbe emelhet.
- A felhasználó saját szerepkörének módosítása tiltott, a master administrator esetében is.
- Az admin felhasználólista HTTP 200 válasszal betöltődik, és a megfelelő módosító űrlap megjelenik.
- A sikeres módosítás után a flash sikerüzenet megjelenik az oldalon.
- A tesztfelhasználó szerepkörét minden ellenőrzés után visszaállítottuk `member` értékre.

#### Tesztfiókok a fejlesztői adatbázisban

| Felhasználónév | E-mail | Szerepkör |
|---|---|---|
| `tesztuser` | `teszt@example.com` | `member` |
| `admin_teszt` | `admin@example.com` | `administrator` |
| `master_teszt` | `master@example.com` | `master_administrator` |

Ezeket a fiókokat nem szabad újra létrehozni, mert a felhasználónév és az e-mail egyedi. A tesztjelszavak a fejlesztői környezetben korábban beállított értékek; ne kerüljenek verziókezelt dokumentumba.

#### Ismert megjegyzések

- A felhasználókezelés alapfunkciói működnek, de a teljes automatikus pytest tesztcsomag még nincs végigfuttatva és igazolva.
- Az ideiglenes `/admin-test` útvonal később eltávolítandó.
- A POST űrlapok CSRF-védelmét a későbbi biztonsági ellenőrzés során át kell tekinteni.
- A flash üzenetek Bootstrap kategóriái (`success`, `danger`) működnek.
- A tesztelés során a Flask Repository metódusok közvetlen hívásához alkalmazáskontextus szükséges (`app.app_context()`).

---

## Aktuális fejlesztési terv

### 1. nap – Projektalapok és autentikáció

**Állapot:** nagyrészt kész.

A projektstruktúra, környezet, adatbázis-alapok, Application Factory, Blueprint-ek, autentikáció és alapvető adminisztráció elkészült. A nap lezárása előtt a teljes kódbázis és az automatikus tesztek később még áttekintendők.

### 2. nap – Ticketkezelés

**Állapot:** következő fejlesztési szakasz.

Feladatok:

- [ ] A meglévő `app/tickets/routes.py` áttekintése.
- [ ] A meglévő TicketRepository és TicketService áttekintése.
- [ ] Ticket létrehozása.
- [ ] Ticketek listázása.
- [ ] Ticket részleteinek megjelenítése.
- [ ] Státuszok és prioritások kezelése.
- [ ] Szerveroldali, `user_id` alapú adatelkülönítés.
- [ ] Részleg szerinti hozzáférés-ellenőrzés.
- [ ] Automatikus operátorkiosztás: a legkevesebb aktív ticketet kezelő operátor kapja a feladatot; döntetlennél a régebben kiosztott operátor élvez elsőbbséget.
- [ ] Ticket eseménynapló kezelése.

### 3. nap – AI-integráció és adminisztráció

**Állapot:** hátravan.

- [ ] Ollama integráció az OpenAI-kompatibilis helyi API-n keresztül.
- [ ] Külön AIService réteg használata.
- [ ] Modell és API-beállítások kezelése a `.env` fájlból.
- [ ] Ticket kategória- és prioritásjavaslat.
- [ ] AI-támogatás az operátorkiosztáshoz.
- [ ] Ticket lezárásakor összefoglaló jelentés készítése.
- [ ] Adminisztrációs áttekintő.
- [ ] Auditnapló megjelenítése.

Az AI javaslatot készít; jogosultságot nem adhat és nem írhatja felül a szerveroldali üzleti szabályokat.

### 4. nap – Tesztelés és véglegesítés

**Állapot:** hátravan.

- [ ] Legalább 5 működő pytest teszt igazolása.
- [ ] Autentikációs és jogosultsági tesztek.
- [ ] Ticketek és felhasználói adatelkülönítés tesztjei.
- [ ] Ruff ellenőrzés.
- [ ] Black formázás.
- [ ] `.gitignore` ellenőrzése.
- [ ] GitHub Actions CI.
- [ ] README és telepítési/futtatási leírás ellenőrzése.
- [ ] Bemutató előkészítése.

---

## Következő munkamenet – induló feladat

**Első lépés:** kérjük be és tekintsük át az `app/tickets/routes.py` teljes tartalmát.

Ezután ellenőrizzük a már meglévő TicketRepository és TicketService osztályokat, és csak a meglévő megoldás ismeretében folytassuk a ticketkezelést. Ne hozzunk létre párhuzamos vagy fölösleges rétegeket.

## Állandó fejlesztési szabályok

- A fejlesztés során a tanfolyamon tanult módszereket és a már kialakított projektarchitektúrát kell követni.
- A felhasználóval magyarul kommunikáljunk.
- A feladat célját a kód előtt röviden magyarázzuk el.
- Kis, ellenőrizhető lépésekben haladjunk; minden lépés után várjuk meg a felhasználó „kész” jelzését.
- Minden Python modulhoz, osztályhoz, függvényhez és metódushoz rövid magyar docstring szükséges.
- A változó- és függvénynevek angolul maradjanak.
- Repository osztályokban hagyományos példánymetódusokat használjunk; ne vezessünk be szükségtelen `@staticmethod` dekorátorokat vagy absztrakciókat.
- A meglévő kódot és fájlokat módosítás előtt ellenőrizzük.
- Minden munkamenet végén frissítsük ezt a naplót: elkészült feladatok, teszteredmények, ismert hibák, hátralévő munka és a következő induló lépés.
