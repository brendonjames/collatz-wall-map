"""Build 311 E2.2: shallow subtrees of #406 weight 14 with the base-48 fiber + coset lenses A (d | 144) and B (d | 432).
Leaf (k, E): exponents <= k are exactly E; r = 13 - |E| free exponents > k; level k pins n mod 2*3^k.
Same pipeline as the tail (w14tail311.py), but with the leaf's own n-classes: n known mod 2^A * 3^k, coset M = gcd(2^A 3^k, ord_G(2)).
Dead leaf -> certificate row; alive leaf below KMAX -> refine (k,E) -> (k+1,E), (k+1,E+[k+1]).  Time budget per run.
usage: python3 -I w14tree311.py 'JSON [[k,[E...]],...]' TAG KMAX BUDGET_S"""
import sys, os, time, json, itertools
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
import w14tail311 as W
from mitm285 import base_survivors, class_list
LEAVES = [(k, tuple(E)) for k, E in json.loads(sys.argv[1])]; TAG = sys.argv[2]; KMAX = int(sys.argv[3]); BUD = float(sys.argv[4])
WT = 14
T = W.Tail(WT, 1, log=lambda *a: None)
out = []; cert = []; opn = []; t0 = time.time()
def log(s): print(s, flush=True); out.append(s)
def save():
    json.dump(dict(W=WT, lens=dict(base=T.P, J=6, ex=T.ex, GA=T.GA, GB=T.GB), cert=cert, open=opn), open(os.path.join(W.RAW, f'E2_tree_{TAG}.json'), 'w'), indent=1)
    open(os.path.join(W.RAW, f'E2_tree_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
def try_leaf(k, E):
    K = 1 + sum(3 ** x for x in E); r = WT - 1 - len(E)
    if r == 0:
        return not (K & (K - 1) == 0), dict(direct=True)
    e = T.e; allp = T.P + T.ex
    k1p = [l for l in e.primes if e.M1 % l == 0]; k2p = [l for l in e.primes if e.M2 % l == 0]
    nb = nA = nalive = 0; kills = {}; fates = {}
    for cls in class_list(K, k, 1, allp, T.POOL):
        t2_, n3, A2 = cls
        assert A2 == T.A2
        t1 = W.crt(k1p, e.J, cls, K, 1, T.POOL); t2 = W.crt(k2p, 0, cls, K, 1, T.POOL)
        surv, over = base_survivors(e, t1, t2, r, 300000)
        if over: return False, dict(overflow=True)
        if not surv: continue
        m3 = 3 ** k; n0 = (t2_ + 2 ** A2 * ((n3 % m3 - t2_) * pow(2 ** A2, -1, m3) % m3)) % (2 ** A2 * m3)
        Mn = 2 ** A2 * m3
        tA = [(G, pow(pow(2, n0, G), -1, G), o2 // gcd(Mn, o2)) for G, o2 in T.GA]
        tB = [(G, pow(pow(2, n0, G), -1, G), o2 // gcd(Mn, o2)) for G, o2 in T.GB]
        tx = W.crt(T.ex, 0, cls, K, 1, T.POOL)
        for u in surv:
            nb += 1
            lifts = W.lift_solutions(u, 48, 144, tx, 37 * 19)
            stage = 'lift144' if not lifts else 'cosetA'
            for xs in lifts:
                if not W.alive(K, xs, tA, kills): continue
                nA += 1; stage = 'lift432'
                if any(W.alive(K, [x + 144 * v for x, v in zip(xs, vv)], tB, kills) for vv in itertools.product(range(3), repeat=len(xs))):
                    stage = None; break
            fates[str(stage)] = fates.get(str(stage), 0) + 1
            if stage is None: nalive += 1
    return nalive == 0, dict(base=nb, passA=nA, alive=nalive, fates=fates, kills={str(g): c for g, c in kills.items()})
def solve(k, E, depth):
    r = WT - 1 - len(E)
    if r < 0: return True
    if time.time() - t0 > BUD:
        opn.append([k, list(E)]); log(f'{"  "*depth}OPEN (budget) level {k} {list(E)}'); save(); return False
    tl = time.time(); dead, st = try_leaf(k, E)
    if dead:
        cert.append(dict(k=k, E=list(E), stats=st)); log(f'{"  "*depth}DEAD  level {k} {list(E)} free {r}: {st}  [{time.time()-tl:.0f}s, total {time.time()-t0:.0f}s]'); save(); return True
    if k >= KMAX:
        opn.append([k, list(E)]); log(f'{"  "*depth}OPEN  level {k} {list(E)} free {r}: {st}'); save(); return False
    log(f'{"  "*depth}refine level {k} {list(E)} {st}  [{time.time()-tl:.0f}s]')
    a = solve(k + 1, E, depth + 1)
    b = solve(k + 1, E + (k + 1,), depth + 1) if len(E) < WT - 1 else True
    return a and b
ok = True
for k, E in LEAVES: ok &= solve(k, E, 0)
log(f'{TAG}: {"ALL DEAD" if ok else "OPEN " + str(opn)}; certs {len(cert)}; {time.time()-t0:.0f}s'); save()
