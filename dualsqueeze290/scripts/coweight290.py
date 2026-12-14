"""Build 290 E3: the co-weight sieve.  2^n in C_3 with exactly s zero trits (all other trits 1), D = number of trits:
      2^(n+1) + 1 + 2 * sum_{i<=s} 3^(z_i) = 3^D,      1 <= z_1 < ... < z_s < D.
Level k: E = the zeros <= k (fixed), r = s - |E| zeros > k (free), D > k (free).  The trits 0..k are then fixed,
which pins n mod 2*3^k (2 is a primitive root mod 3^(k+1)).  For each class of n mod 2^A and each prime l with
ord_l(2) = 2^a 3^b (b <= k, a <= A), ord_l(3) | L, the free part
      F = 2*(3^x1 + ... + 3^xr) - 3^D   must equal   tau = -(2^(n+1) + 1 + 2*sum_E 3^z)   (mod l),
and mod 2^J (n + 1 >= J, 2^(J-2) | L) tau = -(1 + 2 sum_E 3^z).  Exponents only matter mod L, every residue lifts to
an integer > k, and repeats are allowed (multiset relaxation), so 'no tau in the sumset' kills the pattern.
usage: python3 -I coweight290.py s k L J [Nharvest]"""
import sys, os, math, time, itertools, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import harvest, mult_order, vp, dlog2_3adic

def pick_primes(L, k, pool, cap_bits=60, J=0):
    cand = sorted([l for l, (o2, o3) in pool.items() if L % o3 == 0 and vp(o2, 3) <= k], reverse=True)
    M = 2 ** J; out = []
    # prefer primes with large l per unit of ord_2 2-part (fewer classes): greedy by size
    for l in cand:
        if (M * l).bit_length() <= cap_bits: out.append(l); M *= l
    return sorted(out), M

def msums(vals, h, M):
    """all h-fold multiset sums of vals (np.int64 array) mod M"""
    if h == 0: return np.zeros(1, dtype=np.int64)
    L = len(vals); out = []
    def rec(start, depth, acc):
        if depth == h:
            out.append(acc); return
        for i in range(start, L):
            rec(i, depth + 1, (acc + vals[i]) % M) if False else None
    # iterative suffix construction (like Build 285's engine)
    prev = [vals[i:i + 1].copy() for i in range(L)]           # S_1 starting at index i (block i)
    prev = [np.array([vals[i]], dtype=np.int64) for i in range(L)]
    for d in range(2, h + 1):
        # block i of S_d = vals[i] + (S_{d-1} blocks j >= i)
        suf = [None] * (L + 1); suf[L] = np.zeros(0, dtype=np.int64)
        for j in range(L - 1, -1, -1): suf[j] = np.concatenate([prev[j], suf[j + 1]])
        prev = [(suf[i] + vals[i]) % M for i in range(L)]
    return np.concatenate(prev)

class CoEngine:
    def __init__(self, L, J, primes, pool):
        self.L, self.J, self.primes, self.pool = L, J, primes, pool
        self.M = 2 ** J
        for l in primes: self.M *= l
        assert self.M < 2 ** 61
        self.p3 = np.array([pow(3, e, self.M) for e in range(L)], dtype=np.int64)
        self.A = max([vp(pool[l][0], 2) for l in primes] + [1])
        self.cache = {}
    def sets(self, r):
        if r in self.cache: return self.cache[r]
        M = self.M; h = (r + 1) // 2; g = r - h
        Sh = msums(self.p3, h, M) if h else np.zeros(1, dtype=np.int64)
        left = ((2 * Sh)[:, None] - self.p3[None, :]) % M        # 2*S_h - 3^D
        left = np.unique(left.ravel())
        right = (2 * msums(self.p3, g, M)) % M if g else np.zeros(1, dtype=np.int64)
        self.cache[r] = (left, right)
        return left, right
    def targets(self, E, k):
        R = k + 1; m3 = 3 ** R
        T = sum(3 ** j for j in range(R) if j not in E) % m3
        n3 = dlog2_3adic(T, R)                         # n mod 2*3^k
        KE = 1 + 2 * sum(3 ** z for z in E)
        out = []
        for t2 in range(2 ** self.A):
            if t2 % 2 != n3 % 2: continue
            r_, m = 0, 1
            for l in self.primes:
                o2 = self.pool[l][0]; a, b = vp(o2, 2), vp(o2, 3)
                nn = next(x for x in range(o2) if x % (2 ** a) == t2 % (2 ** a) and x % (3 ** b) == n3 % (3 ** b))
                tl = (-(2 * pow(2, nn, l) + KE)) % l
                r_ = r_ + m * ((tl - r_) * pow(m, -1, l) % l); m *= l
            q = 2 ** self.J; tq = (-KE) % q
            r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
            out.append(r_ % m)
        return out, n3
    def alive(self, E, r, k):
        left, right = self.sets(r)
        ts, n3 = self.targets(E, k)
        hits = 0
        for t in ts:
            q = (t - right) % self.M
            i = np.searchsorted(left, q); i[i >= len(left)] = 0
            if (left[i] == q).any(): hits += 1
        return hits, len(ts)

def small_check(s, nmax):
    """all n <= nmax with 2^n in C3 and exactly s zero trits (direct)."""
    sols = []
    for n in range(nmax + 1):
        x = 1 << n; tr = []
        while x: tr.append(x % 3); x //= 3
        if 2 in tr: continue
        if tr.count(0) == s: sols.append(n)
    return sols

def run(s, k, L, J, Nh=3_000_000, log=print):
    t0 = time.time()
    pool = harvest(Nh)
    primes, M = pick_primes(L, k, pool, 60, J)
    eng = CoEngine(L, J, primes, pool)
    log(f'co-weight s = {s}, level k = {k}, L = {L}, J = {J}: {len(primes)} primes {primes}, modulus {eng.M.bit_length()} bits, n-classes 2^{eng.A - 1}')
    assert J <= 2 + vp(L, 2) and (J <= 2 or L % 2 ** (J - 2) == 0)
    assert J <= math.floor(k * math.log2(3)) + 1, 'need n + 1 >= J from D > k'
    alive = []; npat = 0
    for j in range(0, s + 1):
        for E in itertools.combinations(range(1, k + 1), j):
            r = s - j; npat += 1
            h, nc = eng.alive(set(E), r, k)
            if h: alive.append((E, r, h, nc))
    small = small_check(s, math.ceil(k * math.log2(3)) + 2)
    log(f'  patterns {npat}, alive {len(alive)}; small solutions with D <= k+1 (direct): n = {small}; {time.time()-t0:.0f}s')
    for a in alive[:12]: log(f'    alive: E = {a[0]}, free zeros {a[1]}, classes hit {a[2]}/{a[3]}')
    return alive, small, dict(primes=primes, M_bits=eng.M.bit_length(), L=L, J=J, k=k)

if __name__ == '__main__':
    s, k, L, J = map(int, sys.argv[1:5])
    run(s, k, L, J)

# ======================================================================================= fibered version
def msums_idx(L, h):
    """all h-multisets of range(L) as an (N, h) int array (lexicographic, i1 <= ... <= ih)."""
    if h == 0: return np.zeros((1, 0), dtype=np.int64)
    combos = np.array(list(itertools.combinations_with_replacement(range(L), h)), dtype=np.int64)
    return combos

class CoFiber:
    """base stage: every (D, z-multiset) mod Lb hitting tau mod Mb; lift stage: e -> e + Lb v (0 <= v < f) vs extra primes."""
    def __init__(self, Lb, J, base_primes, Lx, extra_primes, pool):
        self.Lb, self.J, self.bp, self.Lx, self.xp, self.pool = Lb, J, base_primes, Lx, extra_primes, pool
        assert Lx % Lb == 0
        for l in base_primes: assert Lb % pool[l][1] == 0
        for l in extra_primes: assert Lx % pool[l][1] == 0
        self.Mb = 2 ** J
        for l in base_primes: self.Mb *= l
        self.Mx = 1
        for l in extra_primes: self.Mx *= l
        assert self.Mb < 2 ** 61 and self.Mx < 2 ** 61
        self.A = max([vp(pool[l][0], 2) for l in base_primes + extra_primes] + [1])
        self.p3 = np.array([pow(3, e, self.Mb) for e in range(Lb)], dtype=np.int64)
        self.cache = {}
    def tau(self, primes, J, E, cls):
        t2, n3 = cls
        KE = 1 + 2 * sum(3 ** z for z in E)
        r_, m = 0, 1
        for l in primes:
            o2 = self.pool[l][0]; a, b = vp(o2, 2), vp(o2, 3)
            nn = next(x for x in range(o2) if x % (2 ** a) == t2 % (2 ** a) and x % (3 ** b) == n3 % (3 ** b))
            tl = (-(2 * pow(2, nn, l) + KE)) % l
            r_ = r_ + m * ((tl - r_) * pow(m, -1, l) % l); m *= l
        if J:
            q = 2 ** J; tq = (-KE) % q
            r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
        return r_ % m
    def classes(self, E, k):
        R = k + 1; T = sum(3 ** j for j in range(R) if j not in E) % 3 ** R
        n3 = dlog2_3adic(T, R)
        for l in self.bp + self.xp: assert vp(self.pool[l][0], 3) <= k
        return [(t2, n3) for t2 in range(2 ** self.A) if t2 % 2 == n3 % 2]
    def sides(self, r):
        if r in self.cache: return self.cache[r]
        M = self.Mb; h = (r + 1) // 2; g = r - h
        Hi = msums_idx(self.Lb, h); Gi = msums_idx(self.Lb, g)
        Hv = (2 * self.p3[Hi].sum(axis=1)) % M if h else np.zeros(1, dtype=np.int64)
        Gv = (2 * self.p3[Gi].sum(axis=1)) % M if g else np.zeros(1, dtype=np.int64)
        Rv = (Gv[:, None] - self.p3[None, :]) % M          # 2 S_g - 3^D, index (gi, D)
        o = np.argsort(Hv, kind='stable')
        self.cache[r] = (Hi, Hv[o], o, Gi, Rv.ravel())
        return self.cache[r]
    def base_survivors(self, E, r, cls, cap=200000):
        Hi, Hs, o, Gi, Rv = self.sides(r)
        t = self.tau(self.bp, self.J, E, cls)
        q = (t - Rv) % self.Mb
        lo = np.searchsorted(Hs, q, 'left'); hi = np.searchsorted(Hs, q, 'right')
        out = []
        for ri in np.nonzero(hi > lo)[0]:
            gi, D = divmod(int(ri), self.Lb)
            for p in range(int(lo[ri]), int(hi[ri])):
                zs = tuple(sorted(int(x) for x in list(Hi[o[p]]) + list(Gi[gi])))
                out.append((D, zs))
                if len(out) > cap: return out, True
        return out, False
    def lift_alive(self, E, cls, D, zs):
        f = self.Lx // self.Lb; Mx = self.Mx
        tx = self.tau(self.xp, 0, E, cls)
        exps = [('D', D)] + [('z', z) for z in zs]
        def opts(kind, e):
            v = np.array([pow(3, e + self.Lb * j, Mx) for j in range(f)], dtype=np.int64)
            return (-v) % Mx if kind == 'D' else (2 * v) % Mx
        half = len(exps) // 2
        def comb(items):
            acc = np.zeros(1, dtype=np.int64)
            for kind, e in items:
                acc = ((acc[:, None] + opts(kind, e)[None, :]) % Mx).ravel()
            return acc
        A1 = np.sort(comb(exps[:half])); A2 = comb(exps[half:])
        qq = (tx - A2) % Mx
        i = np.searchsorted(A1, qq); i[i >= len(A1)] = 0
        return bool((A1[i] == qq).any())

def fiber_run(s, k, Lb, J, Lx, extra, Nh=3_000_000, log=print, base_primes=None):
    t0 = time.time()
    pool = harvest(Nh)
    if base_primes is None:
        base_primes, _ = pick_primes(Lb, k, pool, 60, J)
    eng = CoFiber(Lb, J, base_primes, Lx, extra, pool)
    log(f'co-weight s = {s}, level k = {k}: base Lb = {Lb}, J = {J}, primes {base_primes} ({eng.Mb.bit_length()} bits); '
        f'lift Lx = {Lx} (f = {Lx // Lb}), lens primes {extra} ({eng.Mx.bit_length()} bits); classes per pattern {2 ** (eng.A - 1)}')
    stats = dict(patterns=0, base_alive=0, survivors=0, lifted=0, open=[])
    for j in range(0, s + 1):
        for E in itertools.combinations(range(1, k + 1), j):
            r = s - j; stats['patterns'] += 1; pat_alive = False
            for cls in eng.classes(set(E), k):
                surv, over = eng.base_survivors(set(E), r, cls)
                if over: stats['open'].append((E, 'overflow')); pat_alive = True; break
                stats['survivors'] += len(surv)
                for D, zs in surv:
                    if eng.lift_alive(set(E), cls, D, zs):
                        stats['lifted'] += 1; pat_alive = True
                        stats['open'].append((E, cls, D, zs))
            stats['base_alive'] += pat_alive
    small = small_check(s, math.ceil(k * math.log2(3)) + 2)
    log(f'  patterns {stats["patterns"]}, base survivors {stats["survivors"]}, lifted survivors {stats["lifted"]}; '
        f'small solutions (D <= k+1, direct): n = {small}; {time.time() - t0:.0f}s')
    for o in stats['open'][:10]: log(f'    OPEN: {o}')
    return stats, small
