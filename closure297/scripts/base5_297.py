"""Build 297 E2c: base-5 {0,1} weight 8, Build 287's last two leaves (1,) and (1, 3) at level 10.
2^n = 1 + 5^1 (+ 5^3) + (free powers of 5 above 5^k).  5-adic lens ladder: primes l with ord_l(2) = 2^a 5^b.
Fibered engine: base MITM (Build 285's MEngine arrays, base 5) + lift e -> e + Lb v against lens primes (ord_l(5) | Lx).
usage: python3 -I base5_297.py"""
import sys, os, time, math, json, itertools
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
import numpy as np
from mitm285 import MEngine, harvest, vp, mult_order, base_survivors, lift_alive
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def isprime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def order_smooth(g, l, primes_of_lm1):
    o = l - 1
    for q in primes_of_lm1:
        while o % q == 0 and pow(g, o // q, l) == 1: o //= q
    return o
def factor(n):
    f = []; q = 2
    while q * q <= n:
        if n % q == 0:
            f.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: f.append(n)
    return f

def dlog2_5adic(target, R):
    """n mod 4*5^(R-1) with 2^n = target mod 5^R (2 is a primitive root mod 5^R)."""
    n = next(x for x in range(4) if pow(2, x, 5) == target % 5); mod = 4
    for j in range(2, R + 1):
        for d in range(5):
            c = n + d * mod
            if pow(2, c, 5 ** j) == target % 5 ** j: n = c; break
        else: raise AssertionError
        mod *= 5
    return n

def lens_ladder(maxv=10 ** 12):
    out = {}
    for a in range(1, 41):
        for b in range(1, 18):
            l = 2 ** a * 5 ** b + 1
            if l > maxv: break
            if isprime(l):
                o2 = order_smooth(2, l, (2, 5)); o5 = order_smooth(5, l, (2, 5)); out[l] = (o2, o5)
    # also l = 2^a 5^b m + 1 with small m whose ord_2 is still 2^a' 5^b'
    for m in (3, 7, 9, 11, 13):
        for a in range(1, 30):
            for b in range(1, 14):
                l = 2 ** a * 5 ** b * m + 1
                if l > maxv: break
                if isprime(l):
                    fs = factor(l - 1)
                    o2 = order_smooth(2, l, fs)
                    x = o2
                    while x % 2 == 0: x //= 2
                    while x % 5 == 0: x //= 5
                    if x == 1: out[l] = (o2, order_smooth(5, l, fs))
    return out

class Leaf:
    def __init__(self, E, k, W=8, c=1):
        self.E = tuple(E); self.k = k; self.r = W - 1 - len(E); self.K = 1 + sum(5 ** e for e in E); self.c = c
        self.n5 = dlog2_5adic(self.K * pow(c, -1, 5 ** (k + 1)) % 5 ** (k + 1), k + 1)       # n mod 4*5^k

def residue(l, o2, t2, n5, K, k, c=1):
    a, b = vp(o2, 2), vp(o2, 5)
    assert o2 == 2 ** a * 5 ** b and b <= k
    if t2 % 4 != n5 % 4 and a >= 2: return None
    # n = t2 mod 2^a, n = n5 mod 5^b   (n5 also fixes n mod 4)
    mod = 2 ** a * 5 ** b
    nn = next(x for x in range(t2 % 2 ** a, mod, 2 ** a) if x % 5 ** b == n5 % 5 ** b)
    return (c * pow(2, nn, l) - K) % l

def crt(pairs):
    r_, m = 0, 1
    for (t, q) in pairs:
        r_ = r_ + m * ((t - r_) * pow(m, -1, q) % q); m *= q
    return r_ % m, m

def run_leaf(leaf, Lb, Lx, base_primes, extras, J, pool):
    eng = MEngine(base_primes, J, Lb, pool, base=5)
    k1p = [l for l in eng.primes if eng.M1 % l == 0]; k2p = [l for l in eng.primes if eng.M2 % l == 0]
    A2 = max([vp(pool[l][0], 2) for l in base_primes + extras] + [2])
    nsurv = nlift = ncls = 0
    for t2 in range(2 ** A2):
        if t2 % 4 != leaf.n5 % 4: continue
        ncls += 1
        p1 = [(residue(l, pool[l][0], t2, leaf.n5, leaf.K, leaf.k, leaf.c), l) for l in k1p]
        if J: p1.append(((-leaf.K) % 2 ** J, 2 ** J))
        p2 = [(residue(l, pool[l][0], t2, leaf.n5, leaf.K, leaf.k, leaf.c), l) for l in k2p]
        t1, m1 = crt(p1); t2_, m2 = crt(p2); assert m1 == eng.M1 and m2 == eng.M2
        surv, over = base_survivors(eng, t1, t2_, leaf.r, 200000)
        if over: return None, dict(overflow=True)
        nsurv += len(surv)
        if not surv: continue
        tx, Mx = crt([(residue(l, pool[l][0], t2, leaf.n5, leaf.K, leaf.k, leaf.c), l) for l in extras])
        for u in surv:
            if not extras or lift_alive(u, Lb, Lx, tx, Mx, 5): nlift += 1
    return nlift, dict(classes=ncls, survivors=nsurv, lifted=nlift, bits=eng.bits())

if __name__ == '__main__':
    t0 = time.time()
    pool = harvest(4 * 10 ** 6, base=5)
    lad = lens_ladder()
    P(f'=== P0.3 the 5-adic lens ladder: primes l <= 10^12 with ord_l(2) = 2^a 5^b (forms 2^a 5^b m + 1, m in 1,3,7,9,11,13) ===')
    for l in sorted(lad, key=lambda l: (vp(lad[l][0], 5), lad[l][1])):
        o2, o5 = lad[l]
        if o5 <= 10 ** 6: P(f'  l = {l:>14d}: ord_l(2) = {o2} (5-depth {vp(o2, 5)}, 2-part 2^{vp(o2, 2)}), ord_l(5) = {o5}')
    for l, v in lad.items(): pool.setdefault(l, v)
    P(f'  harvested {len(lad)} lens primes; pool now {len(pool)} primes')
    rows = []; open_ = []
    def plans(k, r):
        out = []
        for Lb in (25, 50, 100, 125, 200, 250, 500):
            h = (r + 1) // 2
            if math.comb(Lb + h - 1, h) > 4 * 10 ** 7: continue
            J = 2 + vp(Lb, 2) if vp(Lb, 2) >= 1 else 0
            bp = sorted(l for l, (o2, o5) in pool.items() if Lb % o5 == 0 and vp(o2, 5) <= k and vp(o2, 2) <= 12)
            while True:
                try: MEngine(bp, J, Lb, pool, base=5); break
                except ValueError: bp = bp[:-1]
            for Lx in (Lb * 5, Lb * 25, Lb * 125, 15625, 31250, 62500, 5000, 10000, 40000):
                if Lx % Lb or Lx == Lb: continue
                f = Lx // Lb
                if f ** ((r + 1) // 2) > 5 * 10 ** 7: continue
                ex = sorted((l for l, (o2, o5) in pool.items() if Lx % o5 == 0 and Lb % o5 and vp(o2, 5) <= k and vp(o2, 2) <= 12), key=lambda l: -vp(pool[l][0], 5))
                exs, M = [], 1
                for l in ex:
                    if (M * l).bit_length() <= 61: exs.append(l); M *= l
                if exs: out.append((Lb, Lx, bp, exs, J))
        return out
    def solve(E, k, depth=0):
        leaf = Leaf(E, k); r = leaf.r
        if r < 0: return True
        for Lb, Lx, bp, ex, J in plans(k, r):
            n, st = run_leaf(leaf, Lb, Lx, bp, ex, J, pool)
            if n == 0:
                rows.append(dict(k=k, E=list(E), Lb=Lb, Lx=Lx, primes=bp, extras=ex, J=J, stats=st))
                P(f'  {"  " * depth}DEAD level {k} {list(E)} free {r}: base L={Lb} ({len(bp)} primes, 2^{st["bits"]}) + lens {ex} (Lx={Lx}); survivors {st["survivors"]}, lifted 0  [{time.time() - t0:.0f}s]')
                return True
            P(f'  {"  " * depth}  try level {k} {list(E)} L={Lb}->{Lx} lens {ex[:4]}: {st}')
            if time.time() - t0 > 2400: break
        if k >= 16 or time.time() - t0 > 2400:
            open_.append((k, list(E))); P(f'  {"  " * depth}OPEN level {k} {list(E)} free {r}'); return False
        P(f'  {"  " * depth}refine level {k} {list(E)} free {r}')
        a = solve(E, k + 1, depth + 1)
        b = solve(E + (k + 1,), k + 1, depth + 1) if len(E) < 7 else True
        return a and b
    P('=== E2c base-5 weight 8: the two open leaves of Build 287 ===')
    ok = solve((1,), 10) & solve((1, 3), 10)
    P(f'  result: {"BOTH LEAVES DEAD" if ok else "OPEN " + str(open_)}; rows {len(rows)}; {time.time() - t0:.0f}s')
    P('=== controls ===')
    import random
    rng = random.Random(297); tested = 0; survived = 0
    for row in rows:
        for _ in range(6):
            free = sorted(rng.sample(range(row['k'] + 1, row['k'] + 40), 7 - len(row['E'])))
            X = 1 + sum(5 ** e for e in row['E']) + sum(5 ** e for e in free)
            n = vp(X, 2); c = X >> n
            if n < row['J']: continue
            leaf = Leaf(tuple(row['E']), row['k'], c=c)
            m, st = run_leaf(leaf, row['Lb'], row['Lx'], row['primes'], row['extras'], row['J'], pool)
            tested += 1; survived += (m or 0) > 0
    P(f'  planted c*2^n = 1 + 5^E + (free powers): {tested} runs on the killing rows, {survived} survive (must be all)')
    MEngine._cache.clear(); rr = 0
    for row in rows:
        m, st = run_leaf(Leaf(tuple(row['E']), row['k']), row['Lb'], row['Lx'], row['primes'], row['extras'], row['J'], pool)
        rr += (m == 0)
    P(f'  cold-cache re-run of every row: {rr} of {len(rows)} still 0 lifted')
    C5 = [n for n in range(5001) if set(np.base_repr(1 << n, 5)) <= {'0', '1'}]
    P(f'  brute force n <= 5000: 2^n with base-5 digits in {{0,1}}: n = {C5}')
    json.dump(dict(rows=rows, open=open_), open(os.path.join(RAW, 'E2c_base5_w8.json'), 'w'), indent=1)
    open(os.path.join(RAW, 'E2c_base5_w8.txt'), 'w').write('\n'.join(OUT) + '\n')
