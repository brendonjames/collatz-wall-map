"""Build 295: age-lattice hazard, the width ledger, B5 vs B5,2, and the C age engine's frontier.

modes: P0 | E1 | LEAK | E2 | CTRL        (python3 -I supermart295.py MODE)
Exact integer / Fraction arithmetic everywhere a claim is PROVED or COMPUTER-ASSISTED; floats only in MEASURED lines.
Tube convention (Build 289): survive step t iff frac((p/q)^t xi / q) not in (a/p, b/p).
  B_{3,2}: p, q, a, b = 9, 8, 4, 5.   B_5: 5, 4, 2, 3.
"""
import sys, os, time, math, glob, random
from fractions import Fraction as F
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, '..', 'raw')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'criticaltube289', 'scripts'))
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def dump(name):
    with open(os.path.join(RAW, name), 'w') as f: f.write('\n'.join(OUT) + '\n')

# ------------------------------------------------------------------ maps
def B5(y):
    if y % 2 == 0: return y // 2
    return (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4
def B52(y):
    if y % 2 == 0: return y // 2
    if y % 4 == 3: return (5 * y + 1) // 4
    return (25 * y + 7) // 8 if y % 8 == 1 else (25 * y + 11) // 8
def B32(y):
    if y % 2 == 0: return y // 2
    r = y % 8
    if r in (1, 5): return (3 * y + 1) // 4
    return (9 * y + 5) // 8 if r == 3 else (9 * y + 9) // 8

def fates(f, N, cap):
    """fate of every 1 <= y < N: the cycle (by its minimum) it falls into. Induction on y: stop when below y0."""
    def cyc_of(y):
        seen = []; s = set(); z = y
        while z not in s: s.add(z); seen.append(z); z = f(z)
        c = seen[seen.index(z):]; return min(c), c
    fate = {}; cycles = {}
    m, c = cyc_of(1); cycles[m] = c; fate[1] = m
    unres = []; longest = (0, 0); tallest = (0, 0)
    for y0 in range(2, N):
        y = y0; n = 0; vis = None; mx = y0
        while True:
            if y < y0: fate[y0] = fate[y]; break
            y = f(y); n += 1
            if y > mx: mx = y
            if y == y0 or (vis is not None and y in vis):
                m, c = cyc_of(y); cycles.setdefault(m, c); fate[y0] = m; break
            if n == 2000: vis = set()
            if vis is not None: vis.add(y)
            if n > cap: unres.append(y0); fate[y0] = '?'; break
        if fate[y0] != '?' and n > longest[0] and n < 2000: longest = (n, y0)
        if mx.bit_length() > tallest[0]: tallest = (mx.bit_length(), y0)
    return fate, cycles, unres, longest, tallest

# ------------------------------------------------------------------ lattice
def gap_count(p, a, N):
    """#{r in [0,N): a/p < r/N < (a+1)/p}"""
    lo = (a * N) // p + 1; hi = -((-(a + 1) * N) // p) - 1
    return max(0, hi - lo + 1)

def hazard_tree(p, s, a, e, D):
    """exact conditional hazards h_d on survivor sets S_d (k mod 2^(s d)), plus exact mean phi on S_d.
    x_d = p^(d-1) (p k + e) / 2^(s d). phi(x) = G(x) - x/p with G = gap measure in [0, x]."""
    b = a + 1; q = 1 << s
    surv = np.zeros(1, dtype=np.int64); rows = []
    for d in range(1, D + 1):
        N = 1 << (s * d); Np = 1 << (s * (d - 1))
        k = (surv[None, :] + Np * np.arange(q, dtype=np.int64)[:, None]).ravel()
        r = (pow(p, d - 1, N) * ((p * k + e) % N)) % N
        pr = p * r
        ing = (a * N < pr) & (pr < b * N)
        G = np.clip(pr - a * N, 0, N)           # p N G(x)
        phisum = int((G - r).sum())             # sum of p N phi(x)
        rows.append(dict(d=d, n=len(k), dead=int(ing.sum()), phi=F(phisum, p * N * len(k))))
        surv = k[~ing]
    return rows

# ------------------------------------------------------------------ P0
def P0():
    P('=== P0.1a B_5 on 1 <= y < 2^20 (even -> y/2; 3 mod 4 -> (5y+1)/4; 1 mod 4 -> (5y+3)/4) ===')
    t0 = time.time(); fate, cyc, unres, longest, tallest = fates(B5, 1 << 20, 10 ** 5)
    from collections import Counter
    cnt = Counter(fate.values())
    for m, c in sorted(cyc.items()):
        nodd = sum(z % 2 for z in c); mult = F(5, 4) ** nodd / F(2) ** (len(c) - nodd)
        P(f'  cycle {c}: length {len(c)}, odd steps {nodd}, slope product {mult} = {float(mult):.6f}, basin {cnt[m]}')
    P(f'  unresolved: {len(unres)}; longest stopping run {longest}; tallest excursion {tallest[0]} bits (y0 = {tallest[1]}); {time.time() - t0:.1f}s')
    P('  drift per return (odd/even each 1/2): (1/2) log2(5/4) - 1/2 =', f'{0.5 * math.log2(1.25) - 0.5:.4f} bits')
    P()
    P('=== P0.1b B_{5,2} (odd y: (5y+1)/2, a second odd step if that is odd, then forced cool) ===')
    P('  returns: even -> y/2; 3 mod 4 -> (5y+1)/4; 1 mod 8 -> (25y+7)/8; 5 mod 8 -> (25y+11)/8')
    for y in range(1, 4000, 2):     # derive the closed forms from the raw definition
        z = (5 * y + 1) // 2
        if z % 2 == 0: ref = z // 2
        else:
            w = (5 * z + 1) // 2; ref = w // 2 if w % 2 == 0 else (w + 1) // 2
        assert ref == B52(y)
    P('  closed forms checked against the raw definition on odd y < 4000: OK')
    dr = 0.5 * (-1) + 0.25 * math.log2(5 / 4) + 0.25 * math.log2(25 / 8)
    P(f'  drift per return (1/2, 1/4, 1/4): {dr:.5f} bits  -> geometric mean {2 ** dr:.5f}  (NEGATIVE, but barely)')
    t0 = time.time(); fate, cyc, unres, longest, tallest = fates(B52, 1 << 16, 2 * 10 ** 6)
    cnt = Counter(fate.values())
    for m, c in sorted(cyc.items()):
        nodd = [z for z in c if z % 2]
        mult = F(1)
        for z in c:
            mult *= F(1, 2) if z % 2 == 0 else (F(5, 4) if z % 4 == 3 else F(25, 8))
        P(f'  cycle {c}: length {len(c)}, slope product {mult} = {float(mult):.6f}, basin {cnt[m]}')
    P(f'  y < 2^16: unresolved {len(unres)}; tallest excursion {tallest[0]} bits from y0 = {tallest[1]}; {time.time() - t0:.1f}s')
    f20 = '/tmp/w295/b52_20.txt'
    if os.path.exists(f20):
        P('  y < 2^20 (separate run, same code):'); [P('   ', l.rstrip()) for l in open(f20)]
    P()
    P('=== P0.1c pure-relay real tubes: lambda * rho for u -> (p u + eps)/q, eps = +-|eps| chosen by class ===')
    P('  tail d_t = sum_r (q/p)^(r+1) eps_(t+r)/q has range length Delta = 2|eps|/(p - q); n_c allowed classes per period q')
    P('  allowed fraction rho = n_c * (q/p) * Delta / q   (if the class translates do not overlap), so lambda rho = 2 n_c |eps| / (q (p - q))')
    rows = [('B_{3,2} long relay  u=y+7', 9, 8, 2, 2), ('B_5 odd relay  u=y+2', 5, 4, 1, 2),
            ('B_{5,2} long relay  u=y+9/17', 25, 8, 2, 2)]
    for name, p, q, eps, nc in rows:
        lr = F(2 * nc * eps, q * (p - q)); Delta = F(2 * eps, p - q)
        P(f'  {name:32s} lambda = {p}/{q}, |eps| = {eps}, classes {nc}: Delta = {Delta}, lambda*rho = {lr}  '
          + ('CRITICAL' if lr == 1 else ('SUBCRITICAL' if lr < 1 else 'SUPERCRITICAL')))
    # B_{5,2} exact allowed set from scratch
    P('  B_{5,2} long relay from scratch: y = 1 mod 8 -> (25y+7)/8, y = 5 mod 8 -> (25y+11)/8, relay needs image = 1 mod 4.')
    P('    ghosts: (25y+7)/8 = y at y = -7/17; (25y+11)/8 = y at y = -11/17 (rational, not integers). u = y + 9/17: u -> (25u -+ 2)/8.')
    dmax = F(2, 25) / (1 - F(8, 25))
    lo1, hi1 = F(-2, 25) - F(8, 25) * dmax, F(-2, 25) + F(8, 25) * dmax
    P(f'    |d| <= {dmax}; class y=1 mod 8: d in [{lo1}, {hi1}]  (length {hi1 - lo1}); class 5: mirror')
    rho = 2 * (hi1 - lo1) / 8
    P(f'    allowed fraction of a/8 mod 1 (interval hull, an over-count): rho <= {rho}; lambda * rho <= {F(25, 8) * rho}  -> SUBCRITICAL')
    P('    and the true set is thinner still: with contraction 8/25 < 1/2 the tails form a Cantor set of dimension log 2 / log(25/8) =',
      f'{math.log(2) / math.log(25 / 8):.4f}')
    P()
    P('=== P0.1d B_5 real tube (2/5, 3/5), C age engine (exact), out to t = 30,000 ===')
    for fn in sorted(glob.glob(os.path.join(RAW, 'P0_B5_tube_*.txt')), key=lambda s: int(s.split('_')[-2])):
        A, B = fn.split('_')[-2], fn.split('_')[-1][:-4]
        ext = [l for l in open(fn) if l.startswith(('EXTINCT', 'ALIVE'))]
        P(f'  [{A}, {B}]: {ext[0].strip() if ext else "?"}')
    P('  5/4 cascade: a_t(5 xi/4) = (5/4)^t (5/4) xi = a_(t+1)(xi), so G(5 xi / 4) = G(xi) - 1 whenever G(xi) >= 1 (PROVED, same one line).')
    rng = random.Random(295); bad = 0
    def G(xi, p, q, a, T=400):
        for t in range(T):
            x = (F(p, q) ** t) * xi / q; fr = x - (x.numerator // x.denominator)
            if F(a, p) < fr < F(a + 1, p): return t
        return None
    for _ in range(300):
        xi = F(rng.randrange(64 * 10 ** 6, 128 * 10 ** 6), 10 ** 6)
        g = G(xi, 5, 4, 2, 120)
        if g is not None and g >= 1:
            g2 = G(xi * F(5, 4), 5, 4, 2, 120)
            bad += (g2 != g - 1)
    P(f'  exact check on 300 random rational xi in [64, 128]: {bad} cascade violations')
    P('  age-1 lattice: (5k + 2 or 3)/4 mod 1 in {0, 1/4, 2/4, 3/4}; only 2/4 lies in (2/5, 3/5): c_1 = 1/4 > 1/5 (PROVED).')
    P()
    P('=== P0.2 B_{3,2} unconditional age-d lattice clip counts c_d = #{r mod 8^d : 4/9 < r/8^d < 5/9} / 8^d ===')
    P('  (9 is a unit mod 8^d, so 9^(d-1)(9k+e) runs over every residue once as k does: c_d is the same for e = 4 and 5)')
    for d in range(1, 11):
        N = 8 ** d; c = gap_count(9, 4, N)
        P(f'  d = {d:2d}: c_d = {c}/{N} = {c / N:.6f}   (c_d - 1/9 = {F(c, N) - F(1, 9)})')
    P('  Age-2 mystery: an edge that reaches age 2 already survived age 1, i.e. 9k + e != 4 mod 8.')
    for e in (4, 5):
        alive = [k for k in range(64) if (9 * k + e) % 8 != 4]
        hit = [k for k in alive if 4 * 64 < 9 * ((81 * k + 9 * e) % 64) < 5 * 64]
        allhit = [k for k in range(64) if 4 * 64 < 9 * ((81 * k + 9 * e) % 64) < 5 * 64]
        P(f'    e = {e}: survivors of age 1 among k mod 64: {len(alive)}; of them in the gap at age 2: {len(hit)} -> {F(len(hit), len(alive))};'
          f' unconditional {len(allhit)}/64; every age-2 hit is an age-1 survivor: {set(hit) == set(allhit)}')
    P('  So the conditional rate is 7/56 = 1/8 exactly (Build 289 measured 0.1242 / 0.1256): the 7 hitting residues 29..35 (mod 64)')
    P('  are = 5, 6, 7, 0, 1, 2, 3 mod 8, none = 4 mod 8, so conditioning removes 8 non-hitters and keeps all 7 hitters.')
    dump('P0.txt')

# ------------------------------------------------------------------ E1
def E1():
    P('=== E1.1 exact conditional hazard h_d on survivor sets S_d (numpy, exact integers) ===')
    for name, p, s, a, D in (('B_{3,2} (9/8, gap (4/9,5/9))', 9, 3, 4, 9), ('B_5 (5/4, gap (2/5,3/5))', 5, 2, 2, 13)):
        P(f'--- {name} ---')
        base = F(p - 1, p)
        for e in (a, a + 1):
            t0 = time.time(); rows = hazard_tree(p, s, a, e, D)
            P(f'  e = {e} ({time.time() - t0:.1f}s)')
            prod = F(1); allbelow = True
            for r in rows:
                h = F(r['dead'], r['n']); prod *= 1 - h
                below = prod < base ** r['d']; allbelow &= below
                P(f'   d={r["d"]:2d} |S_d|={r["n"]:>11d} hit={r["dead"]:>10d} h_d={float(h):.6f} ({"> 1/p" if h > F(1, p) else ("< 1/p" if h < F(1, p) else "= 1/p")})'
                  f'  prod(1-h)=|S_(d+1)|/{2 ** s}^d={float(prod):.6f}  vs ((p-1)/p)^d={float(base ** r["d"]):.6f}  ratio {float(prod / base ** r["d"]):.5f}'
                  f'  below: {below}  E[phi|S_d] = {r["phi"]}')
            P(f'   strictly below ((p-1)/p)^D for every D <= {D}: {allbelow}')
    P('  Build 289 measured age-hit rates (L / R): 0.1264/0.1258, 0.1242/0.1256, 0.1103/0.1102, 0.1119/0.1126, 0.1106/0.1099')
    P()
    P('=== E1.2 the width ledger: why clip rate is not width loss ===')
    P('  For any closed piece [L, R] stretched to step t, the measure removed by the open gaps is exactly')
    P('     removed = s/p + phi(frac R) - phi(frac L),   phi(x) = G(x) - x/p,   G(x) = |[0, x] cap (a/p, b/p)|.')
    P('  (Over the reals the cumulative gap measure is floor(x)/p + G(frac x) = x/p + phi(frac x); subtract at R and L. Exact for every piece,')
    P('   swallowed pieces included.)')
    P('  phi is odd about 1/2: phi(1 - x) = -phi(x) because the gap is centred (a + b = p). The map k -> k* = -k - 2a p^(-1) (mod q^d)')
    P('  sends p^(j-1)(p k + a) to its negative at every age j <= d, so it maps the survivor set S_d onto itself and negates every')
    P('  position; hence E[phi | S_d] = 0 at every age (same for e = b):')
    P('  the conditional lattice is width-NEUTRAL. Exact values printed above (column E[phi|S_d]) are all 0.')
    dump('E1.txt')

# ------------------------------------------------------------------ LEAK: exact ledger on real runs
def LEAK(blocks=((256, 512, 2000), (512, 1024, 12000))):
    from tube289 import _floor
    P('=== LEAK: exact width ledger on the real tube (B_{3,2}) ===')
    P('  W_t = total x-width after the step-t cut; S_t = (9/8) W_(t-1). Identity: W_t = W_(t-1) - excess_t, excess_t = sum phi(R) - phi(L).')
    def phi_exact(X, d):
        N = 9 * 8 ** d; r = X % N         # frac = r / N
        G = min(max(9 * r - 4 * N, 0), N)  # 9 N G(frac)  (gap of measure 1/9 -> 9N G in [0, N])
        return F(G - r, 9 * N)
    for A, B, T in blocks:
        pieces = [(9 * A, 1, 9 * B, 1)]
        from tube289 import _le
        tot_S = F(0); tot_rem = F(0); W0 = None; Wprev = None; exc_tot = F(0); maxdev = 0
        side_age = {}
        t0 = time.time()
        for t in range(T + 1):
            before = F(0); exc = F(0); new = []
            for XL, dL, XR, dR in pieces:
                wnum = XR * 8 ** dL - XL * 8 ** dR; before += F(wnum, 9 * 8 ** (dL + dR))
                if t >= 1:
                    pl = phi_exact(XL, dL); pr = phi_exact(XR, dR); exc += pr - pl
                    for side, ph, d in (('L', pl, dL), ('R', pr, dR)):
                        key = (side, min(d, 8)); v = side_age.setdefault(key, [0, 0.0]); v[0] += 1; v[1] += float(ph)
                kL = _floor(XL, dL); kR = _floor(XR, dR); cX, cd = XL, dL
                for k in range(kL - 1, kR + 1):
                    lo = 9 * k + 4; hi = 9 * k + 5
                    if _le(hi, 0, cX, cd) or _le(XR, dR, lo, 0): continue
                    if _le(cX, cd, lo, 0): new.append((cX, cd, lo, 0))
                    cX, cd = hi, 0
                    if not _le(cX, cd, XR, dR): break
                if _le(cX, cd, XR, dR): new.append((cX, cd, XR, dR))
            after = sum((F(c * 8 ** b_ - a_ * 8 ** d_, 9 * 8 ** (b_ + d_)) for a_, b_, c, d_ in new), F(0))
            if t == 0: W0 = after
            else:
                tot_S += before; tot_rem += before - after; exc_tot += exc
                assert before - after == before / 9 + exc, 'ledger identity failed'
                assert after == Wprev - exc
            Wprev = after
            pieces = [(9 * a_, b_ + 1, 9 * c, d_ + 1) for a_, b_, c, d_ in new]
            if not pieces: break
        P(f'  [{A}, {B}]: extinct at t = {t}; identity removed_t = S_t/9 + excess_t checked exactly at every step; W_t = W_(t-1) - excess_t exact.')
        P(f'     W_0 = {float(W0):.6f}; sum of excess over the run = {float(exc_tot):.6f}; equal to W_0 exactly: {exc_tot == W0}')
        P(f'     removed/stretched = {float(tot_rem / tot_S):.6f} = 1/9 + W_0/sum S = {float(F(1, 9) + W0 / tot_S):.6f}  (exact equality: {tot_rem / tot_S == F(1, 9) + W0 / tot_S}); {time.time() - t0:.0f}s')
        P('     empirical mean phi by side and age (MEASURED; lattice prediction 0):')
        P('      ' + '  '.join(f'{s}{d}:{side_age[(s, d)][1] / side_age[(s, d)][0]:+.2e}' for d in range(1, 9) for s in 'LR' if (s, d) in side_age))
    P('  READING: removed/stretched - 1/9 = W_0 / sum_t S_t is forced by extinction itself (W_T = 0). It is the bill for dying,')
    P('  not a per-step drift that causes dying. A fair martingale that happens to die shows exactly the same "leak".')
    dump('LEAK.txt')

# ------------------------------------------------------------------ E2: frontier from the C engine
def xi_of(X0, j, t, p, s, digits=30):
    q = 1 << s
    x = F(X0, p) if j == 0 else F(p ** (j - 1) * X0, q ** j)     # x = p^(j-1) X0 / q^j  (j = 0: a cut born this step)
    xi = q * x * F(q, p) ** t
    ip = xi.numerator // xi.denominator; rem = xi - ip
    return f'{ip}.' + str((rem.numerator * 10 ** digits) // rem.denominator).zfill(digits)

def E2():
    P('=== E2 C lazy-age engine (scripts/agetube295.c): cross-checks and frontier ===')
    for fn in ['E2_crosscheck.txt']:
        f = os.path.join(RAW, fn)
        if os.path.exists(f): [P('  ' + l.rstrip()) for l in open(f)]
    for fn in sorted(glob.glob(os.path.join(RAW, 'E2_block_*.txt')), key=lambda s: int(s.split('_')[-2])):
        A, B = fn.split('_')[-2], fn.split('_')[-1][:-4]
        L = open(fn).read().split('\n')
        prog = [l for l in L if l.startswith('PROG')]; end = [l for l in L if l.startswith(('EXTINCT', 'ALIVE'))]
        P(f'--- [{A}, {B}] ---')
        for l in prog[::max(1, len(prog) // 12)] + prog[-1:]: P('   ', l)
        P('   ', end[0] if end else f'(no end line: stopped at the time cap; last {prog[-1] if prog else "?"})')
        for l in L:
            if l.startswith('LAST'):
                f_ = l.split(); t = int(f_[1][2:]); X0L = int(f_[2], 16); jL = int(f_[3]); X0R = int(f_[4], 16); jR = int(f_[5])
                P(f'    last survivor at t = {t}: xi in [{xi_of(X0L, jL, t, 9, 3)}, {xi_of(X0R, jR, t, 9, 3)}]')
    dump('E2.txt')

# ------------------------------------------------------------------ CTRL
def CTRL():
    P('=== CTRL lethal controls for the Build 295 mechanisms ===')
    # 1. width-neutral lattice on other gaps / slopes
    P('  [phi-neutrality] mean phi on the conditional lattice for other critical single-branch tubes p/(p-1):')
    for p, s in ((3, 1), (5, 2), (9, 3), (17, 4)):
        q = 1 << s
        if p - q != 1: continue
        a = (p - 1) // 2
        rows = hazard_tree(p, s, a, a, min(8, 24 // s))
        P(f'    lambda = {p}/{q}, gap ({a}/{p}, {a + 1}/{p}): h_1 = {F(rows[0]["dead"], rows[0]["n"])} vs 1/p; E[phi|S_d] = {[str(r["phi"]) for r in rows]}')
    P('    (p = 3, q = 2: the B_3-type relay; p = 17, q = 16: a deeper critical relay. All neutral.)')
    # 2. non-centred gap: neutrality should FAIL (this is what makes the control lethal)
    P('  [off-centre gap] same lattice, gap (3/9, 4/9) (not centred): E[phi | S_d] for e = 3 and e = 4:')
    for e in (3, 4):
        rows = hazard_tree(9, 3, 3, e, 6)
        P(f'    e = {e}: {[str(r["phi"]) for r in rows]}')
    P('    -> with no reflection symmetry the conditional lattice is NOT width-neutral; neutrality is a symmetry fact, not luck.')
    # 3. ghosts: xi = 0 is a permanent survivor; reflection
    P('  [negative cycles / ghosts] B_{3,2} ghosts -5, -9 (u = +-2) and B_5 ghosts -1, -3 (u = -+1) have xi = 0: a_t = 0 forever,')
    P('    frac 0 is never in the gap, so xi = 0 survives every step. Every argument here is symmetric under xi -> -xi, so it cannot')
    P('    tell positive blocks from the negative side where the ghost cycles live: lattice hazards alone can never prove extinction.')
    for name, f, ys in (('B_{3,2}', B32, (-5, -9, -17)), ('B_5', B5, (-1, -3)), ('B_{5,2}', B52, (-1, -3, -5))):
        rep = []
        for y in ys:
            z = y; orb = []
            for _ in range(12): orb.append(z); z = f(z)
            rep.append(f'{y}: {orb[:6]}')
        P(f'    {name}: ' + ' | '.join(rep))
    # 4. 5x+1: drift not relay
    P('  [5x+1] odd y -> (5y+1)/2, image odd iff y = 1 mod 4 -> u = y + 1/3 maps u -> 5u/2 exactly: one class, eps = 0, Delta = 0,')
    P('    lambda * rho = 0. The pure-odd relay tube is empty; 5x+1 diverges by positive drift (1/2)log2(5/2) - 1/2 = '
      f'{0.5 * math.log2(2.5) - 0.5:+.4f} bits/step, not by a tube. B_{{5,2}} sits at {0.5 * -1 + 0.25 * math.log2(1.25) + 0.25 * math.log2(3.125):+.4f}: the same kind of machine, just under the line.')
    P('  [halving] slope 1/2 < 1: no relay, no tube. [B_3] relay slope 3/4 < 1 (p < q): contracting, no tube.')
    # 5. rational ghosts on B_{3,2}
    P('  [rational ghosts 76/5, 251/13 for 3x+1] they are 3x+1 cycles in Q with odd denominators; on the tube side they have bounded')
    P('    orbits, so xi = lim (8/9)^t u_t = 0: they sit at the permanent survivor xi = 0, outside every block [A, 2A]. Not a threat, not a test.')
    P('  [base 4 / base 5] B_5 is the q = 4 analogue: its tube is run with the same engine (P0.1d); the lattice is mod 4^d.')
    dump('CTRL.txt')

if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'P0'
    {'P0': P0, 'E1': E1, 'LEAK': LEAK, 'E2': E2, 'CTRL': CTRL}[m]()
