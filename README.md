# WorkDesk AI

**AI-támogatott belső vállalati bejelentés- és feladatkezelő MVP**

A WorkDesk AI egy Flask és SQLite alapú webalkalmazás, amelyben a vállalati felhasználók belső problémákat és igényeket jelenthetnek be. A rendszer AI-támogatással kategorizálja a bejelentéseket, prioritást javasol, majd segíti a feladatok nyomon követését és operátorhoz rendelését.

> **Fejlesztési állapot:** az MVP fő funkciói már működnek és manuálisan ellenőrzöttek. A projekt még fejlesztés és tesztelés alatt áll; a teljes automatizált tesztcsomag és a vezetői Markdown-jelentés még hátravan.

## Fő funkciók

- **Felhasználókezelés:** regisztráció, bejelentkezés és kijelentkezés.
- **Szerepkörök:** `member`, `operator`, `administrator`, `master_administrator`.
- **Bejelentéskezelés:** ticket létrehozása, listázása és részleteinek megtekintése.
- **AI-feldolgozás:** kategória-, prioritás- és indoklásjavaslat Ollama OpenAI-kompatibilis API-n keresztül.
- **Automatikus kiosztás:** operátor kiválasztása az aktív feladatok száma alapján.
- **Állapotkezelés:** `open`, `in_progress`, `closed`.
- **Eseménynapló:** létrehozási, kiosztási és státuszváltozási események rögzítése.
- **Operátori felület:** bejelentések keresése cím alapján és szűrése státusz szerint.
- **Vezetői Dashboard:** összesített és státusz/prioritás szerinti statisztikák, jogosultsághoz kötött megjelenítéssel.
- **Beküldésvédelem:** a beküldőgomb ismételt megnyomásának kliensoldali megakadályozása.

## Technológiák

- Python 3.12
- Flask 3
- Flask-Login
- SQLite
- OpenAI Python SDK – Ollama OpenAI-kompatibilis API eléréséhez
- HTML, CSS és JavaScript
- pytest, Ruff és Black a teszteléshez és kódminőség-ellenőrzéshez

## Telepítés és indítás

### 1. Repository klónozása

```powershell
git clone https://github.com/Koszika85/workdesk-ai.git
cd workdesk-ai
```

### 2. Virtuális környezet létrehozása és aktiválása

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Függőségek telepítése

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Környezeti változók

A projekt gyökérkönyvtárában hozz létre egy `.env` fájlt. Helyi Ollama használatához például:

```env
SECRET_KEY=replace-with-a-long-random-secret
DATABASE_PATH=data/workdesk.db
AI_BASE_URL=http://localhost:11434/v1
AI_MODEL=gemma3:4b
AI_API_KEY=ollama
```

Az Ollamának futnia kell, és a konfigurációban megadott modellnek elérhetőnek kell lennie. A modellnév és az API-végpont környezeti változókkal módosítható.

**Biztonság:** a valódi titkos kulcsokat és a `.env` fájlt ne töltsd fel GitHubra. A helyi adatbázis és a biztonsági mentések szintén nem részei a repositorynak.

### 5. Alkalmazás indítása

```powershell
python run.py
```

Ezután nyisd meg a terminálban jelzett helyi címet a böngészőben.

## Tesztek és kódellenőrzés

A tesztek futtatása:

```powershell
python -m pytest -v
```

Ruff:

```powershell
ruff check .
```

Black:

```powershell
black --check .
```

**Megjegyzés:** a teljes automatizált tesztcsomag még fejlesztés alatt áll. A tesztparancs lefuttatása önmagában nem jelenti azt, hogy minden funkció automatizáltan ellenőrzött.

## Dokumentáció

A részletes projekt- és fejlesztési dokumentumok a `docs/` mappában találhatók:

- [Projektleírás](docs/01_PROJEKTLEIRAS.md)
- [Fejlesztési terv](docs/02_FEJLESZTESI_TERV.md)
- [User Story-k](docs/03_USER_STORIES.md)
- [Funkcionális követelmények](docs/04_FUNKCIONALIS_KOVETELMENYEK.md)
- [Nem funkcionális követelmények](docs/05_NEM_FUNKCIONALIS_KOVETELMENYEK.md)
- [Adatbázisterv](docs/06_ADATBAZIS_TERV.md)
- [Projektarchitektúra](docs/07_PROJEKT_ARCHITEKTURA.md)
- [Tesztelési stratégia](docs/08_TESTELE%CC%81SI_STRATEGIA.md)
- [Biztonsági terv](docs/09_BIZTONSAGI_TERV.md)
- [Telepítés és futtatás](docs/10_TELEPITES_ES_FUTTATAS.md)
- [Fejlesztési napló](docs/FEJLESZTESI_NAPLO.md)
- [Állapotátadás – 2026-12-20](docs/ALLAPOTATADAS_2026-12-20.md)

A dokumentáció elsődleges nyelve magyar. A tanári bemutatóhoz szükséges olasz változat később készül el.
