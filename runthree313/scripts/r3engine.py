"""Build 313 engine: signed run equation for 2^n in C_3 with R runs of 1-trits:
     2^(n+1) + 1 = sum_{i=1}^{2R-1} (-1)^(i-1) 3^(e_i),   1 <= e_1 < ... < e_(2R-1)   (boundaries b_1, a_2, b_2, ...).
Nodes = bottom trits 0..k (trit 0 = 1).  Known boundaries <= k; f free boundaries > k (residues mod L free = sound relaxation).
n is known mod 2*3^k from the trits (2^n mod 3^(k+1)).  Coset lens: for a prime G with ord_G(3) = d | L,
2^(n+1) lies in the coset 2^(n*+1) <2^M>, M = gcd(2*3^K, ord_G(2)); test: K_E + sum_free s_i 3^(x_i) in that coset (mod G).
2-adic lens: n + 1 >= J, so the sum is 0 mod 2^J; 3 has order 2^(J-2) mod 2^J, which must divide L.
Stages: L = 72 (J = 5) full enumeration -> lift to 144 (J = 6) -> lift to 432.  Everything exact integer arithmetic."""
import json, math, itertools, time
import numpy as np

CAT = json.load(open('/mnt/project-files/cosetsieve311/raw/P0_catalog.json'))
PRIMES = []
for dk, ent in CAT.items():
    for p in ent['primes']:
        if p.get('exceptional') or p.get('big') or 'o2' not in p: continue
        if p['G'] >= 2 ** 59: continue
        PRIMES.append(dict(G=p['G'], d=p['o3'], o2=p['o2'], v2=p['v2'], v3=p['v3']))
for p in PRIMES:
    G = p['G']; assert pow(3, p['d'], G) == 1 and pow(2, p['o2'], G) == 1
    assert all(pow(3, p['d'] // q, G) != 1 for q in (2, 3) if p['d'] % q == 0)

def boundaries(bits):
    out = []
    for j in range(1, len(bits)):
        if bits[j - 1] == 1 and bits[j] == 0: out.append((j, +1))
        elif bits[j - 1] == 0 and bits[j] == 1: out.append((j, -1))
    return out

def dlog2(T, K):
    """n mod 2*3^K with 2^n = T mod 3^(K+1) (T a unit)."""
    T %= 3 ** (K + 1)
    n = 0 if T % 3 == 1 else 1; m = 2
    for j in range(1, K + 1):
        q = 3 ** (j + 1)
        for t in range(3):
            c = n + t * m
            if pow(2, c, q) == T % q: n = c; break
        else: raise ValueError('no dlog')
        m *= 3
    return n % m, m

def nclass(bits, K=None):
    k = len(bits) - 1
    if K is None: K = k
    T = sum(3 ** j for j in range(K + 1) if bits[j]) * pow(CM[0], -1, 3 ** (K + 1))
    return dlog2(T, K)

COSET_CACHE = {}
TABLE_MAX = [3 * 10 ** 6]
CM = [1]   # planted-control multiplier c: sieve c*2^n instead of 2^n
def coset(p, nstar, mod):
    """sorted array of the coset 2^(n+1) can occupy mod G, given n = nstar mod `mod` (mod = 2*3^K); None if too big."""
    G, o2 = p['G'], p['o2']
    M = math.gcd(mod, o2)
    size = o2 // M
    key = (G, (nstar + 1) % M, M, CM[0])
    if key in COSET_CACHE: return COSET_CACHE[key]
    if size > TABLE_MAX[0]: COSET_CACHE[key] = None; return None
    g = pow(2, M, G); x = CM[0] * pow(2, (nstar + 1) % M, G) % G
    arr = np.empty(size, dtype=np.int64)
    for i in range(size): arr[i] = x; x = x * g % G
    arr.sort(); COSET_CACHE[key] = arr
    return arr

def in_coset_pow(p, nstar, mod, X):
    G, o2 = p['G'], p['o2']; M = math.gcd(mod, o2)
    if X % G == 0: return False
    y = X * pow(CM[0] * pow(2, (nstar + 1) % M, G), -1, G) % G
    return pow(y, o2 // M, G) == 1

def member(arr, vals):
    i = np.searchsorted(arr, vals); i[i >= len(arr)] = 0
    return arr[i] == vals

STAGES = [(72, 5), (144, 6), (432, 6)]

def sieve(Kfix, fsigns, nstar, mod, log=None, stats=None, cap=2 * 10 ** 6, want_surv=False):
    """Kfix: list of (exponent or residue mod 432, sign) known boundaries; fsigns: signs of the free boundaries.
    Returns (alive, survivors at the last stage)."""
    f = len(fsigns)
    def Kmod(q): return (sum(s * pow(3, e, q) for e, s in Kfix) - 1) % q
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
        if surv is None and f >= 5:
            # meet in the middle on the most selective table prime: split (x1, x2) | (x3, ..., xf)
            sel0, p0, arr0 = tab[0]; G0 = p0['G']; K0 = Kmod(G0)
            tG = [np.array([s * pow(3, x, G0) % G0 for x in range(L)], dtype=np.int64) for s in fsigns]
            Aidx = np.array(list(itertools.product(range(L), repeat=2)), dtype=np.int64)
            Bidx = np.array(list(itertools.product(range(L), repeat=f - 2)), dtype=np.int64)
            Av = (K0 + tG[0][Aidx[:, 0]] + tG[1][Aidx[:, 1]]) % G0
            Bv = np.zeros(len(Bidx), dtype=np.int64)
            for i in range(f - 2): Bv = (Bv + tG[i + 2][Bidx[:, i]]) % G0
            order = np.argsort(Bv, kind='stable'); Bs = Bv[order]
            cand = []
            for ai in range(len(Av)):
                q = (arr0 - Av[ai]) % G0
                lo = np.searchsorted(Bs, q, 'left'); hi = np.searchsorted(Bs, q, 'right')
                for l_, h_ in zip(lo[hi > lo].tolist(), hi[hi > lo].tolist()):
                    for j in order[l_:h_].tolist():
                        cand.append(np.concatenate([Aidx[ai], Bidx[j]]))
                if len(cand) > cap: return True, None
            CAND = np.array(cand, dtype=np.int64).reshape(-1, f)
            def chunks():
                yield CAND
        elif surv is None:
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
                t = np.array([s * pow(3, x, q2) % q2 for x in range(L)], dtype=np.int64)
                vals = (vals + t[C[:, i]]) % q2
            C = C[vals == 0]
            for sel, p, arr in tab:
                if len(C) == 0: break
                G = p['G']
                vals = np.full(len(C), Kmod(G), dtype=np.int64)
                for i, s in enumerate(fsigns):
                    t = np.array([s * pow(3, x, G) % G for x in range(L)], dtype=np.int64)
                    vals = (vals + t[C[:, i]]) % G
                C = C[member(arr, vals)]
            if len(C) and powp:
                keep = []
                for row in C.tolist():
                    ok = True
                    for sel, p in powp:
                        G = p['G']
                        X = (Kmod(G) + sum(s * pow(3, x, G) for s, x in zip(fsigns, row))) % G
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
