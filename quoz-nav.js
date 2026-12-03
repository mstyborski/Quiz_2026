// QUOZ: wspólna nawigacja po modułach (menu wysuwane z lewej, a na wąskich ekranach także pasek na dole).
// Pokazuje się na stronie głównej, w profilu wyglądu i w widokach prowadzącego (#host, #admin, #tv, #gp, #historia).
// W widokach uczestnika (gra, test, fiszki) jej nie ma: nie zasłania odpowiedzi i nie kusi wyjściem w trakcie testu.
// Kolory biorą się ze zmiennych modułu (--card, --text, --muted, --accent, --border, --bar), więc pasują do skórki z profilu.
(function () {
  if (window.QNav) return;
  var ROOT = (function () { try { return new URL('.', document.currentScript.src).pathname; } catch (e) { return '/quoz/'; } })();
  var MODS = [
    { k: 'home', n: 'QUOZ', d: 'Strona główna', p: '', ic: 'home', l: [] },
    { k: 'v2', n: 'Quiz', d: 'Quiz na żywo, wyzwanie, Grand Prix', p: 'v2/', ic: 'quiz', l: [['Zagraj', 'v2/'], ['Ekran prowadzącego', 'v2/#tv'], ['Panel sterowania', 'v2/#admin'], ['Grand Prix', 'v2/#gp']] },
    { k: 'glos', n: 'Głosowanie i opinie', d: 'Tematy, głosowanie, historia', p: 'v2/?glosowanie', ic: 'glos', l: [['Dołącz', 'v2/?glosowanie'], ['Ekran prowadzącego', 'v2/?glosowanie#tv'], ['Tematy i ustawienia', 'v2/#admin/glosowanie'], ['Historia wyników', 'v2/#historia']] },
    { k: 'impo', n: 'Impostor', d: 'Gra w ukryte hasło', p: 'impo/', ic: 'impo', l: [['Zagraj', 'impo/'], ['Ekran prowadzącego', 'impo/#host'], ['Baza haseł', 'impo/#admin']] },
    { k: 'test', n: 'Sprawdzian', d: 'Q Test na telefonie', p: 'test/', ic: 'test', l: [['Strona uczestnika', 'test/'], ['Panel prowadzącego', 'test/#host']] },
    { k: 'fiszki', n: 'Fiszki', d: 'Nauka z powtórkami', p: 'fiszki/', ic: 'fisz', l: [['Ucz się', 'fiszki/'], ['Postępy uczestników', 'fiszki/#admin']] },
    { k: 'pytania', n: 'Pytania z sali', d: 'Anonimowe pytania z głosowaniem', p: 'pytania/', ic: 'pyt', l: [['Dołącz', 'pytania/'], ['Ekran prowadzącego', 'pytania/#host']] },
    { k: 'matura', n: 'Matura z matematyki', d: 'Q Matura', p: 'matura/', ic: 'mat', l: [['Ćwicz', 'matura/'], ['Panel prowadzącego', 'matura/#admin']] },
    { k: 'profil', n: 'Mój wygląd', d: 'Skórka, czcionka, wielkość tekstu', p: 'profil/', ic: 'look', l: [] }
  ];
  var I = {
    home: '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>', quiz: '<circle cx="11" cy="11" r="7"/><path d="M16 16l5 5"/>',
    glos: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>', impo: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/><path d="M9 8h6"/>',
    test: '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 12l2 2 4-4"/>', fisz: '<rect x="3" y="6" width="14" height="12" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v10"/>',
    pyt: '<path d="M4 5h16v11H9l-5 4z"/><path d="M10 9a2 2 0 1 1 3 1.7c-.6.4-1 .8-1 1.3"/>', mat: '<path d="M5 19L19 5"/><path d="M5 7h4M7 5v4M15 17h4"/>',
    look: '<circle cx="12" cy="12" r="9"/><circle cx="8" cy="10" r="1.3"/><circle cx="12" cy="7.5" r="1.3"/><circle cx="16" cy="10" r="1.3"/><path d="M12 21a3 3 0 0 1 0-6h2"/>',
    menu: '<path d="M4 7h16M4 12h16M4 17h16"/>', out: '<path d="M14 4h5v16h-5"/><path d="M10 8l-4 4 4 4M6 12h10"/>'
  };
  // Zapamiętane PIN-y paneli: każdy moduł trzyma własny, więc wylogowanie w jednym nie wylogowuje z pozostałych.
  function pinKeys() { var out = []; try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (/^(pin|qt_pin|qt_.+_pin|qp_pin|qf_pin|impo_pin|qm_pin|qm_login)$/.test(k) && localStorage.getItem(k)) out.push(k); } } catch (e) {} return out; }
  function logoutAll() { pinKeys().forEach(function (k) { try { localStorage.removeItem(k); } catch (e) {} }); location.reload(); }
  function ic(k) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (I[k] || '') + '</svg>'; }
  function rel() { var p = location.pathname; return p.indexOf(ROOT) === 0 ? p.slice(ROOT.length) : p.replace(/^\//, ''); }
  function current() {
    var r = rel(), q = location.search;
    if (r === '' || r === 'index.html') return 'home';
    if (r.indexOf('v2/') === 0) return (q.indexOf('glosowanie') >= 0 || location.hash.indexOf('glosowanie') >= 0 || location.hash.indexOf('#historia') === 0) ? 'glos' : 'v2';
    for (var i = 0; i < MODS.length; i++) if (MODS[i].p && r.indexOf(MODS[i].p.split('?')[0]) === 0) return MODS[i].k;
    return '';
  }
  function hostView() { return /^#(host|admin|tv|gp|historia)/.test(location.hash); }
  function wanted() { var c = current(); return c === 'home' || c === 'profil' || (hostView() && c !== 'matura'); }
  function go(href) {
    var u = new URL(ROOT + href, location.href);
    // ten sam moduł z innym testem (?t=…): link bez parametru zostaje przy bieżącym teście
    if (u.pathname === location.pathname && !u.search && location.search) u.search = location.search;
    // ta sama strona, inna kotwica (np. z #host na stronę uczestnika): adres zmieniamy od razu i przeładowujemy;
    // samo location.href bez kotwicy rusza nawigację, którą natychmiastowe reload() anulowało (wracał panel)
    if (u.pathname === location.pathname && u.search === location.search) { try { history.pushState(null, '', u.href); } catch (e) { location.href = u.href; return; } location.reload(); }
    else location.href = u.href;
  }
  var css = document.createElement('style');
  css.textContent = [
    '.qn-fab{position:fixed;left:14px;bottom:14px;z-index:60;width:48px;height:48px;border-radius:50%;border:1px solid var(--border,#4A6A8A);background:var(--card,#17395A);color:var(--text,#F4F1EA);display:flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.25);transition:opacity .4s}',
    '.qn-fab svg,.qn-bar svg,.qn-pane svg{width:22px;height:22px;flex:none}',
    '.qn-fab.idle{opacity:.18}.qn-fab:hover,.qn-fab:focus{opacity:1}',
    '.qn-bar{display:none}',
    '@media (max-width:759px){.qn-fab{display:none}.qn-bar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:60;background:var(--card,#17395A);border-top:1px solid var(--border,#4A6A8A);padding:4px 4px calc(4px + env(safe-area-inset-bottom));box-shadow:0 -4px 14px rgba(0,0,0,.12)}',
    ' html.qn-has body{padding-bottom:76px!important}',
    ' .qn-bar button{flex:1;background:none;border:0;font:inherit;font-size:11px;color:var(--muted,#C9D6E2);display:flex;flex-direction:column;align-items:center;gap:2px;padding:6px 2px;border-radius:12px;min-height:52px;cursor:pointer}',
    ' .qn-bar button.on{color:var(--accent,#F09A5E);font-weight:700;background:var(--bar,#2C5C8A)}}',
    '.qn-dr{position:fixed;inset:0;z-index:80;display:flex}',
    '.qn-dr .qn-scrim{position:absolute;inset:0;background:rgba(0,0,0,.45);animation:qnf .2s}',
    '.qn-pane{position:relative;width:min(86vw,340px);height:100%;background:var(--card,#17395A);color:var(--text,#F4F1EA);overflow-y:auto;padding:16px 12px calc(16px + env(safe-area-inset-bottom));box-shadow:4px 0 24px rgba(0,0,0,.3);animation:qns .22s ease-out;font-family:Inter,Arial,sans-serif}',
    '.qn-pane .qn-h{display:flex;align-items:center;justify-content:space-between;padding:4px 8px 12px}.qn-pane .qn-h b{font-size:20px;font-family:"Space Grotesk",Arial,sans-serif}',
    '.qn-pane .qn-x{background:none;border:0;color:inherit;font-size:26px;line-height:1;cursor:pointer;padding:4px 8px}',
    '.qn-it{display:flex;gap:12px;align-items:flex-start;width:100%;background:none;border:0;font:inherit;color:inherit;text-align:left;padding:10px 10px;border-radius:12px;cursor:pointer}',
    '.qn-it:hover{background:var(--bar,#2C5C8A)}.qn-it.on{background:var(--bar,#2C5C8A)}.qn-it span{display:flex;flex-direction:column;font-weight:700;font-size:16px}',
    '.qn-it small{font-weight:400;color:var(--muted,#C9D6E2);font-size:13px;margin-top:2px}',
    '.qn-sub{display:flex;flex-wrap:wrap;gap:6px;margin:-2px 0 8px 44px}',
    '.qn-sub button{background:none;border:1px solid var(--border,#4A6A8A);color:var(--text,#F4F1EA);border-radius:999px;padding:5px 11px;font:inherit;font-size:13px;cursor:pointer}',
    '.qn-sub button.on{border-color:var(--accent,#F09A5E);color:var(--accent,#F09A5E);font-weight:700}',
    '.qn-pane hr{border:0;border-top:1px solid var(--border,#4A6A8A);margin:8px 6px}',
    '@keyframes qnf{from{opacity:0}}@keyframes qns{from{transform:translateX(-100%)}}',
    '@media print{.qn-fab,.qn-bar{display:none}}'
  ].join('\n');
  function here(href) { var u = new URL(ROOT + href, location.href); if (u.pathname === location.pathname && !u.search && location.search) u.search = location.search; return u.pathname === location.pathname && u.search === location.search && u.hash === location.hash; }
  function open() {
    if (document.querySelector('.qn-dr')) return;
    var cur = current(), d = document.createElement('div'); d.className = 'qn-dr';
    d.innerHTML = '<div class="qn-scrim"></div><nav class="qn-pane" role="dialog" aria-label="Menu QUOZ"><div class="qn-h"><b>QUOZ</b><button class="qn-x" aria-label="Zamknij menu">×</button></div>' +
      MODS.map(function (m) {
        return '<button class="qn-it' + (m.k === cur ? ' on' : '') + '" data-go="' + m.p + '">' + ic(m.ic) + '<span>' + m.n + '<small>' + m.d + '</small></span></button>' +
          (m.l.length ? '<div class="qn-sub">' + m.l.map(function (x) { return '<button data-go="' + x[1] + '"' + (here(x[1]) ? ' class="on"' : '') + '>' + x[0] + '</button>'; }).join('') + '</div>' : '') +
          (m.k === 'home' || m.k === 'matura' ? '<hr>' : '');
      }).join('') + (function () { var n = pinKeys().filter(function (k) { return k !== 'qm_login'; }).length;
        return '<hr><button class="qn-it" id="qn-out">' + ic('out') + '<span>Wyloguj ze wszystkich paneli<small>' + (n ? 'Zapamiętane PIN-y na tym urządzeniu: ' + n + '. Usuwa je z quizu, testu, pytań, fiszek, impo i matury.' : 'Na tym urządzeniu nie ma zapamiętanych PIN-ów.') + '</small></span></button>'; })() + '</nav>';
    document.body.appendChild(d);
    var close = function () { d.remove(); document.removeEventListener('keydown', esc); };
    var esc = function (e) { if (e.key === 'Escape') close(); };
    document.addEventListener('keydown', esc);
    d.querySelector('#qn-out').onclick = function () { close(); logoutAll(); };
    d.querySelector('.qn-scrim').onclick = close; d.querySelector('.qn-x').onclick = close;
    Array.prototype.forEach.call(d.querySelectorAll('[data-go]'), function (b) { b.onclick = function () { close(); go(b.getAttribute('data-go')); }; });
    var f = d.querySelector('.qn-it.on') || d.querySelector('.qn-x'); if (f) f.focus();
  }
  var fab = null, bar = null, idleT = 0;
  function idle() { if (!fab) return; fab.classList.remove('idle'); clearTimeout(idleT); if (/^#(tv|host)/.test(location.hash)) idleT = setTimeout(function () { fab && fab.classList.add('idle'); }, 3000); }
  function mount() {
    var want = wanted();
    if (!want) { if (fab) { fab.remove(); fab = null; } if (bar) { bar.remove(); bar = null; } document.documentElement.classList.remove('qn-has'); return; }
    if (!css.parentNode) document.head.appendChild(css);
    if (!fab) {
      fab = document.createElement('button'); fab.className = 'qn-fab'; fab.setAttribute('aria-label', 'Menu QUOZ'); fab.innerHTML = ic('menu'); fab.onclick = open; document.body.appendChild(fab);
      document.addEventListener('mousemove', idle, { passive: true });
    }
    var cur = current(), tabs = [['home', 'Start', ''], ['v2', 'Quiz', 'v2/#admin'], ['test', 'Test', 'test/#host'], ['profil', 'Wygląd', 'profil/']];
    if (bar) bar.remove();
    bar = document.createElement('nav'); bar.className = 'qn-bar'; bar.setAttribute('aria-label', 'Nawigacja QUOZ');
    bar.innerHTML = tabs.map(function (t) { var m = MODS.filter(function (x) { return x.k === t[0]; })[0]; return '<button data-go="' + t[2] + '"' + (cur === t[0] ? ' class="on"' : '') + '>' + ic(m.ic) + t[1] + '</button>'; }).join('') +
      '<button data-menu>' + ic('menu') + 'Menu</button>';
    Array.prototype.forEach.call(bar.querySelectorAll('[data-go]'), function (b) { b.onclick = function () { go(b.getAttribute('data-go')); }; });
    bar.querySelector('[data-menu]').onclick = open;
    document.body.appendChild(bar); document.documentElement.classList.add('qn-has'); idle();
  }
  function start() { mount(); window.addEventListener('hashchange', mount); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  window.QNav = { open: open, mount: mount };
})();
