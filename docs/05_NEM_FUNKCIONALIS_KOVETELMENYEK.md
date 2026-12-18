# WorkDesk AI – Nem funkcionális követelmények

**Verzió:** 1.0  
**Állapot:** Tervezési dokumentum  
**Projekt:** WorkDesk AI

## 1. A dokumentum célja

Ez a dokumentum meghatározza a WorkDesk AI alkalmazás nem funkcionális követelményeit.

A nem funkcionális követelmények azt írják le, hogy a rendszernek milyen minőségi, biztonsági, teljesítménybeli és megbízhatósági elvárásoknak kell megfelelnie.

## 2. Biztonság

### NFR-01 – Jelszavak biztonságos tárolása

- A jelszavakat tilos egyszerű szövegként tárolni.
- A jelszavak hash-elésére a Werkzeug biztonságos függvényeit kell használni.
- A jelszó ellenőrzését a `check_password_hash()` függvénnyel kell elvégezni.

### NFR-02 – Hitelesítés és munkamenetek

- A védett oldalak csak bejelentkezett felhasználók számára érhetők el.
- A hitelesítést Flask session vagy a projektben meghatározott biztonságos munkamenet-kezelés biztosítja.
- Kijelentkezéskor a munkamenetet meg kell szüntetni.
- A bejelentkezési állapotot a szerveroldali alkalmazás ellenőrzi.

### NFR-03 – Jogosultságkezelés

- A jogosultságokat minden esetben szerveroldalon kell ellenőrizni.
- A felhasználó nem módosíthatja saját szerepkörét kliensoldali adatok manipulálásával.
- A normál administrator nem adhat administrator vagy master administrator jogosultságot.
- A master administrator jogosultságot csak megfelelően hitelesített, előre létrehozott fiók kaphatja meg.

### NFR-04 – CSRF-védelem

- Az állapotot módosító űrlapokat CSRF-védelemmel kell ellátni.
- A védelemnek ki kell terjednie a regisztrációra, bejelentkezésre és a ticketműveletekre is.
- A CSRF-token ellenőrzését a szerveroldalon kell elvégezni.

### NFR-05 – Biztonságos HTTP-válaszfejlécek

Az alkalmazásnak megfelelő biztonsági HTTP-fejléceket kell beállítania.

Legalább az alábbi fejlécet kell alkalmazni:

- `X-Content-Type-Options: nosniff`

További fejlécek, például `X-Frame-Options` vagy megfelelő `Content-Security-Policy`, a megvalósítás során alkalmazhatók.

## 3. Adatvédelem és adatelkülönítés

### NFR-06 – Felhasználói adatok elkülönítése

- A felhasználók csak a jogosultságuknak megfelelő adatokat érhetik el.
- A member kizárólag a saját ticketjeit láthatja.
- Az operator csak a számára kiosztott ticketeket kezelheti.
- Az adminisztratív hozzáférést külön jogosultsági szabályok határozzák meg.
- Az adatelkülönítést szerveroldali adatbázis-lekérdezésekkel kell biztosítani.

### NFR-07 – Adatbázis-biztonság

- Minden SQL-lekérdezést paraméterezetten kell végrehajtani.
- A felhasználói bemeneteket tilos közvetlenül SQL-parancsokba illeszteni.
- Az adatbázis-kapcsolatokat megfelelően le kell zárni.
- Az idegen kulcsok integritását az adatbázisban is biztosítani kell.

### NFR-08 – Eseménynapló integritása

- A ticketekhez kapcsolódó eseményeket a `ticket_events` táblában kell tárolni.
- Az adminisztratív és jogosultságkezelési műveleteket külön `audit_logs` táblában kell tárolni.
- Az adminisztratív naplóbejegyzésekhez kapcsolódjon a végrehajtó (`actor_id`), az érintett felhasználó (`target_user_id`, ha van) és az időpont.
- A normál administrator nem törölheti az `audit_logs` bejegyzéseit.
- Egyik napló tartalma sem módosítható jogosulatlanul.

## 4. AI-integráció megbízhatósága

### NFR-09 – AI-szolgáltatás hibakezelése

- Az AI-szolgáltatás hibája nem okozhatja az alkalmazás teljes leállását.
- A hálózati hibákat és API-hibákat megfelelően kezelni kell.
- Az AI válaszát feldolgozás előtt ellenőrizni kell.
- Hibás vagy hiányos válasz nem kerülhet ellenőrzés nélkül az adatbázisba.

### NFR-10 – AI és üzleti logika elkülönítése

- Az AI nem kezelhet közvetlenül felhasználói jogosultságokat.
- Az AI nem kerülheti meg a szerveroldali hozzáférés-ellenőrzést.
- Az AI javaslatot készít, az alkalmazás üzleti logikája végzi a végleges műveleteket.
- Az AIService külön rétegben működik.

### NFR-11 – API-kulcsok védelme

- Az OpenRouter API-kulcsot környezeti változóban kell tárolni.
- A titkos adatokat nem szabad a forráskódba írni.
- A `.env` fájlt ki kell zárni a Git verziókövetésből.
- A repositoryban csak egy `.env.example` fájl szerepelhet mintaértékekkel, valódi titkos adatok nélkül.

## 5. Teljesítmény és erőforrás-használat

### NFR-12 – Megfelelő válaszidő

- Az alapvető alkalmazásfunkcióknak normál fejlesztési és tesztelési környezetben gyorsan kell reagálniuk.
- Az adatbázis-lekérdezések nem végezhetnek szükségtelen teljes táblabeolvasást.
- Az AI-hívások válaszidejét külön kell kezelni az alkalmazás alapvető működésétől.

### NFR-13 – Külső API-hívások

- Az OpenRouter API-hívásoknál időkorlátot kell alkalmazni.
- A rendszernek kezelnie kell a szolgáltató átmeneti elérhetetlenségét.
- A külső API-hívás sikertelensége nem akadályozhatja a manuális ticketkezelést.

### NFR-14 – Erőforrás-használat

- Az alkalmazásnak a rendelkezésre álló fejlesztői hardveren is működőképesnek kell lennie.
- Nem használhat szükségtelenül nagy memóriát vagy processzorterhelést.
- A helyi fejlesztési környezetben nem szükséges külön GPU.

## 6. Megbízhatóság és adatkonzisztencia

### NFR-15 – Adatkonzisztencia

- A ticketekhez tartozó felhasználói és operátori kapcsolatoknak helyesnek kell lenniük.
- A kötelező adatbázis-kapcsolatokat idegen kulcsokkal kell biztosítani.
- A fontos, több adatbázis-műveletből álló műveleteket tranzakcióval kell végezni.
- Hiba esetén nem maradhatnak félkész, egymásnak ellentmondó adatállapotok.

### NFR-16 – Hibakezelés

- A felhasználó számára érthető hibaüzeneteket kell megjeleníteni.
- A belső technikai hiba részleteit nem szabad szükségtelenül megjeleníteni a felhasználói felületen.
- A hibákat a fejlesztő számára követhető módon kell naplózni.
- Az alkalmazás nem jeleníthet meg érzékeny konfigurációs vagy titkos adatokat hibaüzenetben.

## 7. Karbantarthatóság és kódminőség

### NFR-17 – Projektstruktúra

- Az alkalmazásnak moduláris felépítésűnek kell lennie.
- Flask Application Factory mintát kell használni `create_app()` függvénnyel.
- A route-okat Blueprints segítségével kell csoportosítani.
- Az adatbázis-kezelést, üzleti logikát és AI-integrációt külön rétegekben kell kezelni.

### NFR-18 – Kódstílus

- A Python-kódnak követnie kell a PEP 8 ajánlásait.
- A kódminőség ellenőrzésére Ruff használható.
- A kód formázására Black használható.
- A függvények és osztályok neveinek egyértelműnek és következetesnek kell lenniük.

### NFR-19 – Függőségek kezelése

- A projekt függőségeit `requirements.txt` fájlban kell rögzíteni.
- A fejlesztéshez külön Python virtuális környezetet (`.venv`) kell használni.
- A virtuális környezetet nem szabad a Git repositoryba feltölteni.

## 8. Tesztelhetőség

### NFR-20 – Automatizált tesztelés

- A projektnek pytest alapú teszteket kell tartalmaznia.
- Legalább öt működő automatizált tesztet kell készíteni.
- A teszteknek ki kell terjedniük a fő üzleti funkciókra.
- A jogosultságkezelést és az adatelkülönítést külön is tesztelni kell.
- Az AIService hibás válaszát és API-hibáját is ellenőrizni kell.

### NFR-21 – Tesztkörnyezet elkülönítése

- A tesztek nem használhatják a valódi felhasználói adatbázist.
- A teszteléshez külön ideiglenes SQLite adatbázist kell használni.
- A tesztek eredménye nem függhet a korábbi tesztek futásától.
- Az AI-funkciók teszteléséhez lehetőség szerint mockolt válaszokat kell használni, hogy a tesztelés ne fogyasszon szükségtelen API-keretet.

### NFR-22 – Folyamatos integráció

- A projektnek GitHub Actions alapú CI-folyamattal kell rendelkeznie.
- A CI-folyamatnak legalább a teszteket le kell futtatnia.
- A kódellenőrzési hibákat a fejlesztés során javítani kell.

## 9. Felhasználói felület

### NFR-23 – Egyszerű használhatóság

- A felületnek áttekinthetőnek és könnyen használhatónak kell lennie.
- A felhasználó csak a szerepkörének megfelelő funkciókat láthatja.
- Az űrlapoknak egyértelmű mezőneveket és hibaüzeneteket kell tartalmazniuk.
- A fontos műveletek eredményéről visszajelzést kell adni.

### NFR-24 – Reszponzív megjelenés

- A felületnek asztali számítógépen és kisebb képernyőn is használhatónak kell lennie.
- A Bootstrap 5 használható a reszponzív megjelenítés kialakításához.

## 10. MVP-hez kapcsolódó korlátozások

A négy napos fejlesztési idő miatt az alábbi korlátozások érvényesek:

- Nem szükséges nagyvállalati méretű skálázhatóság.
- Nem szükséges több szerveres elosztott infrastruktúra.
- Nem szükséges e-mail-integráció.
- Nem szükséges komplex, valós idejű értesítési rendszer.
- Nem szükséges külön AI-modell hosztolása.
- Az AI-funkciók az OpenRouter API-n keresztül működnek.
- A felület egyszerű, de használható és reszponzív kialakítású lehet.

A biztonsági, jogosultsági és adatelkülönítési követelmények akkor sem hagyhatók el, ha a projekt egyéb részeit egyszerűsítjük.

## 11. Elfogadási alapelv

A nem funkcionális követelmény akkor tekinthető teljesítettnek, ha:

1. A kapcsolódó biztonsági vagy minőségi elvárás megvalósult.
2. A működés teszteléssel ellenőrizhető.
3. A megoldás nem sérti a projekt architektúráját.
4. A megoldás nem veszélyezteti a felhasználói adatokat vagy a rendszer jogosultsági szabályait.

---

**Dokumentum vége**