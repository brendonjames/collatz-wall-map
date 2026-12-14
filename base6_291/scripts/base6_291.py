#!/usr/bin/env python3
"""Build 291: base-6 split-place dynamics.
Modes: P0 | TOP | LP | E2 | CTRL   (python3 -I base6_291.py MODE)
All arithmetic exact (Python ints, Fractions). LP via scipy HiGHS, certificates re-checked exactly."""
import sys, random, os, math, itertools, collections, time
from fractions import Fraction as F

RAW = '/mnt/project-files/base6_291/raw/'
_out = None
def say(s=''):
    print(s); _out.write(s + '\n'); _out.flush()

def digits(x, b):
    d = []
    while x:
        x, r = divmod(x, b); d.append(r)
    return d or [0]
def undig(d, b):
    x = 0
    for v in reversed(d): x = x * b + v
    return x

# ---------- the zero-carry CA for T_q(x) = x/2 or (qx+1)/2 in base 2q (q odd) ----------
def ca_step(d, q):
    """d = base-2q digits (LSB first). Returns digits of T_q(x) computed cell by cell, no carries."""
    b = 2 * q
    dd = list(d) + [0, 0, 0]
    rho = [v // 2 for v in dd]; pi = [v % 2 for v in dd]
    n = len(dd) - 1
    if pi[0] == 0:
        out = [rho[j] + q * pi[j + 1] for j in range(n)]
    else:
        out = [(q + 1) // 2 + q * ((rho[0] + pi[1]) % 2)]
        for j in range(1, n):
            out.append((rho[j - 1] + q * pi[j]) // 2 + q * ((rho[j] + pi[j + 1]) % 2))
    for v in out: assert 0 <= v < b
    while len(out) > 1 and out[-1] == 0: out.pop()
    return out

def T(x, q=3):
    return x // 2 if x % 2 == 0 else (q * x + 1) // 2

def dbl_step(d):
    """x -> 2x in base 6 as d'_j = 2 tau_j + alpha_{j-1}, d = 3 alpha + tau."""
    dd = list(d) + [0]
    al = [v // 3 for v in dd]; ta = [v % 3 for v in dd]
    out = [2 * ta[j] + (al[j - 1] if j else 0) for j in range(len(dd))]
    for v in out: assert 0 <= v < 6
    while len(out) > 1 and out[-1] == 0: out.pop()
    return out

def samples(n, top, seed):
    rnd = random.Random(seed)
    xs = list(range(1, 2001))
    while len(xs) < n:
        k = rnd.randrange(1, top.bit_length())
        xs.append(rnd.randrange(1, min(top, 1 << k) + 1))
    xs += [6**k - 1 for k in range(1, 60)] + [2 * 6**k - 1 for k in range(1, 60)]
    return xs

def mode_P0():
    say('# Build 291 P0: premise checks')
    say('\n## P0.1 base-6 zero-carry 3-cell CA for T(x) (3x+1), exhaustive-by-sample')
    xs = samples(50000, 10**50, 291)
    for x in xs:
        assert undig(ca_step(digits(x, 6), 3), 6) == T(x, 3)
    say(f'  {len(xs)} integers (1..2000 all, random up to 10^50, plus 6^k-1, 2*6^k-1): CA == T(x) every time. ASSERTED.')
    # the brief's worked examples
    for x, img in ((7, 11), (35, 53), (27, 41)):
        d = ca_step(digits(x, 6), 3)
        say(f'  x = {x} = {"".join(map(str, digits(x,6)[::-1]))}_6 -> {"".join(map(str, d[::-1]))}_6 = {undig(d,6)} (T = {img})')
        assert undig(d, 6) == img
    # locality: rule tables. even: (d_j, d_{j+1}); odd: (d_{j-1}, d_j, d_{j+1})
    E = {(a, c): a // 2 + 3 * (c % 2) for a in range(6) for c in range(6)}
    O = {(z, a, c): (z // 2 + 3 * (a % 2)) // 2 + 3 * ((a // 2 + c % 2) % 2) for z in range(6) for a in range(6) for c in range(6)}
    # does the odd rule really need all 3 cells?
    dep_z = any(O[(z, a, c)] != O[(0, a, c)] for z in range(6) for a in range(6) for c in range(6))
    dep_c = any(O[(z, a, c)] != O[(z, a, 0)] for z in range(6) for a in range(6) for c in range(6))
    say(f'  odd rule depends on left cell d_(j-1): {dep_z}; on right cell d_(j+1): {dep_c}. (Radius exactly 1, window 3.)')
    # odd rule reads only rho_(j-1), pi_j, rho_j, pi_(j+1): 3*2*3*2 = 36 inputs, of 216 windows
    say('  odd rule reads (rho_(j-1), d_j, pi_(j+1)): 3*6*2 = 36 effective inputs; even rule reads (rho_j, pi_(j+1)): 6 inputs.')
    # surjectivity / injectivity facts of each uniform rule on bi-infinite rows (images of all 6^3 windows)
    say('  rule images: even rule hits ' + str(sorted(set(E.values()))) + ', odd rule hits ' + str(sorted(set(O.values()))))
    # uniform-row fixed points
    fe = [c for c in range(6) if E[(c, c)] == c]; fo = [c for c in range(6) if O[(c, c, c)] == c]
    say(f'  constant rows fixed by even rule: {fe}; by odd rule: {fo}  (0 = cold feed, 5 = the 6-adic row of -1)')
    # q = 5 base 10 and q = 7 base 14
    say('\n## P0.2 the same CA in base 2q for T_q = (qx+1)/2: q = 5 (base 10), q = 7 (base 14), q = 1 (base 2)')
    for q in (5, 7, 9):
        for x in xs[:20000]:
            assert undig(ca_step(digits(x, 2 * q), q), 2 * q) == T(x, q)
        say(f'  q = {q}, base {2*q}: CA == T_q on 20,000 integers. Bottom injection d\'_0 = {(q+1)//2} + {q}*parity.')
    say('  q = 1 (base 2, the map (x+1)/2 on odd x): bottom injection would be q+1 = 2 = the base itself -> a CARRY.')
    say('  The zero-carry trick needs q + 1 < 2q, i.e. q >= 3. So the B3/B32 cooldown (y+1)/2 is the one carry-bearing move.')
    d = ca_step(digits(99, 10), 5)
    say(f'  brief example: 99 -> {undig(d,10)} = (5*99+1)/2 = {(5*99+1)//2}')
    say('  top-edge speeds (cells per step): base 6  up +log6(3/2) = %.4f, down log6(1/2) = %.4f' % (math.log(1.5, 6), math.log(.5, 6)))
    say('                                    base 10 up +log10(5/2) = %.4f, down log10(1/2) = %.4f' % (math.log(2.5, 10), math.log(.5, 10)))
    say('  fair-coin drift: base 6 %.4f per step (shrinks), base 10 %+.4f (grows): sign = sign(log(q/4)).'
        % (0.5 * math.log(.75, 6), 0.5 * math.log(1.25, 10)))
    # negative cycles: 6-adic rows; check the CA on -1, -5, -17 truncated
    say('\n## P0.3 negative cycles as 6-adic rows (CA on 6^K + y, low K-3 cells follow the cycle)')
    K = 30
    for y0 in (-1, -5, -17):
        y = y0; cyc = [y]
        while True:
            y = T(y, 3)
            if y == y0: break
            cyc.append(y)
        for y in cyc:
            row = digits(6**K + y, 6)[:K]
            img = ca_step(row, 3)[:K - 2]
            tgt = digits(6**K + T(y, 3), 6)[:K - 2]
            assert img == tgt
        say(f'  cycle {cyc}: low {K-2} cells of the CA image match the 6-adic row of T(y). ASSERTED.')
    # doubling CA
    say('\n## P0.4 x -> 2x in base 6 is d\'_j = 2 tau_j + alpha_(j-1) (radius 1, one-sided)')
    for x in xs[:20000]:
        assert undig(dbl_step(digits(x, 6)), 6) == 2 * x
    say('  20,000 integers: ASSERTED.')

# ---------- TOP: top-boundary law ----------
def mode_TOP():
    say('# Build 291 TOP: the top-boundary law')
    for q in (3, 5):
        b = 2 * q
        grow = collections.Counter(); shrink = collections.Counter(); newtop = collections.Counter()
        tot = collections.Counter()
        N = b**6
        for x in range(1, N):
            d = digits(x, b); D = len(d) - 1
            y = T(x, q); e = digits(y, b); par = x % 2
            tot[(par, d[D])] += 1
            if len(e) > len(d): grow[(par, d[D])] += 1; newtop[(par, d[D], e[-1])] += 1
            if len(e) < len(d): shrink[(par, d[D])] += 1
        say(f'\n## q = {q}, base {b}, every x < {b}^6')
        say('  parity top | count  grows  shrinks')
        for k in sorted(tot):
            say(f'   {k[0]}  {k[1]:2d}    | {tot[k]:7d} {grow[k]:7d} {shrink[k]:7d}')
        say('  new top cell after growth: ' + str(dict(newtop)))
    # theorem checks for q=3 exactly
    say('\n## q = 3 statements (PROVED by the CA formula; asserted on all x < 6^7):')
    for x in range(1, 6**7):
        d = digits(x, 6); D = len(d) - 1; e = digits(T(x), 6)
        if x % 2 == 0:
            assert len(e) == len(d) - (1 if d[D] == 1 else 0)
            if d[D] == 1 and D >= 1: assert e[-1] in (3, 4, 5)
        else:
            assert len(e) == len(d) + (1 if d[D] >= 4 else 0)
            if d[D] >= 4: assert e[-1] == 1
            else: assert len(e) == len(d)
    say('  even step: shrinks iff top = 1; then the new top is in {3,4,5}. Odd step: grows iff top in {4,5}, new top = 1; never shrinks.')
    # top-cell Markov machine: track top digit only, transitions depend on (parity, next cell)
    say('\n## The top-cell machine: next top as a function of (parity, top, cell below)')
    tab = collections.defaultdict(set)
    for x in range(36, 6**6):
        d = digits(x, 6); D = len(d) - 1; e = digits(T(x), 6)
        tab[(x % 2, d[D], d[D - 1])].add((len(e) - len(d), e[-1]))
    for p in (0, 1):
        for t in range(1, 6):
            row = [sorted(tab[(p, t, s)]) for s in range(6)]
            say(f'  parity {p} top {t}: below=0..5 -> ' + ' '.join(str(r[0]) if len(r) == 1 else str(r) for r in row))
    # measured top-cell speed on real orbits vs crowd
    say('\n## Real-orbit top-edge accounting: cells gained per up and lost per down, 3x+1, 2000 random 200-digit seeds')
    rnd = random.Random(7)
    g = s = U = Dn = 0
    for _ in range(2000):
        x = rnd.randrange(6**199, 6**200)
        for _ in range(400):
            L = len(digits(x, 6)); od = x % 2; x = T(x); L2 = len(digits(x, 6))
            if od: U += 1; g += L2 - L
            else: Dn += 1; s += L2 - L
    say(f'  per up: {g/U:.4f} cells (log6 1.5 = {math.log(1.5,6):.4f}); per down: {s/Dn:.4f} (log6 .5 = {math.log(.5,6):.4f})')

# ---------- LP over block potentials ----------
def run_machine(name, y, W):
    """W return-steps. 3x+1: T. B3/B32: micro machine started in state 0, one 'step' = return to state 0."""
    if name == '3x+1':
        for _ in range(W): y = T(y)
        return y
    if name == '5x+1':
        for _ in range(W): y = T(y, 5)
        return y
    cap = 1 if name == 'B3' else 2
    for _ in range(W):
        s = 0
        while True:
            if y % 2 == 0: y //= 2; s = 0
            elif s < cap: y = (3 * y + 1) // 2; s += 1
            else: y = (y + 1) // 2; s = 0
            if s == 0: break
    return y

def feat1(x):
    v = [0] * 6
    for c in digits(x, 6): v[c] += 1
    return v
def feat2(x):
    d = digits(x, 6) + [0]
    v = [0] * 36
    for j in range(len(d) - 1): v[6 * d[j] + d[j + 1]] += 1
    return v

def lp(rows, nvar, fixed_zero):
    """max eps s.t. rows.w <= -eps, -1 <= w <= 1, w[fixed]=0. Returns eps*, w, duals."""
    import numpy as np
    from scipy.optimize import linprog
    A = np.array(rows, dtype=float)
    m = A.shape[0]
    # variables w (nvar), eps
    Aub = np.hstack([A, np.ones((m, 1))])
    c = np.zeros(nvar + 1); c[-1] = -1
    bounds = [(-1, 1)] * nvar + [(None, 10)]
    for k in fixed_zero: bounds[k] = (0, 0)
    r = linprog(c, A_ub=Aub, b_ub=np.zeros(m), bounds=bounds, method='highs')
    return -r.fun, r.x[:nvar], r

def mode_LP():
    import numpy as np
    say('# Build 291 E1.2: block potentials on base-6 cells, max eps s.t. Phi(R^W y) - Phi(y) <= -eps on y in [16, 2^18)')
    say('  weights boxed in [-1, 1]; eps* > 0 means a surviving certificate on the range. Families:')
    say('   K1  = sum_j w(d_j), w(0)=0 (5 free)   K2 = sum_j w(d_j, d_j+1), w(0,0)=0 (35 free)')
    say('   K2L = K2 + lam*(number of cells)        (36 free: tests whether cells beat the bare log)')
    say('   LOG = lam*(number of cells) alone')
    Y = list(range(16, 1 << 18))
    fy1 = [feat1(y) for y in Y]; fy2 = [feat2(y) for y in Y]; ly = [len(digits(y, 6)) for y in Y]
    res = {}
    for name in ('B3', 'B32', '3x+1', '5x+1'):
        cur = list(Y)
        for W in range(1, 9):
            cur = [run_machine(name, z, 1) for z in cur]
            if W not in (1, 2, 3, 4, 6, 8): continue
            t0 = time.time()
            r1 = set(); r2 = set(); r2l = set(); rl = set()
            for i, z in enumerate(cur):
                a, bb = fy1[i], feat1(z)
                r1.add(tuple(bb[k] - a[k] for k in range(6)))
                a2, b2 = fy2[i], feat2(z)
                d2 = tuple(b2[k] - a2[k] for k in range(36))
                r2.add(d2)
                dl = len(digits(z, 6)) - ly[i]
                r2l.add(d2 + (dl,)); rl.add(dl)
            e1, w1, _ = lp(list(r1), 6, [0])
            e2, w2, _ = lp(list(r2), 36, [0])
            e2l, w2l, _ = lp(list(r2l), 37, [0])
            el = -max(rl)
            res[(name, W)] = (e1, e2, e2l, el)
            say(f'  {name:5s} W={W}: rows K1 {len(r1):6d} K2 {len(r2):6d} K2L {len(r2l):6d} | eps* K1 {e1:+.4f}  K2 {e2:+.4f}  K2L {e2l:+.4f}  LOG {el:+d}   ({time.time()-t0:.0f}s)')
            if e2l > 1e-9:
                say('     K2L survivor weights: ' + ' '.join(f'{v:+.3f}' for v in w2l))
    return res

# ---------- exact Farkas certificates: pairs/combos with zero total feature change ----------
def mode_CERT():
    say('# Build 291 CERT: exact no-go certificates')
    say('  A certificate is y (Delta = 0) or a pair y1, y2 with Delta(y1) + Delta(y2) = 0 exactly (integer feature vectors).')
    say('  Then no potential of that family has Delta <= -eps < 0 on both: the sum would be <= -2eps and = 0 at once.')
    def show(y): return "".join(map(str, digits(y, 6)[::-1])) + "_6"
    for name in ('B3', 'B32', '3x+1', '5x+1'):
        cur = list(range(16, 1 << 18))
        for W in range(1, 9):
            cur = [run_machine(name, z, 1) for z in cur]
            if W not in (1, 2, 3, 4, 6, 8): continue
            for fam in ('K1', 'K2', 'K2L'):
                seen = {}; found = None
                for i, z in enumerate(cur):
                    y = 16 + i
                    if fam == 'K1':
                        a, bb = feat1(y), feat1(z); d = tuple(bb[k] - a[k] for k in range(6))
                    else:
                        a, bb = feat2(y), feat2(z); d = tuple(bb[k] - a[k] for k in range(36))
                        if fam == 'K2L': d = d + (len(digits(z, 6)) - len(digits(y, 6)),)
                    if not any(d): found = ('zero', y, z); break
                    neg = tuple(-v for v in d)
                    if neg in seen: found = ('pair', seen[neg], y); break
                    seen.setdefault(d, y)
                if found is None:
                    say(f'  {name:5s} W={W} {fam:3s}: no single/pair certificate in [16, 2^18)')
                elif found[0] == 'zero':
                    say(f'  {name:5s} W={W} {fam:3s}: y = {found[1]} = {show(found[1])} -> {show(found[2])}, Delta = 0')
                else:
                    y1, y2 = found[1], found[2]
                    z1, z2 = cur[y1 - 16], cur[y2 - 16]
                    say(f'  {name:5s} W={W} {fam:3s}: {y1} = {show(y1)} -> {show(z1)}  +  {y2} = {show(y2)} -> {show(z2)}, Delta sum = 0')

def exact_null_combo(rows):
    """rows: list of integer vectors. Find lam >= 0, sum lam = 1, sum lam_i rows_i = 0 exactly (Fractions), or None."""
    m = len(rows); n = len(rows[0])
    # unknowns lam_1..lam_m ; equations: for each coord c: sum_i lam_i rows[i][c] = 0 ; sum lam = 1
    M = [[F(rows[i][c]) for i in range(m)] + [F(0)] for c in range(n)] + [[F(1)] * m + [F(1)]]
    piv = []; r = 0
    for c in range(m):
        pr = next((k for k in range(r, len(M)) if M[k][c] != 0), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]
        inv = 1 / M[r][c]; M[r] = [v * inv for v in M[r]]
        for k in range(len(M)):
            if k != r and M[k][c] != 0:
                f = M[k][c]; M[k] = [M[k][j] - f * M[r][j] for j in range(m + 1)]
        piv.append(c); r += 1
    for k in range(r, len(M)):
        if M[k][m] != 0: return None
    lam = [F(0)] * m
    for k, c in enumerate(piv): lam[c] = M[k][m]   # free vars = 0
    if any(v < 0 for v in lam): return None
    return lam

def mode_FARKAS():
    import numpy as np
    from scipy.optimize import linprog
    say('# Build 291 FARKAS: exact multi-row certificates for the cases with no single/pair certificate')
    say('  Find lam >= 0, sum lam = 1, sum lam_i Delta(y_i) = 0 by LP, then re-solve EXACTLY in rationals on the support')
    say('  and check every lam_i >= 0 and the combination is exactly 0. (Columns w(0) / w(0,0) are fixed at 0 and dropped.)')
    def show(y): return "".join(map(str, digits(y, 6)[::-1])) + "_6"
    cases = [('B3', 4, 'K1'), ('B3', 4, 'K2'), ('B3', 4, 'K2L'), ('B3', 6, 'K1'), ('B3', 6, 'K2'), ('B3', 8, 'K1'), ('B3', 8, 'K2'),
             ('B32', 6, 'K2'), ('B32', 6, 'K2L'), ('B32', 8, 'K2'), ('B32', 8, 'K2L')]
    for name, W, fam in cases:
        rows = {}
        for y in range(16, 1 << 18):
            z = run_machine(name, y, W)
            if fam == 'K1':
                a, bb = feat1(y), feat1(z); d = tuple(bb[k] - a[k] for k in range(1, 6))
            else:
                a, bb = feat2(y), feat2(z); d = tuple(bb[k] - a[k] for k in range(1, 36))
                if fam == 'K2L': d = d + (len(digits(z, 6)) - len(digits(y, 6)),)
            rows.setdefault(d, y)
        keys = list(rows); A = np.array(keys, dtype=float)
        m, n = A.shape
        Aeq = np.vstack([A.T, np.ones((1, m))]); beq = np.zeros(n + 1); beq[-1] = 1
        r = linprog(np.zeros(m), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * m, method='highs')
        if r.status != 0:
            say(f'  {name:4s} W={W} {fam:3s}: LP says NO certificate (a strict potential exists on the range).'); continue
        sup = [i for i in range(m) if r.x[i] > 1e-12]
        lam = exact_null_combo([keys[i] for i in sup])
        if lam is None:
            say(f'  {name:4s} W={W} {fam:3s}: float certificate on {len(sup)} rows, exact re-solve failed'); continue
        used = [(sup[i], lam[i]) for i in range(len(sup)) if lam[i] != 0]
        tot = [sum(l * keys[i][c] for i, l in used) for c in range(n)]
        assert all(v == 0 for v in tot) and all(l > 0 for _, l in used)
        den = 1
        for _, l in used: den = den * l.denominator // math.gcd(den, l.denominator)
        ints = [(rows[keys[i]], int(l * den)) for i, l in used]
        say(f'  {name:4s} W={W} {fam:3s}: EXACT certificate, {len(used)} integers, integer weights: ' +
            ', '.join(f'{c}x{y}' for y, c in sorted(ints)))

# ---------- E2: 2^n in base 6 ----------
def mode_E2():
    say('# Build 291 E2: 2^n in base 6')
    d = [1]
    for n in range(1, 2001):
        d = dbl_step(d)
        assert undig(d, 6) == 2**n
    say('  doubling CA d\'_j = 2 tau_j + alpha_(j-1) reproduces 2^n for n <= 2000. ASSERTED.')
    # bottom structure: 2^n mod 6^k is forced by 2^n mod 3^k (n >= k)
    say('\n## E2.1 the bottom cells are a re-encoding of the bottom trits')
    for k in range(1, 9):
        for n in range(k, 400):
            lo6 = 2**n % 6**k; lo3 = 2**n % 3**k
            assert lo6 % 2**k == 0 and lo6 % 3**k == lo3
    say('  for n >= k: 2^n mod 6^k is the unique multiple of 2^k that is = 2^n mod 3^k. ASSERTED k <= 8, n < 400.')
    say('  so cells 0..k-1 of 2^n (base 6) <-> trits 0..k-1 of 2^n, a bijection on the admissible set; the map is')
    say('  sum_j d_j 2^j 3^j mod 3^k: column j enters with weight 2^j, a full multiply, not a local recode.')
    # the bijection count: number of base-6 words of length k that are = 0 mod 2^k equals 3^k
    for k in range(1, 7):
        cnt = sum(1 for v in range(6**k) if v % 2**k == 0)
        assert cnt == 3**k
    say('  words of k cells divisible by 2^k: exactly 3^k (k <= 6). The 0/1-trit condition (#406) on the bottom k trits')
    say('  selects 2^k of these 3^k words. Which ones (k = 3):')
    k = 3
    good = sorted(v for v in range(6**k) if v % 2**k == 0 and all(c < 2 for c in digits(v % 3**k, 3) + [0] * k))
    say('   ' + ' '.join(''.join(map(str, (digits(v, 6) + [0] * k)[:k][::-1])) for v in good))
    # digit and pair statistics
    say('\n## E2.2 digit and pair statistics of 2^n in base 6, n <= 500 (excluding the bottom n-dependent... all cells; then interior only)')
    c1 = collections.Counter(); c2 = collections.Counter(); ci = collections.Counter(); c2i = collections.Counter()
    for n in range(1, 501):
        dd = digits(2**n, 6); L = len(dd)
        for j, v in enumerate(dd):
            c1[v] += 1
            if 3 <= j < L - 3: ci[v] += 1
        for j in range(L - 1):
            c2[(dd[j], dd[j + 1])] += 1
            if 3 <= j < L - 4: c2i[(dd[j], dd[j + 1])] += 1
    T1 = sum(c1.values()); Ti = sum(ci.values()); T2i = sum(c2i.values())
    say('  digit  all-cells freq   interior freq   (uniform 1/6 = .1667)')
    for v in range(6): say(f'    {v}     {c1[v]/T1:.4f}          {ci[v]/Ti:.4f}')
    chi1 = sum((ci[v] - Ti / 6)**2 / (Ti / 6) for v in range(6))
    chi2 = sum((c2i[(a, b)] - T2i / 36)**2 / (T2i / 36) for a in range(6) for b in range(6))
    say(f'  interior chi^2 digits (5 dof) = {chi1:.2f}; pairs (35 dof) = {chi2:.2f}; cells counted {Ti}, pairs {T2i}')
    # alpha / tau tapes
    ca = collections.Counter(); ct = collections.Counter()
    for n in range(1, 501):
        for j, v in enumerate(digits(2**n, 6)):
            if j >= 3: ca[v // 3] += 1; ct[v % 3] += 1
    say(f'  bit tape alpha: P(1) = {ca[1]/sum(ca.values()):.4f}; trit tape tau: ' + ' '.join(f'{ct[i]/sum(ct.values()):.4f}' for i in range(3)))
    # comparison: 2^n in base 3 interior trit frequencies
    c3 = collections.Counter()
    for n in range(1, 501):
        dd = digits(2**n, 3)
        for v in dd[3:-3]: c3[v] += 1
    say('  base-3 interior trits of 2^n: ' + ' '.join(f'{c3[i]/sum(c3.values()):.4f}' for i in range(3)))
    # bottom cells deterministic period: 2^n mod 6^k has period 2*3^(k-1) for n >= k
    say('\n## E2.3 bottom cell j of 2^n (n > j) has exact period 2*3^j in n (from the trit cone)')
    for j in range(6):
        P = 2 * 3**j
        assert all((2**n // 6**j) % 6 == (2**(n + P) // 6**j) % 6 for n in range(j + 1, j + 300))
        assert not all((2**n // 6**j) % 6 == (2**(n + P // 3) // 6**j) % 6 for n in range(j + 1, j + 300)) if j else True
    say('  ASSERTED j <= 5.')

def mode_CTRL():
    say('# Build 291 CTRL: gauntlet')
    # B3 and B32 through the CA: the micro-steps are T or (y+1)/2 = ceil halving; in base 6 (y+1)/2 for odd y:
    # y+1: bottom digit d0 odd -> d0+1 <= 6? d0=5 gives 6: CARRY. So the cooldown step is the only carry-bearing step.
    cnt = 0; mx = 0
    for y in range(1, 6**6, 2):
        d = digits(y, 6)
        k = 0
        while k < len(d) and d[k] == 5: k += 1
        if k: cnt += 1; mx = max(mx, k)
    say(f'  B3/B32 cooldown (y+1)/2: y+1 carries in base 6 iff the bottom cell is 5; a run of k fives carries k cells.')
    say(f'  odd y < 6^6 with a carry: {cnt} of {6**6//2}; longest carry run: {mx} (unbounded: y = 6^k - 1).')
    # but (y+1)/2 = T_{q=1}: base 2q = 2 ... in base 6 it is NOT the zero-carry form. Check the alternative:
    say('  (y+1)/2 = floor(y/2) + 1: halve (zero-carry) then add 1 to the bottom cell rho_0 + 3 pi_1; carries iff that cell is 5.')
    # halving: zero carry in base 6 (even rule alone). wire never grows: top law shrink only.
    say('  halving wire: even rule alone; top cell only shrinks; any K1 potential with w(1) > 0 ... see LP rows (halving excluded: trivial).')
    # base 4/5 for 406: doubling in base 4 = shift of bits: zero-carry? 2x in base 4: d'_j = 2(d_j mod 2) + floor(d_{j-1}/2): yes.
    for b in (4, 10, 6):
        h = b // 2
        for x in range(1, 5000):
            d = digits(x, b) + [0]
            e = [2 * (d[j] % h) + (d[j - 1] // h if j else 0) for j in range(len(d))]
            assert undig(e, b) == 2 * x
    say('  x -> 2x is a zero-carry radius-1 CA in every even base b: d\'_j = 2(d_j mod b/2) + floor(d_(j-1)/(b/2)). base 4, 6, 10 ASSERTED.')
    # ghosts 76/5 and 251/13: 6-adic periodic? 5 and 13 are units mod 6 -> purely periodic 6-adic expansions eventually.
    for num, den in ((76, 5), (251, 13)):
        # 6-adic digits of num/den
        x = F(num, den); ds = []
        for _ in range(40):
            # digit = x mod 6 in Z_6
            dig = (x.numerator * pow(x.denominator, -1, 6)) % 6
            ds.append(dig); x = (x - dig) / 6
        say(f'  {num}/{den} 6-adic cells (low first): {"".join(map(str, ds))}  -> eventually periodic row; the CA sees a rational ghost row')

if __name__ == '__main__':
    mode = sys.argv[1]
    _out = open(RAW + {'P0': 'P0.txt', 'TOP': 'E1_top.txt', 'LP': 'E1_LP.txt', 'CERT': 'E1_cert.txt', 'E2': 'E2.txt', 'FARKAS': 'E1_farkas.txt', 'CTRL': 'CTRL.txt'}[mode], 'w')
    {'P0': mode_P0, 'TOP': mode_TOP, 'LP': mode_LP, 'CERT': mode_CERT, 'E2': mode_E2, 'FARKAS': mode_FARKAS, 'CTRL': mode_CTRL}[mode]()

def growth_gap_check():
    """After a growth step, the next growth needs at least 3 more steps (top 1 -> 2 -> 4 -> grow). Exhaustive x < 6^7."""
    worst = 99
    for x in range(1, 6**7):
        L = len(digits(x, 6)); last = None; y = x
        for t in range(12):
            z = T(y); L2 = len(digits(z, 6))
            if L2 > L:
                if last is not None: worst = min(worst, t - last)
                last = t
            y, L = z, L2
    return worst
