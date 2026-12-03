#!/usr/bin/env python3
"""Szacunek łatwości zadań bez współczynnika CKE (podręcznik, rozdz. 5.2a).

Model na skali logitowej, dopasowany do zadań z łatwością ze sprawozdań CKE (indeks bazy w content.json):
    logit(π) = β0 + β_poziom + β_typ + β_pkt·(pkt − 1) + średnia efektów działów + średnia efektów wymagań
Efekty działów i wymagań szczegółowych są ściągane do zera karą grzbietową (ridge): wymaganie bez danych
nie zmienia szacunku, a wymaganie z kilkoma zadaniami CKE przesuwa go w stronę ich łatwości („podobieństwo”).
Jakość sprawdzana walidacją krzyżową leave-one-out (średni błąd bezwzględny w punktach procentowych)
w porównaniu z naiwnym szacunkiem (średnia łatwość na danym poziomie).

Wynik: pole latwosc_est (dwa miejsca po przecinku) w zadaniach arkuszy bez latwosc_cke; bliźniaki pomijane,
bo dziedziczą łatwość oryginału. Aplikacja używa szacunku w modelu Rascha z mniejszą wagą (0,5) i nigdy nie
pokazuje go uczniowi jako odsetka maturzystów.

Użycie: python3 matura/narzedzia/latwosc.py [--raport]   (potem buduj.py)
"""
import glob, json, os, sys
import numpy as np

DATA = os.path.join(os.path.dirname(__file__), '..', 'data')
LAM_D, LAM_R = 1.0, 1.0          # kary grzbietowe: działy, wymagania (dobrane walidacją LOO)
CLIP = (.03, .97)


def dz(c):  # dział wymagania: 'V.4' → 'V', 'SP-IX.2' → 'SP', 'XIII.R4' → 'XIII'
    return 'SP' if c.startswith('SP-') else c.split('.')[0]


def features(rows, K):
    ip, it, ipk, iw = K.index('poziom'), K.index('typ'), K.index('pkt'), K.index('wym')
    cols = ['b0', 'PR', 'otw', 'pkt']; D, R = sorted({dz(c) for r in rows for c in r[iw]}), sorted({c for r in rows for c in r[iw]})
    cols += ['d:' + d for d in D] + ['r:' + c for c in R]; ix = {c: i for i, c in enumerate(cols)}
    X = np.zeros((len(rows), len(cols)))
    for j, r in enumerate(rows):
        X[j, 0] = 1; X[j, 1] = r[ip] == 'PR'; X[j, 2] = r[it] == 'o'; X[j, 3] = min(r[ipk], 6) - 1
        ds = {dz(c) for c in r[iw]} or {'?'}
        for d in ds:
            if 'd:' + d in ix: X[j, ix['d:' + d]] += 1 / len(ds)
        for c in r[iw]: X[j, ix['r:' + c]] += 1 / len(r[iw])
    pen = np.array([0, 0, 0, 0] + [LAM_D] * len(D) + [LAM_R] * len(R))
    return X, pen, cols


def fit(X, y, pen):
    return np.linalg.solve(X.T @ X + np.diag(pen), X.T @ y)


def logit(p): p = np.clip(p, *CLIP); return np.log(p / (1 - p))
def sig(z): return 1 / (1 + np.exp(-z))


def main():
    core = json.load(open(os.path.join(DATA, 'content.json'), encoding='utf-8'))
    K, W = core['indeks']['kol'], core['indeks']['wiersze']
    il, ip = K.index('latwosc'), K.index('poziom')
    rows = [w for w in W if not w[0].endswith('-B')]
    # zadania z aplikacji spoza indeksu (np. arkusze formuły 2015): wiersz w formacie indeksu z ich własnych pól
    have = {w[0] for w in rows}
    for fp in sorted(glob.glob(os.path.join(DATA, 'arkusze', '*.json'))):
        for t in json.load(open(fp, encoding='utf-8'))['tasks']:
            if t['id'] in have or t.get('blizniak_od'): continue
            r = [None] * len(K); r[K.index('id')] = t['id']; r[K.index('poziom')] = t['poziom']; r[K.index('pkt')] = t['pkt']
            r[K.index('typ')] = 'o' if t['typ'] == 'otwarte' else 'z'; r[K.index('wym')] = t['wym_szczegolowe']; r[il] = t.get('latwosc_cke')
            rows.append(r)
    X, pen, cols = features(rows, K)
    lab = np.array([w[il] is not None for w in rows]); y = np.array([logit(w[il]) if w[il] is not None else 0 for w in rows])
    Xl, yl = X[lab], y[lab]; pl = np.array([w[il] for w in rows if w[il] is not None]); lv = [w[ip] for w in rows if w[il] is not None]
    # walidacja leave-one-out
    err, err0 = [], []
    for i in range(len(yl)):
        m = np.ones(len(yl), bool); m[i] = False
        b = fit(Xl[m], yl[m], pen); err.append(abs(sig(Xl[i] @ b) - pl[i]))
        err0.append(abs(np.mean([p for p, l, k in zip(pl, lv, m) if k and l == lv[i]]) - pl[i]))
    beta = fit(Xl, yl, pen); est = sig(X @ beta)
    print(f'Zadania z łatwością CKE: {lab.sum()} · LOO: model {np.mean(err) * 100:.1f} pp, średnia poziomu {np.mean(err0) * 100:.1f} pp')
    if '--raport' in sys.argv:
        for c, v in sorted(zip(cols, beta), key=lambda x: -abs(x[1]))[:15]: print(f'  {c:12s} {v:+.2f}')
    by = {w[0]: round(float(e), 2) for w, e in zip(rows, est)}
    n = 0
    for fp in sorted(glob.glob(os.path.join(DATA, 'arkusze', '*.json'))):
        doc = json.load(open(fp, encoding='utf-8')); ch = False
        for t in doc['tasks']:
            new = None if t.get('latwosc_cke') is not None or t.get('blizniak_od') else by.get(t['id'])
            if t.get('latwosc_est') != new:
                if new is None: t.pop('latwosc_est', None)
                else: t['latwosc_est'] = new
                ch = True
            n += new is not None
        if ch: json.dump(doc, open(fp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    core['latwosc_model'] = {'n': int(lab.sum()), 'loo_pp': round(float(np.mean(err)) * 100, 1), 'naiwny_pp': round(float(np.mean(err0)) * 100, 1)}
    json.dump(core, open(os.path.join(DATA, 'content.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(f'Szacunek zapisany w {n} zadaniach.')


if __name__ == '__main__':
    main()
