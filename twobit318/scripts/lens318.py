"""Build 318 lens engine (written from scratch): exclude solutions of
        2^j = C + sum_{r=1}^{w} 3^{a_r},   0 <= a_1 < ... < a_w,   j >= JMIN (>= 6)
for a FIXED integer C (C = -1: two-bit odd weight with i = 0;  C = -2^i: two-bit even weight with i fixed).
Tree over 3-adic levels: leaf (k, E) = 'the exponents <= k are exactly E'.  T = C + sum_E 3^a.
  * 3-adic pin:   2^j = T (mod 3^(k+1))  ->  j = j0 (mod N), N = 2*3^k   (2 is a primitive root mod 3^(k+1)); T = 0 mod 3 -> dead.
  * 2-adic pin:   j >= 6  ->  S := sum_free 3^x = -T (mod 64)            (3^x mod 64 depends on x mod 16)
  * pinned primes G (ord_G(2) | N, ord_G(3) | 144): 2^j mod G known exactly -> S = 2^j0 - T (mod G)
    => meet-in-the-middle over multisets of residues x mod 144 of the r = w - |E| free exponents (relaxation: distinctness
       and x > k are dropped, so every true solution survives).
  * coset primes G (ord_G(3) | 144, then | 432 after lifting x -> x + 144 v): 2^j in 2^j0 <2^g>, g = gcd(N, ord_G(2)),
    so V = T + S must satisfy (V 2^-j0)^(ord_G(2)/g) = 1 (mod G).
  Dead leaf = no residue tuple survives.  Alive leaf with k < KMAX -> children (k+1, E), (k+1, E + {k+1}).
  r = 0 leaves: direct check that T is a power of 2 with exponent >= JMIN.
usage (module): Lens(C, w, JMIN).run(k0, KMAX, budget)"""
import sys, json, time, itertools
from math import gcd
from sympy.ntheory import discrete_log
CAT = '/mnt/project-files/cosetsieve311/raw/P0_catalog.json'
def load_primes():
    d = json.load(open(CAT)); out = []
    for key, v in d.items():
        for p in (v.get('primes') if isinstance(v, dict) else v) or []:
            if isinstance(p, dict) and p.get('G') and p['G'] > 3 and 'o2' in p:
                out.append((int(p['G']), int(p['o3']), int(p['o2'])))
    return sorted(set(out))
class Lens:
    def __init__(self, C, w, JMIN, log=print):
        assert JMIN >= 6
        self.C, self.w, self.JMIN, self.log = C, w, JMIN, log
        P = load_primes()
        assert all(pow(3, o3, G) == 1 and pow(2, o2, G) == 1 for G, o3, o2 in P)
        self.P144 = [(G, o3, o2) for G, o3, o2 in P if 144 % o3 == 0]
        self.P432 = [(G, o3, o2) for G, o3, o2 in P if 432 % o3 == 0 and 144 % o3 != 0]
        self.cert = []; self.open = []; self.sols = []
    def classes(self, k, E):
        T = self.C + sum(3 ** a for a in E); m = 3 ** (k + 1)
        if T % 3 == 0: return T, None
        j0 = discrete_log(m, T % m, 2); return T, j0 % (2 * 3 ** k)
    def survivors(self, k, E, T, j0, cap=10 ** 6):
        r = self.w - len(E); N = 2 * 3 ** k
        pinned = [(G, o3, o2) for G, o3, o2 in self.P144 if N % o2 == 0]
        coset = [(G, o3, o2) for G, o3, o2 in self.P144 if N % o2 != 0]
        Mod = 64
        for G, _, _ in pinned: Mod *= G
        tgt = {64: (-T) % 64}
        for G, _, o2 in pinned: tgt[G] = (pow(2, j0 % o2, G) - T) % G
        # CRT target for S mod Mod
        t = 0
        for q, v in tgt.items():
            Mq = Mod // q; t = (t + v * Mq * pow(Mq, -1, q)) % Mod
        p3 = [pow(3, x, Mod) for x in range(144)]
        res = []
        if r == 0: return None
        h1 = r // 2; h2 = r - h1
        def msets(n):  # nondecreasing tuples of length n
            return itertools.combinations_with_replacement(range(144), n)
        table = {}
        for a in msets(h1):
            s = sum(p3[x] for x in a) % Mod
            table.setdefault(s, []).append(a)
        for b in msets(h2):
            s = sum(p3[x] for x in b) % Mod
            for a in table.get((t - s) % Mod, ()):
                if h1 and a[-1] > b[0]: continue      # canonical: a before b in sorted order
                res.append(a + b)
                if len(res) > cap: return 'CAP'
        # coset primes, then lift to 432
        alive = []
        inv = {G: pow(pow(2, j0 % o2, G), -1, G) for G, _, o2 in self.P144 + self.P432}
        def ok(G, o2, xs):
            V = (T + sum(pow(3, x, G) for x in xs)) % G
            if V == 0: return False
            g = gcd(N, o2); return pow(V * inv[G] % G, o2 // g, G) == 1
        for xs in res:
            if not all(ok(G, o2, xs) for G, _, o2 in coset): continue
            for vv in itertools.product(range(3), repeat=r):
                ys = [x + 144 * v for x, v in zip(xs, vv)]
                if all(ok(G, o2, ys) for G, _, o2 in self.P432): alive.append(ys); break
        return dict(base=len(res), alive=len(alive), sample=alive[:3])
    def leaf(self, k, E):
        r = self.w - len(E)
        T, j0 = self.classes(k, E)
        if r == 0:
            sol = T > 0 and T & (T - 1) == 0 and T.bit_length() - 1 >= self.JMIN
            if sol: self.sols.append((T.bit_length() - 1, list(E)))
            return True, dict(direct=True, T=T, solution=sol)
        if j0 is None: return True, dict(mod3=True)
        st = self.survivors(k, E, T, j0)
        if st == 'CAP': return False, dict(cap=True)
        return st['alive'] == 0, st
    def run(self, k0, KMAX, budget):
        t0 = time.time(); todo = []
        for n in range(0, self.w + 1):
            for E in itertools.combinations(range(k0 + 1), n): todo.append((k0, E))
        while todo:
            k, E = todo.pop()
            if time.time() - t0 > budget: self.open.append((k, list(E))); continue
            dead, st = self.leaf(k, E)
            if dead: self.cert.append(dict(k=k, E=list(E), st={a: b for a, b in st.items() if a != 'sample'})); continue
            if k >= KMAX: self.open.append((k, list(E))); self.log(f'  OPEN {k} {list(E)} {st}'); continue
            todo.append((k + 1, E))
            if len(E) < self.w: todo.append((k + 1, E + (k + 1,)))
        return dict(cert=len(self.cert), open=self.open, sols=self.sols, secs=round(time.time() - t0, 1))
