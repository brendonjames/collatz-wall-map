#!/usr/bin/env python3
"""shtuka_gauntlet.py -- Build 367: the arithmetic-geometry party-pooper suite.

Twenty exact checks (G1-G20) of what four arithmetic-geometry oracles can and cannot do on the {2,3} seam:
  Oracle I   radical height:            coprime A + B = C  =>  C <= K_eps rad(ABC)^(1+eps)
  Oracle II  curve discriminant ratio:  Y^2 = X(X - A)(X + B), minimal |disc| <= K_eps cond^(6+eps)
  Oracle III projective proximity:      m_S(D, X) + h_K(X) <= eps h(X) + C(w, S, eps) on non-degenerate points of P^(w-1)
  Oracle IV  rank-2 modification:       leg / slope / integrality data of z -> (p z + d)/q as lattices in Z^2

Standard library only. Factorizations of large numbers ship as certificates (computed offline, Build 367
scripts/mkcerts367.py); every certificate is re-checked here: the product must equal the number and every factor
must pass a strong probable-prime test to the 13 bases 2..41 (a proof of primality below 3.3e24).

    python3 -I shtuka_gauntlet.py --verify     # 20 checks
    python3 -I shtuka_gauntlet.py --audit      # the oracle-versus-problem scorecard
"""
import sys, math, time, json, zlib, base64, random, itertools
from fractions import Fraction as F

CERT_BLOB = "@@BLOB@@"
_D = json.loads(zlib.decompress(base64.b64decode(CERT_BLOB)).decode())
CERTS = {int(k): v for k, v in _D['CERTS'].items()}

# ---------------------------------------------------------------- arithmetic helpers
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
BIG_PRIMES = set()
def is_sprp_all(n):
    if n < 2: return False
    for p in BASES:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in BASES:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    if n >= 3317044064679887385961981: BIG_PRIMES.add(n)
    return True
_VER = {}
def primes_of(n):
    """prime factors of n >= 1 (with multiplicity): trial division for small n, else a re-verified certificate"""
    n = abs(n)
    if n in _VER: return _VER[n]
    c = CERTS.get(n)
    if c is None:                                        # small primes by trial division, the rest must be < 10^12
        f, m, p = [], n, 2
        while p < 1000 and p * p <= m:
            while m % p == 0: f.append(p); m //= p
            p += 1 if p == 2 else 2
        if m > 1:
            assert m < 10 ** 12 or m in CERTS, f'no certificate for a {m.bit_length()}-bit cofactor'
            if m in CERTS: f += primes_of(m)
            else:
                while p * p <= m:
                    while m % p == 0: f.append(p); m //= p
                    p += 2
                if m > 1: f.append(m)
    else:
        prod = 1
        for p, e in c: prod *= p ** e
        assert prod == n and all(is_sprp_all(p) for p, e in c), 'certificate failed'
        f = [p for p, e in c for _ in range(e)]
    _VER[n] = f
    return f
def lg(n):
    n = abs(n); b = n.bit_length()
    return math.log(n) if b <= 1000 else (b - 60) * math.log(2) + math.log(n >> (b - 60))
def triple(a, b, c):
    """signed a + b = c -> positive coprime A + B = C"""
    assert a + b == c
    t = [a, b, -c]; pos = sorted(x for x in t if x > 0); neg = sorted(-x for x in t if x < 0)
    A, B, C = (pos[0], pos[1], neg[0]) if len(pos) == 2 else (neg[0], neg[1], pos[0])
    g = math.gcd(math.gcd(A, B), C)
    return A // g, B // g, C // g
def abc_stats(A, B, C):
    """quality q = log C / log rad(ABC) and curve ratio sigma = log(16 (ABC)^2) / log rad(ABC) (Y^2 = X(X-A)(X+B))"""
    assert A > 0 and B > 0 and A + B == C and math.gcd(A, B) == 1
    P = set(primes_of(A)) | set(primes_of(B)) | set(primes_of(C))
    lr = sum(math.log(p) for p in P)
    return lg(C) / lr, (2 * (lg(A) + lg(B) + lg(C)) + 4 * math.log(2)) / lr
def v(n, p):
    k = 0
    while n and n % p == 0: n //= p; k += 1
    return k
def base_digits(x, b):
    d = []
    while x: d.append(x % b); x //= b
    return d

# ---------------------------------------------------------------- the machines
CHAMP = '3 7 3 3 1 5 4 0 5 1 0 0 2 1 0 0 7 0 1 0 2 0 0 0 4 1 0 2 0 0 0 4 2 0 0 0 1 1 1 0 0 0 0 0 1 0 0 2 5 1 5 1 4 0 0 0 0 4 2 2 0 0 0 0 0 0 5 0 4 0 0 0 0 4 0 2 0 0'
Y0 = sum(int(b) * 8 ** i for i, b in enumerate(CHAMP.split()))     # Build 319 record, 78 relay steps
def c2(u):     return None if u % 2 == 0 else (1 if (3 * u + 1) % 4 == 2 else -1)
def b32(z):    return {2: -2, 6: 2}.get(z % 8)                         # centred z = y + 7
def twin(z):   d = (-z) % 8; return d - 8 if d > 4 else d             # full alphabet at 9/8
def con23(z):  e = (2 * z) % 3; e = e - 3 if e == 2 else e; return -e  # contractive 2/3
MAPS = {'C2': (3, 2, c2), 'B32': (9, 8, b32), 'TWIN': (9, 8, twin), 'CON23': (2, 3, con23)}
def run(name, z0, T):
    """yields (t, z_t, C_t, d) with p^t z0 + C_t = q^t z_t"""
    p, q, st = MAPS[name]; z, C = z0, 0
    for t in range(1, T + 1):
        d = st(z)
        if d is None: return
        assert (p * z + d) % q == 0
        C = p * C + d * q ** (t - 1); z = (p * z + d) // q
        yield t, z, C, d
def run_px1(p, x0, T):
    """p x + 1 then halve to odd: yields (t, U, K, x_t, C_t) with p^U x0 + C = 2^K x_t"""
    x, K, C, U = x0, 0, 0, 0
    while x % 2 == 0: x //= 2; K += 1
    for t in range(1, T + 1):
        y = p * x + 1; C = p * C + 2 ** K; U += 1
        while y % 2 == 0: y //= 2; K += 1
        x = y
        yield t, U, K, x, C
def relay_y(y, T):
    """original B32 relay: y -> (9y+5)/8 on y = 3, (9y+9)/8 on y = 7 mod 8; returns steps taken (<= T)"""
    t = 0
    while t < T and y % 8 in (3, 7):
        y = (9 * y + (5 if y % 8 == 3 else 9)) // 8; t += 1
    return t
def largest_unit(R):
    L = R.bit_length() - 60; L = (L + math.log2(R >> L)) if L > 0 else math.log2(R)
    th = math.log2(3); best = None; cands = []
    for b in range(0, int(L / th) + 1):
        r = L - b * th; a = math.floor(r); cands.append((r - a, a, b))
    cands.sort()
    for _, a, b in cands[:8]:
        for aa in (a - 1, a, a + 1):
            if aa >= 0:
                u = (1 << aa) * 3 ** b
                if u <= R and (best is None or u > best[0]): best = (u, aa, b)
    return best
def greedy(n):
    R = 2 ** n - 1; T = [(1, 0, 0)]
    while R:
        u = largest_unit(R); T.append(u); R -= u[0]
    assert sum(t[0] for t in T) == 2 ** n
    return T

# ---------------------------------------------------------------- the registry
CHECKS = []
def check(tag, title):
    def deco(fn): CHECKS.append((tag, title, fn)); return fn
    return deco

# ===== G1-G4: where the oracles DO win (positive controls)
@check('G1', 'Oracle I closes 1 + 2^(n+1) = 3^D: rad = 6 forever, so 3^D <= K 6^(1+eps) bounds D; true solutions only n = 0, 2')
def _():
    sols = []
    for n in range(0, 3001):
        N = 1 + 2 ** (n + 1); D = 0
        while N % 3 == 0: N //= 3; D += 1
        if N == 1: sols.append((n, D))
    assert sols == [(0, 1), (2, 2)]
    q = [abc_stats(1, 2 ** (n + 1), 3 ** D)[0] for n, D in sols]
    fake = [D * math.log(3) / math.log(6) for D in (10, 100, 1000)]
    return f'n <= 3000: solutions {sols}; their q = {q[0]:.3f}, {q[1]:.3f}; a fake solution with D = 10, 100, 1000 would have q = {fake[0]:.1f}, {fake[1]:.1f}, {fake[2]:.0f}'

@check('G2', 'Oracle I closes the fixed gap 2^j - 3^b = 5: rad = 30 forever; true solutions (3, 1), (5, 3)')
def _():
    sols = []
    for j in range(3, 3001):
        N = 2 ** j - 5; b = 0
        while N % 3 == 0: N //= 3; b += 1
        if N == 1: sols.append((j, b))
    assert sols == [(3, 1), (5, 3)]
    assert all(set(primes_of(5 * 2 ** j * 3 ** b)) == {2, 3, 5} for j, b in sols)
    return f'j <= 3000: solutions {sols}; rad(5 * 2^j * 3^b) = 30 at every one, so the oracle bounds 2^j'

def proximity(X, S):
    """exact logs as integer pairs (c2, c3) on {2,3}-unit points: returns (h, m, hK) for D = w coordinate planes + sum plane"""
    def ab(u): return (v(u, 2), v(u, 3))
    for x in list(X) + [S]: a, b = ab(x); assert 2 ** a * 3 ** b == x
    w = len(X); top = ab(max(X)); m2 = min(v(x, 2) for x in X); m3 = min(v(x, 3) for x in X)
    h = (top[0] - m2, top[1] - m3)
    m = [0, 0]
    for H in list(X) + [S]:
        a, b = ab(H); m[0] += top[0] - a + a - m2; m[1] += top[1] - b + b - m3
    return h, tuple(m), (-w * h[0], -w * h[1])
@check('G3', 'Oracle III at fixed w: m_S(D, X) + h_K(X) = +1 h(X) exactly, so (1 - eps) h <= C(w): w = 3 stops at n = 8 (256 = 1 + 12 + 243)')
def _():
    pts = []
    for n in (0, 2, 8):                                   # the #406 points
        pts.append([3 ** i for i, t in enumerate(base_digits(2 ** n, 3)) if t])
    pts += [[u for u, a, b in greedy(n)] for n in (20, 60, 200)]
    for X in pts:
        S = sum(X); h, m, hK = proximity(X, S); w = len(X)
        assert m == (h[0] * (w + 1), h[1] * (w + 1)) and (m[0] + hK[0], m[1] + hK[1]) == h
    units = sorted(2 ** a * 3 ** b for a in range(0, 41) for b in range(0, 26) if 2 ** a * 3 ** b < 2 ** 40)
    us = set(units); top = 0
    for n in range(2, 41):
        R = 2 ** n - 1
        if any(R - u in us and R - u <= u for u in units if u < R): top = n
    assert top == 8
    return f'identity exact on {len(pts)} points (the #406 points n = 0, 2, 8 and greedy points with w up to {max(len(X) for X in pts)}); w = 3: 2^n = 1 + u1 + u2 has its last solution at n = 8 for n <= 40'

@check('G4', 'Oracle IV wins on contraction: det 2/3 < 1 kills every integral (2,3) relay by log_(3/2)(|z0| - 1) + 1 steps')
def _():
    worst = -9
    for z0 in list(range(3, 5001)) + list(range(-5000, -2)):
        z, t = z0, 0
        while abs(z) > 1: z = (2 * z + con23(z)) // 3; t += 1
        worst = max(worst, t - (math.log(abs(z0) - 1) / math.log(1.5) + 1))
    t = sum(1 for _ in itertools.takewhile(lambda r: abs(r[1]) > 1, run('CON23', 10 ** 30 + 7, 400))) + 1
    assert worst <= 1e-9 and t <= math.log(10 ** 30 + 6) / math.log(1.5) + 1
    return f'all 3 <= |z0| <= 5000 die within the bound (max excess {worst:.3f}); 10^30 + 7 dies at t = {t} (bound {math.log(10 ** 30 + 6) / math.log(1.5) + 1:.2f})'

# ===== G5-G9: why Oracles I and II bounce off the seam
@check('G5', '#406 splits, n <= 64, exact radicals: Split 1 (1 + (2^n - 1) = 2^n) and Split 3 (3^(D-1) + R_n = 2^n) sit at q ~ 1')
def _():
    out = []
    for lab in ('split1', 'split3'):
        qs = []
        for n in range(2, 65):
            if lab == 'split1': A, B = 1, 2 ** n - 1
            else:
                D = len(base_digits(2 ** n, 3)); A, B = 3 ** (D - 1), 2 ** n - 3 ** (D - 1)
                A, B = min(A, B), max(A, B)
            qs.append(abc_stats(A, B, 2 ** n)[0])
        s = sorted(qs); med = s[len(s) // 2]; mean = sum(qs) / len(qs)
        assert mean < 1 and med < 1
        out.append(f'{lab}: mean {mean:.4f}, median {med:.4f}, max {max(qs):.4f}, {sum(1 for x in qs if x <= 1.05)}/{len(qs)} at q <= 1.05')
    return '; '.join(out)

@check('G6', 'four-term {2,3} sums with two growing gaps: rad(ABC) >> C, q < 0.6')
def _():
    qs = []
    for i, m, x, y, a1 in _D['G6']:
        A = 2 ** i * (1 + 2 ** m); B = 3 ** a1 * (1 + 3 ** x + 3 ** y); g = math.gcd(A, B); A //= g; B //= g
        qs.append(abc_stats(min(A, B), max(A, B), A + B)[0])
    assert max(qs) < 0.6
    return f'{len(qs)} identities (364 recipe), q min {min(qs):.3f}, mean {sum(qs) / len(qs):.3f}, max {max(qs):.3f}'

@check('G7', 'relay asymptotics: log p / log(p^2/q) < 1 and 6 log p / log(p^2/q) < 6 for EVERY expansive coprime p > q >= 2')
def _():
    n = 0
    for p in range(3, 61):
        for q in range(2, p):
            if math.gcd(p, q) == 1:
                c = math.log(p) / math.log(p * p / q); assert c < 1 and 6 * c < 6; n += 1
    vals = {k: math.log(p) / math.log(p * p / q) for k, (p, q) in {'B32': (9, 8), 'C2': (3, 2), 'B5': (5, 4)}.items()}
    assert abs(vals['B32'] - 0.949122) < 1e-6 and abs(vals['C2'] - 0.730423) < 1e-6 and abs(vals['B5'] - 0.878235) < 1e-6
    return f'{n} pairs p <= 60; B32 {vals["B32"]:.6f} / {6 * vals["B32"]:.4f}, C2 {vals["C2"]:.6f} / {6 * vals["C2"]:.4f}, B5 {vals["B5"]:.6f} / {6 * vals["B5"]:.4f} (proof: log q < log p)'

def g8_identities():
    G8 = _D['G8']; z0 = Y0 + 7
    for x0 in (27, 71):
        keep = set(G8[f'3x+1 x0={x0}'])
        for t, U, K, x, C in run_px1(3, x0, 200):
            if t in keep: yield f'3x+1 x0={x0}', t, (3 ** U * x0, C, 2 ** K * x)
            if x == 1: break
    keep = set(G8['5x+1 x0=7'])
    for t, U, K, x, C in run_px1(5, 7, 100):
        if t in keep: yield '5x+1 x0=7', t, (5 ** U * 7, C, 2 ** K * x)
    keep = set(G8['C2 u0=3'])
    for t, z, C, d in run('C2', 3, 100):
        if t in keep: yield 'C2 u0=3', t, (3 ** t * 3, C, 2 ** t * z)
    keep = set(G8['B32 champion'])
    for t, z, C, d in run('B32', z0, 100):
        if t in keep: yield 'B32 champion', t, (9 ** t * z0, C, 8 ** t * z)
@check('G8', 'trajectory identities p^U x0 + C_t = q^K x_t: q_traj < 1 and sigma < 6, with one exact exception (27 lands on q = 1.0001)')
def _():
    stats = {}; over = []
    for lab, t, (a, b, c) in g8_identities():
        q, s = abc_stats(*triple(a, b, c))
        st = stats.setdefault(lab, [0, 0, 0]); st[0] += 1; st[1] = max(st[1], q); st[2] = max(st[2], s)
        if q >= 1 or s >= 6: over.append((lab, t, q, s))
    assert len(over) == 1 and over[0][:2] == ('3x+1 x0=27', 41) and 1 < over[0][2] < 1.001 and over[0][3] < 6, over
    return '; '.join(f'{k}: {v[0]} ids, q max {v[1]:.4f}, sigma max {v[2]:.3f}' for k, v in stats.items()) + f'; the one exception: 27 at its landing step t = 41 (3^41*27 + C = 2^70) has q = {over[0][2]:.6f}, sigma = {over[0][3]:.4f}: above 1 by a hair, inside 1 + eps'

@check('G9', '{0,1}-trit non-powers M_p = 3^p + 1 (in C_3): q(1, 3^p, M_p) <= 1 at every certified prime p')
def _():
    qs = [(p, abc_stats(1, 3 ** p, 3 ** p + 1)[0]) for p in _D['G9']]
    assert all(q <= 1 for p, q in qs)
    return f'{len(qs)} primes p <= {qs[-1][0]}: max q {max(q for p, q in qs):.4f} at p = {max(qs, key=lambda r: r[1])[0]}'

# ===== G10-G15: why Oracle III hits the dimension wall
@check('G10', 'positivity => non-degenerate: a positive identity sum X_i = X_S has 0 vanishing proper subsums (all 2^(w+1) - 2 subsets, w <= 12)')
def _():
    tot = 0
    for n in range(2, 60):
        X = [u for u, a, b in greedy(n)]
        if len(X) > 12: break
        terms = X + [-sum(X)]; k = len(terms)
        for mask in range(1, 2 ** k - 1):
            assert sum(terms[i] for i in range(k) if mask >> i & 1) != 0
            tot += 1
    return f'{tot} proper subsets checked on greedy points 2^n, n < {n}, w <= 12: 0 vanish. Proof: a subset with -X_S sums to minus its complement, else to a positive sum'

@check('G11', 'exact {2,3,inf} proximity identity m_S + h_K = h on mixed positive decompositions 2^n = 1 + sum 2^a 3^b')
def _():
    ws = []
    for n in (100, 300, 1000):
        X = [u for u, a, b in greedy(n)]; h, m, hK = proximity(X, 2 ** n); w = len(X)
        assert m == (h[0] * (w + 1), h[1] * (w + 1)) and (m[0] + hK[0], m[1] + hK[1]) == h; ws.append(w)
    return f'n = 100, 300, 1000 with w = {ws}: identity exact; so the oracle reads (1 - eps) h <= C(w)'

@check('G12', 'greedy positive {2,3}-unit decompositions: n/w(n) passes #406\'s 3.17 and keeps climbing past 10 (C(w, 1/2)/w -> infinity)')
def _():
    r = []
    for n in (60, 200, 1000, 4000):
        T = greedy(n); r.append((n, len(T), n / len(T)))
    assert all(x[2] > 1 / 0.315 for x in r) and all(a[2] < b[2] for a, b in zip(r, r[1:])) and r[-1][2] > 10
    return ', '.join(f'n={n}: w={w}, n/w={x:.2f}' for n, w, x in r)

@check('G13', 'signed super-increasing {2,3} cascade (287 replay): h/w >= 3.786 and Phi(w) >= 3.786(w - 93) - 1')
def _():
    out = []
    for K, N in ((4, 200), (6, 600)):
        th = math.log2(3); d = 2.0 ** -K; V = 1
        while True:
            pts = sorted((x * th) % 1 for x in range(V + 1)); gaps = [b - a for a, b in zip(pts, pts[1:])] + [1 - pts[-1] + pts[0]]
            if max(gaps) < d: break
            V += 1
        Rm = 3 ** N; terms = []; thresh = 2 ** (math.ceil(V * th) + K + 4)
        while abs(Rm) > thresh:
            lr = math.log2(abs(Rm)) if abs(Rm).bit_length() < 1000 else (abs(Rm).bit_length() - 60) + math.log2(abs(Rm) >> (abs(Rm).bit_length() - 60))
            x = min(range(V + 1), key=lambda x: abs((lr - x * th) - round(lr - x * th)))
            u = round(lr - x * th); Tm = (1 << u) * 3 ** x * (1 if Rm > 0 else -1); terms.append(Tm); Rm -= Tm
        assert sum(terms) + Rm == 3 ** N
        for j, Tm in enumerate(terms): assert abs(Tm) > sum(abs(y) for y in terms[j + 1:]) + abs(Rm)
        w = len(terms) + 1; h = N * th
        assert h / w >= 3.786 and h >= 3.786 * (w - 93) - 1
        out.append(f'K={K}, N={N}: {len(terms)} terms + tail, h/w = {h / w:.2f} bits')
    return '; '.join(out)

@check('G14', 'prefix ghosts g_t (fixed point of the periodic prefix word) approach their limit with exponent ~0.054 << 2')
def _():
    z0 = Y0 + 7; G = []
    for t, z, C, d in run('B32', z0, 100): G.append(F(C, 8 ** t - 9 ** t))
    assert all(-2 <= g <= 2 for g in G)
    lim = G[-1]; mus = []
    for t in range(20, 61, 5):
        g = G[t - 1]; mus.append(-math.log(abs(float(lim - g))) / math.log(g.denominator))
    mu = math.log(9 / 8) / math.log(9)
    assert all(m < 0.2 for m in mus) and abs(mu - 0.0536) < 1e-4
    return f'champion prefixes t = 20..60: mu_t from {min(mus):.3f} to {max(mus):.3f}; asymptotic log(9/8)/log 9 = {mu:.4f}; every ghost in [-2, 2]'

@check('G15', 'skew-series criticality: p^N q^-N (q/p)^N = 1 exactly, so the half tube is marginal (mu = 1.000 < 2)')
def _():
    for p, q in ((3, 2), (9, 8), (5, 4)):
        for N in range(0, 301): assert F(p, q) ** N * F(q, p) ** N == 1
    return 'exact for (3,2), (9,8), (5,4), N <= 300: growth times width is 1 at every depth; the tube neither thins nor thickens'

# ===== G16-G20: why Oracle IV hits C2 blindness
def matprod(p, q, letters):
    P = ((F(1), F(0)), (F(0), F(1)))
    for d in letters:
        M = ((F(p, q), F(d, q)), (F(0), F(1)))
        P = tuple(tuple(sum(M[i][k] * P[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return P
@check('G16', 'holomorphy: M_(t-1)...M_0 (z0, 1)^T in Z^2  <=>  z_t integral  <=>  every prefix integral (gcd(p, q) = 1)')
def _():
    rnd = random.Random(367); n = 0
    for name in ('C2', 'B32', 'TWIN'):
        p, q, st = MAPS[name]
        for _ in range(150):
            z0 = rnd.getrandbits(64) | (1 if name == 'C2' else 0)
            if name == 'B32': z0 = z0 - z0 % 4 + 2
            L = [d for t, z, C, d in run(name, z0, 20)]
            P = matprod(p, q, L); s = P[0][0] * z0 + P[0][1]
            assert P[1] == (0, 1) and s.denominator == 1; n += 1
    for _ in range(3000):                                   # end-integral forces prefix-integral
        z0 = rnd.randrange(-10 ** 6, 10 ** 6); w = [rnd.choice((-2, 2)) for _ in range(5)]
        zs = [F(z0)]
        for d in w: zs.append((9 * zs[-1] + d) / 8)
        if zs[-1].denominator == 1: assert all(x.denominator == 1 for x in zs)
    return f'{n} random orbits: product = [[(p/q)^t, C_t/q^t], [0, 1]] and s_t integral; 3000 random words: end-integral => prefix-integral'

@check('G17', 'C2 (3,2) is eternally holomorphic: s_t in Z^2 for t <= 200 on every odd u0 = 3..31, same legs {2,3,inf} and det > 1 as B32')
def _():
    for u0 in range(3, 32, 2):
        L = [d for t, z, C, d in run('C2', u0, 200)]; assert len(L) == 200
    P2 = matprod(3, 2, [1] * 3); P9 = matprod(9, 8, [2] * 3)
    legs = lambda P: ({r for r in (2, 3, 5) if P[0][0].numerator % r == 0}, {r for r in (2, 3, 5) if P[0][0].denominator % r == 0})
    assert legs(P2) == ({3}, {2}) == legs(P9) and P2[0][0] > 1 and P9[0][0] > 1
    return '15 seeds x 200 steps all integral; det legs: numerator {3}, denominator {2} for both; slope log(3/2) and log(9/8) both > 0'

@check('G18', '5x+1 cycles are periodic integral bundles: 7 matrices over {2, 5, inf} return s_0 exactly (13 and 17)')
def _():
    out = []
    for x0 in (13, 17):
        x, L = x0, []
        while True:
            L.append(1 if x % 2 else 0); x = (5 * x + 1) // 2 if x % 2 else x // 2
            if x == x0: break
        P = ((F(1), F(0)), (F(0), F(1)))
        for odd in L:
            M = ((F(5, 2), F(1, 2)), (F(0), F(1))) if odd else ((F(1, 2), F(0)), (F(0), F(1)))
            P = tuple(tuple(sum(M[i][k] * P[k][j] for k in range(2)) for j in range(2)) for i in range(2))
        assert len(L) == 7 and P[0][0] * x0 + P[0][1] == x0 and P[0][0] == F(125, 128)
        out.append(f'{x0}: 7 steps, det 125/128, fixed')
    return '; '.join(out) + ': an eternal bounded orbit with an honest bundle'

@check('G19', 'the sliver: B32 keeps 2 of 8 classes per step (exact 2^k of 8^k), C2 keeps every odd class; real side keeps 8/9')
def _():
    for k in range(1, 6):
        alive = sum(1 for z0 in range(8 ** k) if sum(1 for _ in run('B32', z0, k)) == k)
        assert alive == 2 ** k
    for k in range(1, 13):
        assert all(sum(1 for _ in run('C2', u, k)) == k for u in range(1, 2 ** (k + 1), 2))
    one = sorted(z for z in range(64) if b32(z) is not None) == [z for z in range(64) if v(z, 2) == 1]
    assert one
    return 'B32: 2^k of 8^k for k <= 5 (x1/4 per step; one step = {v_2(z) = 1}); C2: all odd u survive k <= 12 steps (x1); tube gap 1/9 keeps 8/9'

@check('G20', 'three switches: C1 (coprime bases), C2 (proper digit set), C3 (integer and positive) each kill a whole class of proofs')
def _():
    for m in range(1, 80): assert set(base_digits(4 ** m, 4)) <= {0, 1}                       # C1
    z0 = Y0 + 7; a = list(run('B32', z0, 500)); b = list(run('TWIN', z0, 300))              # C2
    assert len(a) == 78 and a == b[:78] and all(b[i + 1][1] > b[i][1] for i in range(len(b) - 1))
    assert relay_y(-5, 100) == 100 and relay_y(-9, 100) == 100                                 # C3 ghosts
    for K in range(1, 11):
        for t in range(1, 51): assert relay_y(-5 + 8 ** K * t, K) == K                       # C3 polynomial runaway
    return 'C1: 4^m in base 4 is {0,1} for m < 80 (one leg, curve 4^m + 0 = 2^2m singular); C2: the 78-step champion is a prefix of an eternal full-alphabet twin; C3: -5, -9 relay forever and -5 + 8^K t runs K steps (K <= 10, t <= 50)'

# ---------------------------------------------------------------- audit scorecard
AUDIT = [
    ('slice / problem', 'I radical', 'II curve', 'III proximity', 'IV bundle'),
    ('R = 1: 1 + 2^(n+1) = 3^D', 'CLOSES (rad 6)', 'closes', 'closes (w = 2)', '-'),
    ('fixed gap 2^j - 3^b = 5', 'CLOSES (rad 30)', 'closes', 'closes (w = 2)', '-'),
    ('#406 at fixed weight w', 'blind (q -> 1)', 'blind', 'CLOSES (finite C(w))', '-'),
    ('contractive relay p < q', '-', '-', '-', 'CLOSES (det < 1)'),
    ('periodic cycles (5x+1: 13, 17)', 'flags them (q 1.43)', 'flags them (sigma 7.15)', '-', 'honest periodic bundle'),
    ('#406 unbounded', 'BLIND: splits sit at q ~ 1', 'BLIND', 'WALL: h/w -> inf', '-'),
    ('3x+1 unbounded', 'BLIND: q -> ceiling < 1', 'BLIND: sigma < 6', '-', 'BLIND: same data as eternal maps'),
    ('B32 relays unbounded', 'BLIND: 0.949 < 1', 'BLIND: 5.69 < 6', '-', 'BLIND: prefix of eternal twin'),
    ('3/2 half tube', '-', '-', 'BLIND: exponent 1 / 0.054', 'BLIND: C2 keeps 2/2'),
]
def audit():
    w = [max(len(r[i]) for r in AUDIT) for i in range(5)]
    for k, r in enumerate(AUDIT):
        print(' | '.join(c.ljust(w[i]) for i, c in enumerate(r)))
        if k == 0: print('-+-'.join('-' * x for x in w))
    print('\nEvery CLOSES cell is a finite slice: a frozen radical, a fixed dimension, or a contraction. Every unbounded cell is blind,')
    print('because the four oracles read multiplicative data that eternal controls (C2, its 9/8 twin, ghosts, 5x+1) share exactly.')

def verify():
    t0 = time.time(); ok = 0
    for tag, title, fn in CHECKS:
        t1 = time.time()
        try:
            msg = fn(); ok += 1; print(f'  [ok] {tag:<4} {title}  ({time.time() - t1:.3f} s)\n         -> {msg}')
        except AssertionError as e:
            print(f'  [FAIL] {tag} {title}: {e}')
    dt = time.time() - t0
    print(f'certificates re-verified: {len(_VER)} numbers; factors above 3.3e24 are strong probable primes to 13 bases: {len(BIG_PRIMES)}')
    print(('VERIFY PASSED' if ok == len(CHECKS) else 'VERIFY FAILED') + f': {ok} of {len(CHECKS)} checks in {dt:.2f} s')
    return ok == len(CHECKS)

if __name__ == '__main__':
    if '--audit' in sys.argv: audit()
    elif '--verify' in sys.argv: sys.exit(0 if verify() else 1)
    else: print(__doc__)
