"""Build 337: the FULL ghost (every exponent free) through finite lenses, with the deep 2-adic lens switched on.
   2^(a+9) - K = 3^a3 (3^c1 - 1) + 3^a4 (3^c2 - 1),     K = 512 for the real ghost.
Exponent clock E.  Lenses: primes p < PMAX (p != 2, 3) with 2-clock and 3-clock dividing E; the 2-adic lens mod 2^k, k = v2(E) + 2,
where the left side is -K because a + 9 >= k  (true for the ghost: G1 gives a >= 1458).  G1 also gives a = 0 mod gcd(E, 2*3^(a3-1)) and
a3 >= 7; mod E we only use a = 0 mod gcd(E, 2*3^6) (weaker, still exact).  Every residue tuple (a, a3, c1, a4, c2) mod E is tested:
for each a, the vector  LHS(a) - P(a3, c1)  over all E^2 pairs is looked up in the hashed set of P(a4, c2).  A zero count is an exact kill
(equal vectors give equal hashes); a positive count is re-verified exactly on the tuples found.
modes:  real E PMAX               the real ghost (K = 512, a large)
        anchor E PMAX             the true n = 8 world: a = 0 exactly (2-adic left side honest, 2^9 - 512 = 0): must SURVIVE
        planted E PMAX seed cnt   cnt planted identities 2^(a+9) - K = (two pairs), K := the difference: each must SURVIVE at its own tuple"""
import sys, time, json, random
import numpy as np
from sympy import primerange
def v(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
class Sieve:
    def __init__(self, E, PMAX, k2=None, mult=1, seed=3371):
        self.E = E; t0 = time.time(); self.c = mult
        self.primes = [p for p in primerange(5, PMAX) if pow(2, E, p) == 1 and pow(3, E, p) == 1]
        self.k2 = v(E, 2) + 2 if k2 is None else k2
        assert self.k2 <= v(E, 2) + 2
        self.lens = [p for p in self.primes] + ([1 << self.k2] if self.k2 >= 1 else [])
        rng = np.random.default_rng(seed)
        self.KEY = rng.integers(1, 2 ** 62, size=len(self.lens), dtype=np.int64).astype(np.uint64)
        self.T3 = [np.array([pow(3, i, m) for i in range(E)], dtype=np.int64) for m in self.lens]
        self.T2 = [np.array([pow(2, i, m) for i in range(E)], dtype=np.int64) for m in self.lens]
        self.P = [(t3[:, None] * ((t3[None, :] - 1) % m) % m).reshape(-1).astype(np.int32 if m < 2**31 else np.int64) for m, t3 in zip(self.lens, self.T3)]
        H = np.zeros(E * E, dtype=np.uint64)
        for P, key in zip(self.P, self.KEY): H += P.astype(np.uint64) * key
        self.H = H; self.Hs = np.sort(H); self.build = time.time() - t0
    def lhs(self, a, K, a_large=True):
        out = []
        for m, t2 in zip(self.lens, self.T2):
            if self.k2 >= 1 and m == 1 << self.k2:
                out.append(((-K) % m) if a_large else ((self.c * 2 ** (a + 9) - K) % m))
            else:
                out.append((self.c * int(t2[(a + 9) % self.E]) - K) % m)
        return out
    def run(self, K, a_list, a_large=True, keep=50, probe=None):
        self.probe_hit = None
        E = self.E; total = 0; found = []; self.pairs = set(); self.alive_a = []
        for a in a_list:
            L = self.lhs(a, K, a_large)
            Hq = np.zeros(E * E, dtype=np.uint64)
            for Lm, P, key, m in zip(L, self.P, self.KEY, self.lens):
                Hq += ((Lm - P.astype(np.int64)) % m).astype(np.uint64) * key
            lo = np.searchsorted(self.Hs, Hq, 'left'); hi = np.searchsorted(self.Hs, Hq, 'right')
            cnt = hi - lo; s = int(cnt.sum()); total += s
            if probe is not None and probe[0] == a % E:
                i = probe[1] * E + probe[2]; j = probe[3] * E + probe[4]
                self.probe_hit = bool(cnt[i] > 0 and Hq[i] == self.H[j])
            if keep == 0: continue
            nz = np.nonzero(cnt)[0]; self.pairs.update(nz.tolist())
            if s: self.alive_a.append(a)
            if s and len(found) < keep:
                for i in np.nonzero(cnt)[0][:keep]:
                    a3, c1 = divmod(int(i), E)
                    for j in np.nonzero(self.H == Hq[i])[0][:4]:
                        a4, c2 = divmod(int(j), E); found.append((a % E, a3, c1, a4, c2))
        return total, found
    def exact_check(self, K, t, a_large=True):
        a, a3, c1, a4, c2 = t
        for m, t2, t3 in zip(self.lens, self.T2, self.T3):
            if self.k2 >= 1 and m == 1 << self.k2: l = (-K) % m if a_large else (self.c * 2 ** (a + 9) - K) % m
            else: l = (self.c * int(t2[(a + 9) % self.E]) - K) % m
            r = (int(t3[a3]) * (int(t3[c1]) - 1) + int(t3[a4]) * (int(t3[c2]) - 1)) % m
            if l != r: return False
        return True
if __name__ == '__main__':
    mode, E, PMAX = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); TAG = f'full_{mode}_E{E}' + ('_k' + sys.argv[4] if mode == 'depth' else '')
    out = []
    def say(*a):
        s = ' '.join(map(str, a)); print(s, flush=True); out.append(s)
    t0 = time.time(); S = Sieve(E, PMAX) if mode in ('real', 'anchor', 'planted') else None
    if S: say(f'# {mode}: E = {E}; lens primes {S.primes}; 2-adic lens mod 2^{S.k2}; build {S.build:.1f}s')
    g = int(np.gcd(E, 2 * 3 ** 6))
    if mode == 'real':
        al = list(range(0, E, g))
        if E % 768 == 0 and E > 768:
            al = [a for a in al if a % 768 in (0, 384)]
            say(f'  a prefiltered by the E = 768 verdict (a = 0 or 384 mod 768; every E = 768 lens is also an E lens): {len(al)} residues')
        tot, found = S.run(512, al)
        ok = all(S.exact_check(512, t) for t in found)
        say(f'real ghost, a = 0 mod {g}, all (a3, c1, a4, c2) mod E: surviving tuples {tot}; exact re-check of found tuples {ok}; first {found[:6]}')
        pr = sorted(S.pairs); say(f'surviving a residues mod E: {len(S.alive_a)} {S.alive_a[:20]}')
        say(f'surviving (a3 mod E, c1 mod E) classes: {len(pr)} of {E*E} (fraction {len(pr)/E/E:.5f})')
        c1s = sorted(set(i % E for i in pr)); say(f'  c1 residues that occur: {len(c1s)}; v2 profile of c1 residues: ' + str({k: sum(1 for c in c1s if (v(c, 2) if c else 99) == k) for k in sorted(set((v(c, 2) if c else 99) for c in c1s))}))
        json.dump(pr, open(f'/mnt/project-files/r4ghost337/raw/{TAG}_pairs.json', 'w'))
    elif mode == 'anchor':
        tup = (0, 7, 0, 9, 0)      # the true 2^8 world: a = 0, both pairs vanish at every lens when c1 = c2 = 0 mod E
        tot, found = S.run(512, [0], a_large=False, keep=0, probe=tup)
        say(f'anchor world (a = 0 exactly, 2-adic left side honest = 2^9 - 512 = 0): surviving tuples {tot} (must be > 0); anchor tuple {tup} found by the sieve: {S.probe_hit}')
    elif mode == 'planted':
        seed, cnt = int(sys.argv[4]), int(sys.argv[5]); random.seed(seed); good = 0
        for i in range(cnt):
            a3 = random.randint(7, 60); c1 = random.randint(1, 60); a4 = a3 + c1 + random.randint(1, 60); c2 = random.randint(1, 60)
            Q = 3 ** a3 * (3 ** c1 - 1) + 3 ** a4 * (3 ** c2 - 1)
            a = random.randint(S.k2, 400)
            K = 2 ** (a + 9) - Q          # a genuine identity 2^(a+9) - K = two pairs, with a + 9 >= k
            tup = (a % E, a3 % E, c1 % E, a4 % E, c2 % E)
            assert S.exact_check(K, tup)
            tot, found = S.run(K, [a % E], keep=0, probe=tup)
            good += bool(S.probe_hit)
        say(f'planted identities (K replaced so the equation is TRUE at a known tuple, a + 9 >= k): planted tuple found by the sieve {good}/{cnt}')
    if mode == 'depth':        # lens switch-off: 2-adic depth k (0 = no 2-adic lens), a in {0, 384} only (the classes the depth-10 lens at E = 768 leaves)
        k = int(sys.argv[4]); S = Sieve(E, PMAX, k2=k); al = [0, 384]
        tot, found = S.run(512, al)
        say(f'2-adic lens depth {k} ({"off" if k == 0 else "mod 2^%d" % k}), E = {E}: surviving tuples {tot}; a residues alive {len(S.alive_a)}; sample {found[:3]}')
    if mode == 'planted2423':  # true 4-run solutions of 2423 * 2^m: top two runs as the pairs, the rest as K
        for m_ in (11, 13):
            x = 2 * 2423 * 2 ** m_; tr = []; y = x // 2
            while y: tr.append(y % 3); y //= 3
            runs = []; i = 0
            while i < len(tr):
                if tr[i] == 1:
                    j = i
                    while j < len(tr) and tr[j] == 1: j += 1
                    runs.append((i, j)); i = j
                else: i += 1
            assert all(t in (0, 1) for t in tr)
            (a3, b3), (a4, b4) = runs[-2], runs[-1]
            K = x - (3 ** b3 - 3 ** a3) - (3 ** b4 - 3 ** a4)       # x = 2423 * 2^(m+1) = K + pair + pair
            S2 = Sieve(E, PMAX, mult=2423); a = m_ + 1 - 9                 # 2423 * 2^(a+9) - K = two pairs
            tup = (a % E, a3 % E, (b3 - a3) % E, a4 % E, (b4 - a4) % E)
            assert S2.exact_check(K, tup, a_large=(a + 9 >= S2.k2))
            tot, found = S2.run(K, [a % E], a_large=(a + 9 >= S2.k2), keep=0, probe=tup)
            say(f'planted 2423*2^{m_}: runs {runs}; pairs (a3,b3,a4,b4) = {(a3, b3, a4, b4)}, K = {K}, a + 9 = {a + 9} >= {S2.k2}: planted tuple found by the sieve: {S2.probe_hit}  (survivors in its a class {tot})')
    say(f'[{time.time() - t0:.1f}s]')
    open(f'/mnt/project-files/r4ghost337/raw/{TAG}.txt', 'w').write('\n'.join(out) + '\n')
