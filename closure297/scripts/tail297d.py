"""Build 297 E2-tail stage 2 (ghost killer). The single survivor of the 144-clock lens is the shifted n = 18 anchor
2^18 = 1 + 3^3 + 2*3^4 + 3^5 + 2*3^6 + 2*3^7 + 3^9 + 3^10 + 3^11. It needs n = 18 mod (3-part of every lens 2-clock),
which the lens allows because all its 2-clocks carry at most 3^2 (and 18 = 0 mod 9). Prime 6481 has 3-clock 24 (divides 48,
so it reads the base residues exactly) and 2-clock 810 = 2*3^4*5: the tail forces n = 0 mod 81, so 2^n mod 6481 can only be
one of the 10 values 2^(81 i) (i mod 10). Each base survivor fixes T = K + sum 3^(u_i) mod 6481; if T is not among those values
(restricted to the survivor's parity class) the survivor dies. Valid for every j = rho mod 144 with j >= 6.
usage: python3 -I tail297d.py 'JSON residues mod 144' TAG
"""
import sys, os, time, json
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, class_list, crt_target, base_survivors, fiber_alive, lift_alive
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
RES = json.loads(sys.argv[1]); TAG = sys.argv[2]
POOL = harvest(5 * 10 ** 6)
Lb, W = 48, 12
P = sorted(l for l, (o2, o3) in POOL.items() if Lb % o3 == 0 and vp(o2, 3) <= 12)
e = MEngine(P, 6, Lb, POOL); ex = [37, 19]
G = 6481; assert pow(3, 24, G) == 1 and all(pow(3, 24 // q, G) != 1 for q in (2, 3))
o2G = 810; assert pow(2, 810, G) == 1 and all(pow(2, 810 // q, G) != 1 for q in (2, 3, 5))
out = []; rows = []; t0 = time.time()
def log(s): print(s, flush=True); out.append(s)
log(f'base lens L=48 primes {P}, J=6; ghost-killer prime {G}: ord_3 = 24, ord_2 = 810 = 2*3^4*5')
for rho in RES:
    for j in (144 + rho, 288 + rho):
        K = 1 + 3 ** j
        allp, k1p, k2p = fiber_alive(e, ex, 6, 144, K, j, 1)
        nsurv = 0; nkill = 0; det = []
        for cls in class_list(K, j, 1, allp, POOL):
            t1, m1 = crt_target(k1p, e.J, cls, K, 1, POOL); t2, m2 = crt_target(k2p, 0, cls, K, 1, POOL)
            surv, over = base_survivors(e, t1, t2, W - 2, 300000); assert not over
            par = cls[0] % 2
            allowed = {pow(2, n, G) for n in range(0, o2G, 81) if n % 2 == par}
            for u in surv:
                nsurv += 1
                T = (K + sum(pow(3, x, G) for x in u)) % G
                ok = T in allowed
                if not ok: nkill += 1
                det.append(dict(cls=cls[0], u=list(u), T=T, allowed=sorted(allowed), alive=ok))
        rows.append(dict(res=rho, j=j, base_survivors=nsurv, killed_by_6481=nkill, detail=det))
        log(f'res {rho:3d} (j={j}): base survivors {nsurv}, killed by 6481: {nkill}  {"DEAD" if nkill == nsurv else "ALIVE"}  [{time.time()-t0:.0f}s]')
        json.dump(rows, open(os.path.join(RAW, f'tail297d_{TAG}.json'), 'w'), indent=1)
        open(os.path.join(RAW, f'tail297d_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
log(f'{TAG}: done'); open(os.path.join(RAW, f'tail297d_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
