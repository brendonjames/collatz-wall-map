"""Build 400 E2: the carry tax of the pinned cylinders.
tau_m(omega) = min { S2(y0) : y0 >= 1 in C_m(omega) }.  C_m(omega) is one class r mod q^m with r in [0, q^m) and r >= 3 (B32) / r odd (B5),
and y0 = r + q^m t adds bits only above bit log2(q^m) - 1 (q a power of 2), so tau_m(omega) = S2(r) exactly (PROVED).
For every depth m = 1..M and all 2^m branches: min, mean and the arg-min words; tau_m* = min over branches.
Also the ghost branches (L^m -> -5, l^m -> -9) and the drift of the minimiser."""
import os, sys, time, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))   # edited 2026-12-23 (Build 635): own folder, was the fixed shop path
sys.path.insert(0, HERE)
from lib400 import SYS, S2
RAW = os.path.join(os.path.dirname(HERE), 'raw')
ARGS = [a for a in sys.argv[1:] if a != '--write-log']   # edited 2026-12-23 (Build 635)
MMAX = int(ARGS[0]) if ARGS else 22
out = []; say = lambda s: (out.append(s), print(s, flush=True))
res = {}
for name in ('B32', 'B5'):
    p, q, T = SYS[name]; t0 = time.time()
    level = [(0, 0)]; rows = []
    for d in range(MMAX):
        Q = q ** d; P = p ** d; nxt = []
        for r, y in level:
            for j in range(q):
                t = T(y + P * j)
                if t is not None: nxt.append((r + Q * j, t))
        level = nxt; m = d + 1
        ws = [S2(r) for r, _ in level]; mn = min(ws); arg = [r for (r, _), w in zip(level, ws) if w == mn]
        hist = {}
        for w in ws: hist[w] = hist.get(w, 0) + 1
        gh = (-5) % q ** m if name == 'B32' else None
        rows.append(dict(m=m, tau_star=mn, n_min=len(arg), mean=sum(ws) / len(ws), max=max(ws), bits=m * (q.bit_length() - 1),
                         argmin=[int(a) for a in sorted(arg)[:4]], ghost5=(S2(gh) if gh is not None else None), hist_low={k: hist[k] for k in sorted(hist)[:4]}))
        say(f'{name} m = {m:2d}: tau_m* = {mn:2d} ({len(arg)} branches), mean S2 = {sum(ws)/len(ws):.3f} of {m*(q.bit_length()-1)} bits, '
            f'max {max(ws)}; argmin r = {sorted(arg)[:2]}' + (f'; ghost -5 branch S2 = {S2(gh)} (3m-1 = {3*m-1})' if gh is not None else '') + f'  [{time.time()-t0:.0f}s]')
    res[name] = rows
if '--write-log' in sys.argv:   # edited 2026-12-23 (Build 635): a plain run no longer rewrites the archived results
    json.dump(res, open(f'{RAW}/E2_tax.json', 'w'))
    open(f'{RAW}/E2_tax.txt', 'w').write('\n'.join(out) + '\n')
