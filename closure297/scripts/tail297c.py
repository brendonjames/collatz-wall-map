"""Build 297 E2-tail stage 2. The one ghost that survives the 144-clock lens is the shifted n = 18 anchor:
2^18 = 1 + 3^3 + 2*3^4 + 3^5 + 2*3^6 + 2*3^7 + 3^9 + 3^10 + 3^11 (exponent multiset {3,4,4,5,6,6,7,7,9,10,11}, n = 18 mod 128).
It needs n = 18 mod ord_l(2) at every lens prime, while the tail forces n = 0 mod 3^(j-1). Primes whose 2-clock carries 3^4
(163: ord_2 = 162; 3889: ord_2 = 648) see that clash. Their 3-clocks (162, 81) divide 1296, so each surviving residue mod 144
is split into its 9 residues mod 1296 and re-run with extras [37, 19, 163, 3889], Lx = 1296.
usage: python3 -I tail297c.py 'JSON residues mod 144' TAG
"""
import sys, os, time, json
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, fiber_run
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
RES = json.loads(sys.argv[1]); TAG = sys.argv[2]
POOL = harvest(5 * 10 ** 6)
Lb, Lx, W = 48, 1296, 12
P = sorted(l for l, (o2, o3) in POOL.items() if Lb % o3 == 0 and vp(o2, 3) <= 12)
Jb = 6; e = MEngine(P, Jb, Lb, POOL)
ex = [37, 19, 163, 3889]
b = max(vp(POOL[l][0], 3) for l in P + ex)
out = []; rows = []; t0 = time.time()
def log(s): print(s, flush=True); out.append(s)
log(f'lens: base L={Lb} primes {P} J={Jb}; extras {ex} (ord_2 {[POOL[l][0] for l in ex]}, ord_3 {[POOL[l][1] for l in ex]}); Lx={Lx}; max 3-part of ord_2 = 3^{b}')
for rho in RES:
    for t in range(9):
        r2 = rho + 144 * t
        for jj in (1296 + r2, 2592 + r2):      # representative + one-period check
            n, st = fiber_run(e, ex, Jb, Lx, 1 + 3 ** jj, jj, W - 2, cap=300000)
            rows.append(dict(res144=rho, res1296=r2, j=jj, alive=n, stats=st))
            log(f'res1296 {r2:4d} (j={jj}): {"DEAD" if n == 0 else "ALIVE"} {st}  [{time.time()-t0:.0f}s]')
        json.dump(dict(lens=dict(L=Lb, primes=P, J=Jb, extras=ex, Lx=Lx), rows=rows), open(os.path.join(RAW, f'tail297c_{TAG}.json'), 'w'), indent=1)
        open(os.path.join(RAW, f'tail297c_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
log(f'{TAG}: done {time.time()-t0:.0f}s')
open(os.path.join(RAW, f'tail297c_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
