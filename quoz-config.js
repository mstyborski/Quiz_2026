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
  // Serwer „centralny” (quiz, v2): motyw świąteczny i licznik wejść.
  window.QUOZ_HUB = QUOZ_API.v2 || 'https://script.google.com/macros/s/AKfycbz4e9oBETSZ1E2W5HgDCMPa7KP2Uzk7VcQupOLNoCw4yFNaVEXits1yqmRA9E-XT5jb/exec';

  // 3) Licznik wejść: jedno zgłoszenie na wczytanie strony (i na przejście do panelu), wysyłane po kilku sekundach,
  //    bez ciasteczek, adresu IP i identyfikatorów. W przeglądarce zostaje tylko data ostatniego wejścia na daną stronę,
  //    żeby serwer mógł policzyć urządzenia dziennie. Pomijane: localhost, przeglądarki sterowane automatycznie i boty.
  var sent = {};
  function hitKey() {
    var seg = location.pathname.replace(/\/index\.html$/, '/').split('/').filter(Boolean), mods = ['profil', 'v2', 'impo', 'pytania', 'fiszki', 'test', 'matura'];
    var m = 'start'; for (var i = seg.length - 1; i >= 0; i--) if (mods.indexOf(seg[i]) >= 0) { m = seg[i]; break; }
    if (m === 'v2' && /[?&]glosowanie/.test(location.search)) m = 'glos';
    var h = location.hash;
    if (/^#tv/.test(h) || (/^#host/.test(h) && m !== 'test')) return m + ':ekran';   // ekrany na rzutnik
    if (/^#(admin|historia|host)/.test(h)) return m + ':panel';
    return m;
  }
  function hit() {
    try {
      if (/^(localhost|127\.|\[::1\]|0\.0\.0\.0)/.test(location.hostname) || location.protocol === 'file:' || navigator.webdriver ||
        /bot|crawl|spider|slurp|preview|headless|lighthouse/i.test(navigator.userAgent) || !navigator.sendBeacon) return;
      var k = hitKey(); if (sent[k]) return; sent[k] = 1;
      setTimeout(function () {
        if (document.visibilityState === 'hidden' && !document.hasFocus()) { sent[k] = 0; return; }
        var day = new Date().toISOString().slice(0, 10), u = 1, a = 1;
        try {
          u = localStorage.getItem('quoz_hit_' + k) === day ? 0 : 1; a = localStorage.getItem('quoz_hit_all') === day ? 0 : 1;
          localStorage.setItem('quoz_hit_' + k, day); localStorage.setItem('quoz_hit_all', day);
        } catch (e) {}
        navigator.sendBeacon(window.QUOZ_HUB, JSON.stringify({ type: 'hit', p: k, u: u, a: a }));
      }, 3000 + Math.random() * 9000);
    } catch (e) {}
  }
  hit();
  window.addEventListener('hashchange', hit);

  function framed() { try { return window.top !== window.self; } catch (e) { return true; } }
  function guard() {
    if (!framed() || !/^#(admin|host|tv|gp|historia)/.test(location.hash)) return;
    document.documentElement.style.display = 'none';
    try { window.top.location.href = window.location.href; } catch (e) {}
  }
  guard();
  window.addEventListener('hashchange', guard);
})();
