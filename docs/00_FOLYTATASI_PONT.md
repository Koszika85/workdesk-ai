# Folytatási mentés – WorkDesk AI

**Mentés dátuma:** 2026-12-10  
**Repository:** `Koszika85/workdesk-ai`  
**Munk branch:** `sprint-1`  
**Alap branch:** `main` – változatlan, nincs összeolvasztás.  
**Projektkód:** még nem kezdődött el; jelenleg követelmény- és dokumentációtervezés folyik.

## 1. Hol tartunk?

A projekt egy általános vállalati belső kommunikációs és munkafolyamat-kezelő rendszer AI-integrációval. Nem kizárólag hibajegykezelő. A munkatárs természetes nyelven jelent be igényt vagy problémát; az AI javaslatot tesz a besorolásra, prioritásra és illetékes részlegre, majd a rendszer a jogosultságok és terhelés alapján kezeli a kiosztást. Bizonytalan esetben emberi ellenőrzés szükséges. Az AI soha nem írhatja felül a jogosultságokat.

Az MVP-t körülbelül 7 nap alatt kell bemutatható állapotba hozni (a tervezés kezdetekor, 2026. december 10-én). A tananyagban már tanult technológiákra kell támaszkodni; a határidő miatt kerülni kell a szükségtelen bonyolítást.

## 2. Elfogadott működési szabályok

### Szerepkörök és jogosultságok
- Négy szint: **Master adminisztrátor**, **Adminisztrátor**, **Operátor/moderátor**, **Tag/munkatárs**.
- Master: teljes hozzáférés, minden felhasználó és admin kezelése, minden beállítás és művelet felülbírálása.
- Normál Admin: széles körű, rendszerszintű működtetési jog; láthatja az adminok naplóit is, de a Master műveleteit nem módosíthatja/felülbírálhatja. Felhasználót nem törölhet. Admin szerepkört nem hozhat létre és nem adhat. Tagot Operátorrá léptethet elő.
- Operátor: a saját részlegéhez és egyedi jogosultságaihoz tartozó ügyeket kezelheti; felhasználót nem vehet fel/törölhet, szerepkört nem módosíthat.
- Tag: bejelentést hoz létre, saját ügyét és az arra jogosult módon látható előzményeit követi, információt adhat hozzá és válaszolhat.
- Jogosultságellenőrzés mindig szerveroldalon történik; a UI-elemek elrejtése önmagában nem elegendő. Az AI nem adhat és nem írhat felül jogosultságot.

### Bizalmas adatok és naplózás
- Minden ügybejegyzés/üzenet külön láthatósági szintet kaphat:
  1. Ügy résztvevői
  2. Belső
  3. Korlátozott/bizalmas – csak kifejezetten jogosult szerepkörök vagy felhasználók láthatják.
- Az Operátor/Admin a saját jogosultságán belül állíthatja a láthatóságot; Master mindent felülbírálhat.
- Az AI javasolhat bizalmasságot, de nem állíthat be jogosultságot.
- Egyszerű, külön auditnapló rögzíti, ki, mikor, mely ügy/bejegyzés láthatóságát vagy jogosultságát, milyen korábbi és új értékre változtatta.
- Master és Admin megtekintheti az adminisztrátori naplókat is; a megtekintés nem jelent módosítási/törlési jogot.

### Fiókok és bejelentkezés
- Nyilvános önregisztráció nincs. A fiókokat Admin/Master hozza létre és szerepkört, részleget rendel hozzájuk.
- Bejelentkezés/kijelentkezés, saját jelszó módosítása, biztonságos jelszóhash-elés.
- Elfelejtett jelszó: egyszer használható, időkorlátos e-mailes visszaállító link vagy adminisztrátori segítség. Admin nem láthatja az új jelszót.
- E-mail csak a jelszó-visszaállítás biztonsági kivételére; normál értesítések alkalmazáson belüliek.

### Értesítések
- Csak az alkalmazáson belül, a saját fiókban.
- Saját ügy állapotváltozása, további információ kérése, megoldás/lezárás; Operátornak a hozzá rendelt vagy általa kezelhető ügyek.
- Olvasott/olvasatlan kapcsoló nem kerül az MVP-be.

### Ügyállapotok és lezárás
- Hat állapot: **Új → Ellenőrzés alatt → Kiosztva → Folyamatban → Információra vár → Megoldva**.
- AI az új bejelentést Ellenőrzés alatt állapotba teszi, és besorolási javaslatot ad.
- Tag nem módosíthat közvetlenül állapotot. Az Információra vár állapotban válaszolhat/további adatot adhat; az ügy ezután visszatérhet Folyamatban állapotba. A visszaállítás pontos módja még nyitott döntés.
- Operátor csak a jogosultsági körébe tartozó ügy állapotát módosíthatja; Admin/Master bármelyikét.
- **Megoldva** azonnal és véglegesen lezárja az ügyet. Nincs külön Lezárva állapot, felhasználói jóváhagyás vagy automatikus várakozási idő. Lezárt ügy nem nyitható újra; ismétlődő probléma új bejelentés, amely hivatkozhat az előző ügyre.
- Ügyet normál folyamatban nem törlünk. Hibás vagy duplikált bejelentés megmarad, megfelelő címkét kap; előzménye és statisztikai értéke megőrződik.

### Prioritás és határidő
- Három prioritás: **Alacsony**, **Normál**, **Magas**.
- AI javasolja; Operátor a saját részlegében, Admin/Master bármely ügyben módosíthatja; Tag nem.
- Alap határidők: Magas = 4 munkaóra; Normál = 2 munkanap; Alacsony = 5 munkanap.
- A határidő számítása a bejelentés létrehozásakor indul. Prioritásváltáskor az új prioritás alap-határidője az eredeti létrehozási időpontból számítódik újra, nem indul újra az óra.
- Jogosult Operátor/Admin szükség esetén kézzel módosíthatja a határidőt.
- Egy munkanap névleges értéke 8 munkaóra. **Az MVP-ben nem készül külön munkanaptár vagy összetett munkaidő-/munkaidőnaptár-számítás.** Nincs automatikus lejártügy-kezelés vagy külön emlékeztetőrendszer.

### Operátor-kiosztás és terhelés
- Ügyenként pontosan egy felelős Operátor.
- AI javasolja/meghatározza a releváns részleget; a kiosztás csak az adott részleg megfelelő jogosultságú és feladathoz értő Operátorai között történhet.
- Az aktív ügyek közül a legkevesebbel rendelkező jogosult Operátor kapja az új ügyet.
- Döntetlen esetén az kapja, aki a legrégebben kapott új ügyet (legkorábbi legutóbbi kiosztási időpont).
- Már kiosztott ügyet a terhelés változása miatt automatikusan nem osztunk újra.
- Ha nincs alkalmas és jogosult Operátor, az ügy emberi kiosztásra vár; a rendszer nem kerülheti meg a jogosultságokat.
- Aktív állapotok: Új, Ellenőrzés alatt, Kiosztva, Folyamatban, Információra vár. A Megoldva ügy lezárt, nem számít bele az aktív terhelésbe, de megmarad az előzményekben és statisztikákban.

## 3. MVP tervezett tartalma

- Bejelentkezés/kijelentkezés, Admin által létrehozott fiókok és szerepköralapú védett hozzáférés.
- Természetes nyelvű munkatársi bejelentések.
- AI-besorolás, prioritás- és részlegjavaslat, kiosztás.
- Operátori ügykezelés, állapotkövetés.
- CRUD, dinamikus keresés/szűrés.
- Vezetői áttekintő és alapstatisztikák.
- Adatokon alapuló AI-összefoglaló/jelentés, Markdown-export.
- Legalább 6 automatizált pytest teszt.
- Flask Application Factory és legalább 3 Blueprint.
- Réteges felépítés: web/Flask → Service → Repository → Model, külön AI-modullal.
- SQLite, idegen kulcsok, paraméterezett SQL, egyedi kivételek.
- Black/Ruff konfiguráció, .env, .env.example, .gitignore, requirements.txt, README.
- Későbbi modulok (munkaidő, költség, bérszámfejtés, pénzügy) nem részei az MVP-nek.

## 4. Dokumentáció állapota

A `sprint-1` ágon:
1. `docs/01_PROJEKTLEIRAS.md` – kész.
2. `docs/02_FEJLESZTESI_TERV.md` – kész.
3. `docs/03_USER_STORIES.md` – közel kész; még hiányozhat a vezetői áttekintő, statisztika, keresés/szűrés, AI-jelentés és Markdown-export User Story.
4. `docs/04_FUNKCIONALIS_KOVETELMENYEK.md` – még kidolgozandó.
5. `docs/05_ADATBAZIS_TERV.md` – még kidolgozandó.
6. `docs/06_ARCHITEKTURA.md` – még kidolgozandó.
7. `docs/07_FEJLESZTESI_NAPLO.md` – folyamatosan frissítendő.

Legutóbbi ellenőrzött dokumentációs módosítás:
- `docs/03_USER_STORIES.md`: commit `5d40b931c18d9e3703168b4e42b887a27553c8f75` (a munkanap 8 órás alapértékének és az MVP-ben mellőzött naptárszámításnak rögzítése).
- `docs/07_FEJLESZTESI_NAPLO.md`: commit `7d1b086b81f5968c3236b84cb92b6e4f42e346dd` (ugyanez a pontosítás a fejlesztési naplóban).
- Mindkét fájl visszaolvasással ellenőrizve. A `main` ág nem módosult.

## 5. Következő lépések

A következő munkamenetben:
1. Először frissítsd/olvasd vissza a `sprint-1` ágon ezt a mentést, a User Stories-t és a fejlesztési naplót; ellenőrizd a tényleges GitHub-állapotot.
2. Fejezd be a `docs/03_USER_STORIES.md` fájlt a vezetői áttekintő, statisztika, keresés/szűrés, AI-jelentés és Markdown-export történetekkel.
3. Utána dolgozd ki a funkcionális követelményeket, majd az adatbázistervet és az architektúrát.
4. Minden új döntésnél egyetlen kérdést tegyél fel magyarul, magyarázd el röviden a következményét, és csak a felhasználó jóváhagyása után tekintsd elfogadottnak.
5. Minden jóváhagyott döntés után frissítsd a megfelelő GitHub-dokumentumot és a fejlesztési naplót a `sprint-1` ágon. Friss SHA-t kérj le közvetlenül minden fájl módosítása előtt, a fájlokat egymás után írd, majd olvasd vissza és ellenőrizd a módosítást.
6. A `main` ágat ne módosítsd és a `sprint-1` ágat ne merge-öld idő előtt.
7. A felhasználó tanítási napokon előbb az oktatással akar foglalkozni; a WorkDesk AI tervezését csak az oktatás után folytassátok.
8. Ne kezdj alkalmazáskódot írni, amíg a szükséges dokumentáció és a felhasználó által jóváhagyott követelmények nincsenek lezárva.

## 6. Munkamódszer és kommunikáció

- Magyarul kommunikálj; az olasz tananyagot magyarul fordítsd/magyarázd.
- A felhasználó lépésenként szeret haladni, egy ellenőrizhető lépéssel egyszerre; várd meg a „kész/OK” visszajelzést.
- Ne zúdíts rá teljes megoldást vagy túl sok kérdést egyszerre.
- A WorkDesk AI esetén a követelményeket közösen, döntésenként kell kialakítani; ne találj ki és ne tekints elfogadottnak olyan szabályt, amelyet a felhasználó nem hagyott jóvá.
- Mesterkalauzhoz ne nyúlj, hacsak a felhasználó külön nem kéri.
