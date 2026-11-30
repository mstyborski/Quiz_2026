# Q Impo

Gra „Impostor” z platformy QUOZ. Osobny adres (`/impo/`), osobny projekt Apps Script i osobny arkusz, więc wdrożenia nie dotykają quizu.

Adresy: `impo/` (gracz, link z kodem `?g=ABCD`), `impo/#host` (ekran prowadzącego), `impo/#admin` (baza haseł i ustawienia).

## Uruchomienie (jednorazowo)

1. Utwórz nowy arkusz Google, np. „Q Impo – hasła”.
2. Rozszerzenia → Apps Script, wklej całość `impo/apps_script.gs`, zapisz.
3. Wróć do arkusza i odśwież stronę; w menu „Q Impo” wybierz „Przygotuj arkusz i ustaw PIN…”. Powstaną karty Sterowanie i Hasła z bazą startową (13 kategorii, około 210 haseł).
4. Apps Script → Wdróż → Nowe wdrożenie → Aplikacja internetowa; wykonuj jako: ja; dostęp: każdy.
5. Adres wdrożenia wpisz w `impo/index.html` w `var SCRIPT_URL=""`.

## Arkusz

Karta **Hasła**: Kategoria | Hasło | Podobne hasła (dla impostora, oddzielone średnikiem) | Aktywne (TAK/NIE).
Gdy hasło nie ma podobnych, impostor dostaje inne hasło z tej samej kategorii.
Karta **Historia rund** zapisuje każde rozdanie.
