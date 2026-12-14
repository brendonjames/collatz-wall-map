"""Build 285 E3: base-5 {0,1} control for #406-type sieves, and cyclotomic sumset ghosts."""
import sys, os, math, time, itertools, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mitm285 import MEngine, harvest, vp, mult_order
import numpy as np
RAW = os.path.join(HERE, '..', 'raw')
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)

def digits(x, b):
    out = []
    while x: out.append(x % b); x //= b
    return out

def dlog2_Badic(target, R, B):
    """n mod ord_{B^R}(2) with 2^n = target mod B^R (2 must generate; checked)."""
    m = B ** R; o = mult_order(2, m) if False else None
    # order of 2 mod B^R by brute (B^R small)
    x = 2 % m; o = 1
    while x != 1: x = x * 2 % m; o += 1
    sols = [n for n in range(o) if pow(2, n, m) == target % m]
    return sols, o

class BEngine(MEngine):
    """MEngine with B-adic level pinning (B = 5): n mod ord_{5^(k+1)}(2) = 4*5^k is pinned by the pattern."""
    def targets(self, K, k, c=1):
        B = self.base; R = k + 1
        sols, o = dlog2_Badic(K * pow(c, -1, B ** R) % B ** R, R, B)
        P_ = [(l, self.pool[l][0]) for l in self.primes]
        A2 = max([vp(o2, 2) for _, o2 in P_] + [1])
        out = set()
        for n3 in sols:
            for t2 in range(2 ** A2):
                if t2 % (2 ** min(A2, vp(o, 2))) != n3 % (2 ** min(A2, vp(o, 2))): continue
                res = []
                for (M, first) in ((self.M1, True), (self.M2, False)):
                    r_, m = 0, 1
                    for (l, o2) in P_:
                        if M % l: continue
                        a, b = vp(o2, 2), vp(o2, B)
                        assert o2 == 2 ** a * B ** b and b <= k
                        cands = [x for x in range(o2) if x % (2 ** a) == t2 % (2 ** a) and x % (B ** b) == n3 % (B ** b)]
                        if not cands: res = None; break
                        tl = (c * pow(2, cands[0], l) - K) % l
                        r_ = r_ + m * ((tl - r_) * pow(m, -1, l) % l); m *= l
                    if res is None: break
                    if first and self.J:
                        q = 2 ** self.J; tq = (-K) % q
                        r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
                    res.append(r_ % M)
                if res is not None: out.add(tuple(res))
        return sorted(out)

def base5():
    P('=== E3.1 base-5 {0,1} control ===')
    t = time.time()
    C5 = [n for n in range(5001) if all(d < 2 for d in digits(1 << n, 5))]
    P(f'  exhaustive n <= 5000: 2^n has only base-5 digits 0/1 exactly for n = {C5} ({time.time() - t:.1f}s).')
    P('  Mod-4 parity (PROVED): 5 = 1 mod 4, so f(5) = f(1) = w (mod 4). For n >= 2, 2^n = 0 mod 4 forces w = 0 mod 4.')
    P('  So weights 2 and 6 (and every w = 2 mod 4, and every odd w) are dead for n >= 2 at once; n = 1 (2 = 2_5) has digit 2.')
    P('  Mod 8: 5^a = 1 (a even) or 5 (a odd), so with o odd exponents, w + 4o = 0 mod 8 for n >= 3: at w = 4, o is odd.')
    pool = harvest(2 * 10 ** 6, base=5)
    P(f'  prime pool: {len(pool)} primes <= 2e6 with ord_l(2) = 2^a 5^b; first ones: '
      + ', '.join(f'{l} ({o2},{o5})' for l, (o2, o5) in sorted(pool.items())[:14]))
    LS = sorted({l for l in [4, 5, 8, 10, 16, 20, 25, 40, 50, 80, 100, 125, 200, 250, 400, 500, 625, 1000, 1250]})
    rows = []
    def menu(k, r):
        out = []
        for L in LS:
            Pl = sorted(l for l, (o2, o5) in pool.items() if L % o5 == 0 and vp(o2, 5) <= k)
            if not Pl: continue
            J = 2 + vp(L, 2) if vp(L, 2) >= 1 else 0
            while True:
                try: e = BEngine(Pl, J, L, pool, base=5); break
                except ValueError: Pl = Pl[:-1]
            if r and math.comb(L + (r + 1) // 2 - 1, (r + 1) // 2) > 2 * 10 ** 7: continue
            out.append((math.comb(L + r - 1, r) if r else 1, L, tuple(Pl), J))
        out.sort(); return out
    def solve(W, E, k, depth=0):
        K = 1 + sum(5 ** e for e in E); r = W - 1 - len(E)
        if r < 0: return True
        for cost, L, Pl, J in menu(k, r):
            e = BEngine(list(Pl), J, L, pool, base=5)
            if e.alive(K, r, k) == 0:
                rows.append(dict(W=W, k=k, E=list(E), primes=list(Pl), J=J, L=L, bits=e.bits()))
                P(f'  {"  " * depth}w={W} DEAD level {k} {E} free {r}: L={L} J={J} primes {list(Pl)} M~2^{e.bits()}')
                return True
        if k >= 6:
            P(f'  {"  " * depth}w={W} OPEN level {k} {E} free {r}'); return False
        P(f'  {"  " * depth}w={W} refine level {k} {E} free {r}')
        ok1 = solve(W, E, k + 1, depth + 1)
        ok2 = solve(W, E + (k + 1,), k + 1, depth + 1) if len(E) < W - 1 else True
        return ok1 and ok2
    res = {}
    for W in (2, 4, 6):
        ok = True
        for j in range(0, W):
            for E in itertools.combinations(range(1, 2), j):
                ok &= solve(W, E, 1)
        res[W] = ok
        P(f'  weight {W} in base 5: {"ALL PATTERNS DEAD (sieve alone, no parity used)" if ok else "OPEN"}')
    # planted control: c * 2^n = 1 + three powers of 5 with small c must survive their pattern rows
    planted = []
    for c in range(1, 3000, 2):
        if c % 5 == 0: continue
        for n in range(3, 30):
            d = digits(c * 2 ** n, 5)
            if all(x < 2 for x in d) and sum(d) == 4 and d[0] == 1: planted.append((c, n, [i for i, x in enumerate(d) if x][1:]))
    tested = 0
    for c, n, A in planted[:40]:
        for row in rows:
            if row['W'] != 4: continue
            k = row['k']; E = tuple(a for a in A if a <= k)
            if E != tuple(row['E']) or n < row['J']: continue
            e = BEngine(row['primes'], row['J'], row['L'], pool, base=5)
            assert e.alive(1 + sum(5 ** x for x in E), 3 - len(E), k, c=c) > 0, (c, n, A, row)
            tested += 1; break
    P(f'  planted control: {len(planted)} solutions of c 2^n = 1 + three powers of 5 (c < 3000, n < 30); {tested} row tests, all survive.')
    json.dump(rows, open(os.path.join(RAW, 'E3_base5_cert.json'), 'w'), indent=1)
    return res

def ghosts():
    P('')
    P('=== E3.2 cyclotomic sumset ghosts ===')
    P('Lemma (PROVED). If p is a prime dividing o = ord_l(3) and s = o/p, then w = 3^s is a primitive p-th root of 1 mod l and')
    P('  3^e + 3^(e+s) + ... + 3^(e+(p-1)s) = 3^e (w^p - 1)/(w - 1) = 0 (mod l). So any p free exponents in that')
    P('  progression cancel mod l, and the r-fold sumset mod l contains the (r-p)-fold one.')
    P('Lemma (parity shield, PROVED). No such p-tuple vanishes mod 2^J for J >= 3: for odd p the sum is p odd numbers, so odd;')
    P('  for p = 2, 1 + 3^s = 0 mod 8 would need 3^s = -1 = 7 mod 8, but powers of 3 are 1 or 3 mod 8. So a ghost can never')
    P('  be TOTAL in a sieve that carries 2^J (J >= 3): it is 0 at l and something nonzero at 2^J.')
    P('Lemma (even-shift invisibility, PROVED). If 2^(J-2) divides s, then 3^s = 1 mod 2^J and the p-tuple is p 3^e mod 2^J.')
    P('  For p = 3 that is 3^(e+1): the triple looks EXACTLY like one free term to the 2-adic filter (and to every other prime')
    P('  l\' with 3^s = 1 mod l\'), while it is 0 at l. That is the mod-487 ghost: s = 162 is even, 3^162 = 1 mod 8.')
    P('  For p = 2 (s = o/2): 1 + 3^s = 2 mod 4 if s even, 4 mod 8 if s odd, so the pair is never a single power of 3 mod 2^J.')
    pool = harvest(5 * 10 ** 6)
    rows = []
    certprimes = set()
    for f in ('w6_cert285.json', 'w8_cert285.json', 'w10_cert285.json'):
        pth = os.path.join(RAW, f)
        if os.path.exists(pth):
            d = json.load(open(pth))
            for row in d['cert']:
                certprimes.update(row['primes']); certprimes.update(row.get('extras', []))
    P(f'  primes appearing in the w = 6, 8, 10 certificates: {sorted(certprimes)}')
    P('  prime   ord2   ord3   p | ord3: step s = ord3/p (v2(s)); ghost type at the 2-adic place (J = 3)')
    for l in sorted(certprimes | {487, 139969, 17497, 52489, 1459, 2917}):
        o2, o3 = pool[l]
        items = []
        for p in sorted(q for q in (2, 3, 5, 7, 11, 13) if o3 % q == 0):
            s = o3 // p
            w = pow(3, s, l)
            assert sum(pow(w, j, l) for j in range(p)) % l == 0
            if p == 2: typ = 'pair = 2 mod 4 (s even)' if s % 2 == 0 else 'pair = 4 mod 8 (s odd)'
            elif s % 2 == 0: typ = f'{p}-tuple = {p}*3^e mod 2^{vp(s, 2) + 2}' + (' = 3^(e+1): INVISIBLE' if p == 3 else '')
            else: typ = f'{p}-tuple = 3^e(1+3+9..) visible'
            items.append(f'p={p}: s={s} (v2={vp(s, 2)}), {typ}')
        P(f'  {l:6d} {o2:6d} {o3:6d}   ' + '; '.join(items))
        rows.append((l, o2, o3, items))
    P('  Reading: every prime with 3 | ord3 and an even step carries an invisible cube-root ghost. 487 is the famous one')
    P('  (s = 162): its triples hide from 2^J and from every base prime with ord3 | 162, so in E2 adding 487 alone never')
    P('  killed the w = 8 anchor survivor, and 139969 (ord3 = 972, step 324 for p = 3, but 2-adic order 5832 = 8*729 pins')
    P('  n to 6 more trits) did.')
    # demonstrate on the w=8 tail survivor
    return rows

if __name__ == '__main__':
    base5(); ghosts()
    open(os.path.join(RAW, 'E3.txt'), 'w').write('\n'.join(OUT) + '\n')
