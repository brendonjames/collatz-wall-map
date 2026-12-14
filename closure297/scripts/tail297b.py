"""Build 297 E2-tail stage 2: residues j mod 144 that survive the 48->144 lens are split mod 1296 and hit with
k-independent lenses whose clocks divide 1296: (54->162), (36->324), (108->324).
usage: python3 -I tail297b.py 'JSON residues mod 144' TAG [period_check]
"""
import sys, os, time, json, math
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, fiber_run, mult_order
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
RES = json.loads(sys.argv[1]); TAG = sys.argv[2]; PCHK = len(sys.argv) > 3
POOL = harvest(5 * 10 ** 6)
for l in (39367, 52489, 17497, 139969, 487, 472393, 629857):
    POOL.setdefault(l, (mult_order(2, l), mult_order(3, l)))
W, BCAP = 12, 12
lenses = {}
def lens(Lb, Lx):
    if (Lb, Lx) in lenses: return lenses[(Lb, Lx)]
    P = sorted(l for l, (o2, o3) in POOL.items() if Lb % o3 == 0 and vp(o2, 3) <= BCAP)
    Jb = 2 + vp(Lb, 2)
    while True:
        try: e = MEngine(P, Jb, Lb, POOL); break
        except ValueError: P = P[:-1]
    ex, M = [], 1
    for l in sorted((l for l, (o2, o3) in POOL.items() if Lx % o3 == 0 and Lb % o3 != 0 and vp(o2, 3) <= BCAP), reverse=True):
        if (M * l).bit_length() <= 61 - Jb: ex.append(l); M *= l
    b = max(vp(POOL[l][0], 3) for l in P + ex)
    lenses[(Lb, Lx)] = (e, P, Jb, ex, b); return lenses[(Lb, Lx)]
PLANS = [(54, 162), (36, 324), (108, 324)]
out = []; rows = []; t0 = time.time()
def log(s): print(s, flush=True); out.append(s)
def save():
    json.dump(dict(rows=rows), open(os.path.join(RAW, f'tail297b_{TAG}.json'), 'w'), indent=1)
    open(os.path.join(RAW, f'tail297b_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
for rho in RES:
    for t in range(9):
        r2 = rho + 144 * t; j = 1296 + r2; K = 1 + 3 ** j; done = False
        for Lb, Lx in PLANS:
            e, P, Jb, ex, b = lens(Lb, Lx)
            assert j > b + 2 and 1296 % Lx == 0
            n, st = fiber_run(e, ex, Jb, Lx, K, j, W - 2, cap=300000)
            if n is None: log(f'  {r2} overflow {Lb}->{Lx} {st}'); continue
            if PCHK:
                n2, st2 = fiber_run(e, ex, Jb, Lx, 1 + 3 ** (j + 1296), j + 1296, W - 2, cap=300000)
                assert (n2, st2) == (n, st), (n, st, n2, st2)
            if n == 0:
                rows.append(dict(res1296=r2, j=j, L=Lb, Lx=Lx, primes=P, J=Jb, extras=ex, stats=st))
                log(f'res1296 {r2:4d}: DEAD via {Lb}->{Lx} primes {P} extras {ex} {st}  [{time.time()-t0:.0f}s]'); done = True; break
            log(f'   res1296 {r2:4d} {Lb}->{Lx}: {st}')
        if not done:
            rows.append(dict(res1296=r2, j=j, alive=True)); log(f'res1296 {r2:4d}: ALIVE  [{time.time()-t0:.0f}s]')
        save()
log(f'{TAG}: done {time.time()-t0:.0f}s'); save()
