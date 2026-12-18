# WorkDesk AI – Fejlesztési terv

## 1. A fejlesztés célja

A fejlesztési terv célja a WorkDesk AI működő MVP-változatának elkészítése négy munkanap alatt.

A fejlesztés során elsődleges szempont a tanfolyamon tanult technológiák és architekturális megoldások alkalmazása.

A projektet modulárisan, biztonságosan és tesztelhető módon kell felépíteni.

A fejlesztés során nem a funkciók mennyisége, hanem a kötelező követelmények helyes és működő megvalósítása az elsődleges.

## 2. Fejlesztési alapelvek

A teljes fejlesztési folyamat során az alábbi szabályokat kell betartani:

- A tanfolyami követelmények elsőbbséget élveznek.
- A projekt Application Factory mintát használ.
- A funkcionális modulokat Flask Blueprints segítségével kell elkülöníteni.
- Az adatbázis-műveleteket Repository réteg kezeli.
- Az AI-integráció külön `AIService` osztályba kerül.
- A jelszavak kizárólag hash formájában tárolhatók.
- A jogosultságokat minden esetben szerveroldalon kell ellenőrizni.
- A felhasználói adatok elkülönítése `user_id` alapú szűréssel történik.
- Az SQL-lekérdezések paraméterezettek.
- A titkos adatokat környezeti változókban kell tárolni.
- A fejlesztés során rendszeres Git-mentéseket kell készíteni.
- Minden fontos funkciót tesztelni kell.
- A kódnak meg kell felelnie a PEP 8 irányelveknek.

## 3. Első nap – Projektalapok és autentikáció

### 3.1. Projektkörnyezet kialakítása

Feladatok:

- Projekt virtuális környezetének létrehozása.
- Szükséges Python-csomagok telepítése.
- `requirements.txt` létrehozása.
- `.gitignore` beállítása.
- Projektmappák kialakítása.

### 3.2. Alkalmazásarchitektúra

Feladatok:

- Application Factory kialakítása `create_app()` függvénnyel.
- Flask Blueprints létrehozása.
- Konfigurációs rendszer kialakítása.
- SQLite adatbázis inicializálása.
- Adatbázis-kapcsolat kezelésének kialakítása.
- Repository réteg alapjainak elkészítése.

### 3.3. Felhasználókezelés

Feladatok:

- Felhasználói modell létrehozása.
- Nyilvános regisztráció megvalósítása.
- Új felhasználók automatikus `member` szerepköre.
- Regisztrációs adatok szerveroldali validálása.
- Jelszavak biztonságos hash-elése.
- Bejelentkezés és kijelentkezés.
- Munkamenetek kezelése.
- Védett útvonalak kialakítása `@login_required` segítségével.

### 3.4. Első napi ellenőrzési pont

A nap végére:

- Az alkalmazás elindul.
- A felhasználó regisztrálhat.
- A felhasználó be tud jelentkezni és ki tud jelentkezni.
- A jelszó hash formában kerül az adatbázisba.
- Az új felhasználó automatikusan `member` szerepkört kap.
- A védett oldalak bejelentkezés nélkül nem érhetők el.

## 4. Második nap – Bejelentések és jogosultságok

### 4.1. Adatbázis és kapcsolatok

Feladatok:

- A `users` tábla véglegesítése.
- A `departments` tábla létrehozása.
- A `tickets` tábla létrehozása.
- A `ticket_events` tábla létrehozása a ticketek eseményeihez.
- Az `audit_logs` tábla létrehozása az adminisztratív műveletekhez.
- Az öt tábla közötti idegen kulcsok és kapcsolatok beállítása.
- Paraméterezett SQL-lekérdezések alkalmazása.

### 4.2. Bejelentések kezelése

Feladatok:

- Új bejelentés létrehozása.
- Bejelentések listázása.
- Bejelentések részleteinek megtekintése.
- Feladatok státuszának módosítása.
- Prioritás és célidő kezelése.
- Keresés és szűrés.

### 4.3. Jogosultságkezelés

Feladatok:

- Member jogosultságok kialakítása.
- Operator jogosultságok kialakítása.
- Administrator jogosultságok kialakítása.
- Master Administrator jogosultságok kialakítása.
- Member felhasználók Operator szerepkörbe léptetése.
- Administrator jogosultság kizárólag Master Administrator által történő kiosztása.

### 4.4. Adatelkülönítés és eseménynapló

Feladatok:

- Szerveroldali `user_id` alapú adatszűrés.
- Saját bejelentésekhez való hozzáférés biztosítása.
- Operátorokhoz rendelt feladatok elkülönítése.
- Adminisztrátori hozzáférések ellenőrzése.
- Tickethez kapcsolódó műveletek rögzítése a `ticket_events` táblában.
- Adminisztratív és jogosultságkezelési műveletek rögzítése az `audit_logs` táblában.
- Annak ellenőrzése, hogy a két naplózási típus külön táblába kerül.

### 4.5. Második napi ellenőrzési pont

A nap végére:

- A felhasználók létrehozhatnak bejelentéseket.
- A feladatok megtekinthetők és módosíthatók.
- A szerepköröknek megfelelő jogosultságok működnek.
- A felhasználók nem férhetnek hozzá jogosulatlanul mások adataihoz.
- A fontos műveletek bekerülnek az eseménynaplóba.

## 5. Harmadik nap – AI-integráció és munkafolyamat

### 5.1. AIService kialakítása

Feladatok:

- Külön `AIService` osztály létrehozása.
- OpenRouter API-kapcsolat kialakítása.
- API-kulcs betöltése környezeti változóból.
- Hibakezelés és válaszellenőrzés kialakítása.
- Az AI-válaszok feldolgozása.

### 5.2. AI-funkciók

Feladatok:

- Bejelentések tartalmának elemzése.
- Kategóriajavaslat készítése.
- Prioritásjavaslat készítése.
- Megfelelő részleg vagy felelős kiválasztásának támogatása.
- Lezárási összefoglaló készítése.

Az AI által készített javaslatokat a szerveroldali üzleti logikának ellenőriznie kell.

### 5.3. Automatikus feladatkiosztás

Feladatok:

- Aktív operátorok lekérdezése.
- Operátorok aktív feladatainak megszámolása.
- A legkevesebb aktív feladattal rendelkező operátor kiválasztása.
- Azonos terhelés esetén a legrégebbi kiosztás figyelembevétele.
- A kiválasztott operátor hozzárendelése a feladathoz.

### 5.4. Adminisztrátori felület

Feladatok:

- Felhasználók áttekintése.
- Szerepkörök kezelése.
- Bejelentések és feladatok áttekintése.
- Eseménynapló megtekintése.
- Egyszerű vezetői áttekintő kialakítása.

### 5.5. Harmadik napi ellenőrzési pont

A nap végére:

- Az alkalmazás képes kommunikálni az OpenRouter API-val.
- Az AIService legalább egy valódi AI-funkciót működtet.
- A kategória- és prioritásjavaslatok feldolgozhatók.
- Az automatikus operátorkiosztás működik.
- A feladatok lezárásakor összefoglaló készíthető.
- Az adminisztrátori felület elérhető.

## 6. Negyedik nap – Tesztelés és bemutatás

### 6.1. Automatizált tesztelés

Feladatok:

- Pytest környezet kialakítása.
- Tesztadatbázis és fixture-ök létrehozása.
- A `ticket_events` és az `audit_logs` naplózási működésének külön tesztelése.
- Regisztráció tesztelése.
- Bejelentkezés tesztelése.
- Jogosultságok tesztelése.
- Adatelkülönítés tesztelése.
- Adatbázis-műveletek tesztelése.
- AIService tesztelése.

A projektnek legalább öt működő automatizált tesztet kell tartalmaznia.

Az AI-tesztek során nem szükséges minden esetben valódi API-hívást végrehajtani. A külső szolgáltatás válasza tesztkörnyezetben helyettesíthető.

### 6.2. Kódminőség

Feladatok:

- Ruff ellenőrzés futtatása.
- Black formázás futtatása.
- PEP 8 irányelvek ellenőrzése.
- Felesleges és nem használt kód eltávolítása.
- Hibakezelés ellenőrzése.
- Biztonsági beállítások ellenőrzése.

### 6.3. CI és verziókezelés

Feladatok:

- GitHub Actions munkafolyamat létrehozása.
- Automatizált tesztfuttatás beállítása.
- Függőségek telepítése a CI-környezetben.
- Teszteredmények ellenőrzése.
- Projektverzió mentése Git segítségével.

### 6.4. Dokumentáció és bemutatás

Feladatok:

- README frissítése.
- Telepítési útmutató elkészítése.
- Projektfunkciók bemutatása.
- Környezeti változók dokumentálása.
- Adatbázis felépítésének bemutatása.
- AI-integráció bemutatása.
- Ismert korlátozások dokumentálása.

### 6.5. Negyedik napi ellenőrzési pont

A projekt akkor tekinthető bemutathatónak, ha:

- Az alkalmazás tiszta környezetben telepíthető.
- A regisztráció és bejelentkezés működik.
- A szerepkörök és jogosultságok helyesen működnek.
- A felhasználói adatok elkülönülnek.
- A bejelentések és feladatok kezelhetők.
- Legalább egy AI-funkció működik.
- Az automatikus feladatkiosztás működik.
- Az automatizált tesztek sikeresen lefutnak.
- A GitHub Actions CI működik.
- A dokumentáció alkalmas a projekt bemutatására.

## 7. Prioritási szabályok és egyszerűsítések

A négynapos időkeret miatt a fejlesztés során az alábbi prioritásokat kell alkalmazni.

### 7.1. Nem egyszerűsíthető követelmények

- Application Factory.
- Blueprints.
- SQLite és összekapcsolt táblák.
- Repository réteg.
- Nyilvános regisztráció.
- Biztonságos autentikáció.
- Szerepköralapú jogosultságkezelés.
- Szerveroldali adatelkülönítés.
- Paraméterezett SQL.
- AIService és legalább egy működő AI-funkció.
- Automatizált tesztek.
- CI-alapú ellenőrzés.

### 7.2. Egyszerűsíthető funkciók

- A felhasználói felület legyen egyszerű és áttekinthető.
- A dashboard csak a legfontosabb adatokat jelenítse meg.
- A lezárási jelentés előre meghatározott Markdown-sablon alapján készülhet.
- Az AI csak javaslatokat készítsen.
- Az adminisztrációs felület alapvető funkciókat tartalmazzon.
- A későbbi vállalati integrációk ne kerüljenek bele az MVP-be.

## 8. Fejlesztési napló és ellenőrzés

A fejlesztés minden napján frissíteni kell a `docs/FEJLESZTESI_NAPLO.md` fájlt. Ez a napi munkanapló külön dokumentum, nem azonos a `07_PROJEKT_ARCHITEKTURA.md` fájllal.

A napló tartalmazza:

- Az adott napon elvégzett feladatokat.
- A létrehozott és módosított fájlokat.
- A felmerült hibákat.
- A hibák megoldását.
- A tesztek eredményét.
- A következő napra tervezett feladatokat.

A fejlesztés végén a naplónak pontosan tükröznie kell a projekt tényleges állapotát.

## 9. A fejlesztés végső célja

A négynapos fejlesztési időszak végére egy működő, moduláris, biztonságos és tesztelhető WorkDesk AI MVP elkészítése a cél.

A projektnek egyszerre kell bizonyítania a tanfolyamon elsajátított Python- és Flask-ismereteket, az adatbázis-kezelést, a biztonságos webalkalmazás-fejlesztést, az automatizált tesztelést és a mesterséges intelligencia gyakorlati integrációját.