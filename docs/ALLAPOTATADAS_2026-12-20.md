# WorkDesk AI – állapotátadás

**Dátum:** 2026-12-20  
**Helyi projekt:** `C:\\src\\Progetti_python\\workdesk-ai`  
**GitHub:** [Koszika85/workdesk-ai](https://github.com/Koszika85/workdesk-ai)  
**Branch:** `main`  
**Fejlesztési napló:** `docs/FEJLESZTESI_NAPLO.md`

Ez a dokumentum a 2026-12-20-i munkamenet végén ellenőrzött állapotot rögzíti. Csak a ténylegesen ellenőrzött funkciókat jelöli késznek.

## 1. Projekt célja és architektúra

A WorkDesk AI belső vállalati bejelentés-/ticketkezelő MVP. Tervezett fő funkciói: felhasználókezelés és szerepkörök, ticketkezelés, AI-alapú kategória- és prioritásjavaslat, automatikus kiosztás, állapot- és eseménykövetés, keresés/szűrés, vezetői áttekintő és adat-alapú Markdown-jelentés.

A projekt Python 3.12, Flask és SQLite alapú. A kialakított szerkezet Application Factory-t, Blueprint-eket, Repository és Service rétegeket használ.

## 2. Elkészült és manuálisan ellenőrzött funkciók

### Autentikáció és felhasználókezelés
- Regisztráció, bejelentkezés és kijelentkezés.
- Flask-Login integráció és Werkzeug jelszóhash.
- Szerepkörök: `member`, `operator`, `administrator`, `master_administrator`.
- Az új regisztrált felhasználó alapértelmezett szerepköre `member`; regisztrációkor nem választhat magasabb jogosultságot.
- Admin felhasználólista, jelszóhash-ek megjelenítése nélkül.
- Admin szerepkörmódosítási jogosultságai korlátozottak; master administrator magasabb szerepkört is adhat. Saját szerepkör módosítása tiltott.

### Ticketkezelés
- Ticket létrehozása cím és részletes leírás mezővel.
- Ticketlista és részletező oldal.
- A member saját bejelentéseit látja; a Service-ellenőrzés idegen ticketet nem ad vissza membernek.
- Operátori kezelőfelület: `/tickets/manage`.
- Ticket létrehozásakor `created` esemény kerül a `ticket_events` táblába.

### Automatikus operátorkiosztás
- A rendszer aktív operátorok közül választ.
- Elsődleges szempont a legkevesebb aktív ticket; döntetlennél a korábbi/ régebbi kiosztási idő.
- A kiválasztott operátor a ticket `assigned_to` mezőjébe kerül.
- A kiosztás `assigned` eseményt rögzít.
- Adatbázis-lekérdezéssel ellenőriztük, hogy a 2-es tesztticket a `tesztuser` operátorhoz került, és a `created` valamint `assigned` esemény is megjelent.

### Státuszkezelés
- Engedélyezett státuszok: `open`, `in_progress`, `closed`.
- Operátor, administrator és master administrator módosíthat státuszt.
- A státuszváltozás `status_changed` eseményt rögzít.
- Lezáráskor a `closed_at` kitöltődik, újranyitáskor `NULL` lesz.
- Böngészőben ellenőriztük az `in_progress`, `closed`, majd `open` állapotváltást.
- Member felületen a státuszválasztó és mentés gomb nem jelenik meg.

**Jogosultsági tesztelési korlát:** a member közvetlen POST-kéréses tiltását még nem igazoltuk tényleges HTTP-kéréssel vagy automatizált teszttel. A route dekorátora szerepkör alapján védi az útvonalat, de a 403-as viselkedést tesztelni kell. A CSRF-védelmet külön ellenőrizni kell.

## 3. Fejlesztői tesztadatok

A helyi adatbázisban ellenőrzött fiókok:

| Felhasználónév | E-mail | Szerepkör |
|---|---|---|
| `tesztuser` | `teszt@example.com` | `operator` |
| `admin_teszt` | `admin@example.com` | `administrator` |
| `master_teszt` | `master@example.com` | `master_administrator` |
| `member_teszt` | `member@example.com` | `member` |

Jelszavakat és titkokat nem dokumentálunk.

A tesztadatbázisban két korábban ellenőrzött ticket szerepel. A 2-es ticket a kiosztási és státuszváltási tesztek során `in_progress`, majd `closed`, végül újra `open` állapotba került; az események rögzültek.

## 4. Ellenőrzések és tényleges eredmények

| Ellenőrzés | Eredmény |
|---|---|
| `python -m compileall app run.py` | Sikeres, hibaüzenet nélkül |
| Ticket létrehozása böngészőből | Sikeres |
| Ticketlista és részletek | Sikeres |
| Automatikus kiosztás | Adatbázis-lekérdezéssel ellenőrizve |
| `created` és `assigned` esemény | Adatbázis-lekérdezéssel ellenőrizve |
| Státuszváltás és `status_changed` esemény | Böngészőben ellenőrizve |
| `closed_at` kitöltése és nullázása | Adatbázis-lekérdezéssel ellenőrizve |
| Member státuszvezérlőinek elrejtése | Böngészőben ellenőrizve |
| `python -m pytest -v` | 0 teszt gyűlt össze; `no tests ran` |
| Ruff és Black | Nincs teljes körűen ellenőrizve |
| GitHub Actions CI | Nincs igazolva |

**Fontos:** a tesztfájlok jelenleg üresek, ezért a pytest futása nem jelent sikeres tesztcsomagot. Az `app/services/ai_service.py` szintén üres; az AI-funkció még nincs megvalósítva.

## 5. Ismert hiányosságok

1. A részleg szerinti hozzáférés-ellenőrzés és operátori ticket-szűrés még hiányzik.
2. A kiosztás ticketfrissítése és az `assigned` esemény beszúrása külön commitban történik.
3. A státuszfrissítés és az esemény beszúrása külön repository commitokkal történik.
4. A státuszok közötti átmenetek nincsenek külön szabályozva.
5. A státuszválasztó alapértelmezett opcióját az aktuális státuszhoz kell igazítani.
6. A nem létező ticket státuszmódosítási útvonalának hibakezelése ellenőrzendő.
7. A CSRF-védelmet ellenőrizni kell.
8. Az ideiglenes `/admin-test` útvonal eltávolítandó.
9. Az AIService és az AI-kategorizálás/prioritásjavaslat még nincs megvalósítva.
10. A keresés és szűrés, vezetői áttekintő és adat-alapú Markdown-jelentés még hátravan.
11. A pytest tesztek, Ruff, Black és CI még hátravan.

## 6. Következő fejlesztési sorrend

1. A státuszválasztóban az aktuális státusz legyen előre kiválasztva.
2. Javítsuk és teszteljük a nem létező ticket hibakezelését.
3. Készítsünk automatizált jogosultsági tesztet: member tiltott státuszmódosítása (403), operator engedélyezett módosítása.
4. Ellenőrizzük a ticket-adatelkülönítést és a részleg szerinti jogosultságokat; csak az MVP-hez szükséges mértékben.
5. Valósítsuk meg az AIService-t Ollama OpenAI-kompatibilis API-val, kategória- és prioritásjavaslattal.
6. Készítsük el a keresést/szűrést, vezetői áttekintőt és adat-alapú Markdown-jelentést.
7. Készítsünk legalább 5 valódi pytest tesztet, majd futtassuk a pytest, Ruff és Black ellenőrzéseket.
8. Frissítsük a README-t, ellenőrizzük a CI-t és készítsük elő a bemutatót.

## 7. Git és biztonsági mentés állapota

- A helyi forráskód és a dokumentáció commitolva, majd sikeresen feltöltve a GitHub `main` ágára.
- A 2026-12-20-i push eredménye: `df5f548..7a2225b main -> main`.
- A push előtt a helyi munkakönyvtár tiszta volt.
- A helyi SQLite adatbázis: `data/workdesk.db`.
- Helyi SQLite biztonsági másolat: `backups/workdesk_backup.db`; a backup elkészült és ellenőrizve lett.
- Az adatbázis és a backup nem kerül GitHubra; a `.gitignore` kizárja a `data/*.db` fájlokat és a `backups/` mappát.
- A `.env`, `.venv/`, `.vscode/`, cache és Python bytecode fájlok szintén ki vannak zárva.

A GitHubra történő feltöltés nem jelenti az SQLite adatbázis feltöltését: az adatbázis külön, helyi biztonsági mentésként marad meg.

## 8. Munkamódszer a folytatáshoz

- Magyar magyarázat, rövid célmagyarázat a kód előtt.
- Egyszerre egy kicsi, ellenőrizhető lépés; minden lépés után várjuk meg a felhasználó visszajelzését.
- Módosítás előtt ellenőrizzük a meglévő kódot.
- Minden Python modulhoz, osztályhoz, függvényhez és metódushoz rövid magyar docstring szükséges.
- Kerüljük a fölösleges absztrakciót és a határidőn túli túltervezést.
