"""Build 324 engine: exact residue sieve for signed / weighted sums of powers of q (q = 3; q = 5 for the control).
Problem:   c * 2^(n + kap) = K + sum over free groups g of coeff_g * sum_{x in multiset_g} q^x      (exact integers)
  - K = const + sum coeff * q^e over fixed exponents (known);
  - each free group is a multiset of exponents (only residues mod L are seen: a sound relaxation);
  - n is known mod n_mod (from the node), classes enumerate n mod 2^A on top.
Stages L0 | L1 | L2 ...: at L0 an exact meet-in-the-middle on 'base' primes (q-clock | L0, 2-clock | class modulus) and 2^J;
then every survivor faces coset lenses: a prime G with q-clock d | L puts c*2^(n+kap) in the coset c*2^(n0+kap)<2^M>,
M = gcd(class modulus, 2-clock); lifting e -> e + L v moves survivors to the next stage.  Every stage is a complete enumeration."""
import json, math, itertools, time
import numpy as np
CATFILE = '/mnt/project-files/cosetsieve311/raw/P0_catalog.json'

def vp(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
def mult_order(a, m):
    # order of a mod prime m
    n = m - 1; o = n
    f = {}; x = n; p = 2
    while p * p <= x:
        while x % p == 0: f[p] = f.get(p, 0) + 1; x //= p
        p += 1
    if x > 1: f[x] = f.get(x, 0) + 1
    for p in f:
        while o % p == 0 and pow(a, o // p, m) == 1: o //= p
    return o
def isprime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def prime_pool(q, Lmax_list, lim5=3 * 10 ** 6):
    """list of dict(G, d = q-clock, o2 = 2-clock).  q = 3: Build 311's catalog (every prime of Phi_d(3), d | 432 or 576, < 2^59).
    q = 5: trial search G = 1 + d t < lim5 for d | each L, as in Build 313's base-5 port."""
    out = []
    if q == 3:
        C = json.load(open(CATFILE))
        for d, row in C.items():
            for p in row['primes']:
                if p.get('exceptional') or p.get('big'): continue
                G = int(p['G'])
                if G < 5 or G >= 2 ** 59: continue
                out.append(dict(G=G, d=int(d), o2=int(p['o2'])))
    else:
        seen = set()
        for L in Lmax_list:
            for d in [x for x in range(1, L + 1) if L % x == 0]:
                for t in range(1, lim5 // d + 1):
                    G = 1 + d * t
                    if G in seen or G in (2, 3, 5) or not isprime(G): continue
                    if pow(q, d, G) != 1: continue
                    seen.add(G)
        for G in sorted(seen):
            out.append(dict(G=G, d=mult_order(q, G), o2=mult_order(2, G)))
    for p in out:
        G = p['G']; assert pow(q, p['d'], G) == 1 and pow(2, p['o2'], G) == 1
    return out

def multisets(L, h):
    if h == 0: return np.zeros((1, 0), dtype=np.int64)
    C = np.arange(L, dtype=np.int64)[:, None]
    for _ in range(h - 1):
        last = C[:, -1]; cnt = L - last
        rep = np.repeat(np.arange(len(C)), cnt)
        starts = np.repeat(last, cnt)
        off = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        C = np.concatenate([C[rep], (starts + off)[:, None]], axis=1)
    return C

def side_values(groups, L, mod, q):
    """groups: list of (coeff, count). Returns (values mod `mod` as int64, index array (N, total count))."""
    pw = np.array([pow(q, e, mod) for e in range(L)], dtype=np.int64)
    vals = np.zeros(1, dtype=np.int64); idx = np.zeros((1, 0), dtype=np.int64)
    for coeff, cnt in groups:
        M = multisets(L, cnt)
        v = np.zeros(len(M), dtype=np.int64)
        tc = (coeff % mod) * 1
        tab = np.array([(coeff * int(x)) % mod for x in pw], dtype=np.int64)
        for j in range(cnt): v = (v + tab[M[:, j]]) % mod
        vals = ((vals[:, None] + v[None, :]) % mod).ravel()
        idx = np.concatenate([np.repeat(idx, len(M), axis=0), np.tile(M, (len(idx), 1))], axis=1)
    return vals, idx

class Engine:
    def __init__(self, q=3, kap=1, stages=(144, 432), J=6, A=7, c=1, pool=None, maxbits=59, tablemax=2 * 10 ** 6, side_stage=None):
        self.q, self.kap, self.stages, self.J, self.A, self.c = q, kap, list(stages), J, A, c
        self.pool = pool if pool is not None else prime_pool(q, [stages[-1]] + ([side_stage] if side_stage else []))
        self.maxbits, self.tablemax = maxbits, tablemax
        self.side_stage = side_stage
        assert pow(q, 2 ** (J - 2), 2 ** J) == 1 and stages[0] % 2 ** (J - 2) == 0
        self.sidecache = {}; self.cosetcache = {}
    # ---- classes
    def classes(self, n_res, n_mod):
        """n = n_res mod n_mod; returns list of (n0, Mn) with n0 mod Mn = lcm(n_mod, 2^A)."""
        out = []
        Mn = n_mod * 2 ** self.A // math.gcd(n_mod, 2 ** self.A)
        for t2 in range(2 ** self.A):
            # solve n = n_res mod n_mod, n = t2 mod 2^A
            g = math.gcd(n_mod, 2 ** self.A)
            if (n_res - t2) % g: continue
            # CRT
            m1, m2 = n_mod, 2 ** self.A
            x = n_res
            while x % m2 != t2 % m2: x += m1
            out.append((x % Mn, Mn))
        return out
    def base_primes(self, L, Mn, exclude=()):
        cand = [p for p in self.pool if L % p['d'] == 0 and Mn % p['o2'] == 0 and p['G'] not in exclude and math.gcd(p['G'], self.c) == 1]
        cand.sort(key=lambda p: -p['G'])
        chosen = []; bits = self.J
        for p in cand:
            b = math.log2(p['G'])
            if bits + b <= self.maxbits: chosen.append(p); bits += b
        return chosen
    def coset(self, p, n0, Mn):
        G, o2 = p['G'], p['o2']; M = math.gcd(Mn, o2); size = o2 // M
        key = (G, (n0 + self.kap) % M, M)
        if key in self.cosetcache: return self.cosetcache[key]
        x0 = self.c * pow(2, (n0 + self.kap) % M, G) % G
        if size <= self.tablemax:
            g = pow(2, M, G); arr = np.empty(size, dtype=np.int64); x = x0
            for i in range(size): arr[i] = x; x = x * g % G
            arr.sort(); res = ('tab', arr, size)
        else:
            res = ('pow', pow(x0, -1, G), size)
        self.cosetcache[key] = res
        return res
    def Kmod(self, fixed, const, G):
        return (const + sum(cf * pow(self.q, e, G) for cf, e in fixed)) % G
    # ---- one node
    def run(self, fixed, const, groups, split, n_res, n_mod, log=None, cap=10 ** 6, want=False):
        """groups: list of (coeff, count) for the free multisets, in the order the survivors list them.
        split: (groupsA, groupsB) where groupsA + groupsB == groups (as lists of (coeff, count)).
        Returns dict(alive, n_base, fates, survivors (first few))."""
        L0 = self.stages[0]; nfree = sum(c for _, c in groups)
        st = dict(classes=0, base=0, killed={}, nalive=0, overflow=False)
        alive_list = []
        cls_list = self.classes(n_res, n_mod)
        Mn = cls_list[0][1]
        bp = self.base_primes(L0, Mn)
        Mb = 2 ** self.J
        for p in bp: Mb *= p['G']
        st['base_bits'] = round(math.log2(Mb), 1); st['base_primes'] = [p['G'] for p in bp]
        gA, gB = split
        keyA = (L0, tuple(gA), Mb); keyB = (L0, tuple(gB), Mb)
        if keyA not in self.sidecache:
            vA, iA = side_values(gA, L0, Mb, self.q); o = np.argsort(vA, kind='stable')
            self.sidecache[keyA] = (vA[o], iA[o])
        if keyB not in self.sidecache:
            self.sidecache[keyB] = side_values(gB, L0, Mb, self.q)
        As, Ai = self.sidecache[keyA]; vB, iB = self.sidecache[keyB]
        used = set(p['G'] for p in bp)
        lens = {}
        for L in self.stages + ([self.side_stage] if self.side_stage else []):
            lens[L] = [p for p in self.pool if L % p['d'] == 0 and p['G'] not in used and math.gcd(p['G'], self.c) == 1]
        for n0, Mn in cls_list:
            st['classes'] += 1
            # target mod Mb: c*2^(n0+kap) mod each base prime (exact), 0 mod 2^J
            r, m = 0, 1
            for p in bp:
                t = (self.c * pow(2, (n0 + self.kap) % p['o2'], p['G']) - self.Kmod(fixed, const, p['G'])) % p['G']
                r = r + m * ((t - r) * pow(m, -1, p['G']) % p['G']); m *= p['G']
            qJ = 2 ** self.J; t = (-self.Kmod(fixed, const, qJ)) % qJ
            r = r + m * ((t - r) * pow(m, -1, qJ) % qJ); m *= qJ
            tgt = r % m
            qv = (tgt - vB) % Mb
            lo = np.searchsorted(As, qv, 'left'); hi = np.searchsorted(As, qv, 'right')
            hit = np.nonzero(hi > lo)[0]
            surv = []
            for b in hit.tolist():
                for a in range(int(lo[b]), int(hi[b])):
                    surv.append(np.concatenate([Ai[a], iB[b]]))
            if len(surv) > cap: st['overflow'] = True; return dict(alive=True, **st)
            st['base'] += len(surv)
            if not surv: continue
            S = np.array(surv, dtype=np.int64).reshape(-1, nfree)
            coeffs = np.array(sum([[cf] * cnt for cf, cnt in gA + gB], []), dtype=object)
            # coset lens at each stage, lifting between stages
            prevL = None
            for L in self.stages:
                if prevL is not None:
                    f = L // prevL
                    grid = np.array(list(itertools.product(range(f), repeat=nfree)), dtype=np.int64).reshape(-1, nfree) * prevL
                    S = (S[:, None, :] + grid[None, :, :]).reshape(-1, nfree)
                S = self.filter(S, coeffs, lens[L], fixed, const, n0, Mn, L, st)
                if len(S) == 0: break
                prevL = L
            if len(S) and self.side_stage:
                L = self.side_stage; f = L // self.stages[0]
                # side stage lifts from the base residues (stage 0) - recompute from the stage-0 survivors is costly; we lift the final residues mod gcd
            if len(S):
                st['nalive'] += len(S); alive_list.append((n0, S[:5].tolist()))
                if not want: break
        return dict(alive=bool(alive_list), survivors=alive_list[:3], **st)
    def filter(self, S, coeffs, primes, fixed, const, n0, Mn, L, st):
        if len(S) == 0: return S
        prs = []
        for p in primes:
            kind = self.coset(p, n0, Mn); prs.append((kind[2] / p['G'], p, kind))
        prs.sort(key=lambda t: t[0])
        for sel, p, kind in prs:
            if len(S) == 0: break
            G = p['G']
            pw = np.array([pow(self.q, e, G) for e in range(L)], dtype=np.int64)
            vals = np.full(len(S), self.Kmod(fixed, const, G), dtype=np.int64)
            for j, cf in enumerate(coeffs):
                tab = (pw * 1) if cf == 1 else np.array([(int(cf) * int(x)) % G for x in pw], dtype=np.int64)
                vals = (vals + tab[S[:, j] % L]) % G
            if kind[0] == 'tab':
                arr = kind[1]; i = np.searchsorted(arr, vals); i[i >= len(arr)] = 0
                keep = arr[i] == vals
            else:
                inv, size = kind[1], kind[2]; o2 = p['o2']; M = math.gcd(Mn, o2)
                keep = np.array([v != 0 and pow(int(v) * inv % G, size, G) == 1 for v in vals.tolist()], dtype=bool)
            nk = int((~keep).sum())
            if nk: st['killed'][G] = st['killed'].get(G, 0) + nk
            S = S[keep]
        return S

def dlog2_mod_qpow(T, q, K):
    """n mod (ord of 2 mod q^(K+1)) with 2^n = T mod q^(K+1); q = 3 or 5 (2 is a primitive root mod q^k for q = 3, 5)."""
    m = q ** (K + 1); T %= m
    o = (q - 1) * q ** K
    # baby-step: lift digit by digit
    n = None
    for x in range(q - 1):
        if pow(2, x, q) == T % q: n = x; break
    mod = q - 1
    for j in range(1, K + 1):
        qq = q ** (j + 1)
        for t in range(q):
            cnd = n + t * mod
            if pow(2, cnd, qq) == T % qq: n = cnd; break
        else: raise ValueError('no dlog')
        mod *= q
    return n % mod, mod
