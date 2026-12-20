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

## Jelenlegi állapot – 2026-12-20 végén

### Kész
- [x] Flask Application Factory és Blueprint-alapok.
- [x] Regisztráció, bejelentkezés, kijelentkezés és szerepkörkezelés.
- [x] Ticket létrehozása, listázása és részletezése.
- [x] Automatikus operátorkiosztás és `created`/`assigned` esemény.
- [x] Státuszváltás és `status_changed` esemény.
- [x] Lezárás és újranyitás `closed_at` mező kezeléssel.
- [x] Forráskód és dokumentáció feltöltése GitHubra.

### Még nincs kész vagy nincs igazolva
- [ ] Member közvetlen POST-kéréses jogosultságtiltásának automatizált tesztje (várt eredmény: 403).
- [ ] Operátor sikeres státuszmódosításának automatizált tesztje.
- [ ] Ticket-adatelkülönítés és részleg szerinti hozzáférés teljes ellenőrzése.
- [ ] CSRF-védelem ellenőrzése.
- [ ] Státuszválasztó aktuális státuszhoz igazítása.
- [ ] Nem létező ticket státuszmódosításának szabályos hibakezelése.
- [ ] Tranzakciós atomosság javítása a ticketmódosítás és eseménynaplózás között.
- [ ] AIService és Ollama-integráció; kategória- és prioritásjavaslat.
- [ ] Keresés és szűrés.
- [ ] Vezetői áttekintő és adat-alapú Markdown-jelentés.
- [ ] Legalább 5 valódi pytest teszt.
- [ ] Ruff és Black ellenőrzés.
- [ ] README és CI ellenőrzése.
- [ ] Ideiglenes `/admin-test` útvonal eltávolítása.

**Fontos fájlállapot:** az `app/services/ai_service.py` üres. A tesztmappában a `conftest.py` és a `test_*.py` fájlok üresek, ezért a pytest 0 tesztet gyűjtött össze. Ezt a dokumentáció nem jelöli késznek.

## Következő munkamenet – javasolt induló feladat

Elsőként a státuszkezelés két kis javítását végezzük el:
1. a státuszválasztóban az aktuális ticket-státusz legyen előre kiválasztva;
2. a nem létező ticket kezelése legyen szabályos.

Ezután készítsünk célzott pytest jogosultsági teszteket. A módosítás előtt mindig olvassuk el az érintett meglévő fájl teljes releváns részét.

## Állandó fejlesztési szabályok

- Magyar magyarázat, rövid célmagyarázat a kód előtt.
- Egyszerre egy kicsi, ellenőrizhető lépés; minden lépés után várjuk meg a felhasználó „kész” jelzését.
- Módosítás előtt ellenőrizzük a meglévő kódot.
- Minden Python modulhoz, osztályhoz, függvényhez és metódushoz rövid magyar docstring szükséges.
- A változó- és függvénynevek angolul maradjanak.
- Ne vezessünk be fölösleges absztrakciókat.
- A határidő miatt az MVP-hez szükséges megoldásokat részesítsük előnyben.
- Minden munkamenet végén frissítsük ezt a naplót a tényleges eredményekkel.
