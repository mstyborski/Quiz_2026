# Q Test

Sprawdzian na telefonie z platformy QUOZ. Osobny adres (`/test/`), osobny projekt Apps Script i osobny arkusz, więc wdrożenia nie dotykają quizu.

Adresy: `test/` (uczestnik: numer albumu, imię i nazwisko, ewentualnie kod dostępu), `test/#host` (prowadzący: PIN).

## Czym różni się od trybu „Wyzwanie” w quizie

- Telefon nie dostaje poprawnych odpowiedzi; punkty liczy serwer dopiero po zakończeniu testu.
- Czas na cały test to suma kolumny Czas wylosowanych pytań, liczona przez serwer od startu (odświeżenie strony ani zamknięcie telefonu nie zatrzymuje zegara). Przy każdym pytaniu widać sugerowany czas.
- Uczestnik swobodnie przechodzi między pytaniami (nawigator z numerami, „Poprzednie/Następne”) i zmienia odpowiedzi do końca czasu. Każda zmiana zapisuje się na serwerze; bez sieci czeka w przeglądarce i jest ponawiana, także po odświeżeniu strony.
- „Zakończ test” pokazuje pytania bez odpowiedzi i prosi o potwierdzenie. Po upływie czasu test kończy się sam z zapisanymi odpowiedziami.
- Nie ma punktów za szybkość ani informacji „dobrze/źle”; na końcu (opcjonalnie) tylko suma punktów.
- Pozycja testu (kolumna Nr) może mieć kilka wersji; każdy uczestnik dostaje losową wersję każdej pozycji i losową kolejność odpowiedzi A–D.
- Jedna próba na numer albumu w danym terminie. Drugi telefon z tym samym numerem jest odrzucany; prowadzący może zezwolić na ponowny start (np. po awarii telefonu).
- Telefon rejestruje wyjścia ze strony (inna karta, inny program, wygaszenie ekranu): ich liczba i łączny czas trafiają do panelu i do wyników. Zrzutu ekranu strona internetowa nie może zablokować; licznik wyjść i limit czasu na pytanie są tu jedyną realną przeszkodą.

## Uruchomienie (jednorazowo)

1. Utwórz nowy arkusz Google, np. „Q Test – sprawdziany” (w folderze Q), albo prześlij gotowy plik z bankiem pytań i otwórz go jako arkusz Google.
2. Rozszerzenia → Apps Script, wklej całość `test/apps_script.gs`, zapisz.
3. Wróć do arkusza i odśwież stronę; w menu „Q Test” wybierz „Przygotuj arkusz i ustaw PIN…”. Brakujące karty (Sterowanie, Pytania, Uczestnicy, Próby, Odpowiedzi) powstaną same.
4. Apps Script → Wdróż → Nowe wdrożenie → Aplikacja internetowa; wykonuj jako: ja; dostęp: każdy.
5. Adres wdrożenia wpisz w `test/index.html` w `var SCRIPT_URL=""`.
6. Plik → Ustawienia → Strefa czasowa: ustaw strefę arkusza na (GMT+01:00) Warszawa; tak samo w Apps Script → Ustawienia projektu. Godziny wpisywane ręcznie w Sterowaniu arkusz odczytuje w swojej strefie.
7. Menu „Q Test” → „Sprawdź pytania” pokazuje liczbę pozycji, łączny czas i maksimum punktów.

## Arkusz

**Sterowanie**: nazwa i podtytuł testu, PIN, paleta, okno startu (od–do; puste = test zamknięty), kod dostępu, lista uczestników (Dowolna / Wymagana), wynik po zakończeniu (Pokaż punkty / Nie pokazuj), losowa kolejność odpowiedzi, tolerancja domyślna odpowiedzi liczbowych, sesja (nadaje panel).

**Pytania**: Nr | Wersja | Rodzaj (A–D / Liczba) | Treść | A | B | C | D | Poprawna (A–D) | Pola liczbowe | Wartości | Tolerancja | Punkty | Czas (s) | Aktywne | Źródło.
- Wzory: `$…$` w tekście, `$$…$$` jako wzór wyświetlany (KaTeX), także w odpowiedziach i etykietach pól.
- Wiersze z tym samym Nr to wersje jednej pozycji; powinny mieć ten sam czas i punkty („Sprawdź pytania” ostrzega).
- Liczba: do kilku pól w jednym pytaniu (etykiety i wartości oddzielone średnikiem); punkty dzielą się po równo między pola. Wartość może być ułamkiem (`27/256`). Uczestnik wpisuje liczbę całkowitą, ułamek zwykły albo dziesiętny (kropka lub przecinek); odpowiedź jest poprawna, gdy błąd ≤ tolerancja (domyślnie 0,0006, czyli trzy miejsca po przecinku).

**Uczestnicy**: Nr albumu | Imię i nazwisko. Potrzebne tylko przy „Lista uczestników: Wymagana”; wtedy uczestnik podaje sam numer albumu, a nazwisko bierze się z listy.

**Próby**: jeden wiersz na próbę (punkty, wyjścia z aplikacji, stan, liczba odpowiedzi, sposób zakończenia). **Odpowiedzi**: po zakończeniu jeden wiersz na pozycję (wersja pytania, ostateczna odpowiedź, punkty, moment ostatniej zmiany). **Wyniki**: tabela uczestnik × pozycja (P1, P2, …), odświeżana po każdym zakończonym teście, z panelu albo z menu.

## Na sali

1. Panel `#host`: „Włącz kod” (kod wyświetla się dużymi znakami, można go pokazać na rzutniku), potem „Otwórz start na … min”.
2. Uczestnicy otwierają `…/quoz/test/`, wpisują numer albumu, imię i nazwisko oraz kod i zaczynają.
3. „Zamknij start”, gdy wszyscy zaczęli. Trwające próby kończą się normalnie.
4. Wyniki: karta Wyniki w arkuszu albo „Pobierz CSV” w panelu. „Nowy termin” czyści listę prób w panelu (dane zostają w arkuszu).

Zmiany wysłane później niż 8 s po terminie nie są przyjmowane. Próbę porzuconą po terminie (zamknięty telefon) kończy panel prowadzącego przy najbliższym odświeżeniu, z odpowiedziami zapisanymi wcześniej. Karta Próby pokazuje, czy test zakończył uczestnik, czy upływ czasu.

## Kopia zapasowa

Menu arkusza → „Kopia zapasowa: włącz co tydzień”, jak w pozostałych modułach (podfolder Kopie, 8 najnowszych kopii).
