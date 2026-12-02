#!/usr/bin/env python3
"""Jednorazowe: dzieli stary content.json (wszystkie zadania w jednym pliku) na pliki arkuszy data/arkusze/<ID>.json.
Podpowiedzi z dawnej mapy „hints” (numer zadania → podpowiedzi, tylko PP maj 2026) trafiają do pól „hint” zadań."""
import json, os
DATA = os.path.join(os.path.dirname(__file__), '..', 'data')
p = os.path.join(DATA, 'content.json'); core = json.load(open(p, encoding='utf-8'))
if 'tasks' not in core: raise SystemExit('content.json jest już podzielony')
tasks, hints = core.pop('tasks'), core.pop('hints', {}) or {}
for t in tasks:
    if not t.get('hint') and t['id'].startswith('PP-2026-05') and not t.get('blizniak_od') and hints.get(t['nr']): t['hint'] = hints[t['nr']]
os.makedirs(os.path.join(DATA, 'arkusze'), exist_ok=True)
for i, a in enumerate(core.get('arkusze', [])):
    ts = [t for t in tasks if t['arkusz'] == a['id']]
    doc = {'arkusz': dict(a, kolejnosc=i + 1), 'tasks': ts}
    json.dump(doc, open(os.path.join(DATA, 'arkusze', a['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(a['id'], len(ts))
left = [t['id'] for t in tasks if t['arkusz'] not in {a['id'] for a in core.get('arkusze', [])}]
if left: raise SystemExit('zadania bez arkusza: ' + ', '.join(left))
json.dump(core, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
