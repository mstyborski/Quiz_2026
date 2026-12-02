// QUOZ: konfiguracja wspólna dla wszystkich stron. Wczytywana jako pierwszy skrypt w <head>.
//
// 1) Adresy serwerów (QUOZ_API). Puste = adres wpisany w module (SCRIPT_URL, obecnie Google Apps Script).
//    Po przeniesieniu modułu na własny serwer wystarczy wpisać tu jego adres, np. v2: 'https://api.quoz.pl/v2',
//    bez zmian w stronach. Nowy serwer musi obsłużyć ten sam kontrakt API (docs/ARCHITEKTURA.md):
//    GET ?action=… oraz POST z treścią JSON (Content-Type: text/plain), odpowiedź JSON, nagłówek CORS.
// 2) Ochrona przed osadzaniem paneli prowadzącego w cudzej stronie (clickjacking). GitHub Pages nie pozwala
//    ustawić nagłówka X-Frame-Options ani frame-ancestors; na własnym hostingu należy je ustawić w serwerze
//    (docs/ARCHITEKTURA.md, sekcja „Nagłówki”), a ten fragment zostaje jako druga linia obrony.
(function () {
  window.QUOZ_API = window.QUOZ_API || {
    v2: '',        // Quiz, Głosowanie i opinie, motyw świąteczny
    impo: '',      // Q Impo
    pytania: '',   // Q Pytania
    fiszki: '',    // Q Fiszki
    test: '',      // Q Test (test domyślny; pozostałe testy: test/testy.js)
    matura: ''     // Q Matura
  };
  function framed() { try { return window.top !== window.self; } catch (e) { return true; } }
  function guard() {
    if (!framed() || !/^#(admin|host|tv|gp|historia)/.test(location.hash)) return;
    document.documentElement.style.display = 'none';
    try { window.top.location.href = window.location.href; } catch (e) {}
  }
  guard();
  window.addEventListener('hashchange', guard);
})();
