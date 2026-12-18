# WorkDesk AI – Projektarchitektúra

**Verzió:** 1.1  
**Állapot:** Javított tervezési dokumentum  
**Projekt:** WorkDesk AI  
**Technológia:** Python, Flask, SQLite, Bootstrap 5, OpenRouter API

## 1. A dokumentum célja

Ez a dokumentum meghatározza a WorkDesk AI alkalmazás technikai architektúráját és a projekt forráskódjának felépítését.

A cél egy moduláris, átlátható és tesztelhető Flask-alkalmazás létrehozása.

Az alkalmazásnak támogatnia kell:
- felhasználói regisztrációt és hitelesítést;
- szerepköralapú jogosultságkezelést;
- ticketek létrehozását és kezelését;
- automatikus operátorkiosztást;
- AI-alapú elemzést;
- ticketesemények naplózását;
- adminisztratív műveletek naplózását.

## 2. Alkalmazott technológiák

| Technológia | Feladat |
|---|---|
| Python | Backend programozási nyelv |
| Flask | Webalkalmazás-keretrendszer |
| SQLite | Relációs adatbázis |
| Jinja2 | HTML sablonok kezelése |
| Bootstrap 5 | Felhasználói felület |
| Werkzeug | Jelszóhash és biztonsági funkciók |
| python-dotenv | Környezeti változók betöltése |
| OpenRouter API | AI-integráció |
| pytest | Automatizált tesztelés |
| Ruff | Kódminőség ellenőrzése |
| Black | Kódformázás |
| GitHub Actions | Folyamatos integráció |

## 3. Architektúra alapelvei

Az alkalmazás réteges felépítést használ.

A fő rétegek:

1. Presentation Layer – felhasználói felület és HTTP-kérések kezelése.
2. Route Layer – végpontok és kérések feldolgozása.
3. Service Layer – üzleti logika és AI-integráció.
4. Repository Layer – adatbázis-műveletek.
5. Database Layer – SQLite kapcsolat és inicializálás.

### Rétegek közötti kapcsolat

```text id="a3b8c2"
Browser
   |
   v
Flask Application
   |
   v
Blueprints / Routes
   |
   v
Services
   |
   +--------------------------+
   |                          |
   v                          v
Repositories                AIService
   |                          |
   v                          v
Database Layer             OpenRouter API
   |
   v
SQLite Database
```

A route-ok kezelik a HTTP-kéréseket, a service réteg végzi az üzleti logikát, a repository réteg pedig az adatbázis-műveleteket.

## 4. Application Factory

Az alkalmazás létrehozása Flask Application Factory mintával történik.

A központi függvény:

`create_app()`

Feladatai:
- Flask alkalmazás példányosítása;
- konfiguráció betöltése;
- adatbázis inicializálásához szükséges beállítások;
- Blueprints regisztrálása;
- biztonsági beállítások alkalmazása;
- hibakezelők regisztrálása.

A megoldás lehetővé teszi, hogy külön konfigurációt használjunk fejlesztési és tesztelési környezetben.

## 5. Blueprints felépítése

Az alkalmazás funkcionális részeit Flask Blueprints segítségével kell elkülöníteni.

### 5.1 Auth Blueprint

Feladata a hitelesítés kezelése.

Főbb útvonalak:
- `/auth/register`
- `/auth/login`
- `/auth/logout`

### 5.2 Main Blueprint

Feladata az alapvető alkalmazásoldalak és dashboard kezelése.

Főbb útvonalak:
- `/`
- `/dashboard`

### 5.3 Tickets Blueprint

Feladata a ticketek kezelése.

Főbb útvonalak:
- `/tickets`
- `/tickets/create`
- `/tickets/<int:ticket_id>`
- `/tickets/<int:ticket_id>/status`
- `/tickets/<int:ticket_id>/close`

### 5.4 Admin Blueprint

Feladata az adminisztratív funkciók kezelése.

Főbb útvonalak:
- `/admin/users`
- `/admin/users/<int:user_id>/role`
- `/admin/tickets`
- `/admin/events`

Az útvonalak pontosítása a megvalósítás során történhet, de a jogosultsági szabályokat meg kell tartani.

## 6. Database Layer

Az adatbázis-kapcsolat és az inicializálás külön modulban található:

`app/database.py`

Feladata:
- SQLite kapcsolat létrehozása;
- idegen kulcsok engedélyezése;
- adatbázis-kapcsolat kezelése;
- tranzakciók támogatása;
- adatbázis-táblák inicializálása;
- kapcsolat megfelelő lezárása.

Az adatbázis inicializálásakor az `app/schema.sql` fájlban meghatározott táblákat kell létrehozni.

## 7. Repository réteg

A repository réteg felel az adatbázissal történő kommunikációért.

Feladata:
- SQL-lekérdezések végrehajtása;
- rekordok létrehozása;
- rekordok lekérdezése;
- rekordok módosítása;
- kapcsolódó adatok kezelése.

Minden repository paraméterezett SQL-lekérdezéseket használ.

Tervezett repository osztályok:

### UserRepository

Feladata:
- felhasználó regisztrálása;
- felhasználó keresése e-mail-cím alapján;
- felhasználó lekérdezése azonosító alapján;
- szerepkör módosítása;
- felhasználók listázása.

### TicketRepository

Feladata:
- ticket létrehozása;
- ticketek listázása;
- ticket részleteinek lekérdezése;
- státusz és prioritás módosítása;
- operátor hozzárendelése;
- ticket lezárása.

### DepartmentRepository

Feladata:
- részlegek lekérdezése;
- részlegek létrehozása;
- részlegek kezelése.

### TicketEventRepository

Feladata:
- ticketesemények rögzítése;
- tickethez tartozó események lekérdezése.

### AuditLogRepository

Feladata:
- adminisztratív műveletek naplózása;
- naplóbejegyzések lekérdezése;
- műveletet végrehajtó felhasználó szerinti szűrés;
- érintett felhasználó szerinti szűrés.

A `ticket_events` és az `audit_logs` külön táblában és külön felelősségi körben működik.

## 8. Service réteg

A service réteg tartalmazza az alkalmazás üzleti logikáját.

A route-ok nem tartalmazhatnak összetett üzleti logikát vagy közvetlen SQL-műveleteket.

### 8.1 AuthService

Feladata:
- regisztrációs adatok ellenőrzése;
- jelszó hash-elése;
- bejelentkezési adatok ellenőrzése;
- felhasználói hitelesítés támogatása.

### 8.2 TicketService

Feladata:
- ticket létrehozásának koordinálása;
- kategória és prioritás kezelése;
- operátor automatikus kiválasztása;
- státuszváltozások kezelése;
- ticket lezárása;
- ticketesemények naplózása.

### 8.3 AIService

Az AI-integráció külön szolgáltatási rétegben működik.

Feladata:
- OpenRouter API meghívása;
- ticket leírásának elemzése;
- kategóriajavaslat készítése;
- prioritásjavaslat készítése;
- routingjavaslat készítése;
- lezárási összefoglaló készítése;
- AI-válaszok ellenőrzése és feldolgozása;
- API-hibák kezelése.

Az AIService nem kezelhet közvetlenül jogosultságokat, és nem kerülheti meg az alkalmazás üzleti szabályait.

### 8.4 AssignmentService

Feladata:
- aktív ticketek számának meghatározása operátoronként;
- a legkevésbé terhelt operátor kiválasztása;
- döntetlen esetén a régebbi kiosztás figyelembevétele;
- a kiválasztás eredményének visszaadása a TicketService számára.

### 8.5 AuditService

Feladata:
- adminisztratív műveletek naplózásának koordinálása;
- szerepkörváltozások rögzítése;
- jogosultságkiosztások naplózása;
- AuditLogRepository használata.

## 9. Modellek

A modellek az adatbázisban tárolt főbb entitásokat reprezentálják.

Tervezett modellek:

### User
- id
- name
- email
- password_hash
- role
- department_id
- created_at
- is_active

### Ticket
- id
- user_id
- operator_id
- department_id
- title
- description
- category
- priority
- status
- created_at
- updated_at
- target_at
- closed_at
- closing_summary

### TicketEvent
- id
- ticket_id
- user_id
- event_type
- description
- created_at

### AuditLog
- id
- actor_id
- target_user_id
- action
- details
- created_at

### Department
- id
- name
- description
- created_at

A modelleknek összhangban kell lenniük a `06_ADATBAZIS_TERV.md` dokumentumban meghatározott adatbázis-struktúrával.

## 10. Projekt mappastruktúrája

Tervezett struktúra:

```text id="e6q1h3"
workdesk-ai/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── schema.sql
│   ├── models.py
│   ├── repository.py
│   │
│   ├── auth/
│   │   ├── __init__.py
│   │   └── routes.py
│   │
│   ├── main/
│   │   ├── __init__.py
│   │   └── routes.py
│   │
│   ├── tickets/
│   │   ├── __init__.py
│   │   └── routes.py
│   │
│   ├── admin/
│   │   ├── __init__.py
│   │   └── routes.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── ticket_service.py
│   │   ├── ai_service.py
│   │   ├── assignment_service.py
│   │   └── audit_service.py
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── auth/
│   │   ├── tickets/
│   │   └── admin/
│   │
│   └── static/
│       ├── css/
│       └── js/
│
├── data/
│   └── .gitkeep
│
├── docs/
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_tickets.py
│   ├── test_permissions.py
│   ├── test_repository.py
│   └── test_ai_service.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── run.py
└── README.md
```

A `repository.py` kezdetben tartalmazhatja a repository osztályokat, de a megvalósítás során külön fájlokra bontható, ha ez az átláthatóságot javítja.

## 11. Adatbázistáblák és kapcsolatok

Az alkalmazás öt fő SQLite táblát használ:

1. `users`
2. `departments`
3. `tickets`
4. `ticket_events`
5. `audit_logs`

A kapcsolatok:
- egy részleghez több felhasználó tartozhat;
- egy részleghez több ticket tartozhat;
- egy felhasználó több ticketet hozhat létre;
- egy operátor több ticketet kezelhet;
- egy tickethez több esemény tartozhat;
- egy felhasználó több adminisztratív műveletet hajthat végre;
- egy felhasználó több adminisztratív művelet célpontja lehet.

A tickethez kapcsolódó eseményeket a `TicketEventRepository`, az adminisztratív műveleteket az `AuditLogRepository` kezeli.

## 12. Jogosultságkezelés

A jogosultságokat központilag és szerveroldalon kell ellenőrizni.

A hitelesített felhasználó azonosítóját a Flask munkamenetből kell meghatározni.

A védett route-oknál szükség szerint alkalmazni kell:
- `@login_required`;
- saját jogosultságellenőrző dekorátorokat vagy segédfüggvényeket.

A fő szabályok:
- member csak saját ticketjeit láthatja;
- operator csak a számára kiosztott ticketeket kezelheti;
- administrator kezelheti a rá ruházott adminisztratív funkciókat;
- master_administrator kezelheti az administrator jogosultságokat.

A kliensoldali adatok nem tekinthetők hiteles jogosultsági forrásnak.

## 13. Konfigurációkezelés

A konfigurációs értékek környezeti változókból töltődnek be.

Fontos változók:
- `SECRET_KEY`
- `DATABASE_PATH`
- `OPENROUTER_API_KEY`
- `OPENROUTER_MODEL`

A valódi titkos értékek nem kerülhetnek a GitHub repositoryba.

## 14. Hibakezelés

Az alkalmazásnak központilag kell kezelnie a gyakori hibákat.

Példák:
- 404 – nem található erőforrás;
- 403 – hozzáférés megtagadva;
- 500 – belső szerverhiba;
- adatbázis-kapcsolati hiba;
- AI API-hiba.

A felhasználó számára érthető hibaüzenetet kell megjeleníteni, a technikai részleteket pedig a fejlesztői naplóban kell kezelni.

## 15. Tesztelési architektúra

A tesztelés pytest segítségével történik.

A tesztek külön adatbázist használnak.

Külön ellenőrizendő:
- hitelesítés;
- jogosultságok;
- ticketkezelés;
- adatelkülönítés;
- ticketesemények naplózása;
- adminisztratív műveletek naplózása;
- AIService működése mockolt API-val.

## 16. Architektúra megvalósításának sorrendje

1. Projektmappák létrehozása.
2. Virtuális környezet létrehozása.
3. Függőségek telepítése.
4. `create_app()` megvalósítása.
5. Konfiguráció betöltése.
6. Blueprints regisztrálása.
7. Adatbázis-kapcsolat és inicializálás létrehozása.
8. Öt adatbázistábla létrehozása.
9. Modellek és repository réteg elkészítése.
10. Hitelesítési funkciók megvalósítása.
11. Ticketkezelés és jogosultságok elkészítése.
12. AIService, AssignmentService és AuditService elkészítése.
13. Tesztek létrehozása.

## 17. Architektúra elfogadási feltételei

Az architektúra akkor tekinthető megfelelőnek, ha:
- az alkalmazás `create_app()` függvénnyel hozható létre;
- a funkcionális részek Blueprints segítségével vannak elkülönítve;
- a route-ok nem tartalmaznak összetett adatbázis- és üzleti logikát;
- a repository réteg kezeli az adatbázis-műveleteket;
- az adatbázis-kapcsolat kezelése külön modulban történik;
- az öt adatbázistábla megfelelően kapcsolódik;
- a ticketesemények és adminisztratív műveletek külön naplózódnak;
- az AI-integráció külön AIService modulban működik;
- a jogosultságokat a szerver ellenőrzi;
- a projekt külön tesztadatbázissal tesztelhető;
- a szerkezet megfelel a tanfolyam kötelező követelményeinek.

---

**Dokumentum vége**