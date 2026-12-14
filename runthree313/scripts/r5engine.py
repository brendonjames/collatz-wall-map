"""Build 313 base-5 port (control). 2^n in {0,1}-digit base 5 with R runs: 2^(n+2) + 1 = sum (-1)^(i-1) 5^(e_i).
Original docstring follows.
Build 313 engine: signed run equation for 2^n in C_3 with R runs of 1-trits:
     2^(n+1) + 1 = sum_{i=1}^{2R-1} (-1)^(i-1) 3^(e_i),   1 <= e_1 < ... < e_(2R-1)   (boundaries b_1, a_2, b_2, ...).
Nodes = bottom trits 0..k (trit 0 = 1).  Known boundaries <= k; f free boundaries > k (residues mod L free = sound relaxation).
n is known mod 2*3^k from the trits (2^n mod 3^(k+1)).  Coset lens: for a prime G with ord_G(3) = d | L,
2^(n+1) lies in the coset 2^(n*+1) <2^M>, M = gcd(2*3^K, ord_G(2)); test: K_E + sum_free s_i 3^(x_i) in that coset (mod G).
2-adic lens: n + 1 >= J, so the sum is 0 mod 2^J; 3 has order 2^(J-2) mod 2^J, which must divide L.
Stages: L = 72 (J = 5) full enumeration -> lift to 144 (J = 6) -> lift to 432.  Everything exact integer arithmetic."""
import json, math, itertools, time
import numpy as np

BASE = 5
def _primes_for(d, lim=2 * 10 ** 6):
    out = []
    for t in range(1, lim // d + 1):
        G = 1 + d * t
        if G < 3 or any(G % q == 0 for q in (2, 3, 5, 7, 11, 13) if q != G): continue
        if pow(5, d, G) != 1: continue
        if not all(pow(2, G - 1, G) == 1 for _ in [0]): continue
        # primality (deterministic Miller-Rabin bases for < 3.3e24)
        def isprime(n):
            dd, r = n - 1, 0
            while dd % 2 == 0: dd //= 2; r += 1
            for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
                if a % n == 0: continue
                x = pow(a, dd, n)
                if x in (1, n - 1): continue
                for _ in range(r - 1):
                    x = x * x % n
                    if x == n - 1: break
                else: return False
            return True
        if not isprime(G): continue
        o3 = d
        for q in (2, 3, 5):
            while o3 % q == 0 and pow(5, o3 // q, G) == 1: o3 //= q
        if o3 != d: continue
        o2 = G - 1
        fac = {}
        m = G - 1; q = 2
        while q * q <= m:
            while m % q == 0: fac[q] = 1; m //= q
            q += 1
        if m > 1: fac[m] = 1
        for q in fac:
            while o2 % q == 0 and pow(2, o2 // q, G) == 1: o2 //= q
        v2 = 0; x = o2
        while x % 2 == 0: x //= 2; v2 += 1
        v5 = 0; x = o2
        while x % 5 == 0: x //= 5; v5 += 1
        out.append(dict(G=G, d=d, o2=o2, v2=v2, v3=v5))
    return out
PRIMES = []
for d in (1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 24, 30, 40, 48, 60, 80, 120, 240):
    PRIMES += [p for p in _primes_for(d) if p['G'] != 5]
def boundaries(bits):
    out = []
    for j in range(1, len(bits)):
        if bits[j - 1] == 1 and bits[j] == 0: out.append((j, +1))
        elif bits[j - 1] == 0 and bits[j] == 1: out.append((j, -1))
    return out

def dlog2(T, K):
    """n mod 2*3^K with 2^n = T mod 3^(K+1) (T a unit)."""
    T %= 5 ** (K + 1)
    n = [c for c in range(4) if pow(2, c, 5) == T % 5][0]; m = 4
    for j in range(1, K + 1):
        q = 5 ** (j + 1)
        for t in range(5):
            c = n + t * m
            if pow(2, c, q) == T % q: n = c; break
        else: raise ValueError('no dlog')
        m *= 5
    return n % m, m

def nclass(bits, K=None):
    k = len(bits) - 1
    if K is None: K = k
    T = sum(5 ** j for j in range(K + 1) if bits[j]) * pow(CM[0], -1, 5 ** (K + 1))
    return dlog2(T, K)

COSET_CACHE = {}
TABLE_MAX = [3 * 10 ** 6]
CM = [1]   # planted-control multiplier c: sieve c*2^n instead of 2^n
def coset(p, nstar, mod):
    """sorted array of the coset 2^(n+1) can occupy mod G, given n = nstar mod `mod` (mod = 2*3^K); None if too big."""
    G, o2 = p['G'], p['o2']
    M = math.gcd(mod, o2)
    size = o2 // M
    key = (G, (nstar + 2) % M, M, CM[0])
    if key in COSET_CACHE: return COSET_CACHE[key]
    if size > TABLE_MAX[0]: COSET_CACHE[key] = None; return None
    g = pow(2, M, G); x = CM[0] * pow(2, (nstar + 2) % M, G) % G
    arr = np.empty(size, dtype=np.int64)
    for i in range(size): arr[i] = x; x = x * g % G
    arr.sort(); COSET_CACHE[key] = arr
    return arr

def in_coset_pow(p, nstar, mod, X):
    G, o2 = p['G'], p['o2']; M = math.gcd(mod, o2)
    if X % G == 0: return False
    y = X * pow(CM[0] * pow(2, (nstar + 2) % M, G), -1, G) % G
    return pow(y, o2 // M, G) == 1

def member(arr, vals):
    i = np.searchsorted(arr, vals); i[i >= len(arr)] = 0
    return arr[i] == vals

STAGES = [(60, 4), (120, 5), (240, 6)]

def sieve(Kfix, fsigns, nstar, mod, log=None, stats=None, cap=2 * 10 ** 6, want_surv=False):
    """Kfix: list of (exponent or residue mod 432, sign) known boundaries; fsigns: signs of the free boundaries.
    Returns (alive, survivors at the last stage)."""
    f = len(fsigns)
    def Kmod(q): return (sum(s * pow(5, e, q) for e, s in Kfix) - 1) % q
    surv = None; prevL = None
    for (L, J) in STAGES:
        prs = [p for p in PRIMES if L % p['d'] == 0 and (prevL is None or prevL % p['d'] != 0)]
        tab = []; powp = []
        for p in prs:
            a = coset(p, nstar, mod)
            M = math.gcd(mod, p['o2']); sel = (p['o2'] // M) / p['G']
            if a is not None: tab.append((sel, p, a))
            else: powp.append((sel, p))
        tab.sort(key=lambda t: t[0]); powp.sort(key=lambda t: t[0])
        # candidate tuples
        if surv is None:
            grids = (np.array(list(itertools.product(range(L), repeat=f)), dtype=np.int64).reshape(-1, f) if f else np.zeros((1, 0), dtype=np.int64)) if f <= 3 else None
            def chunks():
                if f <= 3: yield grids
                else:
                    rest = np.array(list(itertools.product(range(L), repeat=f - 1)), dtype=np.int64).reshape(-1, f - 1)
                    for x in range(L):
                        yield np.concatenate([np.full((len(rest), 1), x, dtype=np.int64), rest], axis=1)
        else:
            r = L // prevL
            lifts = (np.array(list(itertools.product(range(r), repeat=f)), dtype=np.int64).reshape(-1, f) if f else np.zeros((1, 0), dtype=np.int64)) * prevL
            def chunks():
                step = max(1, 2 * 10 ** 6 // len(lifts))
                for i in range(0, len(surv), step):
                    s = surv[i:i + step]
                    yield (s[:, None, :] + lifts[None, :, :]).reshape(-1, f)
        out = []
        q2 = 2 ** J
        for C in chunks():
            # 2-adic first
            vals = np.full(len(C), Kmod(q2), dtype=np.int64)
            for i, s in enumerate(fsigns):
                t = np.array([s * pow(5, x, q2) % q2 for x in range(L)], dtype=np.int64)
                vals = (vals + t[C[:, i]]) % q2
            C = C[vals == 0]
            for sel, p, arr in tab:
                if len(C) == 0: break
                G = p['G']
                vals = np.full(len(C), Kmod(G), dtype=np.int64)
                for i, s in enumerate(fsigns):
                    t = np.array([s * pow(5, x, G) % G for x in range(L)], dtype=np.int64)
                    vals = (vals + t[C[:, i]]) % G
                C = C[member(arr, vals)]
            if len(C) and powp:
                keep = []
                for row in C.tolist():
                    ok = True
                    for sel, p in powp:
                        G = p['G']
                        X = (Kmod(G) + sum(s * pow(5, x, G) for s, x in zip(fsigns, row))) % G
                        if not in_coset_pow(p, nstar, mod, X): ok = False; break
                    if ok: keep.append(row)
                C = np.array(keep, dtype=np.int64).reshape(-1, f)
            if len(C): out.append(C)
            if sum(len(c) for c in out) > cap:
                return True, None
        surv = np.concatenate(out) if out else np.zeros((0, f), dtype=np.int64)
        if stats is not None: stats.setdefault(L, []).append(len(surv))
        if len(surv) == 0: return False, surv
        prevL = L
    return True, surv
