# WorkDesk AI – állapotátadás

**Dátum:** 2026-12-21  
**Helyi projekt:** `C:\src\Progetti_python\workdesk-ai`  
**GitHub:** [Koszika85/workdesk-ai](https://github.com/Koszika85/workdesk-ai)  
**Branch:** `main`  
**Fejlesztési napló:** `docs/FEJLESZTESI_NAPLO.md`

Ez a dokumentum a 2026-12-21-i munkamenet során ellenőrzött állapotot rögzíti. Csak a ténylegesen megvalósított vagy ellenőrzött funkciókat jelöli késznek.

## 1. Projekt célja és architektúra

A WorkDesk AI egy belső vállalati ticketkezelő MVP AI-támogatással.

Fő funkciók:
- Felhasználókezelés és szerepkörök.
- Ticketkezelés.
- AI-alapú kategória- és prioritásjavaslat.
- Automatikus operátorkiosztás.
- Állapot- és eseménykövetés.
- Vezetői Dashboard.
- Adat-alapú Markdown-jelentés.

Technológia: Python 3.12, Flask, SQLite, Ollama.

Architektúra: Application Factory, Blueprint-ek, Repository és Service rétegek.

## 2. Elkészült funkciók

### Autentikáció és felhasználókezelés
- Regisztráció, bejelentkezés és kijelentkezés.
- Flask-Login integráció és Werkzeug jelszóhash.
- Szerepkörök: `member`, `operator`, `administrator`, `master_administrator`.
- Új regisztrált felhasználó alapértelmezett szerepköre `member`.
- Admin felhasználólista jelszóhash-ek megjelenítése nélkül.
- Korlátozott szerepkörmódosítás.
- Saját szerepkör módosítása tiltott.

### Ticketkezelés
- Ticket létrehozása cím és részletes leírás mezővel.
- Ticketlista és részletező oldal.
- Member csak a saját ticketjeit látja.
- Operátori kezelőfelület: `/tickets/manage`.
- Ticket létrehozásakor `created` esemény rögzül.

### AI-integráció
- Ollama OpenAI-kompatibilis API használata.
- AI-alapú ticketfeldolgozás és kategória-/prioritásjavaslat.
- AI-hiba esetén a hibakezelés naplózza a problémát; az AI-elemzés hibája nem akadályozza meg automatikusan a ticket létrehozását.

### Automatikus operátorkiosztás
- Aktív operátorok közötti automatikus választás.
- Elsődleges szempont a legkevesebb aktív ticket.
- Döntetlennél a korábbi kiosztási idő alapján történik a választás.
- A kiválasztott operátor a ticket `assigned_to` mezőjébe kerül.
- A kiosztás `assigned` eseményt rögzít.

### Státuszkezelés
- Engedélyezett státuszok: `open`, `in_progress`, `closed`.
- Operátor, administrator és master administrator módosíthat státuszt.
- A státuszváltozás `status_changed` eseményt rögzít.
- Lezáráskor a `closed_at` kitöltődik, újranyitáskor `NULL` lesz.

### Vezetői Dashboard és jelentés
- Vezetői statisztikák megjelenítése.
- Markdown-jelentés letöltése a `/dashboard/report` útvonalon.
- A jelentésletöltés csak operator, administrator és master_administrator szerepkörrel érhető el.
- A member számára a jelentésletöltő gomb nem jelenik meg.

### Beküldőgomb ismétlésvédelme
- A beküldés után a gomb letiltódik.
- Feldolgozási visszajelzés és spinner jelenik meg.
- Ez kliensoldali védelem; szerveroldali idempotencia-védelem nem készült az MVP-ben.

## 3. Fejlesztői tesztadatok

A helyi adatbázisban ellenőrzött fiókok:

| Felhasználónév | E-mail | Szerepkör |
|---|---|---|
| `tesztuser` | `teszt@example.com` | `operator` |
| `admin_teszt` | `admin@example.com` | `administrator` |
| `master_teszt` | `master@example.com` | `master_administrator` |
| `member_teszt` | `member@example.com` | `member` |

Jelszavakat és titkokat nem dokumentálunk.

A pytest külön ideiglenes adatbázist használ, így a fejlesztői adatbázist nem módosítja.

## 4. Automatizált ellenőrzések

| Ellenőrzés | Eredmény |
|---|---|
| `ruff check .` | Sikeres |
| `black --check .` | Sikeres, 28 fájl változatlan |
| `python -m pytest -v` | 5 teszt sikeres |

### Tesztek tartalma
- Regisztráció és alapértelmezett member szerepkör.
- Jelszóhash ellenőrzése.
- Sikeres bejelentkezés.
- Hibás jelszó elutasítása.
- Bejelentkezés nélküli Dashboard-hozzáférés tiltása.
- Member adminisztrációs hozzáférésének tiltása (403).

A tesztcsomag jelenlegi eredménye 5 sikeres teszt. Ez nem jelenti az összes funkció teljes automatizált lefedettségét.

## 5. Ismert korlátok és további ellenőrzések

1. A teljes alkalmazás végső manuális bemutatótesztje még szükséges.
2. A jogosultsági és adat-hozzáférési esetek további célzott ellenőrzése hasznos lehet.
3. A részleg szerinti hozzáférés teljes körű ellenőrzése még nem igazolt.
4. A CSRF-védelem külön ellenőrzése még szükséges.
5. A beküldőgomb ismétlésvédelme csak kliensoldali.
6. GitHub Actions CI működése nincs igazolva.

Ezeket a korlátokat az MVP határidejének figyelembevételével kell kezelni; új, nagy funkciók bevezetése helyett a stabilitás és a bemutathatóság az elsődleges.

## 6. Git és biztonsági mentések

- A GitHub `main` ágán korábban már volt sikeres feltöltés.
- A jelenlegi, 2026-12-21-i módosítások még nincsenek commitolva és pusholva.
- A `.gitignore` kizárja a fejlesztői adatbázist és a helyi backupokat.
- A két helyi mentés:
  - `data/workdesk_before_ai_reason.bak`
  - `data/workdesk_before_category.bak`
- A két `.bak` fájl helyben marad, de nem kerül verziókezelésbe.
- A `.env`, `.venv/`, cache és Python bytecode fájlok szintén ki vannak zárva.

A fejlesztői SQLite-adatbázis: `data/workdesk.db`. Nem kerül GitHubra.

## 7. Következő lépések

1. A dokumentáció véglegesítése.
2. A dokumentáció és a tényleges projektállapot összevetése.
3. Végső Git diff ellenőrzés.
4. Commit készítése.
5. Push a GitHub `main` ágára.
6. A GitHub repository végső ellenőrzése.
7. A projekt bemutatásának előkészítése.

## 8. Munkamódszer

- Magyar magyarázat, rövid célmagyarázat a kód előtt.
- Egyszerre egy kicsi, ellenőrizhető lépés.
- Módosítás előtt ellenőrizzük a meglévő kódot.
- Minden Python modulhoz, osztályhoz, függvényhez és metódushoz rövid magyar docstring szükséges.
- A változó- és függvénynevek angolul maradjanak.
- Kerüljük a fölösleges absztrakciót és a határidőn túli túltervezést.
