# QUOZ

Platforma gier i narzędzi dla grup: https://mstyborski.github.io/quoz/

Moduły: `v2/` Quiz i Głosowanie i opinie (z historią wyników `v2/#historia`), `impo/` Impostor, `fiszki/` Fiszki, `pytania/` Pytania z sali, `matura/` Q Matura (przygotowanie do matury z matematyki), `test/` Q Test (sprawdzian na telefonie z punktowaniem po stronie serwera). Każdy moduł ma własny serwer Apps Script i arkusz (folder Q na Dysku); w menu każdego arkusza jest cotygodniowa kopia zapasowa do Q/Kopie.

Podręcznik prowadzącego: `v2/podrecznik.html`, wyświetlany w panelu `v2/#admin` w zakładce „Podręcznik” (bezpośrednio `v2/#admin/podrecznik`).

Motyw świąteczny (`quoz-swieta.js`): włącza się i wyłącza w panelu quizu `v2/#admin` → Ustawienia; podgląd bez włączania: `?swieta=1` w adresie dowolnej strony.

Architektura, kontrakt API, model bezpieczeństwa i plan migracji na własny hosting i bazę danych: `docs/ARCHITEKTURA.md`. Adresy serwerów modułów można nadpisać w jednym miejscu: `quoz-config.js`. Biblioteki zewnętrzne są w `vendor/`.
