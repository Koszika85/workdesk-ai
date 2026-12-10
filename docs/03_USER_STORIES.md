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

## 3. Adminisztrátori feladatok és jogosultsági szintek

A rendszerben két adminisztrátori szintet különböztetünk meg: **Master adminisztrátor** és **Normál adminisztrátor**.

### 3.1. Master adminisztrátor

**Felhasználói történet**

Master adminisztrátorként szeretném a teljes rendszert, az összes felhasználót, adminisztrátort, részleget, jogosultságot és rendszerszintű beállítást kezelni, hogy teljes körű felügyeletet és ellenőrzést biztosíthassak.

**Jogosultságok**

- Minden részleg és az összes ügy megtekintése.
- Minden ügy kezelése és előzményeinek megtekintése.
- Felhasználók létrehozása, módosítása, letiltása és törlése a rendszer szabályai szerint.
- Részlegek kezelése.
- Normál és Master adminisztrátorok kezelése.
- Szerepkörök és jogosultságok teljes körű kezelése.
- Kritikus, rendszerszintű beállítások módosítása.

### 3.2. Normál adminisztrátor

**Felhasználói történet**

Normál adminisztrátorként szeretném a vállalati működéshez szükséges adminisztrációs feladatokat elvégezni és a rendszer adatait áttekinteni, hogy biztosíthassam a napi működés szervezését, a Master adminisztrátor kizárólagos jogosultságainak megtartása mellett.

**Jogosultságok és korlátozások**

- Minden részleg adatainak és ügyeinek megtekintése.
- Ügyek kezelése.
- Felhasználók kezelése a számára engedélyezett körben.
- Részlegek kezelése a számára engedélyezett körben.
- Egyes jogosultságok kezelése a Master adminisztrátor által meghatározott korlátok között.
- Nem hozhat létre, nem törölhet és nem módosíthat Master adminisztrátort.
- Nem módosíthatja a Master adminisztrátor kizárólagos jogosultságait.
- Nem módosíthatja a kritikus rendszerszintű biztonsági beállításokat.

**Elfogadott alapelv:** a Master adminisztrátor teljes rendszerjogosultsággal rendelkezik. A Normál adminisztrátor széles körű hozzáférést kap, de a kritikus adminisztrációs és biztonsági műveletek a Master adminisztrátor kizárólagos hatáskörében maradnak.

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


## 7. Saját bejelentés megtekintése lezárás után

**Felhasználói történet**

Dolgozóként szeretném a saját bejelentésemet a lezárás után is megtekinteni, hogy lássam, mit jelentettem be, és mi lett az ügy végleges eredménye.

**Látható adatok**

- Az eredeti bejelentés teljes tartalma.
- Az ügy aktuális vagy végleges állapota, különösen a lezárás ténye.
- A dolgozó számára közölt végleges megoldás vagy lezárási összefoglaló.

**Nem látható adatok**

- Az operátorok közötti belső egyeztetések.
- A belső megjegyzések és munkanapló teljes tartalma.
- A bizalmas vagy korlátozott hozzáférésű információk.
- Az ügyintézés teljes belső eseménytörténete.

**Elfogadott alapelv:** a bejelentő a saját bejelentését és annak lezárási eredményét láthatja, de nem férhet hozzá a teljes belső ügyintézési folyamathoz. A belső megjegyzések és események láthatóságát szerveroldali jogosultság-ellenőrzésnek kell biztosítania.
