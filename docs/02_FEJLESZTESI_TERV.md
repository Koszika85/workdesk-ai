# WorkDesk AI – Fejlesztési és haladási terv

## 1. Cél és időkeret

A cél hét napon belül egy működőképes, bemutatható MVP elkészítése a tanfolyam záróprojektjéhez. A terv a tanár eddig ismertetett kötelező követelményeihez igazodik.

A hét nap szoros időkeret. Elsőbbséget élveznek a kötelező funkciók és a stabil bemutatható folyamat; a kényelmi és későbbi vállalati funkciók csak akkor kerülnek be, ha az alapok már működnek.

## 2. Kötelező projektkövetelmények

- Flask alkalmazás Application Factory mintával.
- Legalább 3 Blueprint.
- Réteges felépítés: Model, Repository, Service, webes réteg.
- SQLite adatbázis, teljes CRUD és idegen kulcsok.
- Felhasználói regisztráció, validáció, bejelentkezés, kijelentkezés és védett oldalak.
- Két AI-használati mód: strukturált kimenet, valamint adat-alapú összefoglaló/jelentés vagy többfordulós chat.
- GET paraméterekkel működő dinamikus keresés és szűrés.
- Markdown-jelentés exportálása.
- Saját kivételek és legalább 6 automatizált pytest teszt.
- Black/Ruff konfiguráció.
- `.env`, `.env.example`, `.gitignore`, `requirements.txt` és README.
- Git használata `main` és fejlesztési/sprint ágakkal.
- Paraméterezett SQL-lekérdezések, titkok kizárása a Gitből.

## 3. Hét napos ütemterv

| Nap | Fő feladat | Elvárt eredmény |
|---|---|---|
| 1. nap | Magyar projektterv, User Story-k, funkcionális követelmények, adatbázisterv, Git-struktúra | Jóváhagyott terv és adatmodell |
| 2. nap | SQLite, Model és Repository réteg | Adatbázis és tesztelhető CRUD |
| 3. nap | Service réteg, üzleti szabályok, kivételek, pytest | Működő backend-logika és legalább 6 teszt |
| 4. nap | AI-integráció | Strukturált bejelentés-elemzés és adat-alapú összefoglalás |
| 5. nap | Flask Application Factory, Blueprint-ek, hitelesítés, alap UI | Böngészőből használható alkalmazás |
| 6. nap | Keresés, szűrés, dashboard, Markdown-export | Bemutatható fő felhasználói folyamat |
| 7. nap | Integrációs teszt, hibajavítás, README, dokumentáció és bemutató | Stabil, dokumentált MVP |

Az ütemezés a tanár által már tanított anyagokra és a következő napokban tanított Flask-ismeretekre épül. Nem kezdünk el előre olyan technológiát implementálni, amelyet még nem vettetek át, kivéve ha a tanár kifejezetten kéri.

## 4. Munkaszakaszok és készültségi feltételek

Egy funkció akkor tekinthető késznek, ha:
1. a követelmény egyértelmű;
2. a megvalósítás a megfelelő rétegbe került;
3. a normál és hibás eseteket ellenőriztük;
4. a kapcsolódó tesztek lefutottak;
5. a dokumentáció és a fejlesztési napló frissült;
6. a változás Git commitban rögzült.

## 5. Git-munkafolyamat

- `main`: stabil, bemutatható állapot.
- `sprint-1`: az első MVP sprint integrációs ága.
- Rövid életű `feature/*` ágak: egy-egy elkülönített fejlesztési feladathoz.
- A kész és ellenőrzött funkciók a sprint ágba kerülnek; stabil állapotot csak ellenőrzés után integrálunk a `main` ágba.

Tervezett ágak:
- `feature/database`
- `feature/backend`
- `feature/ai`
- `feature/flask-ui`
- `feature/reporting`

## 6. Napi dokumentálás

Minden munkaszakasz végén frissítjük a `docs/07_FEJLESZTESI_NAPLO.md` fájlt. Rögzítjük:
- a dátumot és az elvégzett feladatokat;
- a létrehozott vagy módosított fájlokat;
- a tesztelés eredményét;
- a Git-ágat és a commitot;
- a nyitott kérdéseket és akadályokat;
- a következő konkrét lépést.

## 7. Tudatosan későbbre halasztott funkciók

A bérszámfejtés, pénzügyi modul, munkaidő-nyilvántartás, ERP/HR-integráció és teljes vállalati jóváhagyási hierarchia a tanfolyam utáni bővítési terv része. Ezeket az első adatmodell és architektúra úgy vegye figyelembe, hogy később bővíthető maradjon, de most ne növeljék az MVP kockázatát.
