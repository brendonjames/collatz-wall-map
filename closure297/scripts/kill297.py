"""Build 297 'subgroup lens': finish #406 weight-12 leaves that carry anchor shadows.
Base: L=48 meet-in-the-middle (9 primes, 2^6) -> every lift to 144 enumerated exactly (v in {0,1,2}^r) -> each lift tested at
  (a) extras 37, 19 and 2^6 (the 144-lens target, same as before), and
  (b) every prime factor G of 3^144 - 1 not already in the lens, by a coset test that needs NO smoothness of ord_G(2):
      on the leaf, n is known mod 2^A2 * 3^k (n-class), so 2^n lies in the coset 2^n0 * <2^M>, M = gcd(2^A2*3^k, ord_G(2)).
      (Z/G)^* is cyclic, so T lies in that coset iff (T * 2^-n0)^(ord_G(2)/M) = 1 (mod G).
A leaf dies when no lift survives (a) and (b). Otherwise it is refined: (k,E) -> (k+1,E), (k+1,E+[k+1]).
usage: python3 -I kill297.py 'JSON [[k,[E...]],...]' TAG KMAX
"""
import sys, os, time, json, itertools
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, class_list, crt_target, base_survivors, fiber_alive, mult_order
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
C = 1   # planted controls set C != 1: c*2^n = K + sum
TAG = 'import'
POOL = harvest(5 * 10 ** 6)
Lb, Lx, W = 48, 144, 12
P = sorted(l for l, (o2, o3) in POOL.items() if Lb % o3 == 0 and vp(o2, 3) <= 12)
e = MEngine(P, 6, Lb, POOL); ex = [37, 19]
GS = [41, 757, 6481, 530713, 1418632417, 282429005041, 56227703611393]
ORD = {}
for G in GS:
    assert (3 ** 144 - 1) % G == 0
    o3 = mult_order(3, G); assert 144 % o3 == 0
    ORD[G] = mult_order(2, G)
out = []; cert = []; opn = []; t0 = time.time()
def log(s): print(s, flush=True); out.append(s)
def save():
    json.dump(dict(lens=dict(L=Lb, primes=P, J=6, extras=ex, Lx=Lx, coset_primes=GS, ord2={str(g): ORD[g] for g in GS}), cert=cert, open=opn),
              open(os.path.join(RAW, f'kill297_{TAG}.json'), 'w'), indent=1)
    open(os.path.join(RAW, f'kill297_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
if __name__ == '__main__':
    LEAVES = [(k, tuple(E)) for k, E in json.loads(sys.argv[1])]; TAG = sys.argv[2]; KMAX = int(sys.argv[3])
    log(f'base L=48 {P}; lift 144 extras {ex}; coset primes {GS} with ord_2 {[ORD[g] for g in GS]}')
def try_leaf(k, E):
    K = 1 + sum(3 ** x for x in E); r = W - 1 - len(E)
    if r == 0:
        return not (K % C == 0 and (K // C) & (K // C - 1) == 0), dict(direct=True)
    allp, k1p, k2p = fiber_alive(e, ex, 6, Lx, K, k, C)
    nb = nl = ng = 0; kills = {}
    for cls in class_list(K, k, C, allp, POOL):
        t2_, n3, A2 = cls
        t1, m1 = crt_target(k1p, e.J, cls, K, C, POOL); t2, m2 = crt_target(k2p, 0, cls, K, C, POOL)
        surv, over = base_survivors(e, t1, t2, r, 300000)
        if over: return False, dict(overflow=True)
        if not surv: continue
        tx, Mx = crt_target(ex, 6, cls, K, C, POOL)
        Mn = 2 ** A2 * 3 ** k                     # n known mod Mn
        # n0: n = t2 mod 2^A2, n = n3 mod 2*3^k
        q3 = 2 * 3 ** k; n0 = None
        # CRT of (t2 mod 2^A2) and (n3 mod 2*3^k) (parities agree by construction)
        m3 = 3 ** k; a3 = n3 % m3
        n0 = (t2_ + 2 ** A2 * ((a3 - t2_) * pow(2 ** A2, -1, m3) % m3)) % (2 ** A2 * m3)
        tests = []
        for G in GS:
            M = gcd(2 ** A2 * m3, ORD[G]); h = ORD[G] // M
            tests.append((G, pow(pow(2, n0, G) * C % G, -1, G), h))
        for u in surv:
            nb += 1
            for v in itertools.product(range(3), repeat=r):
                xs = [ui + 48 * vi for ui, vi in zip(u, v)]
                if sum(pow(3, x, Mx) for x in xs) % Mx != tx: continue
                nl += 1; alive = True
                for G, inv, h in tests:
                    T = (K + sum(pow(3, x, G) for x in xs)) % G
                    if pow(T * inv % G, h, G) != 1:
                        kills[G] = kills.get(G, 0) + 1; alive = False; break
                if alive: ng += 1
    return ng == 0, dict(base_survivors=nb, lifts=nl, alive=ng, killed_by=kills)
def solve(k, E, depth):
    r = W - 1 - len(E)
    if r < 0: return True
    dead, st = try_leaf(k, E)
    if dead:
        cert.append(dict(k=k, E=list(E), stats=st)); log(f'{"  "*depth}DEAD  level {k} {list(E)} free {r}: {st}  [{time.time()-t0:.0f}s]'); save(); return True
    if k >= KMAX:
        opn.append([k, list(E)]); log(f'{"  "*depth}OPEN  level {k} {list(E)} free {r}: {st}'); save(); return False
    log(f'{"  "*depth}refine level {k} {list(E)} {st}')
    a = solve(k + 1, E, depth + 1)
    b = solve(k + 1, E + (k + 1,), depth + 1) if len(E) < W - 1 else True
    return a and b
if __name__ == '__main__':
    ok = True
    for k, E in LEAVES: ok &= solve(k, E, 0)
    log(f'{TAG}: {"ALL DEAD" if ok else "OPEN " + str(opn)}; certs {len(cert)}; {time.time()-t0:.0f}s'); save()
