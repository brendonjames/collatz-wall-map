# Build 555 Part A: exact circle-arc audit (Fractions only), controls, and the homogeneous W-cube.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/audit555.py
# Writes raw/A.txt and raw/A.json.
#
# Chart: y = 4W - 5 (W integer <=> y = 3 mod 4).  One W-test: survive iff W mod 8 in {0, 7}; letter eps = 1 iff W = 7 mod 8;
# then 8 W' = 9 W + eps.  W survives K-1 tests  <=>  freerun(y) >= K.
# Real lift: X_t = W_t + theta_t, theta_t = (1/9) sum_s eps_(t+s) (8/9)^s, so 8 X_(t+1) = 9 X_t and X_t = 8 beta (9/8)^t.
# Finite horizon (letters eps_0..eps_(K-2) known): the valid beta form the open interval
#     ( (W0 + A)/8 , (W0 + A + (8/9)^(K-1))/8 ),   A = (1/9) sum_(s<K-1) eps_s (8/9)^s.
import os, sys, json, random, math, time
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
os.makedirs(RAW, exist_ok=True)
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y); k += 1
    return k
def dist(a):                       # distance to the nearest integer, exact
    f = a - (a.numerator // a.denominator)
    return min(f, 1 - f)
def nearest(a):                    # (k, delta) with a = k + delta, |delta| <= 1/2
    k = a.numerator // a.denominator
    if a - k > F(1, 2): k += 1
    return k, a - k
def letters(W, cap):
    """run the W-chart: returns (list of W_t for t = 0..j, list of eps_t for t < j) where j = tests passed (<= cap)."""
    Ws = [W]; eps = []
    while len(eps) < cap:
        w = Ws[-1]
        if ((w + 1) & 7) > 1: break
        eps.append(1 if w & 7 == 7 else 0); Ws.append(w + ((w + 1) >> 3))
    return Ws, eps
def arc(W0, eps):
    n = len(eps); q = F(8, 9)
    A = sum((F(e, 9) * q**s for s, e in enumerate(eps)), F(0))
    return (W0 + A) / 8, (W0 + A + q**n) / 8
def check_beta(beta, Ws, eps):
    """the finite-horizon conditions at t = 0..len(eps)-1 and the reconstruction W_t = floor(8 beta (9/8)^t), t = 0..len(eps)."""
    n = len(eps); x = beta; ok = True; ks = []; ds = []
    for t in range(n + 1):
        X8 = 8 * x
        if X8.numerator // X8.denominator != Ws[t]: return False, None, None
        if t < n:
            d = dist(x)
            if not (0 < d < F(1, 9)): return False, None, None
            k, de = nearest(x); ks.append(k); ds.append(de)
        x = x * F(9, 8)
    return ok, ks, ds
def laws(ks, eps):
    """alternating law s_t = 8 k_(t+1) - 9 k_t = eps_(t+1) - eps_t, partial sums in {-1, 0, 1}, mod-8 law k_t mod 8 in {0, 1, 7}."""
    bad = 0; ps = 0
    for t in range(len(ks) - 1):
        s = 8*ks[t + 1] - 9*ks[t]
        if s != eps[t + 1] - eps[t]: bad += 1
        ps += s
        if ps not in (-1, 0, 1): bad += 1
        r = ks[t] % 8
        if r not in (0, 1, 7) or (r == 7 and s != 1) or (r == 1 and s != -1) or (r == 0 and s != 0): bad += 1
    return bad
def probe(W0, eps, Ws):
    """interior points pass; points just outside both ends fail (exact)."""
    lo, hi = arc(W0, eps); w = hi - lo; bad = 0; KS = None
    for frac in (F(1, 2), F(1, 1000), F(999, 1000), F(1, 3)):
        ok, ks, ds = check_beta(lo + frac * w, Ws, eps)
        if not ok: bad += 1
        elif frac == F(1, 2): KS = ks
    for b in (lo - w / 10**6, hi + w / 10**6, lo, hi):
        ok, _, _ = check_beta(b, Ws, eps)
        if ok: bad += 1
    return bad, KS, lo, hi
t0 = time.time()
# ---------------- records K = 2..72
lad = {}
import re
for fn in ('cubemitm508/raw/P0_ladder_B32.txt', 'cubemitm508/raw/E1_ladder_B32.txt', 'hullseries511/raw/E1_ladder_K61_62.txt'):
    for ln in open(os.path.join(ROOT, fn)):
        mm = re.match(r'K (\d+) m_K (\d+)', ln)
        if mm: lad[int(mm.group(1))] = int(mm.group(2))
for ln in open(os.path.join(ROOT, 'calendarzero544/raw/E2_ladder_fixed.txt')):
    for K, v in json.loads(ln)['ladder'].items(): lad[int(K)] = int(v['m'])
def cube_min(K):
    """least W >= 2 below 8^(K-1) surviving K-1 W-tests, from the homogeneous cube (all 2^(K-1) corners)."""
    M = 8**(K - 1); G = [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
    best = None; sums = [0]
    for g in G: sums = sums + [(x + g) % M for x in sums]
    for W in sums:
        if W >= 2 and (best is None or W < best): best = W
    return 4*best - 5
for K in range(2, 20):                      # small K from the cube; K <= 12 also by a straight scan
    y = cube_min(K)
    if K <= 12:
        z = 3
        while freerun(z) < K: z += 4
        assert z == y, (K, z, y)
    if K in lad: assert lad[K] == y, (K, lad[K], y)
    lad[K] = y
Ks = list(range(2, 73)); assert all(K in lad for K in Ks)
badR = 0; badL = 0; recs = []
for K in Ks:
    m = lad[K]; W0 = (m + 5) // 4
    Ws, eps = letters(W0, K - 1)
    assert len(eps) == K - 1 and freerun(m) >= K and all(freerun(y) < K for y in range(3, min(m, 4000), 4))
    b, ks, lo, hi = probe(W0, eps, Ws); badR += b
    badL += laws(ks, eps) if ks else 1
    # nested shrinkage: the K+1 arc of the same W0 (if it survives one more test) sits inside the K arc
    Ws2, eps2 = letters(W0, K)
    nest = None
    if len(eps2) == K:
        lo2, hi2 = arc(W0, eps2); nest = lo <= lo2 and hi2 <= hi and (hi2 - lo2) == (hi - lo) * F(8, 9)
    beta = (lo + hi) / 2
    recs.append(dict(K=K, W0=W0, eps=''.join(map(str, eps)), ones=sum(eps), lo=lo, hi=hi, beta=beta, nest=nest, k0=ks[0]))
rec(f'B1 records K = 2..72 ({len(Ks)} minimizers m_K): for each, the exact open beta arc ((W0 + A)/8, (W0 + A + (8/9)^(K-1))/8); 4 interior rationals pass every condition '
    f'(W_t = floor(8 beta (9/8)^t) for t <= K-1, 0 < ||beta (9/8)^t|| < 1/9 for t <= K-2) and both endpoints and points 10^-6 widths outside fail: failures {badR}')
rec(f'B1 alternating law s_t = 8 k_(t+1) - 9 k_t = eps_(t+1) - eps_t, partial sums in {{-1, 0, 1}}, and k_t mod 8 in {{0, 1, 7}} with 7 -> s = +1, 1 -> s = -1, 0 -> s = 0, on every record: failures {badL}')
nn = [r['nest'] for r in recs if r['nest'] is not None]
rec(f'B1 nested arcs: when the record W0 survives one more test the next arc sits inside and is exactly 8/9 as wide ({len(nn)} cases, all True: {all(nn)})')
# ---------------- 200,000 random starts
random.seed(555); NR = 200000; badr = 0; badl = 0; died = 0; lens = {}
for i in range(NR):
    y = 4 * random.randrange(1, 2**80) + 3; W0 = (y + 5) // 4
    Ws, eps = letters(W0, 200); j = len(eps); lens[j] = lens.get(j, 0) + 1
    if freerun(y) != j + 1: badr += 1; continue
    if j == 0:
        # dies at the first test: every beta with floor(8 beta) = W0 has ||beta|| >= 1/8
        lo, hi = F(W0, 8), F(W0 + 1, 8)
        for frac in (F(0), F(1, 7), F(1, 2), F(6, 7)):
            if dist(lo + frac * (hi - lo)) < F(1, 8): badr += 1
        died += 1; continue
    b, ks, lo, hi = probe(W0, eps, Ws); badr += b; badl += laws(ks, eps)
    # death at test j: for beta inside the arc, ||beta (9/8)^j|| >= 1/8
    for frac in (F(1, 2), F(1, 1000), F(999, 1000)):
        bb = (lo + frac * (hi - lo)) * F(9, 8)**j
        if dist(bb) < F(1, 8): badr += 1
    died += 1
rec(f'B2 {NR} random starts y = 3 mod 4 below 2^82: freerun(y) = tests passed + 1 on all; arc probes as in B1 and, at the death step j, ||beta (9/8)^j|| >= 1/8 > 1/9 at 3 interior points of the arc; '
    f'failures {badr}; alternating/mod-8 law failures {badl}; run-length histogram (tests passed: count) {dict(sorted(lens.items())[:10])}')
OUT['B'] = dict(records_fail=badR, laws_fail=badL, random_fail=badr, random_laws_fail=badl, lens=lens)
# ---------------- beta_K statistics
def simplest(lo, hi):
    """the rational with least denominator strictly inside (lo, hi) (continued-fraction descent)."""
    fl = lo.numerator // lo.denominator
    if fl + 1 < hi: return F(fl + 1)
    if lo == fl:
        n = int((1 / (hi - fl)).__floor__()) + 1; return fl + F(1, n)
    return fl + 1 / simplest(1 / (hi - fl), 1 / (lo - fl))
def cf(x, n=12):
    out = []
    for _ in range(n):
        a = x.numerator // x.denominator; out.append(a); x -= a
        if x == 0: break
        x = 1 / x
    return out
st = []
for r in recs:
    lo, hi = r['lo'], r['hi']; s = simplest(lo, hi)
    fb = r['beta'] - (r['beta'].numerator // r['beta'].denominator)
    st.append(dict(K=r['K'], log2beta=round(math.log2(r['beta']), 4), slope=round(math.log2(r['beta']) / r['K'], 4), frac=float(fb), dist=float(dist(r['beta'])),
                   ones=r['ones'], density=round(r['ones'] / (r['K'] - 1), 4), k0mod8=r['k0'] % 8, arc_log2=round(math.log2(hi - lo), 3),
                   simplest_den_log2=round(math.log2(s.denominator), 3), cf_frac=cf(fb, 8)))
for x in st:
    if x['K'] in (2, 3, 5, 10, 20, 30, 40, 50, 55, 60, 66, 70, 72):
        rec(f"  K {x['K']:2d}  log2 beta {x['log2beta']:8.3f}  log2 beta / K {x['slope']:.3f}  ||beta|| {x['dist']:.4f}  letter-1 density {x['density']:.3f}  k0 mod 8 {x['k0mod8']}  arc width 2^{x['arc_log2']}  simplest rational in arc: denominator 2^{x['simplest_den_log2']}")
dd = [x['dist'] for x in st]; den = [x['density'] for x in st if x['K'] >= 20]
rec(f'B3 beta_K over K = 2..72 (MEASURED): ||beta_K|| max {max(dd):.4f} (< 1/9 = 0.1111 as it must be), mean {sum(dd)/len(dd):.4f}; letter-1 density over K >= 20 mean {sum(den)/len(den):.3f} '
    f'range [{min(den):.3f}, {max(den):.3f}]; log2 beta_K / K at K = 72: {st[-1]["slope"]:.3f}; least denominator of a rational inside the arc at K = 72: 2^{st[-1]["simplest_den_log2"]} '
    f'(arc width 2^{st[-1]["arc_log2"]}, so width^(-1/2) = 2^{-st[-1]["arc_log2"]/2:.2f})')
OUT['beta_stats'] = st
# ---------------- controls
# ghosts: W = 0 (y = -5) letters all 0, theta = 0; W = -1 (y = -9) letters all 1, theta = 1, X = 0. B32P y = 7: W = 3, 8 W' = 9 W - 3, theta = -3, X = 0.
g = []
for W, e in ((0, 0), (-1, 1)):
    w = W; ok = True
    for _ in range(50):
        if w % 8 not in (0, 7) or (1 if w % 8 == 7 else 0) != e: ok = False
        w = (9*w + e) // 8
    th = F(e, 9) * 9                  # (1/9) sum e (8/9)^s = e
    g.append(ok and w == W and W + th == 0)
y = 7; okp = True
for _ in range(50):
    y2 = (9*y - 7)//8 if y % 8 == 7 else None; okp &= y2 == 7; y = y2
Wp = (7 + 5)//4
rec(f'C1 ghosts: y = -5 (W = 0, every letter 0, theta = 0) and y = -9 (W = -1, every letter 1, theta = 1) give X_0 = 0, beta = 0: {all(g)}; '
    f'B32P y = 7: W = {Wp}, 8 W\' = 9 W - 3 on the 7-branch, letters all -3, theta = (1/9) sum (-3)(8/9)^s = -3, X_0 = W + theta = 0, beta = 0: {okp and Wp - 3 == 0}')
# TWIN98: z -> (9z + d)/8, d = -9z mod 8 in [-3, 4]; theta = (1/9) sum d (8/9)^s in [-3, 4]; X/8 = z/8 + theta/8 hits every class mod 1
random.seed(98); bins = [0]*72; mx = F(0)
def twin(z):
    d = (-9*z) % 8
    if d > 4: d -= 8
    return (9*z + d)//8, d
for i in range(20000):
    z = random.randrange(1, 2**60); zs = [z]; ds = []
    for _ in range(80):
        z, d = twin(z); zs.append(z); ds.append(d)
    th = sum((F(d, 9) * F(8, 9)**s for s, d in enumerate(ds[:60])), F(0))
    x = (zs[0] + th) / 8
    for t in range(0, 12):
        fx = x - (x.numerator // x.denominator); bins[int(fx * 72)] += 1
        mx = max(mx, dist(x)); x = x * F(9, 8)
rec(f'C2 TWIN98 (MEASURED + PROVED): every residue z mod 8 has a legal digit d in [-3, 4], so there is no forbidden class; 20000 random orbits, 12 times each, '
    f'put beta (9/8)^t mod 1 in all {sum(1 for b in bins if b)}/72 bins, max ||.|| = {float(mx):.4f} (B32 never exceeds 1/9 = 0.1111)')
# B52: (25y+5)/8 on 3 mod 8, (25y+1)/8 on 7 mod 8. Chart V = (17y + 5)/4 (integer iff y = 3 mod 4): 8 V' = 25 V - 17 eps, survive iff V = eps mod 8.
# theta = -(17/25) sum eps (8/25)^s in [-1, 0]; X = V + theta, 8 X' = 25 X; ||X/8|| <= 1/25.
def stepB52(y): return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
okc = True
for y in range(3, 4*10**5, 4):
    V = (17*y + 5)//4; surv = stepB52(y) % 4 == 3
    if surv != (V % 8 in (0, 1)): okc = False
    if surv:
        e = V % 8; V2 = (17*stepB52(y) + 5)//4
        if 8*V2 != 25*V - 17*e or (y % 8 == 7) != (e == 1): okc = False
random.seed(52); mxB = F(0); nB = 0; mxB_by = {}
for i in range(200000):
    y = 4*random.randrange(1, 2**70) + 3; V = (17*y + 5)//4; Vs = [V]; es = []
    while len(es) < 60 and V % 8 in (0, 1):
        e = V % 8; es.append(e); V = (25*V - 17*e)//8; Vs.append(V)
    n = len(es)
    if n < 6: continue
    # the arc for these letters: theta_0 = -(17/25) sum_(s<n) eps_s (8/25)^s - (17/25)(8/25)^n * u, u in [0, 25/17]
    base = -F(17, 25) * sum((e * F(8, 25)**s for s, e in enumerate(es)), F(0))
    for u in (F(0), F(25, 34), F(25, 17)):
        x = (Vs[0] + base - F(17, 25) * F(8, 25)**n * u) / 8
        for t in range(n):
            d = dist(x); mxB = max(mxB, d)
            if d > F(1, 25): okc = False
            x *= F(25, 8)
    nB += 1
rec(f'C3 B52: chart V = (17y + 5)/4, 8 V\' = 25 V - 17 eps, survive iff V = eps mod 8 (checked on every y = 3 mod 4 below 4*10^5: {okc}); '
    f'the real lift gives ||beta (25/8)^t|| <= 1/25 at every surviving step ({nB} random runs of 6+ steps, 3 points of each arc, max {float(mxB):.5f}, 1/25 = 0.04, 1/17 = {1/17:.5f})')
rec('C3 note: the half-width comes out 1/25, not 1/17. Letter 0 needs theta in [-8/25, 0], letter 1 needs 1 + theta in [0, 8/25]; dividing by 8 gives |frac| <= 1/25. '
    'The 17 = 25 - 8 is the kick size in 8 V\' = 25 V - 17 eps, and it is what sets theta in [-1, 0]; the arc itself is 1/P on both sides (P = 9 gives 1/9).')
OUT['controls'] = dict(ghost=all(g), b32p=okp, twin_bins=sum(1 for b in bins if b), twin_max=float(mx), b52_chart=okc, b52_max=float(mxB), b52_runs=nB)
# ---------------- homogeneous W-cube, NOT involution, branchless step
def gens(K):
    M = 8**(K - 1); return M, [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
okc1 = True; ncorn = 0
for K in range(2, 13):
    M, G = gens(K)
    corners = {}
    for mask in range(1 << (K - 1)):
        W = sum(G[t] for t in range(K - 1) if mask >> t & 1) % M; corners[mask] = W; ncorn += 1
        Ws, eps = letters(W, K - 1)
        if len(eps) != K - 1 or sum(e << t for t, e in enumerate(eps)) != mask: okc1 = False
        if corners.get(mask) + (sum(G[t] for t in range(K - 1) if not mask >> t & 1) % M) != M - 1: okc1 = False
        if (sum(G[t] for t in range(K - 1) if not mask >> t & 1) % M) != (M - 1) ^ W: okc1 = False
    # the cube is exactly the survivors below 8^(K-1)
    surv = sorted(W for W in range(M) if len(letters(W, K - 1)[1]) == K - 1) if K <= 9 else None
    if surv is not None and surv != sorted(corners.values()): okc1 = False
    if corners[0] != 0 or corners[(1 << (K - 1)) - 1] != M - 1: okc1 = False
random.seed(5555); okc2 = True
for _ in range(3000):
    K = random.randint(13, 75); M, G = gens(K); mask = random.getrandbits(K - 1)
    W = sum(G[t] for t in range(K - 1) if mask >> t & 1) % M; Wb = sum(G[t] for t in range(K - 1) if not mask >> t & 1) % M
    Ws, eps = letters(W, K - 1)
    if W + Wb != M - 1 or Wb != (M - 1) ^ W or len(eps) != K - 1 or sum(e << t for t, e in enumerate(eps)) != mask: okc2 = False
okb = True
for W in range(-4096, 1 << 20):
    s1 = ((W + 1) & 7) <= 1; s2 = W % 8 in (0, 7)
    if s1 != s2: okb = False
    if s2 and W + ((W + 1) >> 3) != (9*W + (1 if W % 8 == 7 else 0)) // 8: okb = False
    if s2 and W >= 1 and 4*(W + ((W + 1) >> 3)) - 5 != stepy(4*W - 5): okb = False
rec(f'D1 W-cube: for K = 2..12 all {ncorn} corners sum eps_t g_t mod 8^(K-1) (g_t = -8^t 9^-(t+1)) run K-1 W-tests reading exactly their mask, the cube equals the full survivor set below 8^(K-1) (K <= 9, by scanning), '
    f'0 and 8^(K-1) - 1 are the all-0 and all-1 corners, and W0(eps) + W0(not eps) = 8^(K-1) - 1 = (8^(K-1) - 1) xor W0(eps): {okc1}; 3000 random masks at K = 13..75: {okc2}')
rec(f'D2 branchless step: ((W + 1) & 7) <= 1  <=>  W mod 8 in {{0, 7}}, and W + ((W + 1) >> 3) = (9W + eps)/8 = W-chart of the B32 step, on every W in [-4096, 2^20): {okb}')
OUT['cube'] = dict(small=okc1, random=okc2, branchless=okb, ncorners=ncorn)
rec(f'wall {time.time() - t0:.0f}s')
def ser(o):
    if isinstance(o, F): return str(o)
    raise TypeError
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1, default=ser)
