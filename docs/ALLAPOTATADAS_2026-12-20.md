# WorkDesk AI – állapotátadás és mentési jegyzőkönyv

**Dátum:** 2026-12-20  
**Helyi projekt:** `C:\src\Progetti_python\workdesk-ai`  
**GitHub:** [Koszika85/workdesk-ai](https://github.com/Koszika85/workdesk-ai)  
**Központi fejlesztési napló:** `docs/FEJLESZTESI_NAPLO.md`

Ez a dokumentum a 2026-12-20-i munkamenet végén ellenőrzött állapotot rögzíti. A „kész” megjelölés csak a lent felsorolt tényleges ellenőrzésekre vonatkozik.

---

## 1. Projekt célja és fejlesztési szabályok

A WorkDesk AI egy belső vállalati bejelentés-/ticketkezelő MVP. A fő folyamat:

1. bejelentkezés és szerepkörök kezelése;
2. dolgozói bejelentés létrehozása;
3. AI-alapú kategória- és prioritásjavaslat;
4. automatikus operátorkiosztás;
5. állapotkövetés és lezárás;
6. esemény- és auditnapló.

A fejlesztés a tanfolyami Flask-architektúrát követi: Application Factory, Blueprints, Repository és Service rétegek, SQLite, paraméterezett SQL, szerveroldali jogosultság-ellenőrzés.

**Munkamódszer:**
- magyar magyarázat, kis és ellenőrizhető lépések;
- kód előtt rövid célmagyarázat;
- egyszerre egy feladat, a felhasználó „kész” jelzését megvárva;
- minden Python modulhoz, osztályhoz, függvényhez és metódushoz rövid magyar docstring;
- meglévő kód ellenőrzése módosítás előtt;
- ne legyen fölösleges absztrakció vagy túltervezés;
- a tesztjelszavak és titkok nem kerülhetnek verziókezelt dokumentumba.

## 2. Elkészült és működés közben ellenőrzött funkciók

### 2.1. Projektalapok és autentikáció

- Python 3.12 virtuális környezet és függőségek.
- Flask Application Factory: `create_app()`.
- Blueprint-ek: `auth`, `main`, `tickets`, `admin`.
- SQLite adatbázis és a fő táblák: `users`, `departments`, `tickets`, `ticket_events`, `audit_logs`.
- Regisztráció, bejelentkezés, kijelentkezés.
- Flask-Login és Werkzeug jelszóhash.
- Dashboard és szerepkörfüggő adminisztráció.
- Felhasználói szerepkörök: `member`, `operator`, `administrator`, `master_administrator`.

### 2.2. Ticketkezelés

- Bejelentés létrehozása cím és részletes leírás mezővel.
- Bejelentések listázása.
- Bejelentés részleteinek megjelenítése.
- A member a saját bejelentéseit látja; a jelenlegi Service-ellenőrzés a member számára idegen ticketet nem ad vissza.
- Operátor/admin/master számára elérhető kezelőlista: `/tickets/manage`.
- Ticket létrehozásakor `created` esemény kerül a `ticket_events` táblába.
- A kezelőfelületen a bejelentés címe megnyitja a részleteket.

### 2.3. Automatikus operátorkiosztás

- `UserRepository.get_operators()` lekéri az aktív operátorokat.
- `TicketRepository.count_active_by_operator()` megszámolja az operátor aktív ticketjeit; a `closed` és `cancelled` státusz nem számít aktívnak.
- `TicketRepository.get_last_assignment()` lekéri az utolsó kiosztás eseményének idejét.
- `AssignmentService` a legkevesebb aktív ticketet kezelő operátort választja; döntetlennél a régebbi/korábbi kiosztási idő alapján dönt.
- A kiválasztott operátor bekerül a ticket `assigned_to` mezőjébe.
- A kiosztásról `assigned` esemény kerül az eseménynaplóba.
- A `TicketService.create_ticket()` automatikusan meghívja az `AssignmentService().assign_ticket(ticket_id)` metódust.

**Ténylegesen ellenőrizve:** a 2-es tesztbejelentés `assigned_to` értéke a `tesztuser` operátor ID-ja lett; az eseménynaplóban megjelent a `created` és az `assigned` esemény.

### 2.4. Státuszkezelés

- `TicketRepository.update_status(ticket_id, status)` módosítja a státuszt.
- `TicketService.update_ticket_status(ticket_id, status, user_id)` csak a `open`, `in_progress`, `closed` értékeket fogadja el.
- Nem létező ticket esetén `ValueError` keletkezik.
- A státuszváltozásról `status_changed` esemény kerül a `ticket_events` táblába.
- A részletek oldalon szerepkörfüggő státuszválasztó és mentés gomb van.
- A státuszmódosító POST útvonal csak `operator`, `administrator`, `master_administrator` szerepkörnek engedélyezett a `@role_required` dekorátorral.
- Lezáráskor a `closed_at` mező `CURRENT_TIMESTAMP` értéket kap.
- Újranyitáskor a `closed_at` mező `NULL` értékre áll vissza.

**Ténylegesen ellenőrizve a böngészőben:**
- operátor `in_progress` állapotba állította a ticketet;
- az eseménynaplóban megjelent a `status_changed` esemény;
- operátor `closed` állapotba állította, az esemény megjelent;
- újranyitás után a státusz `open` lett;
- az adatbázisban a 2-es ticket `closed_at` mezője a lezárás idején dátumot tartalmazott, újranyitás után `None` lett;
- member fiókkal a részletek oldalon a státusz látható, de a státuszmódosító választó és gomb nem jelenik meg.

**Fontos tesztelési korlát:** a member közvetlen POST-kéréses jogosultságmegkerülését ebben a munkamenetben még nem teszteltük tényleges HTTP-kéréssel. A route dekorátora szerepkör alapján tiltja a member hozzáférését, de ezt automatikus teszttel is igazolni kell. A CSRF-védelmet külön át kell tekinteni.

## 3. Fejlesztői tesztadatok

A helyi adatbázisban 2026-12-20-án ellenőrzött fiókok:

| Felhasználónév | E-mail | Szerepkör |
|---|---|---|
| `tesztuser` | `teszt@example.com` | `operator` |
| `admin_teszt` | `admin@example.com` | `administrator` |
| `master_teszt` | `master@example.com` | `master_administrator` |
| `member_teszt` | `member@example.com` | `member` |

A jelszavakat szándékosan nem rögzítjük ebben a dokumentumban.

### Ellenőrzött ticketek

| ID | Cím | Létrehozó / megjegyzés | Utolsó ellenőrzött státusz | `closed_at` |
|---|---|---|---|---|
| 1 | Teszt – számítógép hiba | Korábban, az automatikus kiosztás bevezetése előtt készült | `open` | `NULL` |
| 2 | Automatikus kiosztás tesztje | Automatikusan a `tesztuser` operátorhoz rendelve | `open` | `NULL` |

A 2-es ticketet a teszt során `in_progress` és `closed` állapotba is állítottuk, majd újranyitottuk. A státuszváltozások eseményei az eseménynaplóban megjelentek.

## 4. Ellenőrzések eredményei

| Ellenőrzés | Eredmény |
|---|---|
| `python -m compileall app` | Sikeres, szintaktikai hiba nem jelent meg |
| Ticket létrehozása böngészőből | Sikeres |
| Saját ticket lista és részletek | Sikeres |
| Operátori `/tickets/manage` felület | Sikeres |
| Automatikus kiosztás | Adatbázis-lekérdezéssel igazolva |
| `created` és `assigned` események | Adatbázis-lekérdezéssel igazolva |
| `in_progress` státuszváltás | Böngészőben igazolva |
| `closed` státuszváltás és esemény | Böngészőben igazolva |
| `closed_at` kitöltése | Adatbázis-lekérdezéssel igazolva |
| Újranyitás és `closed_at = NULL` | Adatbázis-lekérdezéssel igazolva |
| Member UI státuszmező elrejtése | Böngészőben igazolva |
| Member közvetlen POST tiltása | Még nincs ténylegesen tesztelve |
| Teljes pytest | Még nincs lefuttatva/igazolva |
| Ruff és Black | Még nincs végigellenőrizve |
| GitHub Actions CI | Még nincs igazolva |

## 5. Ismert hiányosságok és technikai megjegyzések

1. A részleg szerinti hozzáférés-ellenőrzés még hiányzik. Jelenleg a kezelőlista az összes ticketet adja vissza minden operátornak, és a Service a member szerepkörön kívül minden szerepkörnek enged részlet-hozzáférést.
2. Az automatikus kiosztás jelenlegi kiválasztása az operátorok aktív ticketterhelését hasonlítja össze; a részleg szerinti szűrés nincs megvalósítva.
3. A kiosztás ticketfrissítése és az `assigned` esemény beszúrása jelenleg külön commit, tehát a két művelet tranzakciós atomossága még javítandó lehet.
4. A státuszfrissítés és az esemény beszúrása szintén külön repository commitokkal történik.
5. A státuszváltás jelenlegi logikája engedi a státuszok közötti szabad váltást a három megengedett értéken belül; átmeneti szabályok (például lezárt ticket újranyitásának korlátozása) még nincsenek.
6. A státuszváltás route-jában a nem létező ticket kezelése külön ellenőrzendő: a Service `ValueError`-t dob, a route jelenlegi kivételkezelése pedig visszairányítana a részletekhez.
7. A státuszválasztó alapértelmezett opciója jelenleg mindig `open`; a tényleges aktuális státuszhoz kell igazítani a kiválasztott opciót.
8. A CSRF-védelmet ellenőrizni kell.
9. Az ideiglenes `/admin-test` útvonal eltávolítandó.
10. Az AIService jelenleg üres; AI-kategorizálás és prioritásjavaslat még nincs bekötve.
11. Legalább 5 pytest teszt, Ruff, Black, README, CI és bemutató még hátravan.

## 6. Következő fejlesztési sorrend

1. A státuszválasztó HTML-ben az aktuális státusz legyen előre kiválasztva.
2. A státuszváltó route kezelje szabályosan a nem létező ticketet.
3. Automatizált teszt a member tiltott státuszmódosítására (403), valamint operator sikeres módosítására.
4. Ellenőrizzük a ticket-adatelkülönítést és a részleg szerinti jogosultságokat; csak a szükséges MVP-szintet valósítsuk meg.
5. AIService megvalósítása Ollama OpenAI-kompatibilis API-val, kategória- és prioritásjavaslattal.
6. Admin áttekintő és auditnapló, ha a határidő engedi.
7. Legalább 5 pytest, Ruff, Black, `.gitignore`, README és CI.
8. A teljes helyi forráskód és a szükséges fejlesztői dokumentáció GitHubra mentése, majd a helyi és távoli állapot összehangolása.

## 7. Mentési állapot – fontos különbség

A GitHubon ellenőrzött `main` ágon a központi fejlesztési napló korábbi változata elérhető volt. A vizsgálatkor a következő alkalmazásfájlok **nem voltak megtalálhatók a GitHub `main` ágon**:

- `app/repository.py`
- `app/services/ticket_service.py`
- `app/tickets/routes.py`
- `app/schema.sql`

Ezért ez a dokumentum a fejlesztési állapot és a folytatáshoz szükséges információk mentése, de **nem bizonyítja a teljes helyi alkalmazáskód GitHubra mentését**. A teljes forráskód-biztonsági mentés csak a helyi Git-munkakönyvtár ellenőrzése, majd a megfelelő fájlok commitolása és pusholása után tekinthető késznek. A helyi Git-állapotot (ág, módosított és nem követett fájlok) még ellenőrizni kell; addig semmilyen reset, checkout, clean vagy felülíró műveletet nem szabad futtatni.

A helyi SQLite adatbázis külön mentése is szükséges, ha a tesztadatokat meg akarjuk őrizni. A jelszavakat, `.env` titkokat és virtuális környezetet nem szabad GitHubra feltölteni.

---

**Folytatás új munkamenetben:** először a helyi Git-állapotot ellenőrizzük adatvesztést nem okozó parancsokkal, és csak utána készítünk teljes forráskód- és adatbázismentést. Ezt követően a státuszkezelés apró javításaival, majd a tesztekkel és az AIService-szel folytatjuk.
