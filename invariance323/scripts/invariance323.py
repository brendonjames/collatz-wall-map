"""Build 323: every x2^W-invariant base-6 window sum vanishes (all radii r, all W).
Standard library only.  python3 -I invariance323.py MODE   (MODE in P0 PAIRS LEMMAC REPLAY RANK CTRL ALL)
Window sums: Psi(x) = sum over positions j of w(window of length r starting at j) in the zero-padded base-B digits of x,
with w(0^r) = 0.  'radius r' = window length r, as in Build 312."""
import sys, random, math
from fractions import Fraction
P = (1 << 61) - 1
def say(*a):
    print(*a, flush=True)

def digits(x, B):
    d = []
    while x: d.append(x % B); x //= B
    return d
def counts(x, B, r):
    """window counts of zero-padded x as a dict {window index: count}; window index = sum d_i B^i over the r cells."""
    d = [0] * (r - 1) + digits(x, B) + [0] * (r - 1)
    c = {}
    for j in range(len(d) - r + 1):
        k = 0
        for i in range(r): k = k * B + d[j + i]
        if k: c[k] = c.get(k, 0) + 1
    return c
def psi(x, w, B, r):
    return sum(w[k] * v for k, v in counts(x, B, r).items())
def diffrow(x, y, B, r):
    """count(x) - count(y) as a dict"""
    a = counts(x, B, r); b = counts(y, B, r)
    for k, v in b.items(): a[k] = a.get(k, 0) - v
    return {k: v for k, v in a.items() if v}
def cyc_counts(b, L, B, r):
    d = [(b // B**i) % B for i in range(L)]
    c = {}
    for j in range(L):
        k = 0
        for i in range(r): k = k * B + d[(j + i) % L]
        if k: c[k] = c.get(k, 0) + 1
    return c

class RankMod:
    """incremental row reduction mod P; rows are dicts col -> int"""
    def __init__(self): self.piv = {}; self.rank = 0
    def add(self, row):
        row = {k: v % P for k, v in row.items() if v % P}
        while row:
            c = max(row)
            if c not in self.piv:
                inv = pow(row[c], P - 2, P)
                self.piv[c] = {k: v * inv % P for k, v in row.items()}; self.rank += 1; return True
            f = row[c]; pr = self.piv[c]
            for k, v in pr.items():
                nv = (row.get(k, 0) - f * v) % P
                if nv: row[k] = nv
                else: row.pop(k, None)
        return False

def target_rank(B, r):   # dimension of window weights modulo telescoping (cycle space minus the 0-loop)
    return B**r - B**(r - 1)

# ---------------------------------------------------------------- P0
def mode_P0():
    say('# P0.1  base-4 commensurable control')
    rnd = random.Random(4)
    for r in (1, 2, 3):
        w = {k: rnd.randint(-9, 9) for k in range(1, 4**r)}
        bad = sum(1 for x in range(1, 20001) if psi(4 * x, w, 4, r) != psi(x, w, 4, r))
        say(f'  base 4, W = 2 (x4 = append a 0 digit), r = {r}: random integer weights, Psi(4x) = Psi(x) fails on {bad} of 20000 x')
        R = RankMod()
        for x in range(1, 3000): R.add(diffrow(4 * x, x, 4, r))
        say(f'    rank of the constraints Psi(4x) - Psi(x) = 0: {R.rank}  (so all {4**r - 1} weights stay free)')
    for W in (1, 3, 5):
        for r in (1, 2):
            R = RankMod()
            for x in range(1, 4000): R.add(diffrow(2**W * x, x, 4, r))
            say(f'  base 4, W = {W} (odd: x2^W = x2 then whole-cell shifts), r = {r}: constraint rank {R.rank} of {target_rank(4, r)} -> {target_rank(4, r) - R.rank} independent invariants survive')
    pop = {1: 1, 2: 1, 3: 2}
    bad = sum(1 for x in range(1, 200001) if psi(2 * x, pop, 4, 1) != psi(x, pop, 4, 1))
    say(f'  explicit survivor at W odd: w(d) = number of 1-bits of d (binary weight). Psi(2x) = Psi(x) fails on {bad} of 200000 x')
    say('# P0.2  x2^W invariance forces x3^W invariance (Psi(3^W x) = Psi(2^W 3^W x) = Psi(6^W x) = Psi(x)); ranks and block lengths')
    for r in (1, 2, 3):
        for W in (4, 12):
            Rint = RankMod(); Rboth = RankMod(); X = 0
            while Rint.rank < target_rank(6, r) and X < 200000:
                X += 1; Rint.add(diffrow(2**W * X, X, 6, r))
            for x in range(1, X + 1):
                Rboth.add(diffrow(2**W * x, x, 6, r)); Rboth.add(diffrow(3**W * x, x, 6, r))
            Rc = RankMod(); Lneed = None
            for L in range(1, 9 if r < 3 else 8):
                N = 6**L - 1
                for b in range(1, N):
                    a = cyc_counts(b, L, 6, r); c = cyc_counts(pow(2, W, N) * b % N, L, 6, r)
                    for k, v in a.items(): c[k] = c.get(k, 0) - v
                    Rc.add(c)
                if Rc.rank == target_rank(6, r) and Lneed is None: Lneed = L
                if Lneed: break
            say(f'  r = {r}, W = {W:2d}: integer constraints reach rank {Rint.rank}/{target_rank(6, r)} by x <= {X}; with x3^W too: {Rboth.rank}; '
                f'cyclic blocks reach full rank at L = {Lneed} (rank {Rc.rank})')

# ---------------------------------------------------------------- the close-power pairs
def upper_semiconvergents(K=40):
    """fractions a/b > log3/log2 that are best one-sided approximations from above (semiconvergents), in increasing a.
    Any a with 0 < a log2 - b log3 smaller than for every smaller a is one of these."""
    from decimal import Decimal, getcontext
    getcontext().prec = 120
    x = Decimal(3).ln() / Decimal(2).ln()
    cf = []; y = x
    for _ in range(K):
        q = int(y); cf.append(q); y = 1 / (y - q)
    out = []
    h0, h1, k0, k1 = 1, cf[0], 0, 1          # convergents h/k
    for i in range(1, K):
        for t in range(1, cf[i] + 1):        # semiconvergents (t h1 + h0)/(t k1 + k0)
            h, k = t * h1 + h0, t * k1 + k0
            if Decimal(h) / Decimal(k) > x: out.append((h, k))
        h0, h1, k0, k1 = h1, cf[i] * h1 + h0, k1, cf[i] * k1 + k0
    return sorted(set(out))
_SEMI = None
def find_pair(r, W, amax=None):
    """least a >= 1 (b = its partner): 0 < 2^(aW) - 3^(bW) <= 3^(bW) / 6^(2r-1),
    i.e. 0 < W (a log2 - b log3) <= log(1 + 6^(1-2r)).  Searched over one-sided best approximations (complete for 'least a'),
    checked with 120-digit logs and a margin, and with exact integers whenever aW <= 40000."""
    global _SEMI
    from decimal import Decimal, getcontext
    getcontext().prec = 120
    if _SEMI is None: _SEMI = upper_semiconvergents()
    L2, L3 = Decimal(2).ln(), Decimal(3).ln()
    lim = (1 + Decimal(6) ** (1 - 2 * r)).ln()
    for a, b in _SEMI:
        T = W * (a * L2 - b * L3)
        if 0 < T <= lim:
            assert lim - T > Decimal(10) ** -100 and T > Decimal(10) ** -100
            M, Mp = a * W, b * W; exact = None
            if M <= 40000:
                D = (1 << M) - 3**Mp; exact = D > 0 and 6**(2 * r - 1) * D <= 3**Mp and D % 2 == 1 and D % 3 != 0
                assert exact
            return a, b, M, Mp, exact
    return None
def mode_PAIRS():
    say("# PAIRS: for each (r, W), the least pair M = aW, M' = bW with 0 < D = 2^M - 3^M' <= 3^M' / 6^(2r-1)")
    say("#   then Lemma B gives period D on [0, B), B = 3^M'/6^(r-1) >= 6^r D, and Lemma C gives Psi = 0 on [0, B)")
    for r in range(1, 7):
        row = []; nex = 0
        for W in range(1, 121):
            p = find_pair(r, W)
            assert p is not None, (r, W)
            a, b, M, Mp, ex = p
            nex += ex is True
            row.append((W, a, b, M))
        show = ', '.join(f'W={W}:(a={a},b={b})' for W, a, b, M in row[:6])
        say(f'  r = {r}: every W in 1..120 has a pair ({nex} confirmed with exact integers, the rest by 120-digit logs with margin); '
            f'first six {show}; largest 2-exponent M = {max(m for *_, m in row)}')
    say('#   infinitely many pairs: r = 1, W = 1, all a < 2000 that work:')
    got = []
    for a in range(1, 2000):
        b = int(a * math.log(2) / math.log(3)); D = (1 << a) - 3**b
        if b >= 1 and D > 0 and 6 * D <= 3**b: got.append((a, b))
    say('   ', got[:12], '...', len(got), 'pairs')
    a, b, M, Mp, ex = find_pair(1, 1)
    D = (1 << M) - 3**Mp
    say(f'  smallest instance: 2^{M} - 3^{Mp} = {D}; B = 3^{Mp} = {3**Mp}; 6 D = {6 * D} <= B')

# ---------------------------------------------------------------- Lemma C as a finite linear system
def lemmaC_kernel(D, r, drop=None):
    """unknowns v[0..Bn), Bn = 6^r D.  equations: v[0] = 0; v[n] = v[n-D]; v[6^r y] = v[y]; v[6^r y + 1] = v[y] + v[1].
    Returns dim of the solution space (0 means: only v = 0)."""
    Bn = 6**r * D; R = RankMod()
    R.add({0: 1})
    if drop != 'period':
        for n in range(D, Bn): R.add({n: 1, n - D: -1})
    for y in range(Bn):
        if 6**r * y < Bn and y and drop != 'shift': R.add({6**r * y: 1, y: -1})
        n = 6**r * y + 1
        if n < Bn and drop != 'plus1':
            row = {n: 1}; row[y] = row.get(y, 0) - 1; row[1] = row.get(1, 0) - 1
            R.add({k: v for k, v in row.items() if v})
    return Bn - R.rank
def mode_LEMMAC():
    say('# LEMMAC: the counting step, as an exact linear system on unknown values v[0..6^r D)')
    for r in (1, 2):
        for D in [d for d in range(1, 60 if r == 1 else 14) if d % 2 and d % 3]:
            k = lemmaC_kernel(D, r)
            assert k == 0, (r, D, k)
        say(f'  r = {r}: every D coprime to 6 below {60 if r == 1 else 14}: solution space = {{0}}')
    for drop in ('plus1', 'period'):
        say(f'  ablation, drop the {drop} equations (r = 1, D = 13): solution space dimension {lemmaC_kernel(13, 1, drop)}')

# ---------------------------------------------------------------- replay of the whole proof at r = 1, W = 1
def mode_REPLAY():
    say('# REPLAY (r = 1, W = 1): only the invariance instances the proof uses; their rank must be full (5)')
    r, W, B = 1, 1, 6
    a, b, M, Mp, _ = find_pair(r, W); D = (1 << M) - 3**Mp
    Bv = 3**Mp // 6**(r - 1)
    say(f'  pair: 2^{M} - 3^{Mp} = {D}; B = {Bv}; 6^r D = {6**r * D}')
    R = RankMod(); used = 0
    def inv2(x):            # Psi(2^W x) = Psi(x)
        nonlocal used; used += 1; R.add(diffrow(2**W * x, x, B, r))
    def inv3(x):            # Psi(3^W x) = Psi(x), from the instance at 3^W x plus the shift
        inv2(3**W * x)
    for m in range(0, Bv - D):
        z = 2**M + m        # Lemma A: Psi(2^M + m) -> Psi(3^M (2^M + m)) in M/W steps
        for j in range(M // W): inv3(3**(j * W) * z)
        z = 3**Mp + m + D   # Lemma A': Psi(3^M' + m') -> Psi(2^M' (3^M' + m'))
        for j in range(Mp // W): inv2(2**(j * W) * z)
    say(f'  {used} invariance instances; rank {R.rank} of {target_rank(B, r)}')
    assert R.rank == target_rank(B, r)

# ---------------------------------------------------------------- RANK: extend Build 312's table
def mode_RANK():
    say('# RANK: integer constraints Psi(2^W x) = Psi(x), x = 1, 2, ...: x needed to reach full rank')
    for r, Wmax in ((1, 80), (2, 80), (3, 80), (4, 6)):
        need = []
        for W in range(1, Wmax + 1):
            R = RankMod(); x = 0
            while R.rank < target_rank(6, r):
                x += 1; R.add(diffrow(2**W * x, x, 6, r))
                assert x < 4000000
            need.append(x)
        say(f'  r = {r}: full rank {target_rank(6, r)} for every W <= {Wmax}; largest x needed {max(need)} (at W = {need.index(max(need)) + 1})')

# ---------------------------------------------------------------- controls
def mode_CTRL():
    say('# CTRL')
    for Bs, q in ((10, 5), (14, 7)):
        for r in (1, 2):
            out = []
            for W in (1, 2, 3, 4, 6):
                R = RankMod(); x = 0
                while R.rank < target_rank(Bs, r) and x < 60000:
                    x += 1; R.add(diffrow(2**W * x, x, Bs, r))
                out.append(f'W={W}:{R.rank}')
            say(f'  base {Bs} = 2*{q} (proof applies, 2^M ~ {q}^M\'), r = {r}: rank {", ".join(out)} of {target_rank(Bs, r)}')
    for r in (1, 2):
        out = []
        for W in (1, 2, 3, 4):
            R = RankMod()
            for x in range(1, 20000): R.add(diffrow(2**W * x, x, 5, r))
            out.append(f'W={W}:{R.rank}')
        say(f'  base 5 (odd: no complementary factor, x2 has long carries), r = {r}: rank {", ".join(out)} of {target_rank(5, r)}')
    for Bs in (8, 16):
        R = RankMod()
        for x in range(1, 5000): R.add(diffrow(2 * x, x, Bs, 1))
        say(f'  base {Bs} (a power of 2), W = 1, r = 1: rank {R.rank} of {target_rank(Bs, 1)}; binary weight survives:',
            all(psi(2 * x, {d: bin(d).count("1") for d in range(1, Bs)}, Bs, 1) == psi(x, {d: bin(d).count("1") for d in range(1, Bs)}, Bs, 1) for x in range(1, 20000)))
    # gap additivity and shift, for random weights (unconditional facts F1, F2)
    rnd = random.Random(7); bad = 0
    for _ in range(3000):
        r = rnd.randint(1, 4); w = {k: rnd.randint(-5, 5) for k in range(1, 6**r)}
        y = rnd.randint(1, 10**8); K = rnd.randint(r, 30); z = rnd.randrange(0, 6**(K - r + 1))
        bad += psi(6**K * y + z, w, 6, r) != psi(y, w, 6, r) + psi(z, w, 6, r)
        bad += psi(6 * y, w, 6, r) != psi(y, w, 6, r)
    say(f'  F1 (shift) and F2 (gap additivity, z < 6^(K-r+1)) on 3000 random (w, y, z, K): {bad} failures')
    z = 6**3 * 1 + 1; zz = 6**3 * 1
    say(f'  F2 margin is sharp: r = 2, y = 1, z = 6^(K-r+1) = 6 at K = 2 shares a window: Psi(6^2+6) vs Psi(1)+Psi(6) with w(11)=1, others 0:',
        psi(36 + 6, {7: 1, **{k: 0 for k in range(1, 36) if k != 7}}, 6, 2), 'vs', 0)
    # 5x+1 has a positive cycle, so no strictly decreasing potential certifies it (the collapse cannot wrongly certify)
    x = 13; orb = [x]
    for _ in range(20):
        x = x // 2 if x % 2 == 0 else 5 * x + 1; orb.append(x)
        if x == 13: break
    say(f'  5x+1 positive cycle from 13: {orb}')

if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'ALL'
    for name in (['P0', 'PAIRS', 'LEMMAC', 'REPLAY', 'CTRL', 'RANK'] if m == 'ALL' else [m]):
        globals()['mode_' + name]()
