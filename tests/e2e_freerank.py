# Test rankingu po grze w trybie dowolnym.
import json, re, sys, time, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright
B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8787"
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
def setv(l, v): api("/__set?" + urllib.parse.urlencode({"label": l, "value": v}))
def post(o):
    r = urllib.request.Request(B + "/exec", data=json.dumps(o).encode(), method="POST"); return json.loads(urllib.request.urlopen(r).read())
results = []
def check(name, cond):
    results.append((name, bool(cond))); print(("OK  " if cond else "BŁĄD") + " " + name)
api("/__reset")
for k, v in [("Tryb gry", "Dowolny moment"), ("Tryb dowolny: otwarty od", ""), ("Tryb dowolny: otwarty do", ""), ("Zmiana odpowiedzi w czasie pytania", "Nie"), ("Liczba pytań w quizie", "2")]: setv(k, v)
for n, pts in [("Ola", 1800), ("Piotr", 900), ("Rafał", 300), ("Sara", 0)]:
    post({"type": "result", "att": "a" + n, "name": n, "pts": pts, "good": pts // 900, "tok": "", "id": ""})
with sync_playwright() as p:
    br = p.chromium.launch(); ctx = br.new_context(viewport={"width": 390, "height": 900})
    ctx.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), lambda r: r.abort())
    pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(B + "/v2/"); pg.fill("#nm", "Zuzia"); pg.click("#go")
    for a in [1, 0]:   # pierwsze poprawne (B), drugie błędne
        pg.wait_for_selector("button.tile"); pg.click('button.tile[data-i="%d"]' % a); pg.click("#nx")
    pg.wait_for_selector("#frk:not([disabled])"); pg.click("#frk"); pg.wait_for_selector("text=Twoje miejsce")
    body = pg.inner_text("body")
    check("miejsce 2 z 5 i odsetek graczy z niższym wynikiem", "Twoje miejsce: 2 z 5" in body and "lepszy niż 75%" in body)
    check("czołówka z wyróżnieniem własnego wyniku", "Ola" in body and "Zuzia (Ty)" in body and pg.locator(".rk.rme").count() == 1)
    pg.screenshot(path="/tmp/freerank.png", full_page=True)
    setv("Tryb dowolny: ranking po grze", "Nie")
    pg.goto(B + "/v2/"); pg.wait_for_selector("#nm"); pg.fill("#nm", "Zuzia2"); pg.click("#go")
    for a in [1, 2]:
        pg.wait_for_selector("button.tile"); pg.click('button.tile[data-i="%d"]' % a); pg.click("#nx")
    pg.wait_for_selector("text=Dziękujemy za grę")
    check("ranking wyłączony: brak przycisku", pg.locator("#frk").count() == 0)
    check("brak błędów JavaScript", not errs)
    br.close()
bad = [n for n, ok in results if not ok]
print("\n%d/%d testów zaliczonych" % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
