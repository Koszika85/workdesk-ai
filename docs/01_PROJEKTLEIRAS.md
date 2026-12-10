# WorkDesk AI – Projektleírás

## 1. Projektötlet

A WorkDesk AI egy vállalaton belüli kommunikációs és munkafolyamat-kezelő platform, amelynek célja a vállalati információáramlás egyszerűsítése, a részlegek közötti együttműködés javítása és a bejelentések kezelésének átláthatóvá tétele.

A dolgozók egy közös digitális felületen jelezhetik a munkavégzésük során felmerülő problémákat, anyag- és eszközigényeket, valamint egyéb kéréseiket. A rendszer a bejelentéseket nyomon követhető ügyekké alakítja.

## 2. A megoldandó probléma

Hagyományos vállalati környezetben az információ gyakran több vezetői vagy szervezeti szinten keresztül jut el ahhoz a részleghez, amely intézkedni tud. Ez késedelmet, információvesztést és nehezen követhető felelősségi viszonyokat okozhat.

A WorkDesk AI célja, hogy a rutinszerű információtovábbítást egyszerűsítse, miközben megőrzi a jogosultságokat, az emberi ellenőrzést és a vezetői döntések lehetőségét.

## 3. Tervezett működés

1. A dolgozó természetes nyelven leírja a problémát vagy igényt.
2. A rendszer rögzíti a bejelentést.
3. Az AI elemzi a szöveget, és javaslatot tesz a kategóriára, prioritásra és célrészlegre.
4. A rendszer a bejelentést a megfelelő részleghez vagy felelőshöz irányítja a jogosultsági és jóváhagyási szabályok szerint.
5. Az illetékes munkatárs kezeli az ügyet, frissíti annak állapotát, és szükség esetén kommunikál a bejelentővel.
6. A vezetők áttekinthetik a folyamatban lévő és lezárt ügyeket, valamint összesített jelentéseket készíthetnek.

Az AI javaslatot tesz; a kritikus vagy bizonytalan esetekben emberi ellenőrzés szükséges. A rendszer nem adhat önálló jogosultságot, nem hagyhat jóvá pénzügyi döntést, és nem módosíthat érzékeny adatot felügyelet nélkül.

## 4. Példák a használatra

- **Anyagigény:** a dolgozó alkatrészt kér; a rendszer a raktári részleghez irányítja.
- **Géphiba:** a dolgozó meghibásodást jelez; a rendszer a karbantartáshoz továbbítja.
- **Belső kérés:** a dolgozó adminisztratív vagy személyügyi kérdést rögzít; az ügy az illetékes részleghez kerül.
- **Gyártási probléma:** a bejelentés a termelésért felelős személyek számára válik követhetővé.

## 5. Felhasználói szerepkörök

- **Dolgozó:** bejelentést hoz létre, követi saját ügyeit, és válaszolhat a pontosító kérdésekre.
- **Ügyintéző / részleg munkatársa:** megtekinti a hozzá rendelt ügyeket, frissíti azok állapotát, és rögzíti az intézkedéseket.
- **Adminisztrátor:** kezeli a felhasználókat, szerepköröket és a rendszer alapbeállításait.

A vezetői áttekintés az MVP-ben jogosultsághoz kötött nézetként valósulhat meg; külön negyedik szerepkör csak akkor kerül be, ha a részletes követelmények ezt indokolják.

## 6. Az első verzió hatóköre (MVP)

A hét nap alatt elkészítendő bemutatható változat fő elemei:

- hitelesítés és szerepkörök;
- bejelentések teljes CRUD-kezelése;
- AI-alapú strukturált kategorizálás és prioritásjavaslat;
- részleghez rendelés és állapotkövetés;
- dinamikus keresés és szűrés GET paraméterekkel;
- vezetői áttekintés;
- adat-alapú AI-összefoglaló és Markdown-export;
- automatizált tesztek.

## 7. Későbbi bővítési lehetőségek

A következők nem részei a hét napos MVP-nek:

- munkaidő- és jelenléti nyilvántartás;
- bérszámfejtés és pénzügyi/könyvelési integráció;
- költségkeretek és beszerzési jóváhagyások;
- ERP- és HR-rendszerek összekapcsolása;
- részletes szervezeti hierarchia és többszintű jóváhagyási folyamatok;
- fejlettebb analitika és előrejelzés.

## 8. Alapelv

A WorkDesk AI a vállalati kommunikációt és munkafolyamatokat támogatja. Nem célja, hogy ellenőrizetlenül helyettesítse a vezetői döntéseket vagy a vállalati szakemberek felelősségét.
