# User Story-k

**Állapot:** kidolgozás alatt.

A User Story-k a WorkDesk AI véglegesített koncepciójához igazodnak. A cél, hogy a dolgozói igények, részleghez irányítás, ügyintézés, adminisztráció és vezetői áttekintés folyamatai egyértelműen szerepeljenek.

A dokumentumot először magyarul dolgozzuk ki. Az olasz fordítás csak a teljes magyar változat jóváhagyása után készül el.

## 1. Munkatársi bejelentés létrehozása

**Felhasználói történet**

Munkatársként szeretnék bármilyen munkahelyi problémát, kérést vagy igényt természetes nyelven bejelenteni, hogy az AI felismerje annak típusát, meghatározza a megfelelő részleget és prioritást, majd továbbítsa az ügyet az illetékeseknek.

**Példák**

- Alkatrész- vagy eszközigény.
- Gép meghibásodása.
- Gyártási probléma.
- Egyéb munkahelyi kérés vagy probléma.

**Működési szabályok**

- A dolgozónak nem kell előre kiválasztania a bejelentés kategóriáját vagy a címzett részleget.
- A dolgozó saját szavaival írja le a problémát vagy igényt.
- Az AI elemzi a szöveget, és javaslatot tesz az ügy típusára, prioritására és célrészlegére.
- A rendszer az ügyet a megfelelő munkafolyamatba irányítja.
- Ha az AI bizonytalan, emberi ellenőrzést kell kérni; nem hozhat megalapozatlan automatikus döntést.

**Elfogadott alapelv:** a bejelentés típusa és útvonala ne a dolgozó előzetes kategóriaválasztásától, hanem a bejelentés tartalmának elemzésétől függjön.

**Prioritási szintek**

- **Alacsony:** nem sürgős kérés vagy probléma.
- **Normál:** szokásos munkahelyi probléma vagy igény.
- **Magas:** sürgős probléma, amely akadályozza a munkavégzést.

Az AI a bejelentés tartalma alapján javaslatot tesz a prioritásra. Az Operátor a saját részlegéhez tartozó ügyek prioritását módosíthatja. Az Adminisztrátor és a Master adminisztrátor bármely ügy prioritását módosíthatja. A Tag nem módosíthat prioritást. A prioritás meghatározása nem írhatja felül a hozzáférési jogosultságokat.

**Ügyek határideje**

- Minden prioritási szinthez (Alacsony, Normál, Magas) tartozik egy alapértelmezett határidő.
- Az ügy létrehozásakor a rendszer a beállított prioritásnak megfelelő alapértelmezett határidőt rendeli az ügyhöz.
- A határidő számítása a bejelentés létrehozásának pillanatában indul; az AI-feldolgozás és az operátorhoz rendelés ideje is beleszámít.
- Ha az ügy prioritása később megváltozik, a rendszer az új prioritáshoz tartozó alapértelmezett határidőt alkalmazza, de annak számítása továbbra is az eredeti bejelentés létrehozási időpontjától történik.
- A prioritásváltás nem indítja újra a határidőt. Ha az új prioritáshoz tartozó számított határidő nem megfelelő, az arra jogosult Operátor vagy Adminisztrátor kézzel módosíthatja.
- Az Operátor a saját jogosultsági körébe tartozó ügyek határidejét szükség esetén módosíthatja.
- Az Adminisztrátor és a Master adminisztrátor bármely ügy határidejét módosíthatja.
- A Tag nem módosíthatja a határidőt.
- **Magas prioritás:** 4 munkaóra.
- **Normál prioritás:** 2 munkanap.
- **Alacsony prioritás:** 5 munkanap.
- Az MVP-ben nem készítünk automatikus késéskezelést vagy külön határidő-emlékeztető rendszert.
- A határidők értelmezésénél egy munkanap alapértelmezett hossza 8 munkaóra.
- Az MVP-ben nem készítünk külön munkanaptárat vagy összetett munkaidő-/munkanap-számítási rendszert; a határidőkezelés egyszerű marad.


## 2. Részleg operátorának ügykezelése

**Felhasználói történet**

Operátorként szeretném megtekinteni és kezelni a jogosultságomhoz és részlegemhez tartozó bejelentéseket, hogy elvégezhessem a rám bízott feladatokat, és nyomon követhessem azok állapotát.

**Működési szabályok**

- Az operátor csak azokat az ügyeket és adatokat láthatja, amelyekhez a szerepköre, részlege és egyedi jogosultságai hozzáférést biztosítanak.
- A saját részlegéhez tartozó, számára kiosztott vagy megtekintésre engedélyezett ügyeket kezelheti.
- Az engedélyezett ügyek állapotát frissítheti.
- Rögzítheti az elvégzett munkát és a kapcsolódó megjegyzéseket.
- Más részlegek nem releváns vagy bizalmas adatai nem jelenhetnek meg számára.
- A hozzáférést a szerveroldali rendszer ellenőrzi; az adatok puszta felületi elrejtése nem elegendő.

**Elfogadott alapelv:** a hozzáférés jogosultságfüggő. Minden felhasználó csak a munkájához szükséges és számára engedélyezett adatokat érheti el.

## 3. Felhasználói hierarchia és jogosultsági szintek

A rendszer jogosultsági modellje négyszintű, a klánokhoz hasonló hierarchiát követ. A magasabb szintű szerepkörök szélesebb hatáskörrel rendelkeznek. A jogosultságok szerveroldalon érvényesülnek.

### 3.1. Master adminisztrátor – vezető

A Master adminisztrátor a rendszer legmagasabb szintű vezetője.

- Teljes hozzáférése van minden részleghez, ügyhöz, felhasználóhoz, beállításhoz és naplóhoz.
- Felhasználókat és adminisztrátorokat hozhat létre, módosíthat, előléptethet, lefokozhat, letilthat és törölhet.
- Minden rendszer- és biztonsági beállítást kezelhet.
- Más adminisztrátorok műveleteit is felülbírálhatja vagy módosíthatja.
- Minden adat- és felhasználókezelési műveletre jogosult.

### 3.2. Adminisztrátor – második szint

Az adminisztrátor a Master adminisztrátoréhoz hasonló, teljes körű működtetési hatáskörrel rendelkezik, de a Master adminisztrátor kizárólagos műveleteibe nem avatkozhat be.

- A rendszer minden részlegét, ügyét, adatát, beállítását és naplóját megtekintheti és kezelheti.
- A Master adminisztrátor által végzett műveleteket, beállításokat vagy döntéseket nem módosíthatja, nem vonhatja vissza és nem írhatja felül.
- Felhasználókat – a saját hatáskörén belül – létrehozhat és módosíthat.
- Tagot előléptethet Operátorrá.
- Operátort nem léptethet elő Adminisztrátorrá, és más módon sem adhat Adminisztrátori jogosultságot.
- Adminisztrátori jogosultságot kizárólag a Master adminisztrátor adhat.
- Felhasználót nem törölhet és nem távolíthat el a rendszerből.
- A Master adminisztrátor által végzett műveletek naplóbejegyzéseit megtekintheti, de azokat nem módosíthatja vagy törölheti.

### 3.3. Operátor / moderátor – harmadik szint

Az operátor a napi működéshez szükséges adat- és ügykezelési feladatokat végezheti.

- A jogosultságának megfelelő ügyeket és adatokat megtekintheti és módosíthatja.
- Az ügyek állapotát frissítheti, megjegyzéseket és munkavégzési információkat rögzíthet.
- Nem hozhat létre és nem távolíthat el felhasználókat.
- Nem léptethet elő vagy fokozhat le felhasználókat.
- Nem módosíthatja a magasabb szintű szerepkörök és jogosultságok beállításait.

### 3.4. Tag / munkatárs – negyedik szint

A tag a rendszer alapfelhasználója.

- Bejelentéseket és kéréseket hozhat létre.
- Megtekintheti és követheti a saját ügyeit, azok számára engedélyezett előzményeit és értesítéseit.
- Kiegészítő információkat adhat meg, és válaszolhat az operátorok kérdéseire.
- Nem kezelhet más felhasználókat, és nem módosíthat adminisztrációs beállításokat.

**Elfogadott alapelv:** a Master adminisztrátor a legfelső szintű vezető, és kizárólag ő adhat Adminisztrátori jogosultságot. Az Adminisztrátor széles, a Masteréhez hasonló működtetési jogosultságot kap, de csak Tagot léptethet elő Operátorrá; Adminisztrátori jogosultságot nem adhat, felhasználót nem törölhet vagy távolíthat el, és nem avatkozhat be a Master adminisztrátor saját műveleteibe. Az Operátor módosítási és ügykezelési feladatokat végezhet, felhasználókat nem vehet fel és nem távolíthat el. A Tag a rendszer alapvető funkcióit használja.


## 4. Általános hozzáférés-ellenőrzési alapelv

A rendszer minden műveletnél ellenőrzi a bejelentkezett felhasználó szerepkörét, részlegét és konkrét jogosultságait. A felhasználó csak azokat az adatokat tekintheti meg és azokat a műveleteket végezheti el, amelyekre engedélyt kapott.

A jogosultságokat szerveroldalon is ellenőrizni kell. Az AI nem adhat felül jogosultságot, és nem tehet hozzáférhetővé olyan adatot, amelyet a felhasználó egyébként nem láthat.



## 5. Bejelentkezés és felhasználói fiókok kezelése

**Felhasználói történet**

Felhasználóként szeretnék biztonságosan bejelentkezni a rendszerbe, hogy a szerepkörömnek és jogosultságaimnak megfelelő funkciókat és adatokat érhessem el.

**Fiókkezelési szabályok**

- Nyilvános, önálló felhasználói regisztráció nincs.
- Új felhasználói fiókot adminisztrátor hozhat létre a saját jogosultsági szintjén belül.
- A fiók létrehozásakor meg kell adni a felhasználó szerepkörét és részlegét.
- A felhasználó a számára létrehozott fiókkal jelentkezik be.
- Az adminisztrátor a jogosultságainak megfelelően módosíthatja vagy letilthatja a felhasználói fiókokat.
- Adminisztrátori fiókok és Master adminisztrátori jogosultságok kezelése a korábban meghatározott adminisztrátori szintek szerint történik.

**Jelszókezelési szabályok**

- A felhasználó saját maga megváltoztathatja a jelszavát.
- A jelszómódosítás során a rendszer ellenőrzi a felhasználó személyazonosságát.
- A jelszavakat tilos olvasható, egyszerű szövegként tárolni; biztonságos, erre a célra készült jelszó-hash algoritmust kell használni.
- A kezdeti jelszó átadásának és az első belépéskori megváltoztatásának részletes folyamata a funkcionális és biztonsági követelmények kidolgozásakor kerül meghatározásra.

**Elfogadott alapelv:** a felhasználói fiókok létrehozása adminisztrátori feladat, a saját jelszó megváltoztatása viszont minden felhasználó számára elérhető funkció.


**Elfelejtett jelszó visszaállítása**

- A felhasználó kérhet jelszó-visszaállítást e-mailben küldött, időkorlátos és egyszer használható hivatkozással.
- Ha az e-mailes visszaállítás nem elérhető, a felhasználó az adminisztrátor segítségét kérheti.
- Az adminisztrátor csak a saját jogosultsági szintjén belül kezdeményezhet jelszó-visszaállítást.
- Az adminisztrátor nem ismerheti meg és nem tekintheti meg a felhasználó új jelszavát.
- A visszaállítási folyamat részletes biztonsági szabályait a funkcionális követelményeknél pontosítjuk.

**Elfogadott alapelv:** a jelszó-visszaállítás két módon legyen elérhető: e-mailes önkiszolgáló visszaállítással és adminisztrátori segítséggel.


## 6. Belső értesítések

**Felhasználói történet**

Felhasználóként szeretném a saját fiókomban megkapni a bejelentéseimmel és feladataimmal kapcsolatos értesítéseket, hogy követni tudjam az ügyek alakulását anélkül, hogy külön e-mail értesítéseket kapnék.

**Működési szabályok**

- Az értesítések a felhasználó saját fiókjában, a rendszeren belül jelennek meg.
- A felhasználó értesítést kaphat a saját bejelentése állapotváltozásáról.
- Értesítést kaphat, ha további információt kérnek tőle.
- Értesítést kaphat az ügy megoldásáról vagy lezárásáról.
- Az operátor a számára kiosztott vagy jogosultsága alapján elérhető új ügyekről kaphat belső értesítést.
- Minden felhasználó kizárólag a számára engedélyezett értesítéseket láthatja.
- A rendszer nem küld külön e-mail értesítéseket.

**Elfogadott alapelv:** az értesítések kizárólag a WorkDesk AI saját felületén, a felhasználó bejelentkezett fiókjában jelennek meg.


## 7. Bejelentés követése és kommunikáció a bejelentővel

**Felhasználói történet**

Dolgozóként szeretném a saját bejelentésem teljes, számomra engedélyezett történetét megtekinteni, a feldolgozás alatt további információkat hozzáadni és az operátorok kérdéseire válaszolni, hogy végig követni tudjam az ügyem alakulását, majd a lezárás eredményét is megismerhessem.

**A bejelentő számára látható tartalom**

- Az eredeti bejelentés teljes tartalma.
- A bejelentéshez kapcsolódó, résztvevők számára látható kérdések és válaszok.
- Az ügy állapotváltozásai és a bejelentővel megosztott tájékoztatások.
- A bejelentő által hozzáadott kiegészítések.
- A végleges megoldás vagy lezárási összefoglaló.
- A teljes ügytörténet minden olyan eleme, amelynek láthatósága nincs korlátozva.

**Bizalmas információk és láthatósági szintek**

Az ügy feldolgozása során keletkező minden megjegyzéshez, üzenethez vagy eseményhez láthatósági szint rendelhető. A láthatóságot az arra jogosult felhasználó állíthatja be.

Javasolt láthatósági szintek:

- **Ügy résztvevői:** a bejelentő és az ügy kezelésére jogosult résztvevők láthatják.
- **Belső:** csak a megfelelő jogosultságú operátorok és adminisztrátorok láthatják.
- **Korlátozott / bizalmas:** csak a külön engedélyezett szerepkörök vagy konkrét felhasználók láthatják.

**Működési szabályok**

- A bejelentő a feldolgozás alatt további információt fűzhet a saját ügyéhez.
- Válaszolhat az operátorok információkérő üzeneteire.
- A bejelentő az ügy teljes történetét megtekintheti, kivéve azokat az elemeket, amelyek láthatóságát belső vagy bizalmas szintre állították.
- A bizalmas jelölés és a hozzáférési jogosultságok az ügy egyes elemeire külön-külön is alkalmazhatók; nem szükséges az egész ügyet elrejteni.
- A láthatóságot az adott felhasználó szerepköre, részlege, egyedi jogosultságai és az elemhez rendelt láthatósági szint együttesen határozza meg.
- Az ügyért felelős operátor és az adminisztrátor a saját jogosultsági szintjén belül beállíthatja vagy módosíthatja egy megjegyzés, üzenet vagy esemény láthatóságát.
- A Master adminisztrátor minden láthatósági beállítást felülbírálhat.
- A Normál adminisztrátor és az operátor csak a számukra engedélyezett körben módosíthatja a láthatóságot; nem léphetik túl a saját jogosultságaikat.
- Az AI javasolhatja egy tartalom bizalmas jellegének felismerését, de önmagában nem adhat hozzáférést és nem írhatja felül a jogosultsági szabályokat.
- A hozzáférés-ellenőrzés szerveroldalon történik. A korlátozott tartalom nem kerülhet ki olyan felhasználóhoz sem API-válaszban, sem felületi elemként, akinek nincs hozzá jogosultsága.

**Elfogadott alapelv:** a bejelentő alapértelmezés szerint követheti a saját ügyének teljes, számára engedélyezett kommunikációját és előzményeit. A bizalmas információkat az ügy egészétől elkülönítve, elemenként lehet belső vagy korlátozott láthatóságúvá tenni, szerepkör- és egyedi jogosultságokkal kiegészítve.


**Egyszerű auditnapló a láthatósági változtatásokhoz**

A jogosultsági és láthatósági változtatásokat a rendszer egyszerű, külön naplózási megoldással rögzíti, hogy a megvalósítás ne bonyolítsa túl a fő alkalmazáskódot.

A napló legalább a következő adatokat tartalmazza:

- a módosítást végző felhasználó;
- a módosítás időpontja;
- az érintett ügy vagy bejegyzés azonosítója;
- a korábbi és az új láthatósági szint.

A naplófájlokat minden adminisztrátor – a Master és a Normál adminisztrátor is – megtekintheti. Ez a szabály a napló megtekintésére vonatkozik; a napló módosítására vagy törlésére nem ad automatikusan jogosultságot.

A részletes naplózási megoldást az adatbázis- és architektúratervezés során kell kialakítani.

## 8. Bejelentések állapotkövetése

**Felhasználói történet**

Felhasználóként szeretném látni a bejelentésem aktuális állapotát és annak változásait, hogy tudjam, hol tart az ügyintézés.

**Elfogadott ügyállapotok**

1. **Új** – a bejelentés beérkezett a rendszerbe.
2. **Ellenőrzés alatt** – a bejelentés ellenőrzése és besorolása folyamatban van.
3. **Kiosztva** – az ügyet hozzárendelték az illetékes részleghez vagy felelőshöz.

**Ügyfelelős kijelölése**

- Egy ügyhöz egyszerre csak egy felelős operátor rendelhető hozzá.
- Több operátor egyidejű kijelölésére nincs szükség az MVP-ben.
- A részleghez rendelés és az egyetlen felelős operátor kijelölése az ügykezelés része.
- Az AI a bejelentés tartalma alapján kiválasztja a releváns részleget, majd az adott részleg megfelelő operátorához rendeli az ügyet.
- Minden új ügy kiosztásakor a rendszer az adott részleg ügy kezelésére jogosult operátorai közül azt választja, akinek abban a pillanatban a legkevesebb aktív ügye van.
- Ha több megfelelő operátornak ugyanannyi aktív ügye van, a rendszer azt választja, aki közülük a legrégebben kapott új ügyet (a legutóbbi ügykiosztás időpontja alapján).
- A kijelölésnél az operátor feladatköri megfelelősége és jogosultsága előfeltétel; a terhelés összehasonlítása csak a megfelelő operátorok között történik.
- Kizárólag olyan operátort jelölhet ki, aki az adott ügy kezelésére jogosult.
- Ha nem található megfelelő vagy jogosult operátor, az ügy emberi kijelölésre vár; az AI nem kerülheti meg a jogosultsági szabályokat.
- Az operátor aktuális terhelésének számításakor csak az aktív ügyeket kell figyelembe venni. Az **Új**, **Ellenőrzés alatt**, **Kiosztva**, **Folyamatban** és **Információra vár** állapotú ügyek aktívnak számítanak.
- A **Megoldva** állapotú, véglegesen lezárt ügyek már nem számítanak bele az operátor aktív terhelésébe; ezek az ügytörténetben és a statisztikákban továbbra is megmaradnak.
4. **Folyamatban** – az ügyintéző megkezdte a szükséges munkát.
5. **Információra vár** – az ügyintézéshez további információ szükséges a bejelentőtől.
6. **Megoldva** – a probléma megoldódott, és az ügy ezzel egyidejűleg véglegesen lezárul.

**Állapotok sorrendje**

Az alapértelmezett ügyintézési folyamat:

**Új → Ellenőrzés alatt → Kiosztva → Folyamatban → Információra vár → Megoldva (lezárva)**

Az „Információra vár” állapotból a bejelentő válaszának vagy kiegészítő információjának beérkezése után az ügy visszatérhet a „Folyamatban” állapotba. Ennek pontos vezérlését – automatikus vagy operátori állapotváltás – a részletes működési szabályok kidolgozásakor határozzuk meg.

**Állapotmódosítási jogosultságok**

- Az AI az új bejelentést automatikusan **Ellenőrzés alatt** állapotba helyezi, és javaslatot tesz a besorolásra. Az AI nem dönthet a felhasználói jogosultságokról.
- Az operátor a szerepköre, részlege és egyedi jogosultságai alapján elérhető ügyek állapotát módosíthatja.
- Az Adminisztrátor és a Master adminisztrátor bármely ügy állapotát módosíthatja.
- A Tag közvetlenül nem módosíthatja az ügy állapotát. A saját ügyében válaszolhat az információkérésre vagy kiegészítő adatot adhat meg; ezt követően az ügy visszatérhet a **Folyamatban** állapotba.

A rendszer minden állapotmódosításnál szerveroldalon ellenőrzi a végrehajtó felhasználó jogosultságát.

**Bejelentések megőrzése és hibás bejelentések kezelése**

- A bejelentések a normál ügykezelés során nem törölhetők.
- A téves vagy duplikált bejelentéseket törlés helyett megfelelő jelöléssel kell ellátni (például: **Téves bejelentés** vagy **Duplikált bejelentés**).
- Az eredeti bejelentés és annak előzményei megmaradnak, így az ügytörténet és a statisztikák megőrizhetők.


**Lezárt ügyek kezelése**

- A **Megoldva** állapot végleges lezárást jelent; a lezárt ügyet nem lehet újranyitni.
- Ha ugyanaz a probléma ismét jelentkezik, új bejelentést kell létrehozni.
- Az új bejelentés hivatkozhat a korábbi, kapcsolódó ügyre, hogy az előzmények visszakereshetők legyenek.


