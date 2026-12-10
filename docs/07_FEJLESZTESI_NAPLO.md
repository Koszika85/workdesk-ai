# WorkDesk AI – Fejlesztési napló

A napló a projekt tényleges előrehaladását rögzíti. Csak elvégzett és ellenőrzött munkát jelölünk késznek; a tervezett feladatok nem számítanak befejezettnek.

## 2026-12-10 – Projektindítás és tervezési alapok

### Elvégzett tevékenységek

- A projekt neve és GitHub-repozitóriuma létrejött: [Koszika85/workdesk-ai](https://github.com/Koszika85/workdesk-ai).
- A repozitórium nyilvános, alapértelmezett ága: `main`.
- Létrejött a `README.md` a projekt rövid bemutatásával és a dokumentációs hivatkozásokkal.
- Létrejött a `sprint-1` ág a `main` kezdeti commitjából.
- A projekt alapdokumentációja magyar nyelven készül.
- A koncepció az egyszerű hibajegykezelőből általános vállalati belső kommunikációs és munkafolyamat-kezelő platformmá bővült.
- Rögzítettük, hogy az első cél egy hét alatt elkészíthető, bemutatható MVP; a pénzügyi, bér- és munkaidőmodulok későbbi bővítések.
- Elkészült a projektleírás és a hét napos fejlesztési terv.
- Elkészült és jóváhagyást kapott az első User Story: a dolgozó bármilyen munkahelyi problémát, kérést vagy igényt természetes nyelven jelenthet be; az AI javaslatot tesz a besorolásra, prioritásra és célrészlegre.
- Rögzítettük, hogy bizonytalan AI-besorolás esetén emberi ellenőrzés szükséges.
- Kidolgoztuk a részlegoperátor jogosultságfüggő ügykezelését: csak a szerepköre, részlege és egyedi engedélyei alapján releváns ügyeket láthatja és kezelheti.
- Meghatároztuk a két adminisztrátori szintet: Master adminisztrátor és Normál adminisztrátor.
- Rögzítettük, hogy a Master adminisztrátor teljes rendszerjogosultságot kap, míg a Normál adminisztrátor széles körű, de a kritikus biztonsági műveletekre korlátozott hozzáféréssel rendelkezik.
- Rögzítettük, hogy a hozzáférés-ellenőrzés szerveroldalon történik; az AI nem írhatja felül a jogosultságokat.
- **Pontosítottuk a négyszintű felhasználói hierarchiát:** Master adminisztrátor, Adminisztrátor, Operátor/moderátor és Tag/munkatárs. A Master adminisztrátor teljes jogosultságú; az Adminisztrátor nem törölhet vagy távolíthat el felhasználót, nem írhatja felül a Master adminisztrátor műveleteit, és csak Tagot léptethet elő Operátorrá. Adminisztrátori jogosultságot kizárólag a Master adminisztrátor adhat. Az Operátor ügyeket és adatokat módosíthat, de felhasználókat nem vehet fel vagy távolíthat el. A Tag a saját ügyeit és alapfunkcióit használja.
- Jóváhagytuk, hogy nyilvános önálló regisztráció nem lesz; új felhasználói fiókot adminisztrátor hoz létre.
- Rögzítettük, hogy minden felhasználó saját maga módosíthatja a jelszavát, a jelszavakat pedig biztonságos hash formában kell tárolni.
- Jóváhagytuk a kétféle jelszó-visszaállítási lehetőséget: e-mailes, időkorlátos visszaállító hivatkozás és adminisztrátori segítség.
- Rögzítettük, hogy a rendszer belső értesítéseket használ: a felhasználók a saját fiókjukban látják a számukra engedélyezett értesítéseket; külön e-mail értesítések nem készülnek.
- Jóváhagytuk, hogy a bejelentő a feldolgozás alatt további információt adhasson meg, és válaszolhasson az operátorok kérdéseire.
- Módosítottuk a bejelentő láthatósági szabályát: a saját ügyének teljes történetét láthatja, kivéve az egyedileg belső vagy bizalmas láthatóságúvá tett elemeket.
- Rögzítettük az ügybejegyzések három javasolt láthatósági szintjét: ügy résztvevői, belső, valamint korlátozott/bizalmas. A hozzáférést szerepkörök és egyedi jogosultságok is szabályozzák.
- Rögzítettük, hogy a bizalmas tartalom láthatósága elemenként szabályozható, így nem szükséges a teljes ügyet elrejteni; a szerveroldali jogosultság-ellenőrzés az API-válaszokra is kötelező.
- Jóváhagytuk, hogy az ügyért felelős operátor és az adminisztrátor a saját jogosultsági szintjén belül állíthassa a megjegyzések és események láthatóságát; a Master adminisztrátor minden ilyen beállítást felülbírálhat.

- Elfogadtuk az egyszerű auditnapló bevezetését a jogosultsági és láthatósági változtatások követésére, a fő alkalmazáskód túlzott bonyolítása nélkül. A napló rögzíti a módosítást végző felhasználót, az időpontot, az érintett ügyet vagy bejegyzést, valamint a korábbi és az új láthatósági szintet.
- Rögzítettük, hogy az auditnaplókat minden adminisztrátor – a Master és a Normál adminisztrátor is – megtekintheti. A megtekintési jogosultság önmagában nem jelent módosítási vagy törlési jogosultságot.
- A konkrét adatbázis-megvalósítás az adatbázis- és architektúratervezés során kerül meghatározásra.


- **Pontosítottuk az adminisztrátori jogosultsági modellt:** a Normál adminisztrátor hatásköre megegyezik a Master adminisztrátoréval, beleértve a teljes rendszerhez, a biztonsági beállításokhoz és az összes naplófájlhoz való hozzáférést, valamint a többi adminisztrátor tevékenységének megtekintését. Egyetlen kivétel, hogy a Normál adminisztrátor nem rendelkezik törlési jogosultsággal; a törlés a Master adminisztrátor hatásköre. Ez a pontosítás felülírja a korábbi, szűkebb normál adminisztrátori jogosultságokról szóló megfogalmazást.

### Létrehozott fájlok

- `README.md`
- `docs/01_PROJEKTLEIRAS.md`
- `docs/02_FEJLESZTESI_TERV.md`
- `docs/07_FEJLESZTESI_NAPLO.md`

### Git-állapot

- `main`: a kezdeti README commitot tartalmazza.
- `sprint-1`: a tervezési dokumentáció fejlesztési ága.
- A dokumentációs fájlok ezen a ponton a `sprint-1` ágon készülnek.

### Ellenőrzés

- A GitHub-repozitórium elérhető, a csatlakozás írási jogosultsága ellenőrizve.
- A kezdeti README commit sikeres.
- A `sprint-1` ág létrehozása sikeres.
- A programkód és az adatbázis még nem készült el.

### Nyitott feladatok

- További User Story-k kidolgozása, különösen a bejelentések állapotkövetése és a vezetői áttekintés témakörében.
- Funkcionális követelmények pontosítása.
- Relációs adatbázisséma és idegen kulcsok megtervezése.
- Architektúra és mappastruktúra véglegesítése.
- A szükséges Git feature ágak létrehozása a fejlesztési feladatok megkezdésekor.

### Következő lépés

A további felhasználói történetek kidolgozása: bejelentések állapotkövetése, vezetői áttekintés és belépési folyamat.

---

## Naplóbejegyzés-sablon

A következő munkaszakaszoknál ezt a szerkezetet használjuk:

### ÉÉÉÉ-HH-NN – Munkaszakasz címe

- **Cél:**
- **Elvégzett feladatok:**
- **Létrehozott/módosított fájlok:**
- **Tesztelés és eredmény:**
- **Git-ág és commit:**
- **Nyitott kérdések / akadályok:**
- **Következő lépés:**


### 2026-12-10 – Adminisztrátori előléptetési jogosultság pontosítása

- Jóváhagytuk, hogy a Normál adminisztrátor kizárólag Tagot léptethet elő Operátorrá.
- A Normál adminisztrátor nem léptethet elő Operátort Adminisztrátorrá, és más módon sem adhat Adminisztrátori jogosultságot.
- Adminisztrátori jogosultságot kizárólag a Master adminisztrátor adhat.
- A pontosítás a `docs/03_USER_STORIES.md` hierarchialeírásába is bekerült.


### 2026-12-10 – Ügyállapotok elfogadása

- Jóváhagytuk a bejelentések hét alapállapotát: Új, Ellenőrzés alatt, Kiosztva, Folyamatban, Információra vár, Megoldva és Lezárva.
- Rögzítettük az alapértelmezett állapotsorrendet a User Stories dokumentumban.
- Az „Információra vár” állapotból a bejelentő válasza után vissza lehet térni a „Folyamatban” állapotba; az automatikus vagy operátori vezérlés részlete még pontosítandó.
- A megengedett állapotátmeneteket és az egyes váltásokhoz szükséges szerepkör-jogosultságokat a következő tervezési lépésben határozzuk meg.
- A változtatás a `docs/03_USER_STORIES.md` fájl 8. fejezetébe került.


### 2026-12-10 – Ügyállapot-módosítási jogosultságok elfogadása

- Jóváhagytuk, hogy az AI az új bejelentést Ellenőrzés alatt állapotba helyezze, és javaslatot tegyen a besorolásra.
- Az operátor a saját jogosultsági körébe tartozó ügyek állapotát módosíthatja.
- Az Adminisztrátor és a Master adminisztrátor bármely ügy állapotát módosíthatja.
- A Tag közvetlenül nem módosíthatja az állapotot, de válaszolhat az információkérésre vagy kiegészítő adatot adhat meg; ezt követően az ügy visszatérhet a Folyamatban állapotba.
- Rögzítettük, hogy az állapotmódosítási jogosultságokat a rendszer szerveroldalon ellenőrzi.
- A szabályok bekerültek a `docs/03_USER_STORIES.md` 8. fejezetébe.


### 2026-12-10 – Megoldva állapot és az ügy lezárásának összevonása

- Jóváhagytuk, hogy a **Megoldva** állapot egyben az ügy végleges lezárását is jelentse.
- Külön **Lezárva** állapotot nem tartunk fenn, és nem vezetünk be külön bejelentői megerősítést vagy automatikus várakozási időt.
- Ezzel egyszerűsítjük az ügykezelési folyamatot, és csökkentjük az MVP határidő-kockázatát.
- A User Stories dokumentum 8. fejezetében a hét állapot hatra módosult.


### 2026-12-10 – Lezárt ügyek végleges kezelése

- Jóváhagytuk, hogy a **Megoldva** állapot végleges lezárást jelentsen; lezárt ügyet nem lehet újranyitni.
- Ha egy probléma ismét jelentkezik, új bejelentést kell létrehozni.
- Az új bejelentés hivatkozhat a korábbi kapcsolódó ügyre, így a korábbi előzmények visszakereshetők.
- Ezzel elkerüljük a lezárt ügyek újranyitásához szükséges külön folyamatot, és egyszerűen tartjuk az MVP működését.


### 2026-12-10 – Bejelentések megőrzése és hibás bejelentések kezelése

- Jóváhagytuk, hogy a bejelentések a normál ügykezelés során nem törölhetők.
- A téves vagy duplikált bejelentéseket törlés helyett megfelelő jelöléssel látjuk el.
- Az eredeti bejelentés és előzményei megmaradnak az ügytörténet és a statisztikák megőrzése érdekében.
- A szabály bekerült a `docs/03_USER_STORIES.md` 8. fejezetébe.


### 2026-12-10 – Bejelentések prioritási szintjeinek elfogadása

- Jóváhagytuk a három prioritási szintet: **Alacsony**, **Normál** és **Magas**.
- Az AI a bejelentés tartalma alapján javaslatot tesz a prioritásra.
- Az Operátor és az Adminisztrátor a saját jogosultsági körén belül módosíthatja a prioritást.
- A prioritási szintek és a módosítási jogosultságok bekerültek a `docs/03_USER_STORIES.md` 1. fejezetébe.


### 2026-12-10 – Prioritásmódosítási jogosultságok elfogadása

- Jóváhagytuk, hogy az Operátor a saját részlegéhez tartozó ügyek prioritását módosíthatja.
- Az Adminisztrátor és a Master adminisztrátor bármely ügy prioritását módosíthatja.
- A Tag nem módosíthat prioritást.
- A jogosultsági szabály bekerült a `docs/03_USER_STORIES.md` prioritási szakaszába.


### 2026-12-10 – Ügyek határidejének elfogadása

- Jóváhagytuk, hogy az ügyekhez határidő legyen rendelhető.
- A határidő az ügyintézés tervezését és nyomon követését segíti.
- Az MVP-ben nem készítünk automatikus késéskezelést vagy külön határidő-emlékeztető rendszert.
- A határidő beállításának és módosításának pontos jogosultságait a részletes funkcionális követelmények kidolgozásakor határozzuk meg.
- A szabály bekerült a `docs/03_USER_STORIES.md` 1. fejezetébe.


### 2026-12-10 – Egyetlen felelős operátor kijelölése ügyenként

- Jóváhagytuk, hogy egy ügyhöz egyszerre csak egy felelős operátor rendelhető.
- Több operátor egyidejű kijelölését nem vezetjük be az MVP-ben.
- A szabály bekerült a `docs/03_USER_STORIES.md` 8. fejezetébe.


### 2026-12-10 – AI-alapú operátorkijelölés és terhelésfigyelés

- Jóváhagytuk, hogy az AI ne csak a megfelelő részleget határozza meg, hanem az adott részleg releváns operátorához is rendelje az ügyet.
- A kijelölésnél figyelembe kell venni az operátor feladatkörét és aktuális aktív ügyterhelését.
- Egy ügyhöz továbbra is csak egy felelős operátor rendelhető.
- A kijelölés csak az ügy kezelésére jogosult operátorok közül történhet.
- Ha nincs megfelelő vagy jogosult operátor, az ügy emberi kijelölésre vár.
- A szabály bekerült a `docs/03_USER_STORIES.md` 8. fejezetébe.


### 2026-12-10 – Operátorkijelölés pontosítása: mindig a legkisebb aktív terhelés

- Pontosítottuk, hogy minden új ügy kiosztásakor a rendszer az adott részleghez tartozó, az ügy kezelésére jogosult operátorok közül azt választja, akinek éppen a legkevesebb aktív ügye van.
- A szakmai megfelelőség és a jogosultság előfeltétel; a terhelés összehasonlítása csak az ezeknek megfelelő operátorok között történik.
- Nincs szükség a már kiosztott ügyek automatikus áthelyezésére pusztán a később változó terhelés miatt.
- A pontosítás bekerült a `docs/03_USER_STORIES.md` 8. fejezetébe.


### 2026-12-10 – Aktív ügyterhelés meghatározása operátorkijelöléshez

- Jóváhagytuk, hogy az operátor terhelésének számításakor csak az aktív ügyek számítanak.
- Aktívnak számítanak az **Új**, **Ellenőrzés alatt**, **Kiosztva**, **Folyamatban** és **Információra vár** állapotú ügyek.
- A **Megoldva** állapotú, véglegesen lezárt ügyek nem számítanak bele az aktuális terhelésbe, de az ügytörténetben és a statisztikákban megmaradnak.
- A pontosítás bekerült a `docs/03_USER_STORIES.md` 8. fejezetébe.


### 2026-12-10 – Operátorkijelölési holtverseny feloldása

- Jóváhagytuk, hogy ha több megfelelő operátornak ugyanannyi aktív ügye van, az új ügyet az kapja, aki közülük a legrégebben kapott új ügyet.
- A sorrend meghatározásának alapja az operátor legutóbbi ügykiosztásának időpontja.
- A szabály kiegészíti a legkevesebb aktív ügy alapján működő automatikus kiosztást.
- A pontosítás bekerült a `docs/03_USER_STORIES.md` 8. fejezetébe.

### 2026-12-10 – Alapértelmezett határidők és módosítási jogosultságok

- Jóváhagytuk, hogy minden prioritási szinthez (Alacsony, Normál, Magas) külön alapértelmezett határidő tartozzon.
- Az ügy létrehozásakor a rendszer a prioritás alapján rendeli hozzá az alapértelmezett határidőt.
- Az Operátor a saját jogosultsági körébe tartozó ügyek határidejét szükség esetén módosíthatja.
- Az Adminisztrátor és a Master adminisztrátor bármely ügy határidejét módosíthatja; a Tag nem módosíthat határidőt.
- A három prioritási szint konkrét alapértelmezett időtartamát később határozzuk meg.
- A pontosítás bekerült a `docs/03_USER_STORIES.md` 1. fejezetébe.

### 2026-12-10 – Prioritásonkénti alapértelmezett határidők meghatározása

- Jóváhagytuk a három prioritási szinthez tartozó alapértelmezett határidőket:
  - **Magas:** 4 munkaóra.
  - **Normál:** 2 munkanap.
  - **Alacsony:** 5 munkanap.
- Az ügy létrehozásakor a rendszer a prioritás alapján rendeli hozzá a megfelelő alapértelmezett határidőt.
- Az Operátor a saját jogosultsági körébe tartozó ügyek határidejét szükség esetén módosíthatja; az Adminisztrátor és a Master adminisztrátor bármely ügyét módosíthatja.
- A konkrét időtartamok bekerültek a `docs/03_USER_STORIES.md` 1. fejezetébe.


### 2026-12-10 – A határidő számításának kezdőpontja

- Jóváhagytuk, hogy az ügy határidejének számítása már a bejelentés létrehozásának pillanatában elindul.
- Az AI-feldolgozás és az operátorhoz rendelés időtartama is beleszámít a határidőbe; ezek nem tolják későbbre a kezdőpontot.
- A prioritásonkénti alapértelmezett határidők változatlanok: **Magas: 4 munkaóra; Normál: 2 munkanap; Alacsony: 5 munkanap.**
- A döntés bekerült a `docs/03_USER_STORIES.md` 1. fejezetébe.


### 2026-12-10 – Határidő újraszámítása prioritásváltáskor

- Jóváhagytuk, hogy prioritásmódosításkor a rendszer az új prioritáshoz tartozó alapértelmezett határidőt alkalmazza.
- Az új határidő számítása továbbra is az eredeti bejelentés létrehozási időpontjától történik; a prioritásváltás nem indítja újra az időszámítást.
- Ha az új prioritáshoz tartozó számított határidő nem megfelelő, az arra jogosult Operátor vagy Adminisztrátor kézzel módosíthatja.
- A szabály bekerült a `docs/03_USER_STORIES.md` 1. fejezetébe.

### 2026-12-10 – A munkanap hosszának és az MVP határidő-számításának pontosítása

- Jóváhagytuk, hogy a határidők értelmezésénél egy munkanap alapértelmezett hossza **8 munkaóra**.
- Az MVP rövid fejlesztési határideje miatt nem készítünk külön munkanaptárat vagy összetett munkaidő-/munkanap-számítási rendszert.
- A határidőkezelés egyszerű marad; a pontosítás a docs/03_USER_STORIES.md 1. fejezetébe került.
