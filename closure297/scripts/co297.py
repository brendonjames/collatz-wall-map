"""Build 297 E3: co-weight s = 5, 6.  2^(n+1) + 1 + 2 * sum_{i<=s} 3^(z_i) = 3^D  (2^n in C_3 with exactly s zero trits).
Build 290's fibered sieve (coweight290.CoFiber, unchanged) at base Lb = 144, plus a two-stage lift that returns the
actual lifted exponent tuples: stage 1 to Lx1 = 11664 (f = 81), stage 2 to Lx2 = 34992 (f = 3) or 104976 (f = 9),
so the depth-8 lens 52489 (ord_3 = 2187) and depth-10 lens 472393 can be applied without a 243^4 blow-up.
Every relaxation only enlarges the candidate set (exponents mod L, repeats allowed, top-trit condition dropped).
usage: python3 -I co297.py s k"""
import sys, os, time, math, itertools, json
import numpy as np
sys.path.insert(0, '/mnt/project-files/dualsqueeze290/scripts'); sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from coweight290 import harvest, pick_primes, CoFiber, small_check, vp
from mitm285 import mult_order
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
s, k = int(sys.argv[1]), int(sys.argv[2])
OUT = []
def P(*a):
    x = ' '.join(str(y) for y in a); print(x, flush=True); OUT.append(x)
pool = harvest(3_000_000)
for l in (52489, 39367, 472393, 17497, 139969, 1062883 * 0 + 1594323 * 0 + 52489):
    pool[l] = (mult_order(2, l), mult_order(3, l))

def extras_for(Lx, Lprev, k, cap_bits=60):
    ex = sorted((l for l, (o2, o3) in pool.items() if Lx % o3 == 0 and Lprev % o3 and vp(o2, 3) <= k and vp(o2, 2) <= 7),
                key=lambda l: (-vp(pool[l][0], 3), l))
    res, M = [], 1
    for l in ex:
        if (M * l).bit_length() <= cap_bits: res.append(l); M *= l
    return res, M

def tau(primes, E, cls):
    t2, n3 = cls; KE = 1 + 2 * sum(3 ** z for z in E); r_, m = 0, 1
    for l in primes:
        o2 = pool[l][0]; a, b = vp(o2, 2), vp(o2, 3)
        nn = next(x for x in range(o2) if x % (2 ** a) == t2 % (2 ** a) and x % (3 ** b) == n3 % (3 ** b))
        tl = (-(2 * pow(2, nn, l) + KE)) % l
        r_ = r_ + m * ((tl - r_) * pow(m, -1, l) % l); m *= l
    return r_ % m, m

def lift_solutions(exps, Lprev, Lnew, primes, E, cls, cap=5000):
    """exps: list of (kind, residue mod Lprev). Return all lifted tuples (residues mod Lnew) hitting tau mod prod(primes)."""
    if not primes: return [tuple(e for _, e in exps)]
    t, M = tau(primes, E, cls); f = Lnew // Lprev
    def opts(kind, e):
        v = np.array([pow(3, e + Lprev * j, M) for j in range(f)], dtype=np.int64)
        return (-v) % M if kind == 'D' else (2 * v) % M
    half = len(exps) // 2
    def comb(items):
        acc = np.zeros(1, dtype=np.int64)
        for kind, e in items: acc = ((acc[:, None] + opts(kind, e)[None, :]) % M).ravel()
        return acc
    A1 = comb(exps[:half]); o = np.argsort(A1, kind='stable'); A1s = A1[o]
    A2 = comb(exps[half:])
    q = (t - A2) % M
    lo = np.searchsorted(A1s, q, 'left'); hi = np.searchsorted(A1s, q, 'right')
    out = []
    n1 = len(exps[:half]); n2 = len(exps) - n1
    for i2 in np.nonzero(hi > lo)[0]:
        for p in range(int(lo[i2]), int(hi[i2])):
            i1 = int(o[p]); d1 = []; x = i1
            for _ in range(n1): d1.append(x % f); x //= f
            d1 = d1[::-1]
            d2 = []; x = int(i2)
            for _ in range(n2): d2.append(x % f); x //= f
            d2 = d2[::-1]
            js = d1 + d2
            out.append(tuple(e + Lprev * j for (_, e), j in zip(exps, js)))
            if len(out) > cap: return out
    return out

t0 = time.time()
Lb, J = 144, 6
base, _ = pick_primes(Lb, k, pool, 60, J)
Lx1 = 11664; ex1, M1 = extras_for(Lx1, Lb, k)
stages2 = []
for Lx2 in (34992, 104976, 314928):
    if Lx2 > Lx1:
        ex2, M2 = extras_for(Lx2, Lx1, k)
        if ex2: stages2.append((Lx2, ex2))
eng = CoFiber(Lb, J, base, Lx1, ex1, pool)
P(f'co-weight s = {s}, level k = {k}: base Lb = {Lb}, J = {J}, primes {base} ({eng.Mb.bit_length()} bits); classes/pattern {2 ** (eng.A - 1)}')
P(f'  stage-1 lift Lx = {Lx1} (f = 81), lens {ex1} ({M1.bit_length()} bits)')
for Lx2, ex2 in stages2: P(f'  stage-2 lift Lx = {Lx2}, lens {ex2}')
stats = dict(patterns=0, base=0, lift1=0, lift2=0); alive = []
for j in range(0, s + 1):
    for E in itertools.combinations(range(1, k + 1), j):
        r = s - j; stats['patterns'] += 1; E = set(E)
        for cls in eng.classes(E, k):
            surv, over = eng.base_survivors(E, r, cls)
            if over: alive.append((sorted(E), cls, 'overflow')); continue
            stats['base'] += len(surv)
            for D, zs in surv:
                exps = [('D', D)] + [('z', z) for z in zs]
                L1 = lift_solutions(exps, Lb, Lx1, ex1, E, cls)
                stats['lift1'] += len(L1)
                cur = [(Lx1, x) for x in L1]
                for Lx2, ex2 in stages2:
                    nxt = []
                    for Lprev, x in cur:
                        kinds = [kd for kd, _ in exps]
                        nxt += [(Lx2, y) for y in lift_solutions(list(zip(kinds, x)), Lprev, Lx2, ex2, E, cls)]
                    cur = nxt
                    if not cur: break
                stats['lift2'] += len(cur)
                if cur: alive.append((sorted(E), cls, D, zs, cur[:3]))
    if time.time() - t0 > 3000: P('  TIME CAP'); break
small = small_check(s, math.ceil(k * math.log2(3)) + 2)
P(f'  patterns {stats["patterns"]}, base survivors {stats["base"]}, after stage 1 {stats["lift1"]}, after all stages {stats["lift2"]}; '
  f'small solutions (D <= k+1, direct): n = {small}; {time.time() - t0:.0f}s')
for a in alive[:15]: P('    ALIVE', a)
P(f'  VERDICT s = {s}: ' + ('CLOSED (no pattern survives; small cases only n = ' + str(small) + ')' if not alive else f'{len(alive)} survivors'))
open(os.path.join(RAW, f'E3_coweight_s{s}_k{k}.txt'), 'w').write('\n'.join(OUT) + '\n')
