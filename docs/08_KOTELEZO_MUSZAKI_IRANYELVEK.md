# Kötelező műszaki és architekturális irányelvek – WorkDesk AI

**Állapot:** kötelező projektirányelv.  
**Alap:** a Python + Flask + SQLite + AI Project Work tanári követelményei, a WorkDesk AI korábban jóváhagyott üzleti és jogosultsági szabályaival összehangolva.

Ez a dokumentum a WorkDesk AI fejlesztése során kötelező minimumokat rögzíti. A tanári követelmények nem írhatják felül a projekt korábban elfogadott biztonsági, szerepkör- és munkafolyamat-szabályait.

## 1. Moduláris Flask-architektúra

- Az alkalmazás **Application Factory** mintát használ: az alkalmazást a `create_app()` függvény hozza létre és konfigurálja.
- A funkciók Flask **Blueprints** modulokba kerülnek, legalább az alábbi felelősségi területekkel:
  - `auth`: bejelentkezés, kijelentkezés és admin által kezelt felhasználókezelés;
  - `main`: főoldal, bejelentések, feladatok és általános munkafolyamatok;
  - `ai` vagy domain-specifikus Blueprint: AI-funkciók és kapcsolódó végpontok.
- A route-ok ne tartalmazzanak adatbázis-hozzáférési vagy közvetlen LLM-integrációs üzleti logikát. A felelősségek külön Service és Repository rétegekben legyenek.
- A meglévő Model–Repository–Service–Route szétválasztást meg kell őrizni.

## 2. Relációs adatbázis és adatelkülönítés

- Az MVP adatbázisa SQLite.
- Legalább **két egymással kapcsolatban álló tábla** szükséges, elsődleges és idegen kulcsokkal.
- Az SQL-lekérdezések minden külső vagy felhasználói értéket paraméterezetten kezeljenek; tilos az értékeket SQL-karakterláncba fűzni.
- A felhasználóhoz tartozó rekordokat a bejelentkezett felhasználó azonosítójával (`user_id`) is korlátozni kell.
- A hozzáférés-ellenőrzés mindig szerveroldalon történjen. Az URL-ben vagy űrlapban kapott rekordazonosító önmagában nem jogosít hozzáférésre.
- A `user_id`-alapú szűrés mellett kötelező a WorkDesk AI meglévő szerepkör-, jogosultság- és részlegalapú korlátozásainak érvényesítése. Az operátorok csak az engedélyezett részleghez és ügyekhez férhetnek hozzá; bizalmas, más részleghez tartozó adatok nem szivároghatnak ki.
- A felhasználói adatokhoz kapcsolódó lekérdezések, módosítások és törlések esetén ugyanazt a szerveroldali jogosultsági ellenőrzést kell alkalmazni.

## 3. Hitelesítés és felhasználókezelés

A tanári Project Work regisztrációs, login- és logout-követelményeit a WorkDesk AI jóváhagyott működésével összhangban kell teljesíteni:

- Legyen biztonságos bejelentkezés és kijelentkezés.
- A felhasználói fiókok létrehozása **adminisztrátori művelet**. A dolgozók nem regisztrálhatnak önállóan.
- Az admin rendeli hozzá a felhasználó szerepkörét és részlegét a meglévő jogosultsági szabályok szerint.
- A jelszavak kizárólag biztonságos hash formájában tárolhatók a `werkzeug.security.generate_password_hash()` használatával; ellenőrzésük `check_password_hash()` segítségével történjen. Nyers jelszó nem tárolható és nem naplózható.
- A védett route-ok bejelentkezés-ellenőrzést használnak, például `@login_required` dekorátort.
- A bejelentkezés ellenőrzése nem helyettesíti a szerepkör-, részleg- és rekordtulajdonosi jogosultság ellenőrzését.
- A Master Admin kizárólagos jogosultsága a Master Admin fiókok és a kritikus biztonsági beállítások létrehozása, módosítása és törlése. Normál admin ilyen műveleteket nem végezhet.

## 4. AI-integráció

- Legalább egy ténylegesen működő LLM-funkció szükséges az MVP-ben.
- Az AI-integráció külön **`AIService`** rétegbe kerül. A Flask route és a Repository nem hívhat közvetlenül külső AI API-t vagy helyi modellt.
- Az AI-funkció lehet például kategorizálás, prioritásjavaslat, továbbítási javaslat, kontextuális chatbot vagy adatbázis-adatokból készített jelentés.
- Az AI kimenete nem írhatja felül automatikusan a szerveroldali jogosultsági szabályokat. Az AI javaslatot ad; a kritikus üzleti és jogosultsági döntéseket az alkalmazás validálja.
- Az API-kulcsok és egyéb titkok környezeti változókból vagy biztonságos titokkezelésből származzanak, ne kerüljenek a repositoryba.
- A tesztek ne függjenek szükségtelenül élő, fizetős AI API-hívásoktól; az AIService külső függősége tesztben helyettesíthető mockkal.

## 5. Kódminőség és tesztelés

- A Python-kód kövesse a PEP 8 konvenciókat.
- A Ruff lintellenőrzés és a Black formázásellenőrzés legyen része a fejlesztési ellenőrzőlistának:
  - `ruff check .`
  - `black --check .`
- A repository tartalmazzon tiszta, a projekthez igazított `.gitignore` fájlt. Legalább a virtuális környezetek, cache-ek, helyi adatbázisok, feltöltött/ideiglenes fájlok és titkos konfigurációs fájlok legyenek megfelelően kizárva.
- Legalább **öt működő automatikus pytest-teszt** szükséges. A tesztek valódi viselkedést ellenőrizzenek, ne üres vagy mindig sikeres tesztek legyenek.
- A tesztkörnyezet külön, izolált adatbázist és tesztkonfigurációt használjon; a fejlesztői vagy éles adatbázis nem sérülhet.
- A tesztlefedettségben jelenjen meg legalább a hitelesítés, a jogosultság/adatelkülönítés, egy adatbázis-művelet és egy AIService-viselkedés ellenőrzése.
- A CI-ben a Ruff, Black és pytest ellenőrzések automatikusan fussanak push és Pull Request eseményeknél. Sikertelen ellenőrzés esetén a GitHub státusz legyen sikertelen; a `main` ágba olvasztás blokkolását GitHub Ruleset/Branch Protection szabállyal kell kikényszeríteni.

## 6. A korábban elfogadott WorkDesk AI-szabályok elsőbbsége

A fenti technikai minimumok nem változtatják meg az alábbi projektkövetelményeket:

- Szerepkörök: Member/User, Operator, Admin és Master Admin.
- A normál admin nem hozhat létre, nem törölhet és nem módosíthat Master Admin fiókot, és nem módosíthat kritikus biztonsági beállításokat.
- A felhasználói fiókok létrehozása adminisztrátori feladat; önregisztráció nincs.
- Az operátorok hozzáférése részleghez és jogosultsághoz kötött, backend oldalon kikényszerítve.
- A munkafolyamat állapotai: Új → Ellenőrzés alatt → Kiosztva → Folyamatban → Információra vár → Megoldva → Lezárva.
- Az adminisztratív és üzleti naplók megőrzendők; a korábban rögzített naplózási és törlési korlátozások érvényben maradnak.
- Az operátori kiosztás, prioritási határidők, lezárási jelentés és egyéb jóváhagyott üzleti szabályok változatlanul kötelezők.

## 7. Elfogadási ellenőrzőlista

A Project Work akkor tekinthető a tanári műszaki minimumok szerint késznek, ha:

- [ ] `create_app()` és a szükséges Blueprints működnek.
- [ ] Legalább két kapcsolódó SQLite-tábla létezik, paraméterezett lekérdezésekkel.
- [ ] A `user_id`, szerepkör és részleg szerinti hozzáférés-ellenőrzés backend oldalon működik.
- [ ] Admin által kezelt fióklétrehozás, login és logout működik.
- [ ] A jelszavak hash-elve tárolódnak, a védett route-ok bejelentkezést követelnek.
- [ ] Legalább egy AI-funkció az `AIService` rétegen keresztül működik.
- [ ] A Ruff és Black ellenőrzések sikeresek.
- [ ] A `.gitignore` kizárja a helyi és titkos fájlokat.
- [ ] Legalább öt érdemi pytest-teszt sikeresen lefut.
- [ ] A CI ellenőrzi a kódot push és Pull Request esetén.
- [ ] A WorkDesk AI korábban jóváhagyott jogosultsági és üzleti szabályai nem sérülnek.
