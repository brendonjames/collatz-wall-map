#!/usr/bin/env python3
"""blindspot_harness.py -- adversarial graders for the Collatz-type B_{3,2} potential problem and Erdos #406 filters.
Standard library only. Exact integer dynamics. Run:  python3 -I blindspot_harness.py --selftest

Grader A  audit_b32_potential(phi, window, machine='B32')  ->  dict(verdict, family, bucket, witness, dphi)
  phi(y) -> float (or Fraction), window(y) -> int >= 1. A candidate passes a test point y when
  phi(R^window(y) (y)) < phi(y), with R the machine's return map. Any failure is reported with its witness.
Grader B  audit_406_filter(kill)  and  audit_congruence_sieve(moduli, w)
  kill(n, base=3, c=1) -> True when the filter claims c*2^n has a base-`base` digit outside {0,1}.
"""
import math, sys, random

# ------------------------------------------------------------------ maps (exact)
def R32(y):                       # B_{3,2} return map to state 0
    if y & 1 == 0: return y >> 1
    r = y & 7
    if r in (1, 5): return (3 * y + 1) >> 2
    if r == 3: return (9 * y + 5) >> 3
    return (9 * y + 9) >> 3
def RB3(y):                       # B_3 return map
    if y & 1 == 0: return y >> 1
    z = (3 * y + 1) >> 1
    return z >> 1 if z & 1 == 0 else (z + 1) >> 1
def HALF(y): return y >> 1
def T5(y): return y >> 1 if y & 1 == 0 else (5 * y + 1) >> 1
MAPS = {'B32': R32, 'B3': RB3, 'HALF': HALF, '5x+1': T5}

S2 = lambda x: bin(x).count('1')
def v2(x): return (x & -x).bit_length() - 1 if x else 10**9
def S9(x):
    s = 0
    while x: x, r = divmod(x, 9); s += r
    return s
def log2(y):
    b = y.bit_length()
    return math.log2(y) if b < 1000 else (b - 60) + math.log2(y >> (b - 60))

# ------------------------------------------------------------------ witness families for B_{3,2}
def drain_seeds():
    for N in (30, 60, 120, 300, 600, 1500, 3000):
        for g in (5, 9):
            yield f'GHOST_DRAIN_-{g}', 'A', (1 << N) - g, True
            yield f'GHOST_DRAIN_-{g}', 'A', 2 * ((1 << N) - g), True
def recharge_seeds():
    for N in (30, 60, 120, 300):
        for c in (7, 10, 18):
            yield 'RECHARGE', 'A', (1 << N) - c, False
        for w in range(1, 9):
            yield 'RECHARGE', 'A', (1 << w) * ((1 << N) - 5), False
            yield 'RECHARGE', 'A', (1 << w) * ((1 << N) - 9), False
def doubling_seeds():
    for k in (5, 10, 40, 100):
        core = 64 * ((4**k - 1) // 3) + 3
        N = core.bit_length() + 20
        for w in range(1, 7):
            yield 'DOUBLING', 'A', (1 << (w - 1)) * ((1 << N) + core), False
def collapse_seeds():
    for k in (8, 16, 40, 100):
        N = k + 20
        for w in range(1, 7):
            yield 'COLLAPSE_Lp', 'A', (1 << (w - 1)) * ((1 << N) + (1 << k) - 1), False
def ghost_approx_seeds():
    # 2-adic approximants of ghosts: y = g mod 2^N for g in {-5,-9,-1,-17, 76/5, 251/13}
    for (num, den) in ((-5, 1), (-9, 1), (-1, 1), (-17, 1), (76, 5), (251, 13)):
        for N in (40, 120, 400):
            y = (num * pow(den, -1, 1 << N)) % (1 << N)
            if y > 16: yield f'APPROX_{num}/{den}', 'A', y, False

def smin_seeds(K=20):
    """deepest words of the weight-capped octal tree (Build 293) for K <= 20, plus the K = 44 record."""
    best = {}; st = [(0, 0, 0, 0)]
    while st:
        m, z, w, r = st.pop()
        if m and (w not in best or m > best[w][0]): best[w] = (m, r)
        for lp in (0, 1):
            b = ((7 if lp else 3) - z) & 7; w2 = w + S2(b)
            if w2 > K: continue
            t = z + 9**m * b
            st.append((m + 1, (9 * t + (9 if lp else 5)) >> 3, w2, r + (b << (3 * m))))
    for w in sorted(best):
        if best[w][1] > 16: yield 'SMIN_SEED', 'D', best[w][1], False
    yield 'SMIN_SEED', 'D', 14221588831423097472185543766528691758391662822585495461399, False

# ---- Build 292 state-collision cycle (arbitrary-F killer) ----
def _inert(r): return 3 * (4**r - 1)
def _dbl(k): return (4**k - 1) // 3
def _col(j): return (2**(6 * j + 3) + 1) // 9
def _blocks(a, b):
    p = b % 2
    for n, j in [(0, 0)] + [(1, j) for j in range(1, 2 * (a + b) + 3)]:
        a1 = a - 5 * p - (3 * j + 1) * n; b1 = b - 5 * p - 2 * n
        k = b1 - a1; I = 2 * a1 - b1
        if k < 0 or I < 0 or I % 2 or I in (2, 4): continue
        return [B for B, use in ((_inert(I // 2), I), (_dbl(k), k), (31, p), (_col(j), n)) if use]
    return None
def cycle_seeds(window):
    """Two links whose endpoints carry equal (S2, v2(y+5), v2(y+9)) triples; log2 rises around the cycle."""
    for N in (300, 600, 1200):
        M = N // 3
        Wmax = max(window(1 << b) for b in range(N, 7 * N, max(1, N // 25)))
        K = K2 = Wmax + 1; Lb = N + K + 2 * K2 + 40
        m2 = 1 << K; u = (5 * pow(9, -M, m2)) % m2
        if v2(9**M * u - 5) > K: u += m2
        A0 = (9**M * u - 5) >> K; mod = 1 << (Lb - 1)
        u += ((((-1 - A0) // 2) * pow(9, -M, mod)) % mod) << (K + 1)
        y0 = (u << N) - 5; A = (9**M * u - 5) >> K
        m3 = 1 << (K2 + 3); l = ((-5) * pow(9, -1, m3)) % m3; c = (9 * l + 5) >> (K2 + 3)
        if c % 2 == 0: l += m3; c = (9 * l + 5) >> (K2 + 3)
        bl = _blocks(S2(A) - S2(l), S2(y0) - S2(c))
        if bl is None: continue
        H = 0; sh = 0
        for B in bl: H |= B << sh; sh += B.bit_length() + 5
        X = l + (H << (K2 + 9))
        assert S2(X) == S2(A) and S2((9 * X + 5) >> (3 + K2)) == S2(y0)
        yield 'STATE_CYCLE_292', 'A', 2 * y0, ('drain', M + 1 + K)
        yield 'STATE_CYCLE_292', 'A', 2 * X, ('drain', 2 + K2)

def _test(phi, window, step, y):
    W = window(y); z = y
    for _ in range(W): z = step(z)
    return z, phi(z) - phi(y)

def audit_b32_potential(phi, window, machine='B32', exhaustive=(1 << 10, 1 << 16), b5_control=True, profile=None):
    """profile: optional dict; if given, every family is run and profile[family] = first kill (or None)."""
    step = MAPS[machine]
    first = []
    def fail(fam, bucket, y, d):
        r = dict(verdict=f'KILLED_BY_{fam}', family=fam, bucket=bucket, witness=y, dphi=float(d))
        if profile is not None:
            profile.setdefault(fam, r); first.append(r); return None
        return r
    if machine == 'B32':
        fams = [drain_seeds(), recharge_seeds(), doubling_seeds(), collapse_seeds(), ghost_approx_seeds(),
                cycle_seeds(window), smin_seeds()]
        for gen in fams:
            for fam, bucket, y, chain in gen:
                horizon = (y.bit_length() // 3 + 2) if chain is True else (chain[1] if chain else 0)
                t = 0
                while True:
                    z, d = _test(phi, window, step, y)
                    if d >= 0:
                        r = fail(fam, bucket, y, d)
                        if r: return r
                        break
                    t += window(y); y = z
                    if t >= horizon or y < 16: break
                if profile is not None: profile.setdefault(fam, None)
    lo, hi = exhaustive
    lo = max(lo, 4)
    for y in range(lo, hi):
        z, d = _test(phi, window, step, y)
        if d >= 0:
            r = fail('EXHAUSTIVE_RANGE', 'D', y, d)
            if r: return r
            break
    if profile is not None:
        profile.setdefault('EXHAUSTIVE_RANGE', None)
        if first: return first[0]
    if machine == 'B32' and b5_control:
        # 5x+1 has measurably divergent orbits: a template that also passes there is unsound.
        ok5 = True
        for N in (30, 60, 120):
            y = (1 << N) - 1
            z, d = _test(phi, window, T5, y)
            if d >= 0: ok5 = False; break
        if ok5:
            for y in range(1 << 10, 1 << 13):
                z, d = _test(phi, window, T5, y)
                if d >= 0: ok5 = False; break
        if ok5:
            return dict(verdict='KILLED_BY_B5_CONTROL', family='5x+1', bucket='A', witness=None, dphi=0.0)
    return dict(verdict='PASS_IN_RANGE', family=None, bucket=None, witness=None, dphi=None)

# ------------------------------------------------------------------ Grader B (#406)
def digits(x, b):
    d = []
    while x: x, r = divmod(x, b); d.append(r)
    return d
def in_C(x, b): return all(d < 2 for d in digits(x, b))

SHADOW_2_24 = (24, [0, 2, 6, 8, 10, 10, 11, 12, 13, 15])     # 2^24 with one trit = 2 (Build 285)

def relaxed_anchors(nmax=12, wmax=8):
    """(n, exps) with 2^n = sum 3^e over a multiset (repeats allowed) of size w, even w, nmax small."""
    out = []
    def rec(rem, w, emax, acc, n):
        if w == 0:
            if rem == 0: out.append((n, sorted(acc)))
            return
        if rem < w: return
        for e in range(min(emax, int(math.log(rem, 3)) + 1), -1, -1):
            p = 3**e
            if p * w < rem: break
            if p <= rem: rec(rem - p, w - 1, e, acc + [e], n)
    for n in range(1, nmax + 1):
        for w in range(2, wmax + 1, 2): rec(2**n, w, 40, [], n)
    return out

def planted(cmax=400, nmax=20):
    """c * 2^n in C_3 with c odd > 1: true members of the planted family."""
    return [(c, n) for c in range(3, cmax, 2) for n in range(1, nmax) if in_C(c << n, 3)]

def audit_406_filter(kill):
    """A filter must never kill a true statement. Returns verdict dict."""
    for n in (0, 2, 8):
        if kill(n, 3): return dict(verdict='KILLED_TRUE_MEMBER', witness=(n, 3))
    try:
        for n in range(0, 61, 2):
            if kill(n, 4): return dict(verdict='KILLED_BY_BASE4_CONTROL', witness=(n, 4))
    except TypeError:
        pass
    try:
        for c, n in planted():
            if kill(n, 3, c): return dict(verdict='KILLED_PLANTED_SOLUTION', witness=(c, n))
    except TypeError:
        pass
    return dict(verdict='PASS_SOUND_ON_CONTROLS', witness=None)

def _ord(a, p):
    k, x = 1, a % p
    while x != 1: x = x * a % p; k += 1
    return k

def audit_congruence_sieve(moduli, w, nmax=12):
    """Can a congruence sieve at the given moduli close #406 weight w? If every modulus is coprime to 6, a
    repeated-exponent anchor lifts to a distinct-exponent candidate that matches 2^n' modulo every modulus:
    returns KILLED_BY_ANCHOR with the lifted witness (n', exps'). Own places (2, 3) block the lift."""
    if any(m % 2 == 0 or m % 3 == 0 for m in moduli):
        return dict(verdict='OWN_PLACE_PRESENT', witness=None)
    if w % 2: return dict(verdict='ODD_WEIGHT_PARITY', witness=None)
    L2 = 1; L3 = 1
    for m in moduli: L2 = L2 * _ord(2, m) // math.gcd(L2, _ord(2, m)); L3 = L3 * _ord(3, m) // math.gcd(L3, _ord(3, m))
    for n, exps in relaxed_anchors(nmax, w):
        if len(exps) != w or len(set(exps)) == w: continue
        lifted = [e + i * L3 for i, e in enumerate(exps)]          # distinct, same residues mod every modulus
        for m in moduli:
            assert (pow(2, n, m) - sum(pow(3, e, m) for e in lifted)) % m == 0
        return dict(verdict='KILLED_BY_ANCHOR', witness=(n, exps, lifted, L2))
    return dict(verdict='NO_ANCHOR_FOUND', witness=None)

def greedy_cascade(K, N):
    """Build 287: write 3^N as a super-increasing signed sum of terms 2^u 3^v (v <= V_K) plus a binary tail."""
    th = math.log2(3); d = 2.0**-K
    V = 1
    while True:
        pts = sorted((v * th) % 1 for v in range(V + 1)); gaps = [b - a for a, b in zip(pts, pts[1:])] + [1 - pts[-1] + pts[0]]
        if max(gaps) < d: break
        V += 1
    Rm = 3**N; terms = []; thresh = 2**(math.ceil(V * th) + K + 4)
    while abs(Rm) > thresh:
        lr = log2(abs(Rm))
        v = min(range(V + 1), key=lambda v: abs(((lr - v * th) - round(lr - v * th))))
        u = round(lr - v * th); T = (1 << u) * 3**v * (1 if Rm > 0 else -1)
        terms.append(T); Rm -= T
    tail = Rm
    return V, terms, tail

def check_cascade(K, N):
    V, terms, tail = greedy_cascade(K, N)
    assert sum(terms) + tail == 3**N
    for a, b in zip(terms, terms[1:]):
        assert abs(b).bit_length() <= abs(a).bit_length() - K          # each step shaves >= K bits
    for j, T in enumerate(terms):
        assert abs(T) > sum(abs(x) for x in terms[j + 1:]) + abs(tail)  # super-increasing incl. tail
    return V, len(terms), abs(tail).bit_length()

# ------------------------------------------------------------------ self-test
def selftest(out=print):
    ok = True
    def rep(name, res, expect):
        nonlocal ok
        good = res['verdict'].startswith(expect)
        ok &= good
        out(f"  [{'ok' if good else 'FAIL'}] {name}: {res['verdict']}" + (f"  witness bits={res['witness'].bit_length()} y={str(res['witness'])[:40]} dphi={res['dphi']:+.3f} bucket={res['bucket']}" if isinstance(res.get('witness'), int) else ''))
    out('Grader A calibration (harness sanity): log2 on halving W=1 and on B3 W=1 must pass.')
    rep('log2, halving wire, W=1', audit_b32_potential(log2, lambda y: 1, 'HALF', (2, 1 << 14)), 'PASS')
    rep('log2, B3 return map, W=1, y>=4', audit_b32_potential(log2, lambda y: 1, 'B3', (4, 1 << 14)), 'PASS')
    out('Grader A dead candidates (must be KILLED):')
    rep('pure log2, W=1', audit_b32_potential(log2, lambda y: 1), 'KILLED')
    for a, b, W in ((0.3, 0.2, 3), (-0.3, 0.1, 3), (1.0, 1.0, 5), (0.05, -0.5, 8)):
        rep(f'ghost window log2+{a}v2(y+5)+{b}v2(y+9), W={W}',
            audit_b32_potential(lambda y, a=a, b=b: log2(y) + a * v2(y + 5) + b * v2(y + 9), lambda y, W=W: W), 'KILLED')
    rnd = random.Random(282)
    for _ in range(4):
        a, b, W = rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.choice((2, 4, 6))
        rep(f'cross-base log2{a:+.2f}S2{b:+.2f}S9, W={W}',
            audit_b32_potential(lambda y, a=a, b=b: log2(y) + a * S2(y) + b * S9(y), lambda y, W=W: W), 'KILLED')
    rnd = random.Random(288)
    for _ in range(4):
        cf = [[rnd.uniform(-1, 1) for _ in range(3)] for _ in range(3)]
        rep('tropical max of 3 random linear forms in (S2,v5,v9), W=2',
            audit_b32_potential(lambda y, cf=cf: log2(y) + max(p * S2(y) + q * v2(y + 5) + r * v2(y + 9) for p, q, r in cf),
                                lambda y: 2), 'KILLED')
    ll = lambda y: max(1, math.ceil(math.log2(max(2, y.bit_length()))))
    rep('concave log2+sqrt(S2), W=ceil(log2 log2 y)', audit_b32_potential(lambda y: log2(y) + math.sqrt(S2(y)), ll), 'KILLED')
    rep('concave log2+ln(1+S2), W=ceil(log2 log2 y)', audit_b32_potential(lambda y: log2(y) + math.log(1 + S2(y)), ll), 'KILLED')
    rep('log2+v2(y+5)^2/(S2+1), W=ceil(log2 log2 y)', audit_b32_potential(lambda y: log2(y) + v2(y + 5)**2 / (S2(y) + 1), ll), 'KILLED')
    out('Per-family coverage (which witness families kill each dead class independently; x = kills, . = passes):')
    cands = [('log2, W=1', log2, lambda y: 1),
             ('ghost window +0.3v5+0.2v9, W=3', lambda y: log2(y) + 0.3 * v2(y + 5) + 0.2 * v2(y + 9), lambda y: 3),
             ('cross-base -0.58S2+0.13S9, W=4', lambda y: log2(y) - 0.58 * S2(y) + 0.13 * S9(y), lambda y: 4),
             ('sqrt(S2), W=loglog', lambda y: log2(y) + math.sqrt(S2(y)), ll),
             ('log2, W=ceil(0.5 log2 y)', log2, lambda y: math.ceil(0.5 * log2(y))),
             ('log2, W=ceil(1.05 log2 y)', log2, lambda y: math.ceil(1.05 * log2(y)))]
    fams = None
    for name, ph, wf in cands:
        pr = {}; audit_b32_potential(ph, wf, profile=pr, b5_control=False)
        if fams is None: fams = list(pr); out('    ' + ' | '.join(f[:14] for f in fams) + ' | candidate')
        out('    ' + ' | '.join(('x' if pr.get(f) else '.').center(len(f[:14])) for f in fams) + ' | ' + name)
    out('Grader A survivor (must PASS on the finite suite):')
    rep('log2, W=ceil(1.05 log2 y)', audit_b32_potential(log2, lambda y: math.ceil(1.05 * log2(y))), 'PASS')
    out('Grader B (#406):')
    rep('exact filter (kill iff c*2^n not in C_b)', audit_406_filter(lambda n, b=3, c=1: not in_C(c << n, b)), 'PASS')
    rep('unsound filter "n > 2 => killed" (base-generic)', audit_406_filter(lambda n, b=3, c=1: n > 2), 'KILLED_TRUE_MEMBER')
    rep('unsound filter "n >= 10 => killed" (base-generic)', audit_406_filter(lambda n, b=3, c=1: n >= 10), 'KILLED_BY_BASE4')
    rep('base-3-only filter "c*2^n with n>=9 killed"', audit_406_filter(lambda n, b=3, c=1: b == 3 and n >= 9 and c > 1), 'KILLED_PLANTED')
    pr = [5, 7, 13, 19, 37, 73, 109, 757, 530713, 17, 163, 193, 257, 433, 577, 65537]
    for w in (4, 6, 8):
        rep(f'prime>=5 congruence sieve (16 primes) at weight {w}', audit_congruence_sieve(pr, w), 'KILLED_BY_ANCHOR')
    rep('sieve with an own place (mod 8 added)', audit_congruence_sieve(pr + [8], 6), 'OWN_PLACE')
    n, e = SHADOW_2_24
    assert 2**n == sum(3**x for x in e) and not in_C(2**n, 3) and len(set(e)) == 9
    out('  [ok] 2^24 shadow: 2^24 = sum of 10 powers of 3 with exponent 10 repeated (a true relaxed identity)')
    anc = relaxed_anchors(8, 6)
    assert (4, [0, 1, 1, 2]) in anc and (6, [0, 2, 3, 3]) in anc and (8, [0, 1, 2, 5]) in anc
    assert sum(1 for a in anc if len(a[1]) == 6 and len(set(a[1])) < 6) >= 5
    out(f'  [ok] anchors: 2^4 = 1+3+3+9, 2^6 = 1+9+27+27, real solution 2^8 = 1+3+9+243; weight-6 anchors with n <= 8: '
        f'{sum(1 for a in anc if len(a[1]) == 6 and len(set(a[1])) < 6)}')
    for K, N in ((4, 300), (6, 600), (8, 1200)):
        V, nt, tb = check_cascade(K, N)
        out(f'  [ok] greedy {{2,3}} cascade K={K}, N={N}: V_K={V}, {nt} super-increasing terms, binary tail {tb} bits')
    out('SELFTEST ' + ('PASSED' if ok else 'FAILED'))
    return ok

if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(0 if selftest() else 1)
    print(__doc__)
