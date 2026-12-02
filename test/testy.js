// Q Test: rejestr testów (skoroszytów). Każdy skoroszyt ma własny serwer Apps Script i własny link:
//   uczestnik: https://mstyborski.github.io/quoz/test/?t=SKRÓT
//   prowadzący: https://mstyborski.github.io/quoz/test/?t=SKRÓT#host
// Link bez ?t= prowadzi do testu domyślnego (SCRIPT_URL w test/index.html, obecnie ARiZ).
// Nowy wpis: skrót z małych liter i cyfr (bez polskich znaków), pełna nazwa i adres wdrożenia kończący się na /exec.
// Instrukcja zakładania skoroszytu dla nowego przedmiotu: panel prowadzącego → „Testy i nowy przedmiot”, albo test/README.md.
window.QTESTY = {
  // rr2: { n: 'Równania różniczkowe 2', url: 'https://script.google.com/macros/s/…/exec' },
};
