// QUOZ: wyczuwalne kliknięcia we wszystkich modułach.
// Android (Chrome): krótka wibracja navigator.vibrate. iOS 18+: systemowa haptyka przełącznika <input type="checkbox" switch>
// (Safari nie obsługuje vibrate). Wszędzie: wizualne „wciśnięcie” przycisku. Wyłączenie: localStorage quoz_haptyka = '0'.
(function () {
  if (window.qHaptic) return;
  var off = function () { try { return localStorage.getItem('quoz_haptyka') === '0'; } catch (e) { return false; } };
  var iOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var st = document.createElement('style');
  st.textContent = '.qpress{transform:scale(.96)!important;filter:brightness(.93);transition:transform .07s ease,filter .07s ease}@media (prefers-reduced-motion:reduce){.qpress{transform:none!important}}';
  (document.head || document.documentElement).appendChild(st);
  // iOS 18+: kliknięcie etykiety ukrytego przełącznika daje systemowe „tyknięcie”. Etykieta ma display:none
  // (przełącznik nie może przejąć fokusu – inaczej zamyka klawiaturę przy polach tekstowych) i znika od razu po użyciu.
  var lab = null;
  function iosTick() {
    var act = document.activeElement;
    lab = document.createElement('label'); lab.setAttribute('aria-hidden', 'true'); lab.style.display = 'none';
    var i = document.createElement('input'); i.type = 'checkbox'; i.setAttribute('switch', ''); i.tabIndex = -1;
    lab.appendChild(i); (document.head || document.documentElement).appendChild(lab);
    try { lab.click(); } finally { lab.remove(); lab = null; }
    if (act && act !== document.activeElement && act.focus) try { act.focus({ preventScroll: true }); } catch (e) {}
  }
  // kind: 'tap' (domyślnie), 'ok' (poprawna odpowiedź), 'no' (błędna)
  window.qHaptic = function (kind) {
    if (off()) return;
    try {
      if (navigator.vibrate) navigator.vibrate(kind === 'ok' ? [12, 50, 18] : kind === 'no' ? [35] : 9);
      else if (iOS) { iosTick(); if (kind === 'ok') setTimeout(iosTick, 90); }
    } catch (e) {}
  };
  var SEL = 'button,.btn,[role=button],.chip,.tile,summary,a.o,label.sw';
  var FIELD = 'input:not([type=checkbox]):not([type=radio]):not([type=button]):not([type=submit]),textarea,select,[contenteditable]';
  document.addEventListener('pointerdown', function (e) {
    if (e.target.closest && e.target.closest(FIELD)) return;
    var t = e.target.closest && e.target.closest(SEL); if (!t || t.disabled) return;
    t.classList.add('qpress');
    var up = function () { t.classList.remove('qpress'); removeEventListener('pointerup', up); removeEventListener('pointercancel', up); };
    addEventListener('pointerup', up); addEventListener('pointercancel', up);
  }, { passive: true });
  document.addEventListener('click', function (e) {
    if (lab && (e.target === lab || lab.contains(e.target))) return;
    if (e.target.closest && e.target.closest(FIELD)) return; // pole tekstowe: bez haptyki, żeby nie gubić klawiatury
    var t = e.target.closest && e.target.closest(SEL); if (t && !t.disabled && !t.hasAttribute('data-nohaptic')) window.qHaptic('tap');
  }, true);
})();
