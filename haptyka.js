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
  var lab = null;
  function iosTick() {
    if (!lab) {
      lab = document.createElement('label'); lab.setAttribute('aria-hidden', 'true');
      lab.style.cssText = 'position:fixed;left:-9999px;top:0;width:1px;height:1px;overflow:hidden;opacity:0;pointer-events:none';
      var i = document.createElement('input'); i.type = 'checkbox'; i.setAttribute('switch', ''); i.tabIndex = -1;
      lab.appendChild(i); document.body.appendChild(lab);
    }
    lab.click();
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
  document.addEventListener('pointerdown', function (e) {
    var t = e.target.closest && e.target.closest(SEL); if (!t || t.disabled) return;
    t.classList.add('qpress');
    var up = function () { t.classList.remove('qpress'); removeEventListener('pointerup', up); removeEventListener('pointercancel', up); };
    addEventListener('pointerup', up); addEventListener('pointercancel', up);
  }, { passive: true });
  document.addEventListener('click', function (e) {
    if (e.target === lab || (lab && lab.contains(e.target))) return;
    var t = e.target.closest && e.target.closest(SEL); if (t && !t.disabled && !t.hasAttribute('data-nohaptic')) window.qHaptic('tap');
  }, true);
})();
