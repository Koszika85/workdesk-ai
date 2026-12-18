# WorkDesk AI – User Stories

**Verzió:** 1.0  
**Állapot:** Tervezési dokumentum  
**Projekt:** WorkDesk AI

## 1. A dokumentum célja

Ez a dokumentum a WorkDesk AI felhasználói igényeit írja le az egyes szerepkörök szemszögéből.

A User Story-k azt határozzák meg, hogy az egyes felhasználók mit szeretnének elvégezni az alkalmazásban, és miért van szükségük az adott funkcióra.

A rendszer négy szerepkört támogat:

- Member
- Operator
- Administrator
- Master Administrator

## 2. Regisztráció és hitelesítés

### US-01 – Nyilvános regisztráció

**Felhasználóként** szeretnék önállóan regisztrálni az alkalmazásba, hogy más felhasználó segítsége nélkül is hozzáférhessek a rendszerhez.

Elfogadási feltételek:
- A regisztráció nyilvánosan elérhető.
- A regisztrációhoz név, e-mail-cím és jelszó szükséges.
- Az e-mail-címnek egyedinek kell lennie.
- A jelszó biztonságos hash formában kerül tárolásra.
- Az új felhasználó alapértelmezett szerepköre `member`.
- A regisztrációs űrlapon nem lehet szerepkört választani.
- A felhasználó nem adhat magának adminisztrátori jogosultságot.

### US-02 – Bejelentkezés

**Regisztrált felhasználóként** szeretnék bejelentkezni az alkalmazásba, hogy elérhessem a szerepkörömnek megfelelő funkciókat.

Elfogadási feltételek:
- A bejelentkezés e-mail-cím és jelszó segítségével történik.
- A rendszer ellenőrzi a megadott adatokat.
- Hibás adatok esetén a rendszer nem engedélyezi a belépést.
- Sikeres bejelentkezés után a felhasználó hitelesített munkamenetet kap.

### US-03 – Kijelentkezés

**Bejelentkezett felhasználóként** szeretnék biztonságosan kijelentkezni, hogy más ne férhessen hozzá a fiókomhoz az eszközömön.

Elfogadási feltételek:
- A kijelentkezés megszünteti az aktív felhasználói munkamenetet.
- Kijelentkezés után a védett oldalak nem érhetők el újabb bejelentkezés nélkül.

## 3. Member – Alapfelhasználó

### US-04 – Saját ticket létrehozása

**Memberként** szeretnék új ticketet létrehozni, hogy jelezhessem a problémámat vagy a segítségre vonatkozó igényemet.

Elfogadási feltételek:
- A ticket tartalmazza a tárgyat és a leírást.
- A ticket automatikusan kapcsolódik a létrehozó felhasználóhoz.
- A rendszer elmenti a létrehozás időpontját.
- A rendszer rögzíti a ticket kezdeti státuszát.
- A rendszer AI-alapú kategória- és prioritásjavaslatot készíthet.
- AI-hiba esetén a ticket manuálisan is létrehozható.

### US-05 – Saját ticketek megtekintése

**Memberként** szeretném megtekinteni a saját ticketjeimet, hogy ellenőrizhessem a kéréseim állapotát.

Elfogadási feltételek:
- A member csak a saját ticketjeit láthatja.
- A listában megjelenik a ticket tárgya, státusza, prioritása és létrehozási ideje.
- A felhasználó megnyithatja a saját ticketje részleteit.
- Más felhasználók ticketjei nem érhetők el számára.

### US-06 – Ticket állapotának követése

**Memberként** szeretném látni a ticketem aktuális állapotát, hogy tudjam, hol tart az ügyintézés.

Elfogadási feltételek:
- A ticket részleteinél megjelenik az aktuális státusz.
- A felhasználó láthatja a tickethez kapcsolódó, számára megjeleníthető eseményeket.
- A lezárt tickethez tartozó összefoglaló jelentés megtekinthető.

## 4. Operator – Ügyintéző

### US-07 – Kiosztott ticketek megtekintése

**Operátorként** szeretném megtekinteni a hozzám rendelt ticketeket, hogy elvégezhessem a szükséges ügyintézést.

Elfogadási feltételek:
- Az operator megtekintheti a hozzá rendelt ticketeket.
- A ticketeknél látható a tárgy, leírás, prioritás és státusz.
- Az operator nem férhet hozzá más operátor kizárólagosan hozzá rendelt ticketjeihez, kivéve ha külön felügyeleti jogosultsága van.

### US-08 – Ticket kezelése

**Operátorként** szeretném módosítani a rám kiosztott ticket státuszát, hogy jelezhessem az ügyintézés előrehaladását.

Elfogadási feltételek:
- Az operator módosíthatja a jogosultságának megfelelő ticket státuszát.
- A módosítás időpontja rögzítésre kerül.
- A státuszváltozás bekerül a ticket eseménynaplójába.
- A rendszer ellenőrzi, hogy az operator jogosult-e az adott ticket módosítására.

### US-09 – Ticket lezárása

**Operátorként** szeretném lezárni a megoldott ticketet, hogy az ügyintézés befejezettnek minősüljön.

Elfogadási feltételek:
- A lezárás csak megfelelő jogosultsággal végezhető el.
- A lezárás időpontja rögzítésre kerül.
- A rendszer eseményt rögzít a lezárásról.
- A rendszer AIService segítségével összefoglaló jelentést készíthet.
- AI-hiba esetén a lezárás nem akadályozható meg; szükség esetén manuális összefoglaló használható.

## 5. Administrator – Adminisztrátor

### US-10 – Felhasználók kezelése

**Adminisztrátorként** szeretném megtekinteni a felhasználókat és módosítani a member szerepkörét operator szerepkörre, hogy biztosíthassam a megfelelő ügyintézői jogosultságokat.

Elfogadási feltételek:
- Az administrator megtekintheti a felhasználók megfelelő adminisztratív adatait.
- Member felhasználót operator szerepkörre emelhet.
- Administrator vagy master administrator jogosultságot nem adhat.
- Nem módosíthatja saját jogosultságát administrator vagy master administrator szintre.
- Minden jogosultságmódosítás bekerül az adminisztratív `audit_logs` naplóba.

### US-11 – Ticketek felügyelete

**Adminisztrátorként** szeretném áttekinteni a ticketek állapotát és kiosztását, hogy felügyelhessem az ügyintézési folyamatokat.

Elfogadási feltételek:
- Az administrator a jogosultsági körének megfelelő ticketeket tekintheti meg.
- Ellenőrizheti a ticketek státuszát és prioritását.
- Megtekintheti a hozzárendelt operátort.
- A jogosultsági ellenőrzés szerveroldalon történik.

### US-12 – Eseménynapló megtekintése

**Adminisztrátorként** szeretném megtekinteni a jogosultságomnak megfelelő ticketeseményeket és adminisztratív naplóbejegyzéseket, hogy ellenőrizhessem a műveletek előzményeit.

Elfogadási feltételek:
- A rendszer rögzíti a fontos ticketműveleteket.
- A ticketekhez kapcsolódó eseményeket a rendszer a `ticket_events` táblában rögzíti.
- Az adminisztratív és jogosultságkezelési műveleteket a rendszer külön `audit_logs` táblában rögzíti.
- Az adminisztratív naplóbejegyzés tartalmazza a végrehajtó felhasználót, a művelet típusát és az időpontot.
- A normál administrator nem törölheti az adminisztratív naplóbejegyzéseket.

## 6. Master Administrator – Főadminisztrátor

### US-13 – Administrator jogosultság kiosztása

**Master Administratorként** szeretném administrator szerepkört adni egy felhasználónak, hogy új adminisztrátorokat jelölhessek ki a rendszerben.

Elfogadási feltételek:
- Administrator jogosultságot kizárólag master administrator adhat.
- A master administrator előre létrehozott vagy seedelt fiókkal rendelkezik.
- A normál regisztráció nem hozhat létre master administrator vagy administrator fiókot.
- A jogosultságmódosítás bekerül az `audit_logs` adminisztratív naplóba.

### US-14 – Rendszerfelügyelet

**Master Administratorként** szeretném áttekinteni a rendszer felhasználóit, ticketjeit és adminisztratív eseményeit, hogy ellenőrizhessem a rendszer működését.

Elfogadási feltételek:
- A master administrator rendelkezik a rendszer felügyeletéhez szükséges jogosultságokkal.
- Megtekintheti a felhasználói és adminisztratív adatokat a rendszer szabályainak megfelelően.
- A fontos adminisztratív műveletek az `audit_logs` táblába kerülnek.
- A rendszer ellenőrzi a master administrator jogosultságát minden védett műveletnél.

## 7. AI-funkciók

### US-15 – Ticket automatikus elemzése

**Felhasználóként** szeretném, hogy a rendszer AI segítségével elemezze a ticket leírását, hogy gyorsabban megtörténhessen a megfelelő kategorizálás és prioritás meghatározása.

Elfogadási feltételek:
- Az AIService elküldi a szükséges ticketadatokat az OpenRouter API-n keresztül.
- Az AI kategória- és prioritásjavaslatot készít.
- Az AI routingjavaslatot is adhat a megfelelő ügyintézés támogatására.
- Az AI válaszát a rendszer ellenőrzi és validálja.
- Az AI nem adhat felhasználói jogosultságokat.
- Az AI javaslatai nem írhatják felül a szerveroldali jogosultsági szabályokat.
- AI-hiba esetén a rendszer lehetőséget biztosít a manuális ügyintézésre.

### US-16 – Lezárási összefoglaló készítése

**Operátorként** szeretném, hogy a rendszer AI segítségével összefoglalja a lezárt ticketet, hogy könnyen áttekinthető jelentés készüljön az elvégzett munkáról.

Elfogadási feltételek:
- Az összefoglaló a ticket releváns adatai alapján készül.
- Az összefoglaló a lezárt tickethez kapcsolódik.
- Az AI nem módosíthatja önállóan a ticket jogosultságait vagy státuszát.
- AI-hiba esetén a ticket lezárása továbbra is lehetséges.

## 8. Automatikus ticketkiosztás

### US-17 – Operátor automatikus kiválasztása

**Rendszerként** szeretnék olyan operátort kiválasztani az új tickethez, akinek a legkevesebb aktív ticketje van, hogy kiegyensúlyozott legyen a munkaterhelés.

Elfogadási feltételek:
- A rendszer figyelembe veszi az operátorok aktív ticketjeinek számát.
- A legkevesebb aktív ticketet kezelő operator kapja az új ticketet.
- Döntetlen esetén az a megfelelő operator kapja a ticketet, akinek a legutóbbi kiosztása régebben történt.
- A kiosztás eredménye elmentésre kerül.
- A kiosztási esemény bekerül a ticket eseménynaplójába.

## 9. Határidő és eseménynapló

### US-18 – Alapértelmezett célidő

**Felhasználóként** szeretném, hogy minden új tickethez alapértelmezett, 8 órás célidő tartozzon, hogy követhető legyen az ügyintézés elvárt időkerete.

Elfogadási feltételek:
- Az új ticket alapértelmezett célideje 8 óra.
- A célidő a ticket létrehozásához kapcsolódik.
- A célidő megjeleníthető a ticket részleteinél.
- A célidő ügyintézési célérték, nem garantált valós idejű teljesítési határidő.

### US-19 – Ticket eseményeinek követése

**Adminisztratív jogosultsággal rendelkező felhasználóként** szeretném megtekinteni a ticket fontos eseményeit, hogy visszakövethető legyen az ügyintézés története.

Elfogadási feltételek:
- A rendszer rögzíti a ticket létrehozását.
- Rögzíti a státuszváltozásokat.
- Rögzíti a ticketkiosztást.
- Rögzíti a lezárást.
- Az események tartalmazzák a végrehajtó felhasználót és az időpontot.
- A naplóbejegyzések normál administrator által nem törölhetők.

## 10. Közös biztonsági elvárások

Az összes User Story megvalósítására érvényesek az alábbi szabályok:

- A védett funkciók csak bejelentkezés után érhetők el.
- A jogosultságokat minden esetben a szerver ellenőrzi.
- A felhasználók csak a jogosultságuknak megfelelő adatokat érhetik el.
- A member csak a saját ticketjeit láthatja.
- Az operator csak a számára kiosztott ticketeket kezelheti, a külön adminisztratív jogosultságok kivételével.
- Az SQL-lekérdezések paraméterezettek.
- A jelszavak hash formában tárolódnak.
- Az API-kulcsok és titkos adatok környezeti változókban szerepelnek, és nem kerülhetnek a GitHub repositoryba.

## 11. MVP prioritás

A négy napos fejlesztési idő miatt a User Story-k megvalósítási sorrendje:

**Kötelező MVP-funkciók:**
1. US-01 – Nyilvános regisztráció
2. US-02 – Bejelentkezés
3. US-03 – Kijelentkezés
4. US-04 – Ticket létrehozása
5. US-05 – Saját ticketek megtekintése
6. US-07 – Kiosztott ticketek megtekintése
7. US-08 – Ticket kezelése
8. US-10 – Felhasználók kezelése és szerepkörök
9. US-13 – Administrator jogosultság kiosztása
10. US-15 – AI-alapú ticketelemzés
11. US-17 – Automatikus operátorkiosztás
12. US-19 – Eseménynapló

**A teljes MVP részeként megvalósítandó, egyszerűsített funkciók:**
- Ticket lezárása és összefoglaló jelentés.
- 8 órás alapértelmezett célidő.
- Adminisztratív felügyelet.
- Ticketek státusz- és prioritáskezelése.

A megvalósítás során a biztonsági és jogosultsági követelmények nem egyszerűsíthetők el.

---

**Dokumentum vége**