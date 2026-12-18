# WorkDesk AI – Telepítés és futtatás

**Verzió:** 1.1  
**Állapot:** Javított tervezési dokumentum  
**Projekt:** WorkDesk AI  
**Környezet:** Windows 11, Python, Flask, SQLite

## 1. A dokumentum célja

Ez a dokumentum meghatározza a WorkDesk AI alkalmazás fejlesztői környezetének előkészítését, telepítését és futtatását.

A cél, hogy az alkalmazás egy másik fejlesztői gépen is reprodukálható módon elindítható legyen.

## 2. Előfeltételek

A fejlesztéshez szükséges:

- Windows 10 vagy Windows 11;
- Python 3.11 vagy újabb, a használt csomagokkal kompatibilis verzió;
- Git;
- RSCode vagy Visual Studio Code;
- internetkapcsolat az első telepítéshez és az AI API használatához.

## 3. Repository letöltése

A projekt GitHub repositoryból tölthető le.

```powershell
git clone <GITHUB_REPOSITORY_URL>
cd workdesk-ai
```

A `<GITHUB_REPOSITORY_URL>` helyére a projekt tényleges GitHub-címe kerül.

## 4. Virtuális környezet létrehozása

A projekt saját Python virtuális környezetet használ.

Létrehozás:

```powershell
python -m venv .venv
```

Aktiválás PowerShellben:

```powershell
.\.venv\Scripts\Activate.ps1
```

Ha a PowerShell nem engedélyezi a szkriptek futtatását, az aktuális felhasználó számára szükség lehet a megfelelő Execution Policy beállítására.

A virtuális környezet aktiválása után a terminál elején megjelenik:

```text
(.venv)
```

## 5. Függőségek telepítése

A projekt külső Python-csomagjait a `requirements.txt` fájl tartalmazza.

Telepítés:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

A projekt várható fő függőségei:

- Flask
- python-dotenv
- Flask-WTF
- pytest
- requests

A tényleges függőségeket a megvalósítás során kell véglegesíteni.

## 6. Környezeti változók beállítása

A projekt gyökérkönyvtárában létre kell hozni a `.env` fájlt.

Példa:

```env
SECRET_KEY=replace_with_a_secure_random_value
DATABASE_PATH=data/workdesk.db
OPENROUTER_API_KEY=replace_with_your_api_key
OPENROUTER_MODEL=your_selected_model
```

Fontos:
- A `SECRET_KEY` értékének egyedinek és biztonságosnak kell lennie.
- Az OpenRouter API-kulcsot a szolgáltató által biztosított kulccsal kell kitölteni.
- A `.env` fájlt nem szabad feltölteni GitHubra.
- A `.env.example` fájl csak mintaértékeket tartalmazhat.

## 7. Adatbázis inicializálása

Az alkalmazás SQLite adatbázist használ.

A fejlesztés során az adatbázis inicializálását külön függvény végzi.

Feladata:
- adatbázis-kapcsolat létrehozása az `app/database.py` modulon keresztül;
- az `app/schema.sql` fájlban meghatározott táblák létrehozása;
- az SQLite idegen kulcsok engedélyezése;
- szükséges alapadatok előkészítése.

Az adatbázis öt táblát tartalmaz: `users`, `departments`, `tickets`, `ticket_events` és `audit_logs`. A ticketesemények és az adminisztratív műveletek külön táblában tárolódnak.

Az adatbázis tervezett helye:

```text
data/workdesk.db
```

Az adatbázisfájl nem kerülhet a GitHub repositoryba.

A tényleges inicializálási parancsot a fejlesztés során kell meghatározni, és ebben a dokumentumban a megvalósítás után pontosítani kell. Az inicializálást az Application Factory architektúrával összhangban kell kialakítani.

## 8. Master Administrator létrehozása

A rendszer indulásakor szükség van egy előre létrehozott `master_administrator` fiókra.

Biztonsági követelmények:
- A master administrator nem nyilvános regisztrációval jön létre.
- A jelszó hash-elve kerül az adatbázisba.
- A fiók létrehozását csak ellenőrzött inicializálási folyamat végezheti.
- A kezdeti jelszót az első használat után meg kell változtatni.
- A master administrator jogosultságát normál administrator nem módosíthatja.

A konkrét létrehozási eljárást a fejlesztés során kell megvalósítani.

## 9. Az alkalmazás indítása

Az alkalmazás belépési pontja a projekt gyökérkönyvtárában található `run.py` fájl.

Indítás:

```powershell
python run.py
```

Fejlesztési környezetben a Flask debug mód használható.

Éles környezetben a debug módot ki kell kapcsolni.

A böngészőben az alkalmazás a helyi fejlesztői szerver által megadott címen érhető el.

## 10. Tesztek futtatása

A tesztek futtatása a projekt gyökérkönyvtárából történik.

Összes teszt:

```powershell
python -m pytest
```

Részletesebb kimenet:

```powershell
python -m pytest -v
```

Egy konkrét tesztfájl futtatása:

```powershell
python -m pytest tests/test_auth.py -v
```

A tesztek külön tesztadatbázist használnak.

## 11. Kódminőség ellenőrzése

Ruff ellenőrzés:

```powershell
ruff check .
```

Black formázás ellenőrzése:

```powershell
black --check .
```

A formázás javítása:

```powershell
black .
```

A kódot a GitHubra történő feltöltés előtt ellenőrizni kell.

## 12. Git használata

A módosítások ellenőrzése:

```powershell
git status
```

A módosított fájlok hozzáadása:

```powershell
git add .
```

Commit létrehozása:

```powershell
git commit -m "Initial WorkDesk AI implementation"
```

Feltöltés:

```powershell
git push
```

A valódi API-kulcsokat, `.env` fájlt, virtuális környezetet és adatbázisfájlokat nem szabad feltölteni.

## 13. Hibakeresés

Gyakori problémák:

### Flask modul nem található

Ellenőrizni kell:
- aktív-e a virtuális környezet;
- telepítve van-e a Flask;
- a megfelelő Python-interpreter van-e kiválasztva.

### dotenv modul nem található

Telepítés:

```powershell
python -m pip install python-dotenv
```

### Hiányzó környezeti változó

Ellenőrizni kell:
- létezik-e a `.env` fájl;
- megfelelő-e a változó neve;
- a konfiguráció betölti-e a környezeti változókat.

### Adatbázis-hiba

Ellenőrizni kell:
- létezik-e a `data` könyvtár;
- lefutott-e az adatbázis inicializálása;
- megfelelő-e az adatbázis elérési útja.

### AI API-hiba

Ellenőrizni kell:
- az API-kulcs érvényességét;
- a kiválasztott modell nevét;
- az internetkapcsolatot;
- az API szolgáltatás elérhetőségét.

## 14. Telepítési elfogadási feltételek

A telepítés akkor tekinthető sikeresnek, ha:

- a virtuális környezet létrehozható és aktiválható;
- a függőségek telepíthetők;
- a konfiguráció betölthető;
- az adatbázis inicializálható;
- a master administrator fiók létrehozható;
- az alkalmazás elindul;
- a felhasználó be tud jelentkezni;
- a pytest tesztek lefutnak.

---

**Dokumentum vége**