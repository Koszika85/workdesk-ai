# WorkDesk AI – Biztonsági terv

**Verzió:** 1.1  
**Állapot:** Javított tervezési dokumentum  
**Projekt:** WorkDesk AI

## 1. A dokumentum célja

A dokumentum meghatározza a WorkDesk AI alkalmazás biztonsági követelményeit és az alkalmazandó védelmi intézkedéseket.

A biztonság célja:
- a felhasználói fiókok védelme;
- a jogosulatlan hozzáférések megakadályozása;
- a felhasználói adatok elkülönítése;
- a szerepkörök szerveroldali ellenőrzése;
- a jelszavak biztonságos tárolása;
- az adminisztratív műveletek naplózása;
- a külső AI-szolgáltatás biztonságos használata.

## 2. Hitelesítés

Az alkalmazás regisztrációt és bejelentkezést biztosít.

A felhasználók e-mail-cím és jelszó segítségével jelentkezhetnek be.

### 2.1 Regisztráció

A regisztráció során:
- ellenőrizni kell a kötelező mezőket;
- ellenőrizni kell az e-mail-cím egyediségét;
- a jelszót biztonságos hash formában kell tárolni;
- minden új felhasználó automatikusan `member` szerepkört kap.

A regisztrációs űrlap nem tartalmazhat szerepkörválasztási lehetőséget.

A felhasználó nem adhat saját magának magasabb jogosultságot.

### 2.2 Jelszavak kezelése

A jelszavakat tilos egyszerű szövegként tárolni.

A Flask/Werkzeug biztonsági funkcióit kell használni:

- `generate_password_hash()`
- `check_password_hash()`

A bejelentkezés során a megadott jelszót a tárolt hash értékkel kell ellenőrizni.

### 2.3 Munkamenetek kezelése

A bejelentkezett felhasználó azonosítóját a Flask session segítségével kell kezelni.

A munkamenet biztonságához:
- megfelelő `SECRET_KEY` szükséges;
- a kijelentkezéskor a munkamenetet törölni kell;
- a munkamenethez kapcsolódó biztonsági beállításokat megfelelően kell konfigurálni.

## 3. Jogosultságkezelés

Az alkalmazás szerepköralapú hozzáférés-ellenőrzést használ.

A szerepköröket kizárólag a szerveroldali alkalmazás ellenőrizheti.

### 3.1 Szerepkörök

| Szerepkör | Jogosultság |
|---|---|
| `member` | Saját ticketek kezelése és megtekintése |
| `operator` | Hozzárendelt ticketek kezelése |
| `administrator` | Engedélyezett adminisztratív műveletek |
| `master_administrator` | Teljes adminisztratív jogosultságkezelés |

### 3.2 Jogosultsági szabályok

- A member nem férhet hozzá más felhasználó saját ticketjeihez.
- Az operator csak az engedélyezett ticketeket kezelheti.
- Az administrator member felhasználót operator szerepkörbe léptethet.
- Az administrator nem adhat administrator vagy master_administrator jogosultságot.
- A master_administrator adhat administrator jogosultságot.

A jogosultságokat minden védett útvonalon szerveroldalon kell ellenőrizni.

## 4. Védett útvonalak

A bejelentkezést igénylő útvonalakat `@login_required` dekorátorral kell védeni.

A szerepkörhöz kötött útvonalaknál külön jogosultságellenőrzést kell alkalmazni.

Például:
- adminisztrációs oldalak csak megfelelő adminisztrátori jogosultsággal érhetők el;
- ticketműveleteknél ellenőrizni kell a felhasználó és a ticket kapcsolatát;
- a felhasználó nem módosíthatja más felhasználó adatait jogosultság nélkül.

A jogosultságellenőrzés nem alapulhat kizárólag a kliensoldali felületen.

## 5. Adatelkülönítés

Az alkalmazásnak biztosítania kell, hogy minden felhasználó csak az engedélyezett adatokat érje el.

A felhasználó azonosítóját mindig a hitelesített munkamenetből kell meghatározni.

A szerver nem bízhat meg a kliens által beküldött `user_id` értékben.

Az adatbázis-lekérdezésekben szükség szerint felhasználóazonosító és jogosultsági feltételeket kell alkalmazni.

A jogosulatlan hozzáférést szerveroldalon kell elutasítani.

## 6. SQL-injekció elleni védelem

Az adatbázis-lekérdezések kizárólag paraméterezett SQL használatával történhetnek.

Nem szabad felhasználói adatokat közvetlenül SQL-parancsokba összefűzni.

A repository réteg felel a biztonságos adatbázis-műveletek végrehajtásáért.

## 7. CSRF-védelem

Az alkalmazásnak védenie kell a módosítást végző űrlapokat a Cross-Site Request Forgery támadások ellen.

A Flask-WTF CSRF-védelme használható a POST-kérések ellenőrzésére.

A módosítást végző műveletek nem használhatnak GET-kérést.

## 8. Környezeti változók és titkos adatok

A bizalmas konfigurációs értékeket környezeti változókban kell tárolni.

Fontos változók:
- `SECRET_KEY`
- `OPENROUTER_API_KEY`
- `OPENROUTER_MODEL`
- `DATABASE_PATH`

A valódi `.env` fájlt ki kell zárni a Git verziókezelésből.

A repositoryban csak `.env.example` szerepelhet mintaértékekkel.

## 9. AI-integráció biztonsága

Az AI-integráció az OpenRouter API segítségével működik.

Biztonsági követelmények:
- az API-kulcs nem kerülhet a forráskódba;
- az API-kulcs környezeti változóból töltődik be;
- a külső API hibáit kezelni kell;
- az AI-válaszokat ellenőrizni kell feldolgozás előtt;
- az AI nem kaphat közvetlen jogosultságkezelési feladatot;
- az AI nem módosíthatja önállóan a felhasználói szerepköröket;
- az AI-javaslatok nem írhatják felül a szerveroldali jogosultsági szabályokat.

Az AI által javasolt kategória és prioritás az alkalmazás üzleti logikáján keresztül kerülhet feldolgozásra.

## 10. Hibakezelés és biztonsági információk

A felhasználók számára nem szabad belső technikai információkat megjeleníteni.

A hibaüzenetek legyenek érthetők, de ne tartalmazzanak:
- adatbázis-kapcsolati adatokat;
- titkos kulcsokat;
- jelszóhash értékeket;
- teljes stack trace információkat;
- belső rendszerútvonalakat.

A technikai hibákat fejlesztői naplóban kell kezelni.

## 11. Eseménynaplózás és audit

Az alkalmazás két külön naplózási táblát használ.

### 11.1 Ticketesemények – `ticket_events`

A `ticket_events` tábla a ticketekhez kapcsolódó eseményeket tárolja.

Példák:
- ticket létrehozása;
- ticket státuszának módosítása;
- operátor hozzárendelése;
- ticket lezárása;
- tickethez kapcsolódó fontos műveletek.

A táblában a `ticket_id` kötelező, mert minden eseménynek egy létező tickethez kell kapcsolódnia.

### 11.2 Adminisztratív napló – `audit_logs`

Az `audit_logs` tábla az adminisztratív és jogosultságkezelési műveleteket tárolja.

Példák:
- member felhasználó operator szerepkörbe léptetése;
- administrator jogosultság kiosztása;
- felhasználó aktiválása vagy deaktiválása;
- egyéb fontos adminisztratív műveletek.

A tábla főbb mezői:
- `id`
- `actor_id`
- `target_user_id`
- `action`
- `details`
- `created_at`

Az `actor_id` azonosítja a műveletet végrehajtó felhasználót.

A `target_user_id` az érintett felhasználót azonosítja, ha a műveletnek van ilyen célpontja.

A két mező a `users` táblához kapcsolódik idegen kulccsal.

### 11.3 Naplóbejegyzések védelme

Az adminisztratív naplóbejegyzések nem törölhetők normál administrator jogosultsággal.

A naplókat csak megfelelő jogosultsággal lehet megtekinteni.

A naplózás célja a fontos műveletek visszakövethetősége.

## 12. Biztonsági HTTP-fejlécek

Az alkalmazásnak megfelelő HTTP biztonsági fejléceket kell beállítania.

Legalább az alábbi fejléc alkalmazandó:

`X-Content-Type-Options: nosniff`

További javasolt fejlécek:
- `X-Frame-Options: DENY`
- megfelelő `Content-Security-Policy`, amennyiben az alkalmazás erőforrásaihoz igazítható.

A fejléceket Flask `after_request` kezelővel lehet beállítani.

## 13. Adatbázis biztonsága

Az SQLite adatbázisfájlt nem szabad nyilvánosan elérhetővé tenni.

A fájlt a projekt `data/` mappájában kell tárolni.

A hozzáférést a szerveralkalmazásnak kell kezelnie.

Az adatbázisban:
- idegen kulcsokat kell használni;
- egyedi mezőket megfelelően kell védeni;
- paraméterezett SQL-lekérdezéseket kell alkalmazni;
- szükséges adatkapcsolatokat és megszorításokat kell beállítani.

## 14. Biztonsági ellenőrzések tesztelése

A biztonsági követelményeket automatizált tesztekkel is ellenőrizni kell.

Kiemelt tesztesetek:
- bejelentkezés nélküli hozzáférés elutasítása;
- hibás jelszó elutasítása;
- szerepkör jogosulatlan módosításának elutasítása;
- más felhasználó ticketjéhez történő hozzáférés elutasítása;
- jogosulatlan adminisztratív művelet elutasítása;
- ticketesemények megfelelő naplózása;
- adminisztratív műveletek megfelelő naplózása;
- adminisztratív napló törlésének tiltása normál administrator számára.

## 15. Biztonsági elfogadási feltételek

A projekt akkor tekinthető megfelelően védettnek, ha:
- a jelszavak hash-elve tárolódnak;
- a hitelesítés működik;
- a védett útvonalak megfelelő jogosultságellenőrzést használnak;
- a szerepkörök szerveroldalon kerülnek ellenőrzésre;
- a felhasználói adatok elkülönítése biztosított;
- az SQL-lekérdezések paraméterezettek;
- a CSRF-védelem működik;
- a titkos adatok nem kerülnek a GitHub repositoryba;
- az AI-integráció nem kerülheti meg az alkalmazás biztonsági szabályait;
- a ticketesemények a `ticket_events` táblába kerülnek;
- az adminisztratív műveletek az `audit_logs` táblába kerülnek;
- a biztonsági tesztek sikeresen lefutnak.

---

**Dokumentum vége**