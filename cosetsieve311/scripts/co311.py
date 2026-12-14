"""Build 311 E1: co-weight s with the coset lens.  Equation (c = 1 for the real problem, c != 1 for planted controls):
      c * 2^(n+1) + 1 + 2 * sum_{i<=s} 3^(z_i) = 3^D,      1 <= z_1 < ... < z_s < D.
Level k: E = zeros <= k (fixed), r = s - |E| free zeros > k, D > k.  Trits 0..k are fixed, which pins n mod 2*3^k.

Stage 0 (base fiber, unchanged logic from Builds 290/297): exponents mod Lb = 144, primes l with ord_l(3) | 144 and
  ord_l(2) = 2^a 3^b (b <= k), plus 2^J.  Every (D, z-multiset) mod 144 that hits the target is a base survivor.
  New layout: the SORTED side is 2*S_h (h-multisets, no D), the QUERY side is 2*S_g - 3^D (g = r - h); the sorted side
  is built once per r and reused for every pattern and class.
Stage A (coset lens at L = 144, zero lift): every prime G | 3^144 - 1 not in the base.  n is known mod 2^A * 3^k, so
  c * 2^(n+1) lies in the coset c * 2^(n0+1) * <2^M>, M = gcd(2^A 3^k, ord_G(2)).  (Z/G)^* is cyclic, so
  T in that coset  <=>  (T / (c 2^(n0+1)))^(ord_G(2)/M) = 1 (mod G).  One modular exponentiation per prime.
Stage B (lift 144 -> 432, f = 3): every exponent e -> e + 144 v (v = 0,1,2), coset primes G | Phi_d(3), d | 432, d not | 144.
Stage C (lift 144 -> 576, f = 4): coset primes G | Phi_d(3), d | 576, d not | 144.
A survivor dies at stage B if every 432-lift dies, or at stage C if every 576-lift dies (both are complete enumerations).
usage: python3 -I co311.py s k TAG [c] [planted-json]"""
import sys, os, time, math, itertools, json
from math import gcd
import numpy as np
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts'); sys.path.insert(0, '/mnt/project-files/dualsqueeze290/scripts')
from mitm285 import harvest, vp, dlog2_3adic, mult_order
from coweight290 import pick_primes, small_check
RAW = '/mnt/project-files/cosetsieve311/raw'

CAT = json.load(open(os.path.join(RAW, 'P0_catalog.json')))
def coset_primes(Ldiv, Lnot, exclude):
    out = []
    for d, row in CAT.items():
        d = int(d)
        if Ldiv % d or (Lnot and Lnot % d == 0): continue
        for p in row['primes']:
            if p.get('exceptional') or p.get('big'): continue
            G = int(p['G'])
            if G in exclude or G in (2, 3): continue
            out.append((G, int(p['o2'])))
    return sorted(out)

def multisets(L, h):
    """all h-multisets of range(L) as an (N, h) int16 array, i1 <= ... <= ih."""
    if h == 0: return np.zeros((1, 0), dtype=np.int16)
    C = np.arange(L, dtype=np.int16)[:, None]
    for _ in range(h - 1):
        last = C[:, -1].astype(np.int64); cnt = L - last
        rep = np.repeat(np.arange(len(C)), cnt)
        starts = np.repeat(last, cnt)
        off = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        C = np.concatenate([C[rep], (starts + off).astype(np.int16)[:, None]], axis=1)
    return C

class Engine:
    def __init__(self, s, k, c=1, Lb=144, J=6, Nh=3_000_000, log=print):
        self.s, self.k, self.c, self.Lb, self.J, self.log = s, k, c, Lb, J, log
        self.pool = harvest(Nh)
        self.bp, _ = pick_primes(Lb, k, self.pool, 60, J)
        self.Mb = 2 ** J
        for l in self.bp: self.Mb *= l
        assert self.Mb < 2 ** 60
        self.A = max([vp(self.pool[l][0], 2) for l in self.bp] + [1])
        self.p3 = np.array([pow(3, e, self.Mb) for e in range(Lb)], dtype=np.int64)
        ex = set(self.bp)
        self.GA = coset_primes(144, None, ex)
        self.GB = coset_primes(432, 144, ex)
        self.GC = coset_primes(576, 144, ex)
        for G, o2 in self.GA + self.GB + self.GC:
            assert pow(2, o2, G) == 1 and math.gcd(c, G) == 1
        self.side = {}
    def sides(self, r):
        if r in self.side: return self.side[r]
        Lb, M = self.Lb, self.Mb
        best = None
        for g in range(0, r + 1):
            hh = r - g; cs = math.comb(Lb + hh - 1, hh); cq = math.comb(Lb + g - 1, g) * Lb
            if cs > 2.0e7: continue
            cost = cs * 3 + cq * 8
            if best is None or cost < best[0]: best = (cost, g)
        g = best[1]; h = r - g
        Hi = multisets(Lb, h); Gi = multisets(Lb, g)
        Hv = np.zeros(len(Hi), dtype=np.int64)
        for j in range(h): Hv = (Hv + self.p3[Hi[:, j].astype(np.int64)]) % M
        Hv = (2 * Hv) % M
        Gv = np.zeros(len(Gi), dtype=np.int64)
        for j in range(g): Gv = (Gv + self.p3[Gi[:, j].astype(np.int64)]) % M
        Gv = (2 * Gv) % M
        o = np.argsort(Hv, kind='stable'); Hs = Hv[o]
        self.side[r] = (h, g, Hi, Hs, o, Gi, Gv)
        self.log(f'    sides r={r}: sorted h={h} ({len(Hi)}), query g={g} x D ({len(Gi) * Lb})')
        return self.side[r]
    def classes(self, E):
        k = self.k; R = k + 1
        T = sum(3 ** j for j in range(R) if j not in E) % 3 ** R
        n3 = dlog2_3adic(T * pow(self.c, -1, 3 ** R) % 3 ** R, R)     # n mod 2*3^k
        return [(t2, n3) for t2 in range(2 ** self.A) if t2 % 2 == n3 % 2]
    def tau(self, E, cls):
        t2, n3 = cls; KE = 1 + 2 * sum(3 ** z for z in E); r_, m = 0, 1
        for l in self.bp:
            o2 = self.pool[l][0]; a, b = vp(o2, 2), vp(o2, 3); assert b <= self.k and a <= self.A
            nn = next(x for x in range(o2) if x % (2 ** a) == t2 % (2 ** a) and x % (3 ** b) == n3 % (3 ** b))
            tl = (-(self.c * 2 * pow(2, nn, l) + KE)) % l
            r_ = r_ + m * ((tl - r_) * pow(m, -1, l) % l); m *= l
        q = 2 ** self.J; tq = (-KE) % q
        r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
        return r_ % m
    def n0(self, cls):
        t2, n3 = cls; A, k = self.A, self.k; m3 = 3 ** k
        return (t2 + 2 ** A * (((n3 % m3) - t2) * pow(2 ** A, -1, m3) % m3)) % (2 ** A * m3)
    def base_survivors(self, E, r, cls, cap=2_000_000):
        h, g, Hi, Hs, o, Gi, Gv = self.sides(r)
        t = self.tau(E, cls); M = self.Mb; Lb = self.Lb; out = []
        for D in range(Lb):
            q = (t - Gv + self.p3[D]) % M          # need 2 S_h = t - 2 S_g + 3^D
            lo = np.searchsorted(Hs, q, 'left'); hi = np.searchsorted(Hs, q, 'right')
            for gi in np.nonzero(hi > lo)[0]:
                for p in range(int(lo[gi]), int(hi[gi])):
                    zs = tuple(sorted([int(x) for x in Hi[o[p]]] + [int(x) for x in Gi[gi]]))
                    out.append((D, zs))
                    if len(out) > cap: return out, True
        return out, False
    def tests(self, cls, Gs):
        n0 = self.n0(cls); Mn = 2 ** self.A * 3 ** self.k; res = []
        for G, o2 in Gs:
            Mg = gcd(Mn, o2)
            res.append((G, pow(self.c * pow(2, n0 + 1, G) % G, -1, G), o2 // Mg))
        return res
    @staticmethod
    def alive_at(T_of, tests, kills):
        for G, inv, hpow in tests:
            if pow(T_of(G) * inv % G, hpow, G) != 1:
                kills[G] = kills.get(G, 0) + 1; return False
        return True
    def survivor_fate(self, E, cls, D, zs, kills):
        """returns 'A', 'B', 'C' (stage that killed it) or None (alive)."""
        SE = sum(3 ** z for z in E)
        def T(G, D=D, zs=zs):
            return (pow(3, D, G) - 1 - 2 * (SE % G) - 2 * sum(pow(3, z, G) for z in zs)) % G
        tA = self.tests(cls, self.GA)
        if not self.alive_at(T, tA, kills): return 'A'
        exps = (D,) + tuple(zs)
        for stage, f, Gs in (('B', 3, self.GB), ('C', 4, self.GC)):
            if not Gs: continue
            tB = self.tests(cls, Gs); any_alive = False
            for v in itertools.product(range(f), repeat=len(exps)):
                xs = [e + 144 * vv for e, vv in zip(exps, v)]
                def TB(G, xs=xs):
                    return (pow(3, xs[0], G) - 1 - 2 * (SE % G) - 2 * sum(pow(3, z, G) for z in xs[1:])) % G
                if self.alive_at(TB, tB, kills): any_alive = True; break
            if not any_alive: return stage
        return None

def run(s, k, c=1, tag='', log=print, patterns=None, timecap=1e9):
    t0 = time.time(); eng = Engine(s, k, c, log=log)
    log(f'co-weight s = {s}, level k = {k}, c = {c}: base Lb = 144, J = 6, primes {eng.bp} ({eng.Mb.bit_length()} bits), A = {eng.A}')
    log(f'  coset lens A (d | 144): {[G for G, _ in eng.GA]}')
    log(f'  coset lens B (d | 432, lift 3): {[G for G, _ in eng.GB]}')
    log(f'  coset lens C (d | 576, lift 4): {[G for G, _ in eng.GC]}')
    st = dict(patterns=0, classes=0, base=0, killA=0, killB=0, killC=0, alive=0, overflow=0); alive = []; kills = {}
    pats = patterns if patterns is not None else [set(E) for j in range(s + 1) for E in itertools.combinations(range(1, k + 1), j)]
    for E in sorted(pats, key=lambda E: -len(E)):
        r = s - len(E); st['patterns'] += 1
        for cls in eng.classes(E):
            st['classes'] += 1
            surv, over = eng.base_survivors(E, r, cls)
            if over: st['overflow'] += 1; alive.append(dict(E=sorted(E), cls=cls, overflow=True)); continue
            st['base'] += len(surv)
            for D, zs in surv:
                f = eng.survivor_fate(E, cls, D, zs, kills)
                if f: st['kill' + f] += 1
                else: st['alive'] += 1; alive.append(dict(E=sorted(E), cls=list(cls), D=D, zs=list(zs)))
        if time.time() - t0 > timecap: log('  TIME CAP'); st['timecap'] = True; break
    st['time'] = round(time.time() - t0, 1)
    log(f'  {st}')
    log(f'  kills by prime: {dict(sorted(kills.items(), key=lambda x: -x[1]))}')
    for a in alive[:20]: log(f'    ALIVE {a}')
    return st, alive, eng

if __name__ == '__main__':
    s, k, TAG = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    c = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    OUT = []
    def log(x): print(x, flush=True); OUT.append(x); open(os.path.join(RAW, f'E1_co{TAG}.txt'), 'w').write('\n'.join(OUT) + '\n')
    st, alive, eng = run(s, k, c, TAG, log)
    if c == 1:
        small = small_check(s, math.ceil(k * math.log2(3)) + 2)
        log(f'  small solutions (D <= k+1, direct): n = {small}')
        log(f'  VERDICT s = {s}: ' + ('CLOSED' if not alive and not st.get('timecap') else f'{len(alive)} alive / open'))
    json.dump(dict(stats=st, alive=alive, base=eng.bp, GA=eng.GA, GB=eng.GB, GC=eng.GC),
              open(os.path.join(RAW, f'E1_co{TAG}.json'), 'w'), indent=1)
