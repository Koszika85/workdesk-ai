# WorkDesk AI – Projektleírás

## 1. A projekt célja

A WorkDesk AI egy AI-integrációval rendelkező, vállalati belső kommunikációs és munkafolyamat-kezelő webalkalmazás.

A rendszer célja, hogy a vállalaton belüli bejelentéseket, problémákat és feladatokat egyetlen központi felületen lehessen kezelni.

A hagyományos, többlépcsős eszkalációs folyamat helyett a rendszer AI segítségével támogatja a bejelentések kategorizálását, prioritásának meghatározását és a megfelelő munkatárshoz történő továbbítását.

Az AI javaslatokat készít, de a végleges döntések és jogosultsági ellenőrzések minden esetben az alkalmazás szerveroldali logikájához tartoznak.

## 2. A rendszer fő funkciói

A WorkDesk AI MVP az alábbi funkciókat biztosítja:

- Nyilvános felhasználói regisztráció.
- Bejelentkezés és kijelentkezés.
- Szerepköralapú hozzáférés-kezelés.
- Belső bejelentések és feladatok létrehozása.
- Bejelentések kategorizálása és prioritásának meghatározása AI segítségével.
- Bejelentések felelőshöz rendelésének támogatása.
- Feladatok státuszának követése és módosítása.
- Eseménynapló a feladatokon végrehajtott műveletekről.
- Keresés és szűrés.
- Feladatok lezárásakor összefoglaló jelentés készítése.
- Egyszerű adminisztrátori és vezetői áttekintő felület.

Az MVP nem tartalmaz e-mail-integrációt, külső vállalati rendszerekhez való kapcsolódást vagy összetett munkafolyamat-szerkesztőt. Ezek későbbi fejlesztési lehetőségek.

## 3. Felhasználói szerepkörök és jogosultságok

A rendszer négy szerepkört különböztet meg.

### 3.1. Member

- Nyilvános regisztrációval hozhat létre fiókot.
- Bejelentéseket és feladatokat hozhat létre.
- Megtekintheti a saját bejelentéseit és azok állapotát.
- Hozzáférhet a számára engedélyezett információkhoz.

### 3.2. Operator

- Megtekintheti és kezelheti a hozzá rendelt feladatokat.
- Módosíthatja a feladatok státuszát.
- Rögzítheti a megoldás részleteit.
- Feladatlezáráskor összefoglalót készíthet.

### 3.3. Administrator

- Felügyelheti a rendszer felhasználóit és feladatait.
- Member felhasználókat Operator szerepkörbe léptethet elő.
- Megtekintheti az adminisztrációhoz szükséges naplókat.
- Nem adhat Administrator vagy Master Administrator jogosultságot.

### 3.4. Master Administrator

- Teljes adminisztrátori jogosultsággal rendelkezik.
- Administrator szerepkört adhat más felhasználóknak.
- Kezelheti a rendszerszintű beállításokat.
- Felügyelheti az adminisztrátori jogosultságokat.

### 3.5. Regisztrációs és jogosultsági szabályok

- A regisztráció nyilvánosan elérhető.
- Minden új felhasználó automatikusan `member` szerepkört kap.
- A regisztrációs űrlapon nem választható szerepkör.
- A felhasználó nem módosíthatja saját jogosultságait.
- A Master Administrator fiók előre létrehozott, ellenőrzött fiók.
- Minden jogosultság-ellenőrzés szerveroldalon történik.

## 4. Feladatkezelés és AI-integráció

### 4.1. Feladatok kezelése

A felhasználók belső bejelentéseket hozhatnak létre, amelyekből a rendszer kezelhető feladatokat hoz létre.

Minden feladathoz tartozik:

- Létrehozó felhasználó.
- Cím és részletes leírás.
- Kategória.
- Prioritás.
- Felelős operátor.
- Aktuális státusz.
- Létrehozási és módosítási időpont.
- Célidő.

Az alapértelmezett teljesítési célidő 8 óra. A prioritás és a célidő a későbbi kezelés során módosítható.

### 4.2. Automatikus feladatkiosztás

A rendszer a feladatokat az elérhető operátorok között osztja ki.

A kiválasztás szempontjai:

1. Elsőként a legkevesebb aktív feladattal rendelkező operátort választja.
2. Azonos terhelés esetén azt részesíti előnyben, aki régebben kapott feladatot.

### 4.3. AI-integráció

Az `AIService` külön szolgáltatási rétegként kezeli a mesterséges intelligenciával kapcsolatos műveleteket.

Az AI feladatai:

- A bejelentések tartalmának elemzése.
- Kategóriajavaslat készítése.
- Prioritásjavaslat készítése.
- A megfelelő felelős vagy részleg kiválasztásának támogatása.
- Lezárási összefoglaló készítése.

Az AI külső API-n keresztül, az OpenRouter szolgáltatáson keresztül kapcsolódik a rendszerhez.

Az API-kulcs környezeti változóban, `.env` fájlban tárolandó, és nem kerülhet a Git-tárolóba.

Az AI által készített javaslatokat az alkalmazás üzleti logikája ellenőrzi. Az AI nem módosíthat felhasználói jogosultságokat, és nem kerülheti meg a szerveroldali hozzáférés-ellenőrzést.

## 5. Biztonság és adatvédelem

A rendszer kialakításánál kiemelt szempont a felhasználói adatok védelme és a jogosulatlan hozzáférés megakadályozása.

A kötelező biztonsági szabályok:

- A jelszavak kizárólag biztonságos hash formájában tárolhatók.
- A jelszóhash-eléshez a Werkzeug `generate_password_hash()` és `check_password_hash()` függvényeit kell használni.
- A bejelentkezéshez és kijelentkezéshez biztonságos munkamenet-kezelés szükséges.
- A védett útvonalakon autentikációs ellenőrzést kell alkalmazni.
- A jogosultságokat minden esetben szerveroldalon kell ellenőrizni.
- A felhasználók kizárólag a saját adataikhoz és a számukra engedélyezett feladatokhoz férhetnek hozzá.
- Az adatbázis-lekérdezésekben kötelező a paraméterezett SQL használata.
- A felhasználói adatok elkülönítését szerveroldali `user_id` alapú szűréssel kell biztosítani.
- Az adminisztrátori műveleteket naplózni kell.
- Az adminisztrátori naplók normál adminisztrátori jogosultsággal nem törölhetők.
- Az API-kulcsokat és más titkos adatokat környezeti változókban kell tárolni.
- A `.env` fájl nem kerülhet a Git-tárolóba.

## 6. Technológiai háttér és architektúra

A projekt az alábbi technológiákra épül:

- **Python:** alkalmazásfejlesztés.
- **Flask:** webalkalmazás-keretrendszer.
- **SQLite:** relációs adatbázis.
- **HTML5 és Bootstrap 5:** felhasználói felület.
- **Jinja2:** dinamikus HTML-sablonok.
- **Werkzeug:** jelszóhash-elés és biztonsági funkciók.
- **python-dotenv:** környezeti változók betöltése.
- **OpenRouter API:** mesterséges intelligencia integrációja.
- **pytest:** automatizált tesztelés.
- **Ruff és Black:** kódminőség és formázás.
- **Git és GitHub:** verziókezelés és projektkövetés.
- **GitHub Actions:** automatizált tesztelés és CI.

### 6.1. Alkalmazásarchitektúra

Az alkalmazás moduláris felépítésű lesz.

Kötelező architekturális elemek:

- Application Factory minta a `create_app()` függvénnyel.
- Flask Blueprints az alkalmazás funkcionális részeinek elkülönítésére.
- Repository réteg az adatbázis-műveletek kezelésére.
- Külön `AIService` réteg a mesterséges intelligencia integrációjához.
- Külön validációs és üzleti logikai rétegek.

### 6.2. Adatbázis

Az MVP SQLite adatbázist használ, öt egymással kapcsolatban álló táblával:

- `users`: felhasználói adatok és szerepkörök.
- `departments`: szervezeti részlegek.
- `tickets`: bejelentések és feladatok.
- `ticket_events`: kizárólag ticketekhez kapcsolódó események.
- `audit_logs`: adminisztratív és jogosultságkezelési műveletek naplója.

A táblák közötti kapcsolatokat idegen kulcsok biztosítják. A `ticket_events` és az `audit_logs` külön felelősségi körrel rendelkezik: ticketesemény nem kerül az adminisztratív naplóba, adminisztratív művelet pedig nem kerül a ticketesemények közé.

## 7. Tesztelés és kódminőség

A projekt fejlesztése során kiemelt figyelmet kell fordítani a megbízhatóságra és a karbantarthatóságra.

Kötelező követelmények:

- Legalább 5 működő automatizált pytest-teszt.
- A regisztráció és bejelentkezés tesztelése.
- A szerepköralapú hozzáférés tesztelése.
- A felhasználói adatok elkülönítésének tesztelése.
- Az adatbázis-műveletek ellenőrzése.
- Az AIService működésének ellenőrzése megfelelő tesztelési módszerrel.
- PEP 8 kódolási irányelvek betartása.
- Ruff és Black használata.
- GitHub Actions alapú automatizált tesztelés.

## 8. Fejlesztési ütemterv – négynapos MVP

### 1. nap – Projektalapok és autentikáció

- Projektmappák és virtuális környezet létrehozása.
- Application Factory és Blueprints kialakítása.
- SQLite adatbázis és modellek létrehozása.
- Nyilvános regisztráció.
- Alapértelmezett `member` szerepkör.
- Bejelentkezés és kijelentkezés.
- Jelszóhash-elés és védett útvonalak.

### 2. nap – Bejelentések és jogosultságok

- Ticketek létrehozása és listázása.
- Státuszok kezelése.
- Member és Operator jogosultságok.
- Felhasználó- és részlegalapú adatszűrés.
- Eseménynapló kialakítása.

### 3. nap – AI és munkafolyamat

- `AIService` kialakítása.
- OpenRouter API integráció.
- Kategorizálási és prioritásjavaslatok.
- Operátor automatikus kiválasztása.
- Lezárási jelentés készítése.
- Adminisztrátori felület.

### 4. nap – Tesztelés és bemutatás

- Legalább 5 pytest-teszt elkészítése.
- Adatelkülönítés és jogosultságok ellenőrzése.
- Ruff és Black futtatása.
- `.gitignore` ellenőrzése.
- GitHub Actions CI kialakítása.
- README és projektbemutató elkészítése.

## 9. Későbbi fejlesztési lehetőségek

Az MVP elkészülte után a rendszer továbbfejleszthető az alábbi funkciókkal:

- Pénzügyi és bérszámfejtési modulok.
- Munkaidő- és jelenléti nyilvántartás.
- Külső vállalati rendszerek integrációja.
- E-mail-értesítések.
- Fejlettebb AI-alapú munkafolyamat-kezelés.
- Részletesebb vezetői dashboard.
- Összetett riportok és statisztikák.

## 10. A projekt sikerének feltételei

A WorkDesk AI MVP akkor tekinthető sikeresnek, ha:

- A felhasználók önállóan regisztrálhatnak és bejelentkezhetnek.
- A szerepkörök és jogosultságok megfelelően működnek.
- A felhasználói adatok szerveroldalon elkülönülnek.
- A bejelentések és feladatok kezelhetők.
- Az AIService legalább egy valódi AI-funkciót biztosít.
- A feladatok kiosztása a meghatározott szabályok szerint működik.
- Az eseménynapló rögzíti a fontos műveleteket.
- A kötelező automatizált tesztek sikeresen lefutnak.
- A projekt megfelel a tanfolyami architekturális és kódminőségi követelményeknek.