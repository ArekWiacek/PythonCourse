# R1 – Wprowadzenie do języka Python

Autorzy: **Jan Pavulon** & **Arkadiusz Papież** — styl luźny, treść akademicka.  
Ten plik jest w **Markdownie** (łatwy do czytania/drukowania/konwersji do PDF).

---

## Spis treści
- [1. Geneza i ewolucja Pythona](#1-geneza-i-ewolucja-pythona)
- [2. Charakterystyka języka](#2-charakterystyka-języka)
- [3. Dlaczego Python jest tak popularny?](#3-dlaczego-python-jest-tak-popularny)
- [4. Performance (wydajność – mechanika, pułapki i obejścia)](#4-performance-wydajność--mechanika-pułapki-i-obejścia)
  - [4.1 Pipeline wykonania kodu](#41-pipeline-wykonania-kodu)
  - [4.2 Global Interpreter Lock (GIL)](#42-global-interpreter-lock-gil)
  - [4.3 Modele współbieżności](#43-modele-współbieżności)
  - [4.4 Optymalizacja krytycznych ścieżek](#44-optymalizacja-krytycznych-ścieżek)
  - [4.5 Porównanie do C# / JVM](#45-porównanie-do-c--jvm)
- [5. Zastosowania Pythona](#5-zastosowania-pythona)
- [6. Ekosystem narzędzi + komendy (z rozbiciem)](#6-ekosystem-narzędzi--komendy-z-rozbiciem)
- [7. Praca w VS Code (projekt, debug, testy)](#7-praca-w-vs-code-projekt-debug-testy)
- [8. Pytania rekrutacyjne (R1) — z odpowiedziami](#8-pytania-rekrutacyjne-r1--z-odpowiedziami)

---

## 1. Geneza i ewolucja Pythona

Python powstał w **1991** roku; autorem jest **Guido van Rossum**. Założenia: **czytelność**, **prostota**, **produktywność**. Język miał przypominać pseudokod, ale być wystarczająco mocny do realnych systemów.

**Kamienie milowe:**
- **Python 2 (2000)** — szeroka adopcja, ale niespójności (np. `print` jako statement, różne typy stringów).
- **Python 3 (2008)** — czyszczenie designu, **Unicode** domyślnie, poprawione API. Od **2020** Python 2 nie jest wspierany.
- **The Zen of Python** (`import this`): prostota, jawność, preferencja jednej oczywistej drogi.

---

## 2. Charakterystyka języka

- **Interpretowany + bytecode**: plik `.py` kompiluje się do **bytecode** (`.pyc` w `__pycache__`), a ten wykonuje **PVM** (Python Virtual Machine) w implementacji **CPython**.
- **Dynamiczne typowanie**: typy sprawdzane są **w runtime**, nazwy to tylko **referencje** do obiektów.
- **Duck typing**: liczy się **zachowanie/interfejs** obiektu (metody/atrybuty), nie nominalna klasa.
- **Pamięć**: **reference counting** + **generacyjny GC** do sprzątania **cykli referencji**.
- **„Wszystko jest obiektem”**: liczby, funkcje, moduły itd.

---

## 3. Dlaczego Python jest tak popularny?

- Składnia czytelna jak pseudokod → szybki onboarding i development.
- Ogromny ekosystem: **NumPy, pandas, scikit‑learn, PyTorch, TensorFlow, Django, FastAPI, pytest**.
- Silna społeczność; łatwa integracja z C/C++/CUDA (heavy lifting poza interpreterem).
- Cross‑platform, tooling, dokumentacja.

---

## 4. Performance (wydajność – mechanika, pułapki i obejścia)

### 4.1 Pipeline wykonania kodu
- **Źródło `.py` → parser/kompilacja → bytecode `.pyc` → PVM**.
- CPython **nie ma JIT** (w przeciwieństwie do CLR/JVM), więc nie optymalizuje „w locie”.

### 4.2 Global Interpreter Lock (GIL)
- **GIL** to mutex chroniący struktury interpretera: **jeden wątek** wykonuje bytecode naraz.
- Wątki są świetne do **I/O-bound** (sieć, dysk) — GIL bywa wtedy zwalniany.
- Do **CPU-bound** używaj: **multiprocessing**, C/Cython/Numba, czasem **PyPy** (JIT).

### 4.3 Modele współbieżności
- **threading** — dobry do I/O, nie przyspiesza CPU-bound (GIL).
- **multiprocessing** — wiele procesów, każdy z własnym GIL → realne skalowanie na rdzeniach.
- **asyncio** — event loop, `async/await` → obsługa **wielu połączeń I/O**.

### 4.4 Optymalizacja krytycznych ścieżek
1. **Profiluj** (np. `cProfile`, `py-spy`) → optymalizuj **hot path**.
2. Zastępuj pętle Pythonowe **wektoryzacją** (NumPy/pandas).
3. **Cython/Numba** albo rozszerzenia w **C/C++**; alternatywnie **PyPy**.

### 4.5 Porównanie do C# / JVM
- CLR/JVM: JIT, inlining, escape analysis → szybsze CPU-bound.
- Python: wygrywa **czasem wytwarzania** i **produktywnością**, przegrywa w **surowej prędkości**.

---

## 5. Zastosowania Pythona

- **AI/ML/Data** (NumPy, pandas, scikit-learn, PyTorch, TensorFlow).
- **Web** (Django, FastAPI), **automatyzacja/DevOps** (Ansible, Fabric), **testy** (pytest).
- **IoT/Raspberry Pi**, **glue language** (spajanie komponentów w innych językach).

---

## 6. Ekosystem narzędzi + komendy (z rozbiciem)

**pip / venv / conda / poetry** – najważniejsze narzędzia do zależności i środowisk.

### Komendy (Linux/WSL)

```bash
python3 --version
```
**Rozbicie:**  
- `python3` — interpreter Python 3,  
- `--version` — pokaż wersję i zakończ.

```bash
python3 -m venv .venv
```
**Rozbicie:**  
- `python3` — interpreter,  
- `-m` — uruchom moduł,  
- `venv` — moduł tworzący środowisko,  
- `.venv` — nazwa katalogu środowiska (ukryty folder).

```bash
source .venv/bin/activate
```
**Rozbicie:**  
- `source` — wykonaj skrypt w bieżącej powłoce,  
- `.venv/bin/activate` — aktywacja venv (zmienia `PATH`, prompt).

```bash
python3 -m pip install --upgrade pip
```
**Rozbicie:**  
- `python3` — interpreter z aktywnego venv,  
- `-m pip` — uruchom instalator,  
- `install --upgrade pip` — zaktualizuj `pip` do najnowszej wersji.

---

## 7. Praca w VS Code (projekt, debug, testy)

**Minimalna struktura projektu:**
```
projekt/
├─ .venv/
├─ src/
│  ├─ __init__.py
│  └─ main.py
├─ tests/
│  └─ test_main.py
└─ (opcjonalnie) pyproject.toml / requirements.txt
```

**Debug – szybki start:**
1. Zainstaluj rozszerzenie „Python” (Microsoft) *w WSL*.
2. Wybierz interpreter: `./.venv/bin/python` (status bar / „Python: Select Interpreter”).
3. Otwórz `src/main.py`, ustaw breakpoint (F9).
4. **F5 → Python: Current File**.

**Opcjonalny `launch.json` (uruchamianie jako moduł):**
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Run module src.main (WSL)",
      "type": "python",
      "request": "launch",
      "module": "src.main",
      "justMyCode": true
    }
  ]
}
```

---

## 8. Pytania rekrutacyjne (R1) — z odpowiedziami

**Czy Python jest interpretowany czy kompilowany?**  
CPython kompiluje `.py` do **bytecode** (`.pyc`) i **interpretuje** go w PVM. Formalnie: język interpretowany **z krokiem kompilacji** do bytecode. Brak JIT → mniej optymalizacji w locie niż CLR/JVM.

**Różnice między Python 2 a 3?**  
`print` to **funkcja**; `str` to **Unicode**; `/` zwraca **float**; `range` jest leniwy; Python 2 ma **EOL (2020)**. Nowe biblioteki wspierają wyłącznie 3.x.

**Na czym polega GIL i kiedy nie przeszkadza?**  
GIL pozwala wykonywać bytecode tylko jednemu wątkowi naraz. Nie boli przy **I/O-bound** (wątki zwalniają GIL podczas oczekiwania) i gdy ciężkie obliczenia robi **C/CUDA** (NumPy/PyTorch). Boli w czysto pythonowych pętlach **CPU-bound**.

**Jak skalować CPU-bound w Pythonie?**  
**Multiprocessing** (wiele procesów, każdy ze swoim GIL), **C/Cython/Numba** na hot path, czasem **PyPy** (JIT). Dla wsadów: **celery/dask/ray**.

**Dynamic typing vs duck typing?**  
Dynamiczne typowanie = typy sprawdzane w **runtime**; nazwy to referencje. Duck typing = liczy się **interfejs** obiektu, nie klasa. W dużych bazach kodu używaj **typing + mypy** dla kontraktów.

**Jak Python zarządza pamięcią?**  
**Reference counting** (zwolnienie kiedy licznik spada do zera) + **generacyjny GC** do cykli. Uwaga na cykle i obiekty z `__del__`.

**Kiedy asyncio zamiast wątków?**  
Gdy masz **dużo I/O** (HTTP, sockety). Event loop z `await` ogarnia tysiące połączeń. Do CPU-bound **nie** przyspieszy.

**Dlaczego Python dominuje w AI/ML?**  
Bogaty ekosystem + integracja z **C/CUDA** (obliczenia poza interpreterem). Python jest warstwą sterującą.

---

> **Zadanie R1 (krótkie):** Stwórz projekt jak powyżej, dołóż funkcję `version_info()` w `src/main.py`, która zwróci `sys.version_info` oraz `platform.platform()`. Wypisz to w `main()`. Uruchom z F5 i z terminala.

