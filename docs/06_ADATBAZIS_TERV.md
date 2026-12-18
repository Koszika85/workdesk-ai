# WorkDesk AI – Adatbázisterv

**Verzió:** 1.1  
**Állapot:** Javított tervezési dokumentum  
**Projekt:** WorkDesk AI  
**Adatbázis:** SQLite

## 1. A dokumentum célja

A dokumentum meghatározza a WorkDesk AI alkalmazás adatbázisának szerkezetét, tábláit, mezőit és kapcsolatait.

Az adatbázis feladata:
- felhasználói adatok tárolása;
- részlegek kezelése;
- ticketek tárolása és követése;
- ticketekhez kapcsolódó események naplózása;
- adminisztratív műveletek naplózása.

Az adatbázis relációs szerkezetű, a táblák közötti kapcsolatokat idegen kulcsok biztosítják.

## 2. Adatbázis-technológia

A projekt SQLite adatbázist használ.

Az adatbázis tervezett fájlneve:

`workdesk.db`

Elérési út:

`data/workdesk.db`

A fejlesztés során minden adatbázis-műveletet paraméterezett SQL-lekérdezésekkel kell végrehajtani.

Az idegen kulcsok ellenőrzését minden adatbázis-kapcsolatnál engedélyezni kell a `PRAGMA foreign_keys = ON` beállítással.

## 3. Adatbázistáblák

Az adatbázis öt fő táblából áll:

1. `users` – felhasználók.
2. `departments` – szervezeti részlegek.
3. `tickets` – bejelentések és feladatok.
4. `ticket_events` – ticketekhez kapcsolódó események.
5. `audit_logs` – adminisztratív műveletek naplózása.

## 4. Users tábla

A `users` tábla tárolja az alkalmazás felhasználóit.

| Mező | Típus | Leírás |
|---|---|---|
| id | INTEGER PRIMARY KEY | Egyedi azonosító |
| name | TEXT NOT NULL | Felhasználó neve |
| email | TEXT NOT NULL UNIQUE | E-mail-cím |
| password_hash | TEXT NOT NULL | Hash-elt jelszó |
| role | TEXT NOT NULL | Felhasználói szerepkör |
| department_id | INTEGER | Részleg azonosítója |
| created_at | TEXT NOT NULL | Létrehozás időpontja |
| is_active | INTEGER NOT NULL DEFAULT 1 | Aktív állapot |

### Szerepkörök

A `role` mező megengedett értékei:

- `member`
- `operator`
- `administrator`
- `master_administrator`

Minden új regisztrált felhasználó automatikusan `member` szerepkört kap.

A felhasználó nem választhat saját magának magasabb jogosultságot.

A `department_id` mező a `departments.id` mezőre hivatkozik.

## 5. Departments tábla

A `departments` tábla a szervezeti részlegeket tárolja.

| Mező | Típus | Leírás |
|---|---|---|
| id | INTEGER PRIMARY KEY | Egyedi azonosító |
| name | TEXT NOT NULL UNIQUE | Részleg neve |
| description | TEXT | Részleg leírása |
| created_at | TEXT NOT NULL | Létrehozás időpontja |

Egy részleghez több felhasználó és több ticket tartozhat.

## 6. Tickets tábla

A `tickets` tábla tárolja a felhasználók bejelentéseit és a hozzájuk kapcsolódó feladatokat.

| Mező | Típus | Leírás |
|---|---|---|
| id | INTEGER PRIMARY KEY | Egyedi azonosító |
| user_id | INTEGER NOT NULL | A ticket létrehozója |
| operator_id | INTEGER | Hozzárendelt operátor |
| department_id | INTEGER | Érintett részleg |
| title | TEXT NOT NULL | Ticket címe |
| description | TEXT NOT NULL | Ticket leírása |
| category | TEXT | Ticket kategóriája |
| priority | TEXT NOT NULL | Prioritás |
| status | TEXT NOT NULL | Ticket állapota |
| created_at | TEXT NOT NULL | Létrehozás időpontja |
| updated_at | TEXT | Utolsó módosítás időpontja |
| target_at | TEXT | Célidő |
| closed_at | TEXT | Lezárás időpontja |
| closing_summary | TEXT | Lezárási összefoglaló |

### Kapcsolatok

- `user_id` → `users.id`
- `operator_id` → `users.id`
- `department_id` → `departments.id`

### Prioritások

A prioritás lehetséges értékei:

- `low`
- `medium`
- `high`
- `critical`

### Státuszok

A ticket állapotai:

- `open`
- `assigned`
- `in_progress`
- `resolved`
- `closed`

A pontos állapotátmeneteket az alkalmazás üzleti logikája ellenőrzi.

### Célidő

Az alapértelmezett célidő 8 óra.

A ticket létrehozásakor a rendszer meghatározza a célidőt, amely a `target_at` mezőben kerül tárolásra.

## 7. Ticket_events tábla

A `ticket_events` tábla kizárólag a ticketekhez kapcsolódó eseményeket tárolja.

| Mező | Típus | Leírás |
|---|---|---|
| id | INTEGER PRIMARY KEY | Egyedi azonosító |
| ticket_id | INTEGER NOT NULL | Kapcsolódó ticket |
| user_id | INTEGER | Az eseményt végrehajtó felhasználó |
| event_type | TEXT NOT NULL | Esemény típusa |
| description | TEXT | Esemény leírása |
| created_at | TEXT NOT NULL | Esemény időpontja |

### Kapcsolatok

- `ticket_id` → `tickets.id`
- `user_id` → `users.id`

A `user_id` lehet NULL, ha az eseményt automatikusan a rendszer hozta létre.

### Példák eseménytípusokra

- `ticket_created`
- `ticket_assigned`
- `status_changed`
- `priority_changed`
- `comment_added`
- `ticket_closed`

A tickethez kapcsolódó fontos változásokat naplózni kell.

## 8. Audit_logs tábla

Az `audit_logs` tábla az adminisztratív és jogosultságkezelési műveleteket tárolja.

Ez a tábla különül el a `ticket_events` táblától, mert az adminisztratív műveletek nem feltétlenül kapcsolódnak egy tickethez.

| Mező | Típus | Leírás |
|---|---|---|
| id | INTEGER PRIMARY KEY | Egyedi azonosító |
| actor_id | INTEGER NOT NULL | A műveletet végrehajtó felhasználó |
| target_user_id | INTEGER | Az érintett felhasználó |
| action | TEXT NOT NULL | A végrehajtott művelet |
| details | TEXT | A művelet részletei |
| created_at | TEXT NOT NULL | Művelet időpontja |

### Kapcsolatok

- `actor_id` → `users.id`
- `target_user_id` → `users.id`

### Példák naplózott műveletekre

- `user_role_changed`
- `operator_promoted`
- `administrator_granted`
- `user_deactivated`
- `user_activated`

### Biztonsági szabályok

- Az adminisztratív műveleteket naplózni kell.
- A naplóbejegyzések normál administrator által nem törölhetők.
- A naplóbejegyzések tartalmazzák a műveletet végrehajtó felhasználót.
- A master administrator jogosultságával kapcsolatos műveletek szintén naplózandók.

Az auditnapló célja a fontos adminisztratív műveletek utólagos ellenőrizhetősége.

## 9. Táblák közötti kapcsolatok

Az adatbázis fő kapcsolatai:

- Egy részleghez több felhasználó tartozhat.
- Egy részleghez több ticket tartozhat.
- Egy felhasználó több ticketet hozhat létre.
- Egy operátor több ticketet kezelhet.
- Egy tickethez több esemény tartozhat.
- Egy felhasználó több adminisztratív műveletet hajthat végre.
- Egy felhasználó több adminisztratív művelet célpontja lehet.

### Kapcsolati áttekintés

```text
departments
    |
    +------ users
    |         |
    |         +------ tickets
    |         |          |
    |         |          +------ ticket_events
    |         |
    |         +------ audit_logs
    |
    +------ tickets
```

A kapcsolatok megvalósításánál minden idegen kulcsot megfelelően definiálni kell.

## 10. Indexek és egyedi korlátozások

A megfelelő lekérdezési teljesítmény érdekében indexeket kell létrehozni a gyakran használt mezőkön.

Tervezett indexek:

- `users.email` – egyedi e-mail-cím biztosítása; a UNIQUE korlátozás önmagában is létrehozza a szükséges indexet.
- `tickets.user_id` – felhasználó ticketjeinek lekérdezése.
- `tickets.operator_id` – operátorhoz rendelt ticketek lekérdezése.
- `tickets.department_id` – részleg szerinti lekérdezés.
- `tickets.status` – státusz szerinti szűrés.
- `ticket_events.ticket_id` – ticket eseményeinek lekérdezése.
- `audit_logs.actor_id` – műveletet végrehajtó felhasználó szerinti keresés.
- `audit_logs.target_user_id` – érintett felhasználó szerinti keresés.

## 11. Adatbázis-biztonság

Az adatbázis biztonságos használatának követelményei:

- Paraméterezett SQL-lekérdezések használata.
- Idegen kulcsok ellenőrzésének engedélyezése.
- Jelszavak kizárólag hash-elt formában tárolhatók.
- A felhasználók csak a jogosultságuknak megfelelő adatokat érhetik el.
- A ticketekhez való hozzáférést szerveroldalon ellenőrizni kell.
- Az adminisztratív naplóbejegyzések nem törölhetők normál administrator jogosultsággal.

## 12. Tesztelési követelmények

Az adatbázis működését automatizált tesztekkel kell ellenőrizni.

Tesztelendő:
- felhasználó létrehozása;
- e-mail-cím egyedisége;
- szerepkör alapértelmezett értéke;
- ticket létrehozása;
- ticket és felhasználó közötti kapcsolat;
- ticket esemény rögzítése;
- adminisztratív naplóbejegyzés létrehozása;
- idegen kulcsok működése;
- jogosulatlan hozzáférés megakadályozása.

A tesztek külön tesztadatbázist használnak.

## 13. Adatbázisterv elfogadási feltételei

Az adatbázisterv akkor tekinthető megfelelőnek, ha:

- mind az öt tábla létrehozható;
- a táblák közötti kapcsolatok megfelelően működnek;
- az idegen kulcsok ellenőrzése aktív;
- az e-mail-cím egyedi;
- a jelszavak hash-elve tárolódnak;
- a ticketekhez kapcsolódó események naplózhatók;
- az adminisztratív műveletek külön naplózhatók;
- a lekérdezések paraméterezettek;
- a tesztelés külön adatbázist használ.

---

**Dokumentum vége**