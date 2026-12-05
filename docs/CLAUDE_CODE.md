# Praca nad QUOZ w Claude Code

Instrukcja dla właściciela. Zasady, które Claude ma stosować, są w `CLAUDE.md` w katalogu głównym; ten plik opisuje, jak zacząć i jak pracować na co dzień.

## 1. Uruchomienie

**Wariant A – w przeglądarce (claude.ai/code), bez instalacji.** Wybierz repozytorium `mstyborski/quoz` i rozpocznij sesję. Claude pracuje w chmurze, sam instaluje narzędzia i uruchamia testy. Pliki (np. PDF-y arkuszy CKE) dołączasz do wiadomości.

**Wariant B – na własnym komputerze.**

```
git clone https://github.com/mstyborski/quoz.git
cd quoz
python3 -m pip install playwright numpy
python3 -m playwright install chromium
brew install poppler          # macOS; w Linuksie: sudo apt install poppler-utils
claude                        # start Claude Code w folderze repozytorium
```

Potrzebny jest też Node 18+ (`node -v`). PDF-y do przerobienia wrzucasz do folderu `wejscie/` – nie trafia on do repozytorium.

## 2. Pierwsza sesja

Wklej:

> Przeczytaj CLAUDE.md, docs/ARCHITEKTURA.md i tests/README.md. Uruchom `bash tests/wszystkie.sh` i zgłoś wynik. Potem krótko opisz, jak rozumiesz strukturę projektu i zasady pracy.

Jeśli wszystkie testy przejdą, środowisko jest gotowe.

## 3. Praca na co dzień

- **Jedna sesja – jedno zadanie**, np. „paczka arkuszy PR 2019”, „redakcja komunikatów ucznia w Q Maturze”, „nowa skórka dla Q Fiszek”. Krótkie sesje nie gubią szczegółów.
- **Uwagi paczkami.** Kilka punktów w jednej wiadomości – Claude zaplanuje je razem i uruchomi testy raz.
- **Ustalenia na stałe** kończ zdaniem „dopisz to do CLAUDE.md”. Ten plik jest pamięcią projektu.
- **Wdrożenie Apps Script.** Gdy zmieni się `*/apps_script.gs`, Claude poda opis wersji `vX.Y · RRRR-MM-DD · opis · skrót commita`. Wdrożenie robisz ręcznie w edytorze Apps Script (Wdróż → Zarządzaj wdrożeniami → nowa wersja). Zmiany stron wchodzą same po pushu.
- **Rozmowy koncepcyjne** (metodyka, nazwy, plany) można dalej prowadzić w zwykłym czacie Claude; decyzje przenieś do sesji w Claude Code albo do CLAUDE.md.

## 4. Przykładowe polecenia

- „W `wejscie/` są arkusze PP z 2019 r. z kluczami. Przerób je według procedury z CLAUDE.md, przygotuj bliźniaki, oszacuj łatwość i zrób commit.”
- „Przejrzyj komunikaty, które uczeń widzi w Q Maturze, według zasad z rozdziału 10.1 podręcznika. Pokaż mi listę zmian przed commitem.”
- „Dodaj Q Fiszkom manifest i ikonę na ekran główny, tak jak w Q Maturze.”

## 5. Osobne projekty

Każdy projekt ma własne repozytorium i własny `CLAUDE.md`. Nie łącz QUOZ z projektami, które przechowują dane osobowe w kodzie lub konfiguracji (np. aplikacja do grafiku pracy powinna być w prywatnym repozytorium).
