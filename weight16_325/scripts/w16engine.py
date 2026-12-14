"""Build 325: the weight-16 coset sieve at base period L0 = 36.

Problem (#406 weight 16):  c * 2^n = 1 + 3^e_1 + ... + 3^e_15,  1 <= e_1 < ... < e_15   (c = 1 real; c != 1 planted).
Leaf (k, E): the exponents <= k are exactly the set E; the other r = 15 - |E| exponents are > k and free.
  K = 1 + sum_{e in E} 3^e.  Mod 3^(k+1): c 2^n = K, so n is pinned mod 2 * 3^k  (capped at 3^EFOLD, see the fold).

Stage 0 (exact base, complete):  L0 = 36.  Primes with 3-clock | 36 AND 2-clock = 2^a 3^b (so c 2^n mod p is known per class):
  5, 7, 13, 19, 37, 73, plus 2^4 (3^e mod 16 has period 4 | 36).  M = 16 * 5*7*13*19*37*73  (29 bits).
  The free sum only sees exponents mod 36, so every solution gives an r-multiset of residues mod 36.
  Classes: n mod 4 (the largest 2-part of those 2-clocks), parity fixed by the 3-adic pin.  Split r = h + g multisets,
  meet in the middle on M: every pair (A, B) with A + B = target (mod M) is produced, none lost.
Stage 1 (coset prefilter on the pairs, complete): 757 (3-clock 9) and 530713 (3-clock 36).  Their 2-clocks carry 7 and 91,
  which the class does not know, so c 2^n is only known to lie in a coset c 2^n0 <2^M>, M = gcd(n-modulus, 2-clock).
  A pair survives iff its sum lands in that coset (lookup table).
Stage 2 (lift to 72, coset lens, complete): each survivor u (r residues mod 36) lifts to 2^r tuples u_i + 36 v_i mod 72.
  Lens: every catalog prime with 3-clock | 72 not used above (41, 6481, 282429005041, ...), with n refined mod 2^7.
Stage 3 (lift to 108, only if stage 2 leaves anything): lens 150094634909578633 (3-clock 108, 2-clock depth 3^18).
Fold: the base sees j only through 3^j mod (M's primes, 16) -> j mod 36; stage 2 through primes with 3-clock | 72 -> j mod 72.
  With EFOLD = 20 >= every v3(2-clock) used (max 18), the tail leaf (j,[j]) has the same n-class for all j >= 21.
"""
import sys, os, math, time, json, itertools
from math import gcd
import numpy as np

RAWC = '/mnt/project-files/cosetsieve311/raw/P0_catalog.json'
CAT = json.load(open(RAWC))
EFOLD = 20
L0 = 36
P = [5, 7, 13, 19, 37, 73]
J = 4
PRE = [757, 530713]
COLD = bool(os.environ.get('COLD'))
if COLD: PRE = [530713, 757]   # cold rerun: prefilter order swapped

def mult_order(a, p):
    o = p - 1; f = {}; x = o; q = 2
    while q * q <= x:
        while x % q == 0: f[q] = 1; x //= q
        q += 1
    if x > 1: f[x] = 1
    for q in f:
        while o % q == 0 and pow(a, o // q, p) == 1: o //= q
    return o
def vp(x, p):
    c = 0
    while x % p == 0: x //= p; c += 1
    return c
def dlog2_mod3(T, R):
    """n mod 2*3^(R-1) with 2^n = T mod 3^R."""
    n = 0 if T % 3 == 1 else 1; mod = 2
    for k in range(2, R + 1):
        for j in range(3):
            c = n + j * mod
            if pow(2, c, 3 ** k) == T % 3 ** k: n = c; break
        else: raise AssertionError('no log')
        mod *= 3
    return n, mod

def lens_list(div, notdiv, exclude):
    out = []
    for d, row in CAT.items():
        d = int(d)
        if div % d or (notdiv and notdiv % d == 0): continue
        for p in row['primes']:
            if p.get('exceptional') or p.get('big') or 'o2' not in p: continue
            G = int(p['G'])
            if G not in exclude: out.append((G, int(p['o2']), int(p['o3'])))
    return sorted(out, key=lambda t: (t[0] if COLD else -t[0]))

_TAB = {}
def table(h):
    """all h-multisets of residues mod L0: mats (N,h) uint8 (sorted rows), values mod M, mod 757, mod 530713."""
    if h in _TAB: return _TAB[h]
    M = 2 ** J * math.prod(P)
    mats = table_mats(h)
    pw = np.array([pow(3, b, M) for b in range(L0)], np.int64)
    v = pw[mats].sum(axis=1) % M if h else np.zeros(1, np.int64)
    pre = []
    for G in PRE:
        pg = np.array([pow(3, b, G) for b in range(L0)], np.int64)
        pre.append((pg[mats].sum(axis=1) % G).astype(np.int64) if h else np.zeros(1, np.int64))
    o = np.argsort(v, kind='stable')
    _TAB[h] = (mats[o], v[o], [x[o] for x in pre], M); _MATS.pop(h, None)
    return _TAB[h]
_MATS = {}
def table_mats(h):
    if h in _TAB: return _TAB[h][0]
    if h in _MATS: return _MATS[h]
    if h == 0: return np.zeros((1, 0), np.uint8)
    if h == 1: m = np.arange(L0, dtype=np.uint8).reshape(-1, 1)
    else:
        prev = table_mats(h - 1); first = prev[:, 0]; rows = []
        for i in range(L0):
            sel = prev[first >= i]
            rows.append(np.concatenate([np.full((len(sel), 1), i, np.uint8), sel], axis=1))
        m = np.concatenate(rows)
    _MATS[h] = m
    return m

class Leaf:
    def __init__(self, k, E, c=1, A=None, log=None):
        if A is None: A = 6 if COLD else 7
        self.k, self.E, self.c, self.A = k, tuple(E), c, A
        self.K = 1 + sum(3 ** e for e in E)
        self.r = 15 - len(E)
        R = min(k, EFOLD) + 1
        self.n3, self.m3 = dlog2_mod3(self.K * pow(c, -1, 3 ** R) % 3 ** R, R)   # n = n3 mod m3 = 2*3^(R-1)
        self.L72 = lens_list(72, None, set(P) | set(PRE))
        self.L108 = lens_list(108, 72, set(P) | set(PRE))
        self.maxv3 = max(vp(o2, 3) for _, o2, _ in self.L72 + self.L108 + [(G, mult_order(2, G), 0) for G in PRE])
        assert self.maxv3 <= EFOLD
    def nclass(self, t2, A):
        """n0 with n0 = t2 mod 2^A and n0 = n3 mod m3; modulus lcm."""
        m3 = self.m3 // 2
        if t2 % 2 != self.n3 % 2: return None
        n0 = t2 + 2 ** A * ((self.n3 - t2) * pow(2 ** A, -1, m3) % m3)
        return n0 % (2 ** A * m3), 2 ** A * m3
    def coset_ok_table(self, G, n0, Mn):
        o2 = mult_order(2, G); Mc = gcd(Mn, o2)
        tab = np.zeros(G, dtype=bool); x = self.c * pow(2, n0, G) % G; step = pow(2, Mc, G)
        for _ in range(o2 // Mc): tab[x] = True; x = x * step % G
        return tab
    def run(self, cap=5 * 10 ** 6):
        st = dict(k=self.k, E=list(self.E), r=self.r, base=0, pre=0, lift=0, alive=False, kills={}, classes=0)
        h = (self.r + 1) // 2; g = self.r - h
        if COLD: h, g = g, h   # cold rerun: the halves swap roles (the small side is sorted)
        mA, vA, preA, M = table(h); mB, vB, preB, _ = table(g)
        survivors = []
        for t2 in range(4):
            cl = self.nclass(t2, 2)
            if cl is None: continue
            n0, Mn = cl; st['classes'] += 1
            # target mod each base prime and 16
            r_, m = 0, 1
            for p in P:
                o2 = mult_order(2, p); assert Mn % o2 == 0
                tp = (self.c * pow(2, n0, p) - self.K) % p
                r_ = r_ + m * ((tp - r_) * pow(m, -1, p) % p); m *= p
            q = 2 ** J; tq = (-self.K) % q
            r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
            assert m == M
            qv = (r_ - vB) % M
            lo = np.searchsorted(vA, qv, 'left'); hi = np.searchsorted(vA, qv, 'right')
            cnt = hi - lo; tot = int(cnt.sum()); st['base'] += tot
            if tot == 0: continue
            ib = np.repeat(np.arange(len(vB)), cnt)
            ia = np.concatenate([np.arange(a, b) for a, b in zip(lo[cnt > 0], hi[cnt > 0])]) if tot else np.zeros(0, np.int64)
            keep = np.ones(tot, bool)
            for gi, G in enumerate(PRE):
                tab = self.coset_ok_table(G, n0, Mn)
                s = (preA[gi][ia] + preB[gi][ib] + self.K % G) % G
                ok = tab[s]
                st['kills'][G] = st['kills'].get(G, 0) + int((keep & ~ok).sum())
                keep &= ok
            ia, ib = ia[keep], ib[keep]
            st['pre'] += len(ia)
            if len(ia) > cap: st['overflow'] = True; st['alive'] = True; return st
            for a, b in zip(ia.tolist(), ib.tolist()):
                u = tuple(sorted(mA[a].tolist() + mB[b].tolist()))
                survivors.append((t2, u))
        survivors = sorted(set(survivors))
        st['survivors_pre'] = len(survivors)
        alive_list = []
        for t2, u in survivors:
            if self.lift72(t2, u, st): alive_list.append((t2, u))
        st['alive'] = bool(alive_list)
        st['alive_examples'] = [list(u) for _, u in alive_list[:5]]
        return st
    def lift72(self, t2, u, st):
        """True iff some lift of u to residues mod 72 passes every 72-lens for some refinement of the class mod 2^A."""
        r = len(u); h = r // 2
        subs = [t for t in range(2 ** self.A) if t % 4 == t2]
        for t in subs:
            cl = self.nclass(t, self.A)
            if cl is None: continue
            n0, Mn = cl
            alive = np.ones(2 ** r, bool)
            for G, o2, o3 in self.L72:
                if not alive.any(): break
                Mc = gcd(Mn, o2); e = o2 // Mc
                inv = pow(self.c * pow(2, n0, G) % G, -1, G)
                Kg = self.K % G
                idx = np.nonzero(alive)[0]
                for i in idx.tolist():
                    T = Kg
                    for pos in range(r):
                        T += pow(3, u[pos] + 36 * ((i >> pos) & 1), G)
                    if pow(T % G * inv % G, e, G) != 1:
                        alive[i] = False; st['kills'][G] = st['kills'].get(G, 0) + 1
                    st['lift'] += 1
            if alive.any(): return True
        return False
