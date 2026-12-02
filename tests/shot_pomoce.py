"""Zrzuty ekranu narzędzi z matura/pomoce.html (podgląd wizualny). Użycie: python3 tests/shot_pomoce.py PORT nazwa..."""
import sys
from playwright.sync_api import sync_playwright

port = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1000, 'height': 900})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    for t in sys.argv[2:]:
        pg.goto(f"http://localhost:{port}/matura/pomoce.html#{t.split('+')[0]}")
        for c in t.split("+")[1:]: pg.click(c)
        t = t.split("+")[0]
        pg.wait_for_timeout(400)
        pg.screenshot(path=f'/tmp/pom_{t}.png', full_page=True)
    print('błędy JS:', errs)
    b.close()
