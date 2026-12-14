"""Build 297 ghost killer for finite weight-12 leaves (k, E), k >= 12.
The leaves that refuse to die carry shadows of the relaxed anchors (2^n with base-3 digit sum 12 using 2s, e.g. n = 24).
A shadow agrees with the leaf's forced 3-adic clock n3 (n = n3 mod 2*3^k) only up to some 3^b0, and lens primes whose 2-clock
has 3-part <= b0 cannot tell them apart. Prime G = 282429005041 has 3-clock 72 (divides 144) and 2-clock 35303625630 =
2 * 3^12 * 33215. On the leaf, 2^n mod G is confined to 33215 values (n fixed mod 2*3^12, the cofactor 33215 left free).
Procedure per n-class: base survivors at L=48 (9 primes, 2^6), every lift to 144 (v in {0,1,2}^r) checked exactly against the
extras [37, 19] + 2^6 target (the same test lift_alive does) AND against G.
usage: python3 -I gk297.py 'JSON [[k, [E...]], ...]' TAG
"""
import sys, os, time, json, itertools
import numpy as np
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, class_list, crt_target, base_survivors, fiber_alive
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
LEAVES = [(k, tuple(E)) for k, E in json.loads(sys.argv[1])]; TAG = sys.argv[2]
POOL = harvest(5 * 10 ** 6)
Lb, Lx, W = 48, 144, 12
P = sorted(l for l, (o2, o3) in POOL.items() if Lb % o3 == 0 and vp(o2, 3) <= 12)
e = MEngine(P, 6, Lb, POOL); ex = [37, 19]
G = 282429005041; OG = 35303625630; assert OG == 2 * 3 ** 12 * 33215
assert pow(3, 72, G) == 1 and all(pow(3, 72 // q, G) != 1 for q in (2, 3))
assert pow(2, OG, G) == 1 and all(pow(2, OG // q, G) != 1 for q in (2, 3, 5, 7, 13, 73))  # 33215 = 5*7*13*73
gen = pow(2, 2 * 3 ** 12, G)
out = []; rows = []; t0 = time.time()
def log(s): print(s, flush=True); out.append(s)
log(f'base L=48 primes {P}, J=6; lift to 144 with extras {ex}; ghost killer G={G} (ord_3 72, ord_2 2*3^12*33215)')
def allowed_set(n3, par):
    n0 = n3 % (2 * 3 ** 12)
    assert n0 % 2 == par
    b = pow(2, n0, G); s = set(); x = b
    for _ in range(33215): s.add(x); x = x * gen % G
    return s
for k, E in LEAVES:
    assert k >= 12
    K = 1 + sum(3 ** x for x in E); r = W - 1 - len(E)
    allp, k1p, k2p = fiber_alive(e, ex, 6, Lx, K, k, 1)
    nb = nl = ng = 0; det = []
    for cls in class_list(K, k, 1, allp, POOL):
        t1, m1 = crt_target(k1p, e.J, cls, K, 1, POOL); t2, m2 = crt_target(k2p, 0, cls, K, 1, POOL)
        surv, over = base_survivors(e, t1, t2, r, 300000); assert not over
        if not surv: continue
        tx, Mx = crt_target(ex, 6, cls, K, 1, POOL)
        A = None
        for u in surv:
            nb += 1
            for v in itertools.product(range(3), repeat=r):
                ex_ = [ui + 48 * vi for ui, vi in zip(u, v)]
                if sum(pow(3, x, Mx) for x in ex_) % Mx != tx: continue
                nl += 1
                if A is None: A = allowed_set(cls[1], cls[0] % 2)
                T = (sum(pow(3, x, G) for x in ex_) + K) % G
                ok = T in A
                if ok: ng += 1
                det.append(dict(cls=cls[0], lift=ex_, G_alive=ok))
    rows.append(dict(k=k, E=list(E), base_survivors=nb, lifted=nl, alive_after_G=ng, detail=det[:50]))
    log(f'level {k} {list(E)} free {r}: base survivors {nb}, lifts passing 144-lens {nl}, alive after G {ng}  {"DEAD" if ng == 0 else "ALIVE"}  [{time.time()-t0:.0f}s]')
    json.dump(rows, open(os.path.join(RAW, f'gk297_{TAG}.json'), 'w'), indent=1)
    open(os.path.join(RAW, f'gk297_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
