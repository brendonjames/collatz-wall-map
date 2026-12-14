"""Build 297 E2-tail: fold the infinite empty-leaf tail of #406 weight 12 onto a clock of 144.
Any solution whose smallest positive exponent is j lives in leaf (j, [j]): K = 1 + 3^j, 10 free exponents > j.
For j >= 14 the lens (base L=48, 9 primes, 2^6; extras 37, 19; Lx = 144) sees j only through 3^j mod l (ord_3(l) | 144),
3^j mod 2^6 (period 16 | 144) and the n-class, which is n = 0 mod 3^b for every lens prime once j > b (b <= 13).
So the certificate for (j,[j]) depends only on j mod 144. We run one representative per residue, plus a period check.
usage: python3 -I tail297.py RES_LO RES_HI TAG
"""
import sys, os, time, json
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
from mitm285 import MEngine, harvest, vp, fiber_run, mult_order
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
lo, hi, TAG = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
POOL = harvest(5 * 10 ** 6)
for l in (39367, 52489, 17497, 139969, 487, 472393, 629857):
    POOL.setdefault(l, (mult_order(2, l), mult_order(3, l)))
Lb, Lx, W = 48, 144, 12
P = sorted(l for l, (o2, o3) in POOL.items() if Lb % o3 == 0 and vp(o2, 3) <= 12)
assert max(vp(POOL[l][0], 3) for l in P) <= 13
Jb = 2 + vp(Lb, 2)
while True:
    try: e = MEngine(P, Jb, Lb, POOL); break
    except ValueError: P = P[:-1]
ex, M = [], 1
for l in sorted((l for l, (o2, o3) in POOL.items() if Lx % o3 == 0 and Lb % o3 != 0 and vp(o2, 3) <= 12), reverse=True):
    if (M * l).bit_length() <= 61 - Jb: ex.append(l); M *= l
bmax = max(vp(POOL[l][0], 3) for l in P + ex)
out = []; rows = []; t0 = time.time()
def log(s): print(s, flush=True); out.append(s)
log(f'lens: base L={Lb} primes {P} (2^{e.bits()}), J={Jb}, extras {ex}, Lx={Lx}; max 3-part of ord_2 over lens = 3^{bmax}')
def run(j):
    K = 1 + 3 ** j
    n, st = fiber_run(e, ex, Jb, Lx, K, j, W - 2, cap=300000)
    return n, st
for rho in range(lo, hi):
    j = 144 + rho          # representative >= 144 > 21
    n, st = run(j)
    rows.append(dict(res=rho, j=j, alive=n, stats=st))
    log(f'res {rho:3d} (j={j}): {"DEAD" if n == 0 else "ALIVE"} {st}  [{time.time()-t0:.0f}s]')
    json.dump(dict(lens=dict(L=Lb, primes=P, J=Jb, extras=ex, Lx=Lx), rows=rows), open(os.path.join(RAW, f'tail297_{TAG}.json'), 'w'), indent=1)
    open(os.path.join(RAW, f'tail297_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
