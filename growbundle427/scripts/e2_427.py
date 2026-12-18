#!/usr/bin/env python3
"""e2_427.py -- E2: fit Lambda(eps) for growing bundles j = eps*k against sqrt(288) = 16.971 and 16.757.
Data: raw/E1_grow.jsonl (alpha = 90760 and its lifts, k = 3..13) -- ONE alpha family, so these are not worst cases.
Model (per grouping): log(norm) = a + b k + c j, norm = CS / sqrt(2)^(k-1) (flat <=> sqrt(288)); then along j = eps k
    Lambda(eps) = sqrt(288) * exp(b + c eps),  per trit = (Lambda/32)^(1/6).
Also: path-wise Lambda from first and last points of each path (no model), and the proved floor along the same path:
    top floor lambda(j, j)/(6 2^j) with lambda ratio 0.5105 per bundled trit (E1)  ->  floor base sqrt(288) * (0.5105/2)^eps.
usage: e2_427.py OUT"""
import sys, json, math, numpy as np
sys.dont_write_bytecode = True
S288 = math.sqrt(288); L339 = 16.757
rows = [json.loads(l) for l in open('/mnt/project-files/growbundle427/raw/E1_grow.jsonl')]
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
def pt(L): return (L / 32) ** (1 / 6)
w(f'== data: {len(rows)} records, k = {min(r["k"] for r in rows)}..{max(r["k"] for r in rows)}, alpha = 90760 family')
fits = {}
for kind in ('low', 'top'):
    X, Y = [], []
    for r in rows:
        if r['k'] < 6: continue
        for key, v in r['rows'].items():
            if key.startswith(kind) and int(key[3:]) >= 1: X.append([1, r['k'], int(key[3:])]); Y.append(math.log(v['norm']))
    X = np.array(X, float); Y = np.array(Y); coef, *_ = np.linalg.lstsq(X, Y, rcond=None); res = Y - X @ coef
    a, b, c = coef; fits[kind] = (a, b, c)
    w(f'-- {kind}: log norm = {a:.4f} + {b:.5f} k + {c:.4f} j   ({len(Y)} points, k >= 6, rms residual {math.sqrt((res**2).mean()):.4f})')
    w(f'   per bundled trit: x{math.exp(c):.4f};  per k at fixed j: x{math.exp(b):.4f} (fixed-j base {S288 * math.exp(b):.3f}; the proved fixed-j base is sqrt(288), so b < 0 is a finite-k drift)')
    for eps in (0.25, 1 / 3, 0.5):
        L = S288 * math.exp(b + c * eps); Lf = S288 * math.exp(c * eps)
        w(f'   eps = {eps:.3f}: Lambda = {L:.3f} (per trit {pt(L):.6f});  with the drift b set to 0: {Lf:.3f} (per trit {pt(Lf):.6f});  vs sqrt(288) {S288:.3f} / 16.757')
w()
w('== path-wise Lambda (no model): 12 * (CS(k2, j(k2)) / CS(k1, j(k1)))^(1/(k2-k1)), first to last k on the path')
paths = {'k//4': lambda k: k // 4, 'k//3': lambda k: k // 3, '(k-1)//2': lambda k: (k - 1) // 2}
for kind in ('low', 'top'):
    for name, f in paths.items():
        pts = [(r['k'], r['rows'].get(f'{kind}{f(r["k"])}')) for r in rows]
        pts = [(k, v['CS']) for k, v in pts if v and f(k) >= 1]
        if len(pts) < 2: continue
        (k1, c1), (k2, c2) = pts[0], pts[-1]
        L = 12 * (c2 / c1) ** (1 / (k2 - k1))
        w(f'   {kind} j = {name:9s}: k = {k1}..{k2}: Lambda = {L:.3f} (per trit {pt(L):.6f})   {"BELOW" if L < L339 else "above"} 16.757, {"BELOW" if L < S288 else "above"} sqrt(288)')
w()
w('== the proved floor along growing paths (top grouping, E1 + 406): FL / sqrt(2)^(k-1) >= lambda(j, j) / (6 2^j), lambda ratio -> 0.5105')
for eps in (0.25, 1 / 3, 0.5):
    Lfl = S288 * (0.5105 / 2) ** eps
    w(f'   eps = {eps:.3f}: floor base {Lfl:.3f} (per trit {pt(Lfl):.6f}) -- the floor no longer forbids going under sqrt(288) once j grows')
o.close()
# --- true worst cases (406's full unit sweeps, k <= 7, from groupgram406/build406.md E2 table; normalized CS/sqrt(2)^(k-1))
W406 = {('low', 1): {3: .1547, 4: .1616, 5: .1674, 6: .1699, 7: .1713}, ('low', 2): {3: .1384, 4: .1269, 5: .1117, 6: .1135, 7: .1136},
        ('low', 3): {4: .0982, 5: .0923, 6: .0880, 7: .0804}, ('top', 1): {3: .1670, 4: .1764, 5: .1694, 6: .1725, 7: .1681},
        ('top', 2): {3: .1384, 4: .1373, 5: .1198, 6: .1258, 7: .1165}, ('top', 3): {4: .0982, 5: .1005, 6: .0898, 7: .0822}}
o = open(sys.argv[1], 'a')
w('')
w('== the same paths on 406\'s TRUE worst cases (full unit sweeps, k <= 7; short paths, read as a sanity check only)')
for kind in ('low', 'top'):
    for name, f in paths.items():
        pts = [(k, W406.get((kind, f(k)), {}).get(k)) for k in range(3, 8)]
        pts = [(k, v) for k, v in pts if v and f(k) >= 1]
        if len(pts) < 2: continue
        (k1, c1), (k2, c2) = pts[0], pts[-1]; L = S288 * (c2 / c1) ** (1 / (k2 - k1))
        ours = [r['rows'].get(f'{kind}{f(r["k"])}') for r in rows if r['k'] in (k1, k2)]
        La = S288 * (ours[1]['norm'] / ours[0]['norm']) ** (1 / (k2 - k1)) if all(ours) else float('nan')
        w(f'   {kind} j = {name:9s}: k = {k1}..{k2}: worst-case Lambda = {L:.3f}; alpha-90760 Lambda on the same span = {La:.3f}')
o.close()
