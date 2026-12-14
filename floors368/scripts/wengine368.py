"""Build 368: the weight-20 coset sieve (Build 338 engine, NFREE = 19 by default) with base period L0 = 18.
Problem (#406 weight 18):  c * 2^n = 1 + 3^e_1 + ... + 3^e_17,  1 <= e_1 < ... < e_17   (c = 1 real; c != 1 planted).
Leaf (k, E): exponents <= k are exactly E; the other r = 17 - |E| are > k and free.  K = 1 + sum_{e in E} 3^e.
  Mod 3^(k+1): c 2^n = K, so n is pinned mod 2*3^min(k, EFOLD).
Stage 18 (exact base, complete): primes with 3-clock | 18 and 2-clock = 2^a 3^b: 7, 13, 19, 37, plus 2^3 (3^e mod 8 has period 2).
  (73 is NOT one of them: its 3-clock is 12, not 9.)  n classes: n mod 4.  Meet in the middle on 19 bits; every pair is produced.
  Coset prefilter 757 (3-clock 9, 2-clock 756 = 4*27*7): c 2^n lies in a coset of size 7 (or less).
Stage 36 (lift e -> e + 18 v, complete over all 2^r lifts): exact 5 (2-clock 4), exact 73 (2-clock 9), 2^4, coset 530713 (size 91).
Stage 72 (lift e -> e + 36 v, n refined mod 2^A): coset lenses with 3-clock | 72 not used above: 41, 6481, 282429005041.
Stage 144 (only if needed): 17, 97, 193, 577, 1418632417, 56227703611393, ... (3-clock | 144), n mod 2^A.
Fold: stage 18 sees j through j mod 18, stage 36 through j mod 36, stage 72 through j mod 72 (144 if used).
  EFOLD = 20 >= every v3(2-clock) of a lens prime, so the n-class of the tail leaf (j,[j]) is the same for every j >= 21."""
import sys, os, math, json, time
from math import gcd
import numpy as np
sys.path.insert(0, '/mnt/project-files/axes324/scripts')
import eng324 as E324
CAT = json.load(open('/mnt/project-files/cosetsieve311/raw/P0_catalog.json'))
EFOLD = 20
NFREE = int(os.environ.get("NFREE", 19))
mo = E324.mult_order
def vp(x, p):
    c = 0
    while x % p == 0: x //= p; c += 1
    return c
def dlog2_mod3(T, R):
    n = 0 if T % 3 == 1 else 1; mod = 2
    for k in range(2, R + 1):
        for j in range(3):
            c = n + j * mod
            if pow(2, c, 3 ** k) == T % 3 ** k: n = c; break
        else: raise AssertionError('no log')
        mod *= 3
    return n, mod
def catalog(div, used):
    out = []
    for d, row in CAT.items():
        if div % int(d): continue
        for p in row['primes']:
            if p.get('exceptional') or p.get('big') or 'o2' not in p: continue
            G = int(p['G'])
            if G < 5 or G in used or G >= 2 ** 62: continue
            out.append((G, int(p['o2'])))
    return sorted(set(out))
COLD = bool(os.environ.get('COLD'))
class Cfg:
    def __init__(self):
        self.L0 = 18; self.P = [7, 13, 19, 37]; self.J = 3; self.PRE = [757]
        self.S36 = [(5, 4), (73, 9), (530713, mo(2, 530713))]; self.J36 = 4
        used = set(self.P) | set(self.PRE) | {5, 73, 530713}
        self.S72 = catalog(72, used)
        self.S144 = catalog(144, used | set(G for G, _ in self.S72))
        self.A = 6 if COLD else 7
        if COLD: self.S72 = self.S72[::-1]          # cold: weakest lens first
CFG = Cfg()
_TAB = {}
def table(h):
    if h in _TAB: return _TAB[h]
    L0 = CFG.L0; M = 2 ** CFG.J * math.prod(CFG.P)
    mats = E324.multisets(L0, h).astype(np.uint8) if h else np.zeros((1, 0), np.uint8)
    pw = np.array([pow(3, b, M) for b in range(L0)], np.int64)
    v = (pw[mats].sum(axis=1) % M) if h else np.zeros(1, np.int64)
    pre = []
    for G in CFG.PRE:
        pg = np.array([pow(3, b, G) for b in range(L0)], np.int64)
        pre.append((pg[mats].sum(axis=1) % G) if h else np.zeros(1, np.int64))
    o = np.argsort(v, kind='stable')
    _TAB[h] = (mats[o], v[o], [x[o] for x in pre], M)
    return _TAB[h]
def coset_arr(c, G, o2, n0, Mn):
    Mc = gcd(Mn, o2); size = o2 // Mc
    x = c * pow(2, n0 % o2, G) % G; g = pow(2, Mc, G)
    if size > 3 * 10 ** 6: return None, size
    arr = np.empty(size, np.int64)
    for i in range(size): arr[i] = x; x = x * g % G
    arr.sort(); return arr, size
def subset_sums(u, L, G, K):
    """values mod G of K + sum_i 3^(u_i + L v_i) over all v in {0,1}^r (index bit i = v_i)."""
    vals = np.array([K % G], np.int64)
    for ui in u:
        a = pow(3, int(ui), G); b = a * pow(3, L, G) % G
        vals = np.concatenate([(vals + a) % G, (vals + b) % G])     # new index = v_i * 2^i + old index
    return vals
# index convention: index = sum_i v_i 2^i (bit i belongs to u_i)
def lifted(u, L, idx, r):
    out = np.empty((len(idx), r), np.int64)
    for i in range(r):
        bit = (idx >> i) & 1
        out[:, i] = u[i] + L * bit
    return out
class Leaf:
    def __init__(self, k, E, c=1):
        self.k, self.E, self.c = k, tuple(E), c
        self.K = 1 + sum(3 ** e for e in E); self.r = NFREE - len(E)
        R = min(k, EFOLD) + 1
        self.n3, self.m3 = dlog2_mod3(self.K * pow(c, -1, 3 ** R) % 3 ** R, R)
    def nclass(self, t2, A):
        m3 = self.m3 // 2
        if t2 % 2 != self.n3 % 2: return None
        n0 = t2 + 2 ** A * ((self.n3 - t2) * pow(2 ** A, -1, m3) % m3)
        return n0 % (2 ** A * m3), 2 ** A * m3
    def lens_pass(self, U, L, lenses, n0, Mn, st, J2=None):
        """U: (N, r) residues mod L/2 ... lift each row by L/2 * v; return (M, r) rows mod L passing every lens."""
        half = L // 2; outs = []
        tabs = []
        for G, o2 in lenses:
            arr, size = coset_arr(self.c, G, o2, n0, Mn); tabs.append((G, o2, arr, size))
        tabs.sort(key=lambda t: t[3] / t[0])
        for u in U:
            alive = np.arange(2 ** self.r, dtype=np.int64)
            if J2:
                q = 2 ** J2; vals = subset_sums(u, half, q, self.K)
                keep = vals[alive] == 0; st['kills'][q] = st['kills'].get(q, 0) + int((~keep).sum()); alive = alive[keep]
            for G, o2, arr, size in tabs:
                if len(alive) == 0: break
                vals = subset_sums(u, half, G, self.K)[alive]
                if arr is not None:
                    i = np.searchsorted(arr, vals); i[i >= len(arr)] = 0; keep = arr[i] == vals
                else:
                    Mc = gcd(Mn, o2); inv = pow(self.c * pow(2, n0 % o2, G) % G, -1, G)
                    keep = np.array([pow(int(v) * inv % G, size, G) == 1 for v in vals.tolist()], bool)
                st['kills'][G] = st['kills'].get(G, 0) + int((~keep).sum()); alive = alive[keep]
            st['lifts%d' % L] = st.get('lifts%d' % L, 0) + 2 ** self.r
            if len(alive): outs.append(lifted(u, half, alive, self.r))
        return np.concatenate(outs) if outs else np.zeros((0, self.r), np.int64)
    def run(self, cap=4 * 10 ** 6):
        st = dict(k=self.k, E=list(self.E), r=self.r, base=0, pre=0, s36=0, s72=0, alive=False, kills={}, classes=0)
        h = (self.r + 1) // 2; g = self.r - h
        if COLD: h, g = g, h
        mA, vA, preA, M = table(h); mB, vB, preB, _ = table(g)
        alive_ex = []
        for t2 in range(4):
            cl = self.nclass(t2, 2)
            if cl is None: continue
            n0, Mn = cl; st['classes'] += 1
            r_, m = 0, 1
            for p in CFG.P:
                assert Mn % mo(2, p) == 0
                tp = (self.c * pow(2, n0, p) - self.K) % p
                r_ = r_ + m * ((tp - r_) * pow(m, -1, p) % p); m *= p
            q = 2 ** CFG.J; tq = (-self.K) % q
            r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
            qv = (r_ - vB) % M
            lo = np.searchsorted(vA, qv, 'left'); hi = np.searchsorted(vA, qv, 'right')
            cnt = hi - lo; tot = int(cnt.sum()); st['base'] += tot
            if tot == 0: continue
            ib = np.repeat(np.arange(len(vB)), cnt)
            starts = np.repeat(lo, cnt); off = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt); ia = starts + off
            keep = np.ones(tot, bool)
            for gi, G in enumerate(CFG.PRE):
                arr, size = coset_arr(self.c, G, mo(2, G), n0, Mn)
                s = (preA[gi][ia] + preB[gi][ib] + self.K % G) % G
                ok = np.isin(s, arr)
                st['kills'][G] = st['kills'].get(G, 0) + int((keep & ~ok).sum()); keep &= ok
            ia, ib = ia[keep], ib[keep]; st['pre'] += len(ia)
            if len(ia) == 0: continue
            if len(ia) > cap: st['overflow'] = True; st['alive'] = True; return st
            U = np.sort(np.concatenate([mA[ia].astype(np.int64), mB[ib].astype(np.int64)], axis=1), axis=1)
            U = np.unique(U, axis=0)
            U36 = self.lens_pass(U, 36, CFG.S36, n0, Mn, st, J2=CFG.J36)
            U36 = np.unique(np.sort(U36, axis=1), axis=0); st['s36'] += len(U36)
            if len(U36) == 0: continue
            for t in range(2 ** CFG.A):
                if t % 4 != t2: continue
                cl2 = self.nclass(t, CFG.A)
                if cl2 is None: continue
                n1, Mn1 = cl2
                U72 = self.lens_pass(U36, 72, CFG.S72, n1, Mn1, st)
                if len(U72) == 0: continue
                U72 = np.unique(np.sort(U72, axis=1), axis=0); st['s72'] += len(U72)
                U144 = self.lens_pass(U72, 144, CFG.S144, n1, Mn1, st)
                if len(U144):
                    st['alive'] = True; alive_ex.append(U144[:2].tolist())
                    st['alive_examples'] = alive_ex; return st
        return st
