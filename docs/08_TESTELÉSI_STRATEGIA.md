# WorkDesk AI – Tesztelési stratégia

**Verzió:** 1.1  
**Állapot:** Javított tervezési dokumentum  
**Projekt:** WorkDesk AI  
**Tesztelési keretrendszer:** pytest

## 1. A tesztelés célja

A tesztelés célja annak ellenőrzése, hogy a WorkDesk AI alkalmazás megfelelően működik, betartja a jogosultsági szabályokat, és biztonságosan kezeli a felhasználói adatokat.

Kiemelt célok:
- a regisztráció és bejelentkezés ellenőrzése;
- a szerepköralapú jogosultságok ellenőrzése;
- a ticketek létrehozásának és kezelésének tesztelése;
- a felhasználók közötti adatelkülönítés ellenőrzése;
- az adatbázis-műveletek ellenőrzése;
- a ticketesemények és adminisztratív műveletek naplózásának tesztelése;
- az AIService működésének ellenőrzése.

## 2. Tesztelési eszközök

| Eszköz | Feladat |
|---|---|
| pytest | Automatizált tesztek futtatása |
| Flask test client | HTTP-kérések szimulálása |
| SQLite | Tesztadatbázis |
| unittest.mock | Külső API-hívások helyettesítése |
| Ruff | Kódminőség ellenőrzése |

## 3. Tesztelési környezet

A tesztek külön tesztadatbázist használnak.

A tesztelés során nem használható az éles vagy fejlesztési adatbázis.

A tesztkörnyezet feladata:
- külön adatbázis létrehozása;
- tesztadatok betöltése;
- alkalmazás tesztkonfigurációval történő indítása;
- tesztek végrehajtása;
- tesztadatok elkülönítése.

A teszteléshez a Flask Application Factory mintáját kell használni.

A tesztelési konfigurációban:
- `TESTING = True`;
- külön SQLite adatbázis;
- teszteléshez megfelelő `SECRET_KEY`;
- külső AI API-hívások helyettesítése mock objektumokkal.

## 4. Tesztmappák felépítése

A tesztek a projekt `tests/` mappájában találhatók.

```text
tests/
├── conftest.py
├── test_auth.py
├── test_tickets.py
├── test_permissions.py
├── test_repository.py
├── test_audit_logs.py
└── test_ai_service.py
```

### 4.1 conftest.py

Feladata:
- tesztalkalmazás létrehozása;
- tesztadatbázis inicializálása;
- Flask test client biztosítása;
- tesztfelhasználók létrehozása;
- közös fixture-ök biztosítása.

### 4.2 test_auth.py

A hitelesítési funkciókat ellenőrzi.

### 4.3 test_tickets.py

A ticketek létrehozását és kezelését ellenőrzi.

### 4.4 test_permissions.py

A szerepköröket és az adatelkülönítést ellenőrzi.

### 4.5 test_repository.py

Az adatbázis-műveleteket ellenőrzi.

### 4.6 test_audit_logs.py

Az adminisztratív műveletek naplózását ellenőrzi.

### 4.7 test_ai_service.py

Az AIService működését ellenőrzi külső API-hívás nélkül.

## 5. Hitelesítési tesztek

Ellenőrizendő esetek:

- sikeres regisztráció;
- már létező e-mail-cím elutasítása;
- érvénytelen regisztrációs adatok elutasítása;
- új felhasználó alapértelmezett `member` szerepköre;
- jelszó hash-elve kerül az adatbázisba;
- sikeres bejelentkezés;
- hibás jelszó elutasítása;
- kijelentkezés;
- bejelentkezés nélküli hozzáférés elutasítása a védett oldalakhoz.

Kiemelt biztonsági ellenőrzés:

A regisztrációs űrlap nem engedheti meg, hogy a felhasználó saját szerepkört válasszon.

A szerveroldali logika minden új regisztrációhoz automatikusan `member` szerepkört rendel.

## 6. Ticketkezelési tesztek

Ellenőrizendő esetek:

- ticket sikeres létrehozása;
- hiányzó kötelező mezők elutasítása;
- ticket részleteinek lekérdezése;
- ticket státuszának módosítása;
- prioritás kezelése;
- operátor hozzárendelése;
- ticket lezárása;
- lezárási összefoglaló mentése;
- ticketesemények rögzítése.

A ticket létrehozásakor ellenőrizni kell, hogy a rendszer a bejelentkezett felhasználó azonosítóját használja.

A felhasználó nem küldheti be saját maga helyett egy másik felhasználó azonosítóját.

## 7. Jogosultsági tesztek

A jogosultságokat minden esetben szerveroldalon kell ellenőrizni.

### Member

- saját ticketjeit láthatja;
- más felhasználó ticketjeihez nem férhet hozzá;
- nem kezelhet adminisztratív funkciókat;
- nem módosíthat saját jogosultságot.

### Operator

- hozzáférhet a számára kiosztott ticketekhez;
- kezelheti az engedélyezett ticketműveleteket;
- nem férhet hozzá jogosulatlan adminisztratív funkciókhoz.

### Administrator

- végrehajthatja az engedélyezett adminisztratív műveleteket;
- member felhasználót operator szerepkörbe léptethet;
- nem adhat administrator vagy master_administrator jogosultságot.

### Master Administrator

- administrator jogosultságot adhat;
- kezelheti a magasabb szintű adminisztratív műveleteket;
- a jogosultságkezelési műveleteit naplózni kell.

A teszteknek igazolniuk kell, hogy a jogosultságok nem kerülhetők meg közvetlen URL-kérésekkel.

## 8. Adatelkülönítési tesztek

Különösen fontos annak ellenőrzése, hogy a felhasználók csak az engedélyezett adatokat érhetik el.

Ellenőrizendő:
- egy member nem láthatja más member ticketjeit;
- egy member nem módosíthat más member ticketjét;
- egy operator nem kezelhet más operátorhoz kiosztott ticketet, ha erre nincs jogosultsága;
- a szerver a bejelentkezett felhasználó azonosítóját használja;
- az adatbázis-lekérdezések paraméterezettek.

A teszteknek a jogosulatlan hozzáférés HTTP-válaszát is ellenőrizniük kell.

## 9. Repository és adatbázis tesztek

Az adatbázis-műveleteket külön tesztadatbázison kell ellenőrizni.

Az alkalmazás öt fő táblája:
- `users`;
- `departments`;
- `tickets`;
- `ticket_events`;
- `audit_logs`.

Ellenőrizendő:
- rekordok létrehozása;
- rekordok lekérdezése;
- rekordok módosítása;
- idegen kulcsok működése;
- egyedi mezők megszorításai;
- kapcsolódó rekordok lekérdezése;
- paraméterezett SQL használata.

A teszteknek ellenőrizniük kell, hogy a `tickets` tábla megfelelően kapcsolódik a felhasználókhoz és a részlegekhez.

## 10. Ticketesemények naplózásának tesztelése

A `ticket_events` tábla kizárólag ticketekhez kapcsolódó eseményeket tárol.

Ellenőrizendő:
- ticket létrehozásakor esemény rögzül;
- státuszváltozáskor esemény rögzül;
- ticket lezárásakor esemény rögzül;
- az esemény a megfelelő tickethez kapcsolódik;
- az eseményhez tartozó felhasználó megfelelően kerül rögzítésre;
- egy ticket eseményei lekérdezhetők.

A `ticket_id` kötelező mező, ezért minden ticketeseménynek egy létező tickethez kell kapcsolódnia.

## 11. Adminisztratív naplózás tesztelése

Az adminisztratív műveleteket külön `audit_logs` tábla tárolja.

Ellenőrizendő:
- adminisztratív művelet végrehajtásakor naplóbejegyzés készül;
- a műveletet végrehajtó felhasználó azonosítója rögzül az `actor_id` mezőben;
- az érintett felhasználó azonosítója rögzül a `target_user_id` mezőben, ha van ilyen;
- a művelet típusa az `action` mezőben szerepel;
- a részletek a `details` mezőben tárolódnak;
- a naplóbejegyzés időpontja rögzül;
- a naplóbejegyzések lekérdezhetők.

Külön tesztelendő:
- member → operator előléptetés naplózása;
- administrator jogosultság kiosztásának naplózása;
- felhasználói státusz módosításának naplózása;
- jogosulatlan adminisztratív művelet elutasítása.

Az adminisztratív műveleteket nem a `ticket_events`, hanem az `audit_logs` táblában kell rögzíteni.

A normál administrator nem törölheti az adminisztratív naplóbejegyzéseket.

## 12. AIService tesztelése

Az AIService tesztelése során nem szükséges valódi OpenRouter API-hívást végrehajtani.

A külső API válaszát mock objektummal kell helyettesíteni.

Ellenőrizendő:
- megfelelő kérésadatok összeállítása;
- kategóriajavaslat feldolgozása;
- prioritásjavaslat feldolgozása;
- hibás AI-válasz kezelése;
- API-hiba kezelése;
- hiányzó API-kulcs kezelése;
- lezárási összefoglaló feldolgozása.

Az AI által adott javaslat nem írhatja felül az alkalmazás szerveroldali jogosultsági szabályait.

## 13. Automatikus operátorkiosztás tesztelése

Az AssignmentService működését külön ellenőrizni kell.

Ellenőrizendő:
- a legkevesebb aktív ticketet kezelő operátor kiválasztása;
- döntetlen esetén a régebben kiosztott operátor kiválasztása;
- inaktív operátor nem kaphat új ticketet;
- megfelelő operátor hiányában a rendszer kezelje a helyzetet hiba nélkül.

A kiosztás eredményét az adatbázisban is ellenőrizni kell.

## 14. Minimális tesztkövetelmény

A projektnek legalább 5 működő automatizált pytest teszttel kell rendelkeznie.

A teszteknek több különböző funkcionális területet kell lefedniük.

Javasolt minimális lefedettség:
1. sikeres regisztráció;
2. hibás bejelentkezés elutasítása;
3. saját és más felhasználó ticketjei közötti adatelkülönítés;
4. ticket létrehozása és eseménynaplózása;
5. jogosulatlan szerepkör-módosítás elutasítása;
6. adminisztratív művelet naplózása;
7. AIService válaszának feldolgozása mockolt API-val.

Az öt teszt a tanfolyami minimum, a felsorolt hét eset pedig a projekt javasolt alaptesztje.

## 15. Tesztek futtatása

A tesztek futtatása a projekt virtuális környezetében történik.

Parancs:

```powershell
python -m pytest -v
```

Egyetlen tesztfájl futtatása:

```powershell
python -m pytest tests/test_auth.py -v
```

A teszteknek hibamentesen kell lefutniuk a végleges projekt leadása előtt.

## 16. Folyamatos integráció

A GitHub Actions segítségével a tesztek automatikusan lefutnak a repositoryba történő push és pull request eseményeknél.

A CI-folyamat feladata:
- Python környezet előkészítése;
- függőségek telepítése;
- Ruff ellenőrzés futtatása;
- pytest tesztek futtatása.

A hibás teszt vagy kódellenőrzés sikertelen CI-folyamatot eredményez.

## 17. Tesztelési elfogadási feltételek

A projekt akkor tekinthető megfelelően teszteltnek, ha:
- a regisztráció és bejelentkezés működik;
- a jelszavak hash-elve tárolódnak;
- a szerepkörök szerveroldalon ellenőrzöttek;
- a felhasználói adatok megfelelően elkülönülnek;
- a ticketek létrehozása és kezelése működik;
- a ticketesemények naplózása működik;
- az adminisztratív műveletek naplózása működik;
- az AIService mockolt API-val tesztelhető;
- legalább 5 automatizált teszt sikeresen lefut;
- a GitHub Actions CI-folyamat sikeres.

---

**Dokumentum vége**