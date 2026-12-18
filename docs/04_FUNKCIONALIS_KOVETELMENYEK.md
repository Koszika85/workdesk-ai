# WorkDesk AI – Funkcionális követelmények

**Verzió:** 1.0  
**Állapot:** Tervezési dokumentum  
**Projekt:** WorkDesk AI

## 1. A dokumentum célja

Ez a dokumentum meghatározza a WorkDesk AI alkalmazás funkcionális követelményeit.

A funkcionális követelmények leírják, hogy a rendszernek milyen műveleteket és szolgáltatásokat kell biztosítania a felhasználók számára.

A követelmények összhangban állnak a projektleírással és a User Stories dokumentummal.

## 2. Felhasználói regisztráció és hitelesítés

### FR-01 – Nyilvános regisztráció

A rendszernek biztosítania kell az új felhasználók nyilvános regisztrációját.

- A regisztrációhoz név, e-mail-cím és jelszó szükséges.
- Az e-mail-címnek egyedinek kell lennie.
- A rendszernek ellenőriznie kell a kötelező mezőket.
- Sikeres regisztráció után a felhasználó `member` szerepkört kap.
- A regisztrációs űrlapon nem lehet szerepkört választani.
- A szerepkört a szerveroldali alkalmazás határozza meg.

### FR-02 – Bejelentkezés

A rendszernek lehetővé kell tennie a regisztrált felhasználók bejelentkezését.

- Bejelentkezés e-mail-cím és jelszó alapján történik.
- A rendszer ellenőrzi a megadott adatokat.
- Hibás hitelesítési adatok esetén a belépést el kell utasítani.
- Sikeres belépés után felhasználói munkamenetet kell létrehozni.

### FR-03 – Kijelentkezés

A rendszernek biztosítania kell a biztonságos kijelentkezést.

- A kijelentkezés megszünteti az aktív munkamenetet.
- Kijelentkezés után a védett oldalak nem érhetők el újabb hitelesítés nélkül.

### FR-04 – Jelszavak biztonságos tárolása

A rendszer nem tárolhatja a felhasználók jelszavát egyszerű szövegként.

- A jelszavakat a Werkzeug biztonságos hash-funkcióival kell kezelni.
- A bejelentkezés során a tárolt hash alapján kell ellenőrizni a jelszót.

## 3. Jogosultságkezelés

### FR-05 – Szerepkörök kezelése

A rendszernek négy szerepkört kell támogatnia:

- `member`
- `operator`
- `administrator`
- `master administrator`

A szerepkörökhöz tartozó jogosultságokat a szerveroldali alkalmazásnak kell ellenőriznie.

### FR-06 – Member jogosultság

A member:
- regisztrálhat és bejelentkezhet;
- létrehozhat új ticketet;
- megtekintheti a saját ticketjeit;
- követheti a saját ticketjeinek állapotát;
- nem férhet hozzá más felhasználók privát ticketjeihez.

### FR-07 – Operator jogosultság

Az operator:
- megtekintheti a számára kiosztott ticketeket;
- kezelheti a jogosultsági körébe tartozó ticketeket;
- módosíthatja a ticketek státuszát;
- lezárhatja a megoldott ticketeket;
- nem férhet hozzá más operátor kizárólagosan kiosztott ticketjeihez, kivéve ha külön jogosultsága van.

### FR-08 – Administrator jogosultság

Az administrator:
- megtekintheti a felügyeleti feladataihoz szükséges felhasználói és ticketadatokat;
- member felhasználót operator szerepkörre emelhet;
- felügyelheti a ticketek kiosztását és állapotát;
- megtekintheti az adminisztratív eseménynaplót;
- nem adhat administrator vagy master administrator jogosultságot;
- nem törölheti az eseménynapló bejegyzéseit.

### FR-09 – Master Administrator jogosultság

A master administrator:
- előre létrehozott vagy seedelt fiókkal rendelkezik;
- administrator jogosultságot adhat megfelelő felhasználóknak;
- felügyelheti a rendszer adminisztratív működését;
- hozzáférhet a rendszer felügyeletéhez szükséges funkciókhoz.

Normál regisztrációval nem lehet master administrator vagy administrator jogosultságot szerezni.

### FR-10 – Szerveroldali jogosultság-ellenőrzés

A rendszernek minden védett művelet előtt ellenőriznie kell a felhasználó jogosultságát.

- A jogosultságellenőrzés nem alapulhat kizárólag a böngészőben megjelenített elemek elrejtésén.
- A jogosultságokat a szerveroldali route-okban vagy az azok által használt szolgáltatási rétegben kell ellenőrizni.
- Jogosulatlan műveletet a rendszernek el kell utasítania.

## 4. Ticketkezelés

### FR-11 – Ticket létrehozása

A rendszernek lehetővé kell tennie új ticket létrehozását.

A ticket legalább az alábbi adatokat tartalmazza:
- egyedi azonosító;
- létrehozó felhasználó azonosítója;
- tárgy;
- leírás;
- kategória;
- prioritás;
- státusz;
- létrehozás időpontja;
- célidő;
- hozzárendelt operator, ha már kiosztásra került.

A létrehozó felhasználót a rendszernek a hitelesített munkamenetből kell meghatároznia, nem pedig a kliens által küldött `user_id` értékből.

### FR-12 – Ticketek listázása

A rendszernek szerepkör alapján kell megjelenítenie a ticketeket.

- A member kizárólag a saját ticketjeit láthatja.
- Az operator a számára kiosztott ticketeket láthatja.
- Az administrator és master administrator a felügyeleti jogosultságuknak megfelelő adatokat láthatják.
- A szűrést szerveroldalon kell végrehajtani.

### FR-13 – Ticket részleteinek megtekintése

A rendszernek lehetővé kell tennie egy ticket részletes adatainak megtekintését.

A megjelenített adatok között szerepelhet:
- tárgy és leírás;
- kategória;
- prioritás;
- státusz;
- létrehozás időpontja;
- célidő;
- hozzárendelt operator;
- kapcsolódó események;
- lezárási összefoglaló, ha rendelkezésre áll.

A ticket részleteinek megtekintése előtt a rendszernek ellenőriznie kell a hozzáférési jogosultságot.

### FR-14 – Ticket státuszának kezelése

A rendszernek támogatnia kell a ticketek státuszának módosítását.

A státuszok:
- `open` – új vagy megnyitott;
- `in_progress` – folyamatban;
- `resolved` – megoldott;
- `closed` – lezárt.

A státusz módosítására csak megfelelő jogosultsággal rendelkező felhasználó jogosult.

Minden státuszváltozást rögzíteni kell az eseménynaplóban.

### FR-15 – Ticket prioritásának kezelése

A rendszernek támogatnia kell a ticketek prioritásának meghatározását.

A prioritások:
- `low`
- `medium`
- `high`
- `critical`

A prioritást az AIService javasolhatja, de a végleges értéket az alkalmazásnak kell ellenőriznie és elmentenie.

### FR-16 – Ticket lezárása

A megfelelő jogosultsággal rendelkező operator lezárhatja a megoldott ticketet.

- A lezárás időpontját rögzíteni kell.
- A lezárási műveletet naplózni kell.
- A rendszer megpróbálhat AI-alapú összefoglalót készíteni.
- Az AI szolgáltatás hibája nem akadályozhatja meg a ticket lezárását.

## 5. Automatikus ticketkiosztás

### FR-17 – Operator automatikus kiválasztása

Új ticket esetén a rendszernek automatikusan ki kell választania a megfelelő operátort.

A kiválasztás szabályai:
1. A rendszer megvizsgálja az operátorok aktív ticketjeinek számát.
2. Az új ticketet a legkevesebb aktív ticketet kezelő operator kapja.
3. Döntetlen esetén az kapja a ticketet, akinek a legutóbbi kiosztása régebben történt.
4. A kiválasztott operator azonosítóját a tickethez kell menteni.
5. A kiosztást rögzíteni kell az eseménynaplóban.

A kiosztási logika nem támaszkodhat az AI döntésére; azt az alkalmazás szerveroldali szabályai végzik.

## 6. AI-integráció

### FR-18 – AIService réteg

A rendszernek külön AIService réteget kell biztosítania az AI-funkciók kezelésére.

- Az AI-integrációt nem szabad közvetlenül a route-okba beépíteni.
- Az AIService felel az API-hívásokért és a válaszok feldolgozásáért.
- Az AI-szolgáltató az OpenRouter API.
- Az API-kulcsot környezeti változóban kell tárolni.
- Az API-kulcs nem kerülhet a Git repositoryba.

### FR-19 – Ticket kategorizálása

A rendszernek AI segítségével kategóriajavaslatot kell készítenie az új ticket leírása alapján.

- Az AI a ticket tartalmát elemzi.
- A válasznak a rendszer által elfogadott kategóriák egyikét kell tartalmaznia.
- Az ismeretlen vagy hibás AI-választ validálni kell.
- Az AI javaslata nem írhatja felül a szerveroldali jogosultságokat.

### FR-20 – Prioritásjavaslat

A rendszernek AI segítségével prioritásjavaslatot kell készítenie.

- A javaslat a ticket leírásán alapul.
- A válasz csak a megengedett prioritásértékeket tartalmazhatja.
- Hibás AI-válasz esetén biztonságos alapértelmezett vagy manuális érték használható.

### FR-21 – Routingjavaslat

A rendszernek lehetőséget kell biztosítania arra, hogy az AI javaslatot készítsen a ticket megfelelő kezelésére vagy kategóriájára.

A tényleges operátorkiosztást azonban az alkalmazás saját, szerveroldali terheléselosztási szabálya végzi.

### FR-22 – Lezárási összefoglaló

A rendszernek AI-alapú összefoglalót kell készítenie a lezárt ticket releváns adatai alapján.

- Az összefoglalónak a tickethez kell kapcsolódnia.
- Az összefoglaló nem módosíthatja a ticket státuszát vagy jogosultságait.
- AI-hiba esetén a lezárási folyamatnak tovább kell működnie.

### FR-23 – AI-hibák kezelése

A rendszernek kezelnie kell az AI-szolgáltatás hibáit.

- Hálózati hiba vagy API-korlát esetén a rendszer nem omolhat össze.
- Hibás vagy hiányos AI-választ nem szabad ellenőrzés nélkül felhasználni.
- Az AI-hiba nem akadályozhatja meg a ticket manuális létrehozását és kezelését.
- A rendszernek lehetőséget kell biztosítania manuális kategória- és prioritásmegadásra.

## 7. Határidőkezelés

### FR-24 – Alapértelmezett célidő

Minden új tickethez 8 órás alapértelmezett célidőt kell rendelni.

- A célidő a ticket létrehozásának időpontjától számítandó.
- A célidő értékét a rendszer tárolja.
- A célidő megjeleníthető a ticket részleteinél.
- A célidő ügyintézési célérték, nem garantált valós idejű teljesítési határidő.

## 8. Eseménynapló

### FR-25 – Ticketesemények rögzítése

A rendszernek a `ticket_events` táblában kell naplóznia a fontos ticketműveleteket.

Legalább az alábbi eseményeket kell rögzíteni:
- ticket létrehozása;
- ticketkiosztás;
- státuszváltozás;
- prioritásváltozás, ha módosítás történik;
- ticket lezárása;
- lezárási összefoglaló elkészítése, ha sikeres.

### FR-26 – Adminisztratív események rögzítése

A rendszernek a külön `audit_logs` táblában kell naplóznia a fontos adminisztratív és jogosultságkezelési műveleteket.

Például:
- member operator szerepkörre emelése;
- administrator jogosultság kiosztása;
- egyéb jogosultságmódosítások.

Az adminisztratív naplóbejegyzéseknek tartalmazniuk kell a végrehajtó felhasználót (`actor_id`), az érintett felhasználót (`target_user_id`, ha van), a művelet típusát (`action`), a részleteket és a művelet időpontját.

### FR-27 – Eseménynapló megtekintése és védelme

A rendszernek jogosultsághoz kell kötnie az eseménynapló megtekintését.

- A ticketesemények a `ticket_events` táblából kérdezhetők le.
- Az adminisztratív naplóbejegyzések az `audit_logs` táblából kérdezhetők le.
- A normál administrator csak a jogosultságának megfelelő naplóbejegyzéseket tekintheti meg.
- A normál administrator nem törölheti az `audit_logs` bejegyzéseit.
- Mindkét naplóhoz csak megfelelő jogosultsággal lehet hozzáférni.

## 9. Adatbázis és adatelkülönítés

### FR-28 – SQLite adatbázis

A rendszernek SQLite adatbázist kell használnia.

A projekt adatmodelljének az alábbi öt, egymással kapcsolatban álló táblát kell tartalmaznia:
- `users`
- `departments`
- `tickets`
- `ticket_events` – ticketekhez kapcsolódó események
- `audit_logs` – adminisztratív és jogosultságkezelési műveletek

A táblák közötti kapcsolatokat idegen kulcsokkal kell megvalósítani, ahol azok indokoltak.

### FR-29 – Paraméterezett SQL-lekérdezések

Minden adatbázis-lekérdezésnél paraméterezett SQL-t kell használni.

A felhasználói bemeneteket tilos közvetlenül SQL-parancsokba fűzni.

### FR-30 – Felhasználói adatok elkülönítése

A rendszernek szerveroldalon kell biztosítania a felhasználói adatok elkülönítését.

- A ticketek tulajdonosát `user_id` alapján kell meghatározni.
- A member csak a saját adatait és ticketjeit érheti el.
- A tickethez való hozzáférést minden lekérdezésnél ellenőrizni kell.
- A kliens által küldött azonosító önmagában nem jelent hozzáférési jogosultságot.
- Az adminisztratív hozzáférés csak a meghatározott szerepkörök és jogosultságok alapján engedélyezhető.

## 10. Alkalmazásarchitektúra és konfiguráció

### FR-31 – Application Factory

Az alkalmazásnak Flask Application Factory mintát kell használnia.

- Az alkalmazás létrehozása a `create_app()` függvényen keresztül történik.
- A konfigurációt az alkalmazás inicializálásakor kell betölteni.

### FR-32 – Blueprints

Az alkalmazás funkcionális részeit Flask Blueprints segítségével kell elkülöníteni.

A route-okat logikai funkciók szerint kell csoportosítani.

### FR-33 – Környezeti konfiguráció

A rendszernek támogatnia kell a környezeti változókból történő konfigurációbetöltést.

- A titkos kulcsokat és API-kulcsokat `.env` fájlban vagy megfelelő környezeti változóban kell tárolni.
- A `.env` fájlt ki kell zárni a Git verziókövetésből.
- A projektnek biztosítania kell a szükséges konfigurációs változók dokumentálását.

## 11. Funkcionális követelmények prioritása

A négy napos MVP fejlesztés során az alábbi sorrend alkalmazandó.

**Kritikus követelmények:**
- FR-01 – Regisztráció
- FR-02 – Bejelentkezés
- FR-03 – Kijelentkezés
- FR-04 – Jelszóhash
- FR-05–FR-10 – Jogosultságkezelés
- FR-11–FR-14 – Ticket létrehozása, listázása és kezelése
- FR-28–FR-30 – Adatbázis és adatelkülönítés
- FR-31–FR-33 – Alkalmazásarchitektúra és konfiguráció

**MVP-funkciók:**
- FR-15–FR-17 – Prioritás és automatikus kiosztás
- FR-18–FR-23 – AI-integráció
- FR-24 – Célidő
- FR-25–FR-27 – Eseménynapló
- FR-16 – Ticket lezárása

## 12. Elfogadási alapelv

Egy funkcionális követelmény akkor tekinthető teljesítettnek, ha:

1. A funkció a meghatározott szerepkörrel használható.
2. A szerveroldali jogosultság-ellenőrzés működik.
3. Az adatok megfelelően mentésre és visszaolvasásra kerülnek.
4. Hibás vagy jogosulatlan művelet esetén a rendszer megfelelően reagál.
5. A funkcióhoz tartozó teszt sikeresen lefut, ahol tesztelés szükséges.

---

**Dokumentum vége**