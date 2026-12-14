"""Build 311 E2.1: the weight-14 empty tail, folded onto a clock.
#406 weight 14:  c * 2^n = 1 + 3^a_1 + ... + 3^a_13,  1 <= a_1 < ... < a_13   (c = 1 real; c != 1 planted).
Leaf (j,[j]): smallest exponent is j, so K = 1 + 3^j and r = 12 free exponents > j.  On this leaf n = 0 mod 2*3^(j-1).

Pipeline (every stage is a complete enumeration, so a real solution can never be lost):
  base   : L = 48, 9 primes (ord_3 | 48, ord_2 = 2^a 3^b, b <= 2) + 2^6, two-key meet-in-the-middle, 6 + 6 split.
           Sees j only through 3^j mod (those primes, 64): j mod 48.  -> base survivors (12-multisets mod 48), per n-class.
  lift144: each survivor lifted e -> e + 48 v (v = 0,1,2) against the exact primes 37, 19 (ord_3 = 18), meet-in-the-middle;
           every surviving lift is tested by the coset lens A: every prime G | 3^144 - 1 not used above.
  lift432: each surviving 144-lift lifted again e -> e + 144 v (v = 0,1,2), tested by coset lens B: G | Phi_d(3), d | 432, d not | 144.
Coset test: n is known mod 2^A * 3^e (t2 mod 2^A from the class, 0 mod 3^e on the tail), so c*2^n lies in c*2^n0*<2^M>,
M = gcd(2^A 3^e, ord_G(2)); T in it iff (T / (c 2^n0))^(ord_G(2)/M) = 1 mod G.
Fold: with e = EFOLD = 20 >= every v3(ord_G(2)) used (max is 18, at G = 150094634909578633), the 3-adic input is the same
for every j >= EFOLD + 1, so the verdict for (j,[j]) depends only on j mod 432.  The base stage depends only on j mod 48.
usage: python3 -I w14tail311.py 'JSON residues mod 48' TAG [W]"""
import sys, os, time, json, itertools, math
from math import gcd
import numpy as np
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, base_survivors, residue_for, mult_order
RAW = '/mnt/project-files/cosetsieve311/raw'
CAT = json.load(open(os.path.join(RAW, 'P0_catalog.json')))
EFOLD = 20

def coset_list(Ldiv, Lnot, exclude):
    out = []
    for d, row in CAT.items():
        d = int(d)
        if Ldiv % d or (Lnot and Lnot % d == 0): continue
        for p in row['primes']:
            if p.get('exceptional') or p.get('big'): continue
            G = int(p['G'])
            if G not in exclude: out.append((G, int(p['o2'])))
    return sorted(out)

class Tail:
    def __init__(self, W=14, c=1, log=print):
        self.W, self.c, self.log = W, c, log
        self.POOL = harvest(5 * 10 ** 6)
        self.P = sorted(l for l, (o2, o3) in self.POOL.items() if 48 % o3 == 0 and vp(o2, 3) <= 12)
        self.e = MEngine(self.P, 6, 48, self.POOL)
        self.ex = [37, 19]
        used = set(self.P) | set(self.ex)
        self.GA = coset_list(144, None, used)
        self.GB = coset_list(432, 144, used)
        self.A2 = max(vp(self.POOL[l][0], 2) for l in self.P + self.ex)
        self.maxv3 = max(vp(o2, 3) for _, o2 in self.GA + self.GB)
        assert self.maxv3 <= EFOLD
    def classes(self):
        # tail: n = 0 mod 2*3^(j-1); every lens prime reads at most 3^EFOLD of n, so n3 = 0 (mod 2*3^EFOLD) for every j > EFOLD
        return [(t2, 0, self.A2) for t2 in range(0, 2 ** self.A2, 2)]
    def base(self, j):
        K = 1 + 3 ** j; e = self.e; r = self.W - 2
        k1p = [l for l in e.primes if e.M1 % l == 0]; k2p = [l for l in e.primes if e.M2 % l == 0]
        out = []
        for cls in self.classes():
            t1 = crt(k1p, e.J, cls, K, self.c, self.POOL); t2 = crt(k2p, 0, cls, K, self.c, self.POOL)
            surv, over = base_survivors(e, t1, t2, r, 300000)
            assert not over
            out += [(cls, u) for u in surv]
        return out
    def n0(self, cls):
        t2 = cls[0]; m3 = 3 ** EFOLD; A = self.A2
        return (t2 + 2 ** A * ((0 - t2) * pow(2 ** A, -1, m3) % m3)) % (2 ** A * m3)
    def coset_tests(self, cls, Gs):
        n0 = self.n0(cls); Mn = 2 ** self.A2 * 3 ** EFOLD
        return [(G, pow(self.c * pow(2, n0, G) % G, -1, G), o2 // gcd(Mn, o2)) for G, o2 in Gs]
    def fate(self, j, cls, u, kills):
        """u: 12 residues mod 48 (a base survivor). Returns None if some full lift survives everything, else the stage that killed it."""
        K = 1 + 3 ** j
        tx = crt(self.ex, 0, cls, K, self.c, self.POOL); Mx = 37 * 19
        lifts = lift_solutions(u, 48, 144, tx, Mx)
        if not lifts: return 'lift144', 0
        tA = self.coset_tests(cls, self.GA); tB = self.coset_tests(cls, self.GB)
        nA = 0
        for xs in lifts:
            if not alive(K, xs, tA, kills): continue
            nA += 1
            for v in itertools.product(range(3), repeat=len(xs)):
                ys = [x + 144 * vv for x, vv in zip(xs, v)]
                if alive(K, ys, tB, kills): return None, nA
        return ('cosetA' if nA == 0 else 'lift432'), nA

def crt(primes, J, cls, K, c, pool):
    r_, m = 0, 1
    for l in primes:
        tl = residue_for(l, pool[l][0], cls, K, c)
        r_ = r_ + m * ((tl - r_) * pow(m, -1, l) % l); m *= l
    if J:
        q = 2 ** J; tq = (-K) % q
        r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
    return r_ % m

def lift_solutions(u, Lb, Lx, tx, Mx):
    """all lifts e_i = u_i + Lb v_i (0 <= v_i < Lx/Lb) with sum 3^e_i = tx (mod Mx); exact enumeration via meet-in-the-middle."""
    f = Lx // Lb; r = len(u); h = r // 2
    def half(us):
        acc = np.zeros(1, dtype=np.int64)
        for uu in us:
            opts = np.array([pow(3, uu + Lb * v, Mx) for v in range(f)], dtype=np.int64)
            acc = ((acc[:, None] + opts[None, :]) % Mx).ravel()
        return acc
    A1 = half(u[:h]); o = np.argsort(A1, kind='stable'); A1s = A1[o]; A2 = half(u[h:])
    q = (tx - A2) % Mx
    lo = np.searchsorted(A1s, q, 'left'); hi = np.searchsorted(A1s, q, 'right')
    out = []
    n1, n2 = h, r - h
    for i2 in np.nonzero(hi > lo)[0]:
        d2 = digits(int(i2), f, n2)
        for p in range(int(lo[i2]), int(hi[i2])):
            d1 = digits(int(o[p]), f, n1)
            out.append(tuple(uu + Lb * v for uu, v in zip(u, d1 + d2)))
    return out
def digits(x, f, n):
    d = []
    for _ in range(n): d.append(x % f); x //= f
    return d[::-1]
def alive(K, xs, tests, kills):
    for G, inv, h in tests:
        T = (K + sum(pow(3, x, G) for x in xs)) % G
        if pow(T * inv % G, h, G) != 1:
            kills[G] = kills.get(G, 0) + 1; return False
    return True

if __name__ == '__main__':
    RES = json.loads(sys.argv[1]); TAG = sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 14
    out = []; rows = []; t0 = time.time()
    def log(s): print(s, flush=True); out.append(s); open(os.path.join(RAW, f'E2_tail_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
    T = Tail(W, 1, log)
    log(f'W = {W}: base L=48 primes {T.P} (2^{T.e.bits()}), J=6, classes {len(T.classes())}; lift144 exact {T.ex}; '
        f'coset A {[g for g, _ in T.GA]}; coset B {[g for g, _ in T.GB]}; max v3(ord_2) over cosets = {T.maxv3} <= EFOLD = {EFOLD}')
    for rho in RES:
        jb = 432 + rho
        tb = time.time(); surv = T.base(jb)
        log(f'res48 {rho:2d}: base survivors {len(surv)}  [{time.time()-tb:.0f}s]')
        for rr in range(rho, 432, 48):
            j = 432 + rr; kills = {}; fates = {}
            for cls, u in surv:
                f, nA = T.fate(j, cls, u, kills)
                fates[str(f)] = fates.get(str(f), 0) + 1
            dead = 'None' not in fates
            rows.append(dict(res432=rr, j=j, base=len(surv), fates=fates, kills={str(k): v for k, v in kills.items()}, dead=dead))
            log(f'   res432 {rr:3d} (j={j}): {"DEAD" if dead else "ALIVE"} fates {fates} kills {kills}  [{time.time()-t0:.0f}s]')
        json.dump(rows, open(os.path.join(RAW, f'E2_tail_{TAG}.json'), 'w'), indent=1)
    log(f'{TAG}: done, {sum(r["dead"] for r in rows)}/{len(rows)} residues mod 432 dead')
