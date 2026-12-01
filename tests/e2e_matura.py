# Q Matura: logowanie kodem, sesja zadań, zapis prób i zgłoszeń, kolejka offline, panel prowadzącego.
# Mock: GS=matura/apps_script.gs FIX=tests/matura_fixture.json node tests/server.js 8791
# Użycie: python3 tests/e2e_matura.py [http://localhost:8791] [katalog_na_zrzuty]
# KATEX=<katalog katex/dist> i MARKED=<ścieżka do marked.min.js> podają biblioteki lokalnie zamiast z CDN
# (bez MARKED strona nie wyrenderuje treści zadań – test interfejsu zostaje pominięty).
import json, os, re, sys, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8791'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
KATEX, MARKED = os.environ.get('KATEX'), os.environ.get('MARKED')

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def sheet(n): return json.loads(urllib.request.urlopen(BASE + '/__sheet?n=' + urllib.parse.quote(n)).read())
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()

# --- API ---
ok(api({'type': 'login', 'code': 'ZZZ999'})['ok'] == 0, 'nieznany kod odrzucony')
ok(api({'type': 'login', 'code': 'XYZ-789'})['ok'] == 0, 'zablokowany uczeń nie wchodzi')
r = api({'type': 'login', 'code': 'abc 234'})
ok(r['ok'] and r['state']['name'] == 'Ola Testowa' and r['state']['lesson'] == '2026-12-10', 'logowanie kodem (wielkość liter i odstępy bez znaczenia), domyślna data lekcji')
items = [{'k': 'attempt', 'uid': 'a1', 'id': 'PP-2026-05-1', 'p': 1, 'pkt': 1, 'dt': 40, 'h': 1},
         {'k': 'attempt', 'uid': 'a2', 'id': 'PP-2026-05-4', 'p': 0, 'pkt': 1, 'dt': 9, 'diag': 'Odwrócenie kolejności'},
         {'k': 'feel', 'uid': 'f1', 'id': 'PP-2026-05-4', 'f': 'talk', 'r': ['koncepcja'], 'note': 'nie rozumiem', 'p': 0, 'pkt': 1},
         {'k': 'skip', 'uid': 's1', 'id': 'PP-2026-05-7', 'typ': 'otwarte'}, {'k': 'early', 'uid': 'e1'},
         {'k': 'pool', 'uid': 'p1', 'ids': ['PP-2026-05-1', 'PP-2026-05-2', 'zle'], 'lesson': '2026-12-10'},
         {'k': 'attempt', 'uid': 'x1', 'id': '../zle', 'p': 1, 'pkt': 1}]
ok(api({'type': 'sync', 'code': 'ABC234', 'items': items})['saved'] == 6, 'zapis paczki zdarzeń (błędny identyfikator zadania pominięty)')
ok(api({'type': 'sync', 'code': 'ABC234', 'items': items})['saved'] == 0, 'ponowne wysłanie tej samej paczki ignorowane')
api({'type': 'sync', 'code': 'ABC234', 'items': [{'k': 'feel', 'uid': 'f2', 'id': 'PP-2026-05-4', 'f': 'doubt', 'r': [], 'p': 0, 'pkt': 1}]})
ok(len(sheet('Zgłoszenia')) == 2 and sheet('Zgłoszenia')[1][3] == 'Mam wątpliwość', 'nowsza samoocena zastępuje poprzednią dla tego zadania')
st = api({'type': 'login', 'code': 'ABC234'})['state']
ok(len(st['attempts']) == 2 and st['attempts']['PP-2026-05-1'][0]['h'] == 1, 'stan ucznia: próby z podpowiedziami')
ok(st['pool']['ids'] == ['PP-2026-05-1', 'PP-2026-05-2'] and st['skips'][0]['typ'] == 'otwarte' and st['early'] == 1, 'stan ucznia: pula, pominięcia, przerwane sesje')
ok(api({'type': 'sync', 'code': 'XYZ789', 'items': items}).get('relogin') == 1, 'zablokowany uczeń nie zapisuje')
ok(api({'type': 'sync', 'code': 'ABC234', 'items': [{'k': 'attempt', 'uid': 'b1', 'id': 'PP-2026-05-12.1-B', 'p': 2, 'pkt': 2}]})['saved'] == 1, 'próba zadania bliźniaczego zapisana')

ok(api({'type': 'admin', 'pin': '0000', 'op': 'load'})['error'] == 'pin', 'zły PIN prowadzącego')
A = api({'type': 'admin', 'pin': '1213', 'op': 'load'})
ola = [s for s in A['students'] if s['code'] == 'ABC-234'][0]
ok(ola['attempts'] == 3 and ola['open'] == 1, 'lista uczniów: liczba prób i otwartych zgłoszeń')
n = api({'type': 'admin', 'pin': '1213', 'op': 'add', 'name': 'Nowy Uczeń', 'level': 'PR', 'mode': 'konsultacje'})
ok(n['ok'] and len(n['code']) == 7 and n['code'][3] == '-', 'nowy uczeń dostaje kod XXX-XXX')
ok(api({'type': 'login', 'code': n['code']})['state']['mode'] == 'konsultacje', 'nowy uczeń loguje się od razu, tryb konsultacji')
api({'type': 'admin', 'pin': '1213', 'op': 'set', 'code': 'ABC-234', 'lesson': '2026-12-17', 'pool': ['PP-2026-05-10']})
st = api({'type': 'login', 'code': 'ABC234'})['state']
ok(st['lesson'] == '2026-12-17' and st['pool']['ids'] == ['PP-2026-05-10'], 'prowadzący ustawia datę lekcji i pulę ucznia')
ok(api({'type': 'admin', 'pin': '1213', 'op': 'discussed', 'code': 'ABC-234', 'ids': ['PP-2026-05-4']})['marked'] == 1, 'zgłoszenie oznaczone jako omówione')
ok(api({'type': 'admin', 'pin': '1213', 'op': 'student', 'code': 'ABC-234'})['state']['feel']['PP-2026-05-4']['done'] is True, 'raport widzi omówione zgłoszenie')

if not MARKED:
    print('pominięto test interfejsu (brak MARKED)'); sys.exit(0)

# --- interfejs ucznia ---
urllib.request.urlopen(BASE + '/__reset').read()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 420, 'height': 900})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    def route(rt):
        u = rt.request.url
        if 'marked' in u: return rt.fulfill(path=MARKED, content_type='text/javascript')
        if KATEX and 'katex' in u:
            f = os.path.join(KATEX, u.split('/dist/')[1].split('?')[0])
            return rt.fulfill(path=f) if os.path.exists(f) else rt.abort()
        rt.abort()
    pg.route('https://cdn.jsdelivr.net/**', route)
    pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    pg.goto(BASE + '/matura/?k=ABC234'); pg.wait_for_selector('#code')
    ok(pg.input_value('#code') == 'ABC234', 'link z kodem wypełnia pole')
    pg.click('#go'); pg.wait_for_selector('[data-q="1"]')
    ok('Ola Testowa' in pg.inner_text('main'), 'uczeń zalogowany, ekran startowy')
    pg.wait_for_timeout(1600)
    ok(len(re.findall(r'PP-20\d\d-\d\d-', sheet('Uczniowie')[1][9])) == 6, 'pula tygodnia wylosowana i zapisana na serwerze (6 zadań)')
    pg.click('[data-q="1"]'); pg.wait_for_selector('#tc')
    t = pg.evaluate('SES.list[0]')
    if pg.locator('#hb').count(): pg.click('#hb')
    if t['typ'] == 'wybor': pg.click('button.o[data-k="%s"]' % t['poprawna'])
    elif t['typ'] == 'pf':
        for j, ch in enumerate(t['poprawna']): pg.locator('.pf .b').nth(j).locator('button', has_text=ch).click()
        pg.click('.chk')
    else:
        for j, l in enumerate(t['luki']): pg.locator('.luka input').nth(j).fill(l['odpowiedz'])
        pg.click('.chk')
    pg.click('[data-f="talk"]'); pg.click('[data-r="szczegol"]'); pg.fill('#note', 'skąd ten krok')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_zadanie.png'), full_page=True)
    pg.click('#nx'); pg.wait_for_timeout(1800)
    P = sheet('Próby'); F = sheet('Zgłoszenia')
    ok(len(P) == 2 and P[1][1] == t['id'] and P[1][4] == t['pkt'] and P[1][7] in (0, 1), 'próba zapisana z czasem i podpowiedziami')
    ok(len(F) == 2 and F[1][3] == 'Chcę omówić' and F[1][5] == 'skąd ten krok', 'zgłoszenie do omówienia zapisane z notatką')
    # brak zasięgu: zdarzenia czekają w kolejce i dochodzą po powrocie połączenia
    pg.route('**/exec', lambda rt: rt.abort() if rt.request.method == 'POST' else rt.continue_())
    pg.click('#one'); pg.wait_for_selector('#tc'); pg.click('#skip'); pg.wait_for_timeout(1500)
    ok(pg.evaluate("JSON.parse(localStorage.getItem('qm_q_ABC234')).length") >= 1, 'bez połączenia zdarzenie czeka w kolejce')
    pg.unroute('**/exec'); pg.evaluate('flush()'); pg.wait_for_timeout(800)
    ok(any(r[1] == 'pominięcie' for r in sheet('Zdarzenia')[1:]), 'po powrocie połączenia kolejka wysłana')
    pg.goto(BASE + '/matura/'); pg.wait_for_selector('[data-q="1"]')
    ok('Ola Testowa' in pg.inner_text('main'), 'kod zapamiętany na urządzeniu')
    # --- panel prowadzącego ---
    pg.goto(BASE + '/matura/#admin'); pg.wait_for_selector('#pin'); pg.fill('#pin', '1213'); pg.click('#go')
    pg.wait_for_selector('[data-c="ABC-234"]'); pg.click('[data-c="ABC-234"]'); pg.wait_for_selector('#disc')
    txt = pg.inner_text('main')
    ok('Agenda' in txt and 'skąd ten krok' in txt, 'raport przed spotkaniem pokazuje zgłoszenie ucznia')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_raport.png'), full_page=True)
    pg.click('#disc'); pg.wait_for_timeout(500)
    ok(sheet('Zgłoszenia')[1][9] == 'TAK', 'prowadzący oznacza zgłoszenia jako omówione')
    ok(not errs, 'brak błędów JavaScript: %s' % errs)
    b.close()
print('Q Matura: wszystkie testy zaliczone')
