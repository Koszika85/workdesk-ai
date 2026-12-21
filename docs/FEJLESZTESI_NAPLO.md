# WorkDesk AI – Fejlesztési napló

Ez a dokumentum a projekt tényleges fejlesztési állapotának központi naplója. A „kész” jelölés csak a ténylegesen ellenőrzött feladatokra vonatkozik. A következő munkamenetben a napló és az állapotátadó dokumentum alapján kell folytatni a munkát.

---

## Projekt áttekintése

- **Repository:** `Koszika85/workdesk-ai`
- **Helyi projektmappa:** `C:\\src\\Progetti_python\\workdesk-ai`
- **Technológia:** Python 3.12, Flask, SQLite
- **Fejlesztési cél:** belső vállalati ticketkezelő MVP AI-támogatással.
- **Fő elvárások:** autentikáció és szerepkörök, ticketkezelés, AI-kategorizálás és prioritásjavaslat, automatikus kiosztás, állapot- és eseménykövetés, keresés/szűrés, vezetői áttekintő és adat-alapú Markdown-jelentés.

## Fejlesztési napló

### 2026-12-18 – Projektalapok, autentikáció és felhasználókezelés

#### Elkészült
- Python 3.12-es virtuális környezet és a projektfüggőségek beállítása.
- Flask Application Factory alapú alkalmazásindítás (`create_app()`).
- Blueprint-ek létrehozása és regisztrálása: `auth`, `main`, `tickets`, `admin`.
- SQLite adatbázis és az öt fő tábla: `users`, `departments`, `tickets`, `ticket_events`, `audit_logs`.
- Regisztráció, bejelentkezés és kijelentkezés.
- Flask-Login és Werkzeug jelszóhash.
- Főoldal és védett Dashboard.
- Szerepkör-ellenőrző dekorátor.
- Admin felhasználólista jelszóhash megjelenítése nélkül.
- Adminisztrációs Service és szerepkörmódosító POST útvonal.
- Flash üzenetek megjelenítése a közös sablonban.

#### Manuálisan ellenőrzött működés
- Regisztráció, bejelentkezés és kijelentkezés.
- A jelszó hash formában kerül tárolásra.
- A Dashboard bejelentkezés nélkül nem érhető el.
- A védett admin útvonal szerepkör-ellenőrzése.
- Administrator member felhasználót operator szerepkörbe emelhet, de administrator szerepkört nem adhat.
- Master administrator administrator szerepkört is adhat.
- A felhasználó saját szerepkörének módosítása tiltott.
- Az admin felhasználólista betöltődik, a sikeres módosítás flash üzenetet jelenít meg.

### 2026-12-19 – Projektellenőrzés és adatbázis-alapok

- A fejlesztés a tanfolyami Flask-struktúrában folytatódott.
- A projekt adatbázissémája és az alapvető Repository/Service rétegek rendelkezésre állnak.
- A fejlesztési napló és az állapotátadó dokumentum elkészült; a napló korábbi ticket-állapotot rögzítő részeit a 2026-12-20-i frissítés felülírja.

### 2026-12-20 – Ticketkezelés, automatikus kiosztás és státuszkezelés

#### Ticketkezelés – elkészült és böngészőben ellenőrzött
- Ticket létrehozása külön cím és részletes leírás mezővel.
- Ticketlista és ticket részletező oldal.
- Member a saját ticketjeit látja; a Service-ellenőrzés member számára idegen ticketet nem ad vissza.
- Operátori kezelőfelület: `/tickets/manage`.
- Ticket létrehozásakor `created` esemény kerül a `ticket_events` táblába.

#### Automatikus operátorkiosztás – elkészült és adatbázissal ellenőrzött
- Aktív operátorok lekérdezése.
- Operátoronként az aktív ticketek számának meghatározása.
- A legkevesebb aktív ticketet kezelő operátor kiválasztása; döntetlennél a régebbi/korábbi kiosztási idő alapján történik a döntés.
- A kiválasztott operátor beírása a ticket `assigned_to` mezőjébe.
- `assigned` esemény rögzítése.
- A 2-es tesztticket kiosztása a `tesztuser` operátorhoz adatbázis-lekérdezéssel igazolva; a `created` és `assigned` esemény megjelent.

#### Státuszkezelés – elkészült és manuálisan ellenőrzött
- Engedélyezett státuszok: `open`, `in_progress`, `closed`.
- Operátor, administrator és master administrator módosíthat státuszt.
- A státuszváltozás `status_changed` eseményt rögzít.
- Lezáráskor a `closed_at` mező `CURRENT_TIMESTAMP` értéket kap; újranyitáskor `NULL` lesz.
- Böngészőben ellenőrizve: `open` → `in_progress` → `closed` → `open`.
- Az eseménynaplóban megjelentek a státuszváltási események.
- Member fiókkal a részletező oldalon a státusz látható, de a módosító választó és mentés gomb nem jelenik meg.

#### Fejlesztői tesztadatok állapota
| Felhasználónév | E-mail | Ellenőrzött szerepkör |
|---|---|---|
| `tesztuser` | `teszt@example.com` | `operator` |
| `admin_teszt` | `admin@example.com` | `administrator` |
| `master_teszt` | `master@example.com` | `master_administrator` |
| `member_teszt` | `member@example.com` | `member` |

Jelszavakat nem rögzítünk a verziókezelt dokumentációban.

#### Kód- és tesztellenőrzések
- `python -m compileall app run.py`: sikeres, hibaüzenet nélkül.
- `python -m pytest -v`: 0 teszt gyűlt össze, a kimenet `no tests ran` volt. Ez nem sikeres tesztcsomag; a tesztfájlok jelenleg üresek.
- Ruff és Black teljes körű futtatása nincs igazolva.
- GitHub Actions CI nincs igazolva.

#### GitHub-mentés
- A helyi forráskód és dokumentáció commitolva és feltöltve a GitHub `main` ágára.
- A push visszaigazolt célja: `7a2225b` (a korábbi távoli `df5f548` commitról).
- A push előtt a helyi munkakönyvtár tiszta volt.
- A helyi adatbázis külön mentése: `backups/workdesk_backup.db`. Az adatbázis és a backup a `.gitignore` miatt nem kerül GitHubra.

---

## 2026-12-21 – MVP stabilizálás, jelentéskészítés és minőségellenőrzés

### Elkészült és ellenőrzött

- AI-alapú ticketelemzés Ollama-integrációval.
- Automatikus operátorkiosztás.
- Ticketek eseménynaplózása és státuszkövetése.
- Vezetői Dashboard-statisztikák.
- Vezetői Markdown-jelentés letöltése a `/dashboard/report` útvonalon.
- A jelentésletöltés jogosultságkorlátozása: operator, administrator és master_administrator.
- A ticketbeküldő gomb ismételt megnyomásának kliensoldali megakadályozása.
- README frissítése a GitHub main ágán.
- A `.gitignore` kiegészítése két helyi adatbázismentés kizárásával.

### Automatizált tesztek

A `python -m pytest -v` futtatás eredménye:

- 5 teszt sikeres.
- Regisztráció és member szerepkör ellenőrzése.
- Jelszóhash ellenőrzése.
- Sikeres bejelentkezés.
- Hibás jelszóval történő bejelentkezés elutasítása.
- Bejelentkezés nélküli Dashboard-hozzáférés átirányítása.
- Member adminisztrációs hozzáférésének tiltása (403).

A tesztek külön, ideiglenes SQLite-adatbázist használnak. A fejlesztői adatbázis nem módosul.

### Kódminőség-ellenőrzés

- `ruff check .` – sikeres, minden ellenőrzés megfelelt.
- `black --check .` – sikeres, 28 fájl változatlan formázású.
- `python -m pytest -v` – 5 teszt sikeres.

### Git és mentések

- A két helyi `.bak` adatbázismentés kizárva a Gitből.
- A fejlesztői mentések helyben maradnak.
- A commit és push még nem történt meg.

---

## Jelenlegi állapot – 2026-12-21

### Kész és ellenőrzött

- [x] Flask Application Factory és Blueprint-struktúra.
- [x] Regisztráció, bejelentkezés és kijelentkezés.
- [x] Szerepkörök és jogosultságkezelés.
- [x] Ticket létrehozása, listázása és részletezése.
- [x] AI-alapú ticketelemzés.
- [x] Automatikus operátorkiosztás.
- [x] Ticketesemények és státuszkezelés.
- [x] Operátori kezelőfelület.
- [x] Vezetői Dashboard.
- [x] Markdown-jelentés letöltése jogosultságvédelemmel.
- [x] Beküldőgomb kliensoldali ismétlésvédelme.
- [x] Legalább 5 sikeres pytest-teszt.
- [x] Ruff ellenőrzés.
- [x] Black formázásellenőrzés.
- [x] README frissítése.

### Még ellenőrizendő

- [ ] A teljes alkalmazás végső manuális bemutatótesztje.
- [ ] A fontos jogosultsági és adat-hozzáférési esetek további ellenőrzése.
- [ ] A dokumentáció és az állapotátadó dokumentum összehangolása.
- [ ] Git diff végső átvizsgálása.
- [ ] Commit és push a GitHub main ágára.

## Következő munkamenet

1. A dokumentáció véglegesítése.
2. Az állapotátadó dokumentum frissítése.
3. Végső projektellenőrzés.
4. Git commit.
5. GitHub push.
6. A GitHub repository végső ellenőrzése.

## Állandó fejlesztési szabályok

- Magyar magyarázat, rövid célmagyarázat a kód előtt.
- Egyszerre egy kicsi, ellenőrizhető lépés.
- Módosítás előtt ellenőrizzük a meglévő kódot.
- Minden Python modulhoz, osztályhoz, függvényhez és metódushoz rövid magyar docstring szükséges.
- A változó- és függvénynevek angolul maradjanak.
- Ne vezessünk be fölösleges absztrakciókat.
- A határidő miatt az MVP-hez szükséges megoldásokat részesítsük előnyben.
- Minden munkamenet végén frissítsük a naplót a tényleges eredményekkel.