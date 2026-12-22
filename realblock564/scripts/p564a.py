# Build 564 Stage A: real x 2-adic block coupling. The block-pinning inequality (and its at-most-one-integer window), the gate on that integer,
# the B52 contrast, the multi-block unrolled lower bound on W_0 and what it really buys against Build 511's single-run floor, record audits
# K = 2..80, and the joint real x 2-adic window thinning test.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B realblock564/scripts/p564a.py
# Records: diffautomaton560/raw/records.json (K = 2..75), diffautomaton560/raw/B.json (76..78), blockjump561/raw/B.json (79, 80). Read-only.
# Writes raw/A.txt, raw/A.json.  Exact ints / Fractions everywhere except the printed logs.
import os, json, math, random, bisect
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def v2(n): return (n & -n).bit_length() - 1
Lam = lambda L: (9**L - 1)//8
AL = math.log2(9/8)
recs = {int(k): int(v) for k, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'records.json'))).items()}
for fn in (('diffautomaton560', 'raw', 'B.json'), ('blockjump561', 'raw', 'B.json')):
    for k, v in json.load(open(os.path.join(ROOT, *fn)))['new_records'].items():
        if v is not None: recs[int(k)] = int(v)
def wpath(W):
    Ws = [W]; es = []
    while W % 8 in (0, 7):
        e = 1 if W % 8 == 7 else 0; es.append(e); W = (9*W + e)//8; Ws.append(W)
    return Ws, es
def fr(y):
    k = 0
    while y % 4 == 3: y = (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8; k += 1
    return k
def blocks(y):
    Ws, es = wpath((y + 5)//4); ks = [b - a for a, b in zip(Ws, Ws[1:])]; out = []; i = 0
    while i < len(es):
        j = i
        while j < len(es) and es[j] == es[i]: j += 1
        closed = j < len(es); L = j - i; b = es[i]; s = 1 if b == 0 else -1
        q = ks[i] // 8**(L - 1) if closed else None
        out.append(dict(t=i, L=L, b=b, k=ks[i], q=q, s=s, u=(q + s)//8 if closed else None, closed=closed))
        i = j
    return out, Ws, es, ks
okrec = all(fr(y) >= K for K, y in recs.items())
rec(f'records loaded: K = {min(recs)}..{max(recs)} ({len(recs)} orbits), each free-runs >= K: {okrec}')

# ---------------------------------------------------------------- A1: block pinning
rec('')
rec('A1 REAL BLOCK-PINNING INEQUALITY (PROVED).')
rec('   Real lift (555): X_t = W_t + theta_t = 8 beta (9/8)^t with theta_t = (1/9) sum_(s>=0) eps_(t+s) (8/9)^s, and beta (9/8)^t = k_t + delta_t, delta_t = (theta_t - eps_t)/8.')
rec('   Letter 0: theta_t in [0, 8/9) so delta_t in [0, 1/9); letter 1: theta_t in (1/9, 1] so delta_t in (-1/9, 0]. Strict on every survivor of a finite horizon (choose the tail inside (0, 1)).')
rec('   Block entry (560/561): k_(t_i) = q_i 8^(L_i - 1) = 8^(L_i - 1)(8 u_i - s_i). Divide beta (9/8)^(t_i) = k_(t_i) + delta by 8^(L_i):')
rec('      beta (9/8)^(t_i) / 8^(L_i) = (u_i - s_i/8) + delta / 8^(L_i),   so   | (u_i - s_i/8) - beta (9/8)^(t_i) / 8^(L_i) | = |delta| / 8^(L_i) < 1 / (9 8^(L_i)) <= 1/72.')
rec('   The window for u_i has width 2/(9 8^(L_i)) <= 1/36 < 1, so for every real beta at most one integer u_i fits: u_i = round(beta (9/8)^(t_i) / 8^(L_i) + s_i/8).')
rec('   (Even sharper: delta has a SIGN, so the window is one-sided: s_i = +1 gives u_i - 1/8 in [x - 1/(9 8^L), x], s_i = -1 gives u_i + 1/8 in [x, x + 1/(9 8^L)], x = beta (9/8)^t / 8^L.)')
rec('   The integer the real place picks must then pass the 2-adic gate of the reduced block-jump equation 9^L u - s Lambda(L) = 8^(L\'-1)(8u\' + s):')
rec('      9^(L_i) u_i = s_i (Lambda(L_i) + 8^(L_(i+1) - 1)) mod 8^(L_(i+1)).')
rec('   So: beta fixes EVERY u_i by rounding; survival is the statement that each of those rounded integers lands in its gate class. One real number, a chain of 2-adic tests.')
nb = 0; bad = {'ineq': 0, 'round': 0, 'gate': 0, 'sign': 0}; ngate = 0; worst = F(0)
for K, y in sorted(recs.items()):
    bl, Ws, es, ks = blocks(y); n = len(es)
    th = F(1, 2)                      # tail theta_n = 1/2, inside (0, 1)
    for t in range(n - 1, -1, -1): th = (es[t] + 8*th) / 9
    beta = (Ws[0] + th) / 8
    for i, b in enumerate(bl):
        if not b['closed']: continue
        nb += 1; t, L, s, u = b['t'], b['L'], b['s'], b['u']
        xr = beta * F(9, 8)**t / 8**L; dev = (F(u) - F(s, 8)) - xr
        if not abs(dev) < F(1, 9 * 8**L): bad['ineq'] += 1
        worst = max(worst, abs(dev) * 9 * 8**L)
        if s == 1 and not (dev <= 0): bad['sign'] += 1
        if s == -1 and not (dev >= 0): bad['sign'] += 1
        z = xr + F(s, 8); rnd = math.floor(z + F(1, 2))
        if rnd != u: bad['round'] += 1
        if i + 1 < len(bl) and bl[i + 1]['closed']:
            L2 = bl[i + 1]['L']; ngate += 1
            if (9**L * u - s * (Lam(L) + 8**(L2 - 1))) % 8**L2: bad['gate'] += 1
rec(f'   audited on all {len(recs)} records K = 2..80 at beta from the exact finite word with tail 1/2: {nb} closed blocks, {ngate} gates; failures {bad};')
rec(f'   largest |deviation| * 9 * 8^L seen = {float(worst):.4f} (< 1 required)')
OUT['A1'] = dict(blocks=nb, gates=ngate, bad=bad, worst=float(worst))

# ---------------------------------------------------------------- A1b: the B52 contrast
rec('')
rec('A1b B52 CONTRAST (PROVED, checked). B52: y = 3 mod 8 -> (25y + 5)/8, y = 7 mod 8 -> (25y + 1)/8. In the chart y = 4W - 5 a step survives iff W mod 8 is 4 (letter 0) or 5 (letter 1),')
rec('   with 8W\' = 25W - 20 - eps. Shift Y = W - 20/17 (the real fixed point): 8Y\' = 25Y - eps. Put theta_t = (1/25) sum eps_(t+s) (8/25)^s in [0, 1/17]; then X_t = Y_t - theta_t obeys')
rec('   8X_(t+1) = 25X_t, so X_t = 8 beta (25/8)^t. Survival <=> beta (25/8)^t mod 1 lies in')
rec('      arc0 = [1/2 - 5/34 - 1/425, 1/2 - 5/34]  (letter 0, width 1/425)   or   arc1 = [5/8 - 5/34 - 1/136, 5/8 - 5/34 - 1/200]  (letter 1, width 1/425).')
rec('   So B52\'s survival set is TWO separate slivers of total length 2/425 = 0.0047, centred near 0.351 and 0.472, while B32\'s is ONE arc of length 2/9 = 0.222 wrapped around an integer.')
rec('   The pinning step goes through on B52 too (each block entry is pinned by a window of width < 1, so at most one integer), so pinning by itself cannot tell the two machines apart.')
rec('   What differs is the real growth: (25/8)^t adds log2(25/8) = 1.644 bits per step against the 2 bits per step the 2-adic gates eat (4^-t), while (9/8)^t adds 0.170.')
rec('   On B32 the real place grows 11.8 times slower than the 2-adic sieve; on B52 the two rates are within 0.36 bits of each other. The 1/(9 8^L) window is the place B32\'s slowness lives.')
def b52_step(W):
    m = W % 8
    if m == 4: return (25*W - 20)//8, 0
    if m == 5: return (25*W - 21)//8, 1
    return None, None
rng = random.Random(564); badB = 0; nB52 = 0
a0 = (F(1, 2) - F(5, 34) - F(1, 425), F(1, 2) - F(5, 34)); a1 = (F(5, 8) - F(5, 34) - F(1, 136), F(5, 8) - F(5, 34) - F(1, 200))
for trial in range(3000):
    # build a surviving word of length n by lifting, then test the arc picture at every t
    n = rng.randrange(3, 14); W = 4 + 8 * rng.randrange(10**6)
    Ws = [W]; es = []
    for t in range(60):
        W2, e = b52_step(W)
        if W2 is None: break
        es.append(e); W = W2; Ws.append(W)
    nn = len(es)
    th = F(1, 34)
    for t in range(nn - 1, -1, -1): th = (es[t] + 8*th) / 25
    beta = (Ws[0] - F(20, 17) - th) / 8
    for t in range(nn + 1):
        fpart = (beta * F(25, 8)**t) % 1
        inarc = (a0[0] <= fpart <= a0[1]) or (a1[0] <= fpart <= a1[1])
        alive = t < nn
        nB52 += 1
        if alive and not inarc: badB += 1
        if not alive and inarc: badB += 1
rec(f'   checked on 3000 random B52 starts (every step, exact Fractions, tail chosen inside its range): arc membership = survival at {nB52} steps, failures {badB}')
OUT['A1b'] = dict(steps=nB52, bad=badB)

# ---------------------------------------------------------------- A2: multi-block lower bound
rec('')
rec('A2 MULTI-BLOCK UNROLLED BOUND ON W_0 (PROVED) - and the place it breaks.')
rec('   561\'s B-block identity, for blocks i..i+B-1 (L_i..L_(i+B-1)) and the next block i+B:')
rec('      q_(i+B) 8^(L_(i+1) + ... + L_(i+B)) = 9^(L_i + ... + L_(i+B-1)) q_i + s_i Sigma,  Sigma = sum_(j=1..B) (-1)^(j-1) 9^(L_(i+j) + ... + L_(i+B-1)) 8^(L_(i+1) + ... + L_(i+j-1)).')
rec('   Sigma is fixed by the lengths alone. q_(i+B) = -s_(i+B) mod 8 gives q_(i+B) >= qmin = 7 (zero-block) or 1 (one-block). So, EXACTLY,')
rec('      q_i >= ceil_class( (qmin 8^(L_(i+1)+...+L_(i+B)) - s_i Sigma) / 9^(L_i+...+L_(i+B-1)) ),  k_(t_i) = 8^(L_i - 1) q_i,')
rec('   and k_t is the nearest integer to beta (9/8)^t, so beta >= (k_(t_i) - 1/9)(8/9)^(t_i) and W_0 >= 8 beta - 1.')
rec('   With M = L_i + ... + L_(i+B): numerator 8^M (3 bits a step), denominator 9^(M - L_(i+B)) (3.17 bits a step): the prompt\'s exponent count is right.')
rec('   THE BREAK (PROVED): push that through the real place. (8/9)^(t_i) 8^(L_i - 1) 8^(L_(i+1)+...+L_(i+B)) / 9^(L_i+...+L_(i+B-1)) = 8^(L_(i+B) - 1) (8/9)^(t_(i+B)) exactly,')
rec('   because t_(i+B) = t_i + L_i + ... + L_(i+B-1). So the B-block bound transported to W_0 is the SINGLE-block bound of block i+B, qmin 8^(L-1) (8/9)^t,')
rec('   minus the Sigma correction. The cluster never beats its own last block: every block\'s floor is already "seen" by the real growth at that block\'s own time.')
rec('   511\'s run law is the same single-run floor in y-coordinates (X = y + e >= 4 8^l, i.e. 3l + 2 bits). The class floor qmin = 7 on zero-blocks is worth log2 7 = 2.81 bits')
rec('   (0.81 more than 511\'s 4x); on one-blocks qmin = 1 is worth 0 (2 bits LESS than 511\'s 4x, which comes from the free step after the run). Best of both per block:')
rec('   floor_i = max(511 run term, class term). Audit on every record below.')
def single_terms(bl):
    """log2 lower bounds on W_0 from each closed block: class version (qmin 8^(L-1) at time t) and 511's run version (4 8^L at time t, in X = y + e terms)."""
    out = []
    for b in bl:
        if not b['closed']: continue
        t, L, s = b['t'], b['L'], b['s']; qmin = 7 if s == 1 else 1
        kmin = F(qmin * 8**(L - 1))
        v_ = 8 * (kmin - F(1, 9)) * F(8, 9)**t - 1; cls = math.log2(float(v_)) if v_ > 0 else -9
        # 511: X_t = y_t + e >= 4 8^L for a run followed by a free step; y_0 + 9 >= X_t (8/9)^t. Then W_0 = (y_0 + 5)/4.
        run = math.log2(max(1e-300, (4 * 8**L * (8/9)**t - 9 + 5) / 4)) if 4 * 8**L * (8/9)**t > 4 else -9
        out.append((cls, run))
    return out
def multi(bl, Bmax=12):
    best = -9; arg = None
    cl = [b for b in bl if b['closed']]
    for i in range(len(cl)):
        for B in range(1, Bmax + 1):
            if i + B >= len(cl): break
            if any(cl[i + j + 1]['t'] != cl[i + j]['t'] + cl[i + j]['L'] for j in range(B)): break
            Ls = [cl[i + j]['L'] for j in range(B + 1)]; si = cl[i]['s']; sB = cl[i + B]['s']; qmin = 7 if sB == 1 else 1
            Sig = sum((-1)**(j - 1) * 9**sum(Ls[j:B]) * 8**sum(Ls[1:j]) for j in range(1, B + 1))
            num = qmin * 8**sum(Ls[1:B + 1]) - si * Sig; den = 9**sum(Ls[0:B])
            qlo = -(-num // den)
            r = (-si) % 8
            qlo = qlo + ((r - qlo) % 8)                  # round up into the class q = -s_i mod 8
            if qlo < 1: continue
            k = F(qlo * 8**(Ls[0] - 1)); t = cl[i]['t']
            if k <= F(1, 9): continue
            v_ = 8 * (k - F(1, 9)) * F(8, 9)**t - 1
            if v_ <= 0: continue
            val = math.log2(float(v_))
            if val > best: best = val; arg = (i, B)
    return best, arg
okid = True; nid = 0
rows = []
for K, y in sorted(recs.items()):
    bl, Ws, es, ks = blocks(y)
    cl = [b for b in bl if b['closed']]
    for i in range(len(cl)):
        for B in range(1, 6):
            if i + B >= len(cl): break
            Ls = [cl[i + j]['L'] for j in range(B + 1)]
            Sig = sum((-1)**(j - 1) * 9**sum(Ls[j:B]) * 8**sum(Ls[1:j]) for j in range(1, B + 1))
            nid += 1
            okid &= cl[i + B]['q'] * 8**sum(Ls[1:B + 1]) == 9**sum(Ls[0:B]) * cl[i]['q'] + cl[i]['s'] * Sig
    W0 = Ws[0]; st = single_terms(bl)
    cls = max(c for c, r in st); run = max(r for c, r in st); mb, arg = multi(bl)
    rows.append(dict(K=K, log2W0=math.log2(W0), single_class=cls, single_511=run, best_single=max(cls, run), multi=mb, multi_arg=arg))
rec(f'   B-block identity re-audited (B = 1..5, every start block, every record): {nid} instances, all exact: {okid}')
rec('   per record: log2 W_0 | 511 run floor | class floor | multi-block floor | slack log2 W_0 - best floor')
for r in rows:
    if r['K'] % 6 == 2 or r['K'] >= 76:
        rec(f'   K {r["K"]:2d}: {r["log2W0"]:7.2f} | {r["single_511"]:7.2f} | {r["single_class"]:7.2f} | {r["multi"]:7.2f} | {r["log2W0"] - max(r["best_single"], r["multi"]):6.2f}')
dom = sum(1 for r in rows if r['multi'] > r['best_single'] + 1e-9)
cls_beats = sum(1 for r in rows if r['single_class'] > r['single_511'] + 1e-9)
valid = all(r['log2W0'] >= max(r['best_single'], r['multi']) - 1e-9 for r in rows)
meanslack = sum(r['log2W0'] - max(r['best_single'], r['multi']) for r in rows) / len(rows)
rec(f'   every floor is below the true log2 W_0: {valid}. Records where the multi-block floor beats the best single-block floor: {dom} of {len(rows)} (only through integrality rounding, see next line).')
gain = max(r['multi'] - r['best_single'] for r in rows)
rec(f'   Largest gain of the multi-block floor over the best single-block floor: {gain:.2f} bits. It comes only from integrality: q_i must be a positive integer in its class mod 8, so a')
rec('   transported value just above a class point rounds up by up to 8 (e.g. 7.5 -> 15). That is the whole surplus of the cluster, as the telescoping predicts.')
OUT['A2_gain'] = gain
rec(f'   Records where the class floor beats 511\'s run floor: {cls_beats} of {len(rows)}. Mean slack of the best floor: {meanslack:.2f} bits; at K = 80 the slack is {rows[-1]["log2W0"] - max(rows[-1]["best_single"], rows[-1]["multi"]):.2f} bits.')
rec('   So the honest picture: all of these floors are one-block floors in disguise, and they sit ~2K - (3 L_max - 0.17 t) bits under the truth. The 2 bits per step')
rec('   that the records actually pay (log2 m_K ~ 2K) come from the CHAIN of gates (4^-t density), not from any single block. That is the next thing to weld.')
OUT['A2'] = dict(identity_instances=nid, identity_ok=okid, rows=rows, multi_beats=dom, class_beats=cls_beats, valid=valid, mean_slack=meanslack)
# alternating stretches: closed form
rec('')
rec('   Alternating 1-1-1-... stretch (all L = 1, PROVED closed form): Sigma = sum_(j=1..B) (-1)^(j-1) 9^(B-j) 8^(j-1) = (9^B - (-8)^B)/17, so')
rec('   q_i = (q_(i+B) 8^B - s_i (9^B - (-8)^B)/17) / 9^B. The floor is q_(i+B) (8/9)^B - O(1): it DECAYS along an alternating stretch. The real place says the same thing:')
rec('   a long run of switches costs nothing in size, only the 4^-1 per step in density.')
okalt = all(sum((-1)**(j - 1) * 9**(B - j) * 8**(j - 1) for j in range(1, B + 1)) * 17 == 9**B - (-8)**B for B in range(1, 60))
rec(f'   closed form checked B = 1..59: {okalt}')
OUT['A2_alt'] = okalt

# ---------------------------------------------------------------- A3: window thinning
rec('')
rec('A3 JOINT REAL x 2-ADIC WINDOW THINNING (exact counts, MEASURED statistics).')
rec('   Survivors of t W-tests are exactly W_0 mod 8^t in a set C_t of 2^t corners (density 4^-t). A real window of beta values [b0, b0 + D) is the W_0 window [8 b0, 8 b0 + 8D).')
rec('   Count survivors in windows of length N = 8D << 8^t (so the window sees only part of one period) and compare with the 2-adic prediction N 4^-t.')
def corners(t):
    """all W_0 mod 8^t passing t tests: lift residue sets digit by digit"""
    S = [0, 7]; mod = 8
    for k in range(1, t):
        nS = []; nmod = mod * 8
        for c in S:
            for j in range(8):
                W = c + j * mod; ok = True; w = W
                for _ in range(k + 1):
                    if w % 8 not in (0, 7): ok = False; break
                    w = (9*w + (w % 8 == 7))//8
                if ok: nS.append(W % nmod)
        S = nS; mod = nmod
    return sorted(S), mod
thin = {}
for t in (8, 12, 16, 18):
    C, mod = corners(t)
    assert len(C) == 2**t
    rng = random.Random(t)
    for logN in (2*t + 2, 2*t + 6, 3*t - 3):
        N = 2**logN
        if N > mod: continue
        exp_ = N / 4**t; vals = []
        for _ in range(400):
            A = rng.randrange(mod)
            lo = A; hi = A + N
            if hi <= mod: c = bisect.bisect_left(C, hi) - bisect.bisect_left(C, lo)
            else: c = len(C) - bisect.bisect_left(C, lo) + bisect.bisect_left(C, hi - mod)
            vals.append(c)
        mean = sum(vals) / len(vals); var = sum((v - mean)**2 for v in vals) / len(vals)
        thin[(t, logN)] = (exp_, mean, var)
        rec(f'   t = {t:2d}, window 2^{logN} (of the period 2^{3*t}): predicted N 4^-t = {exp_:10.2f}; mean over 400 random windows = {mean:10.2f}; variance / mean = {var / max(mean, 1e-9):6.3f} (independent random points give 1)')
rec('   The mean matches N 4^-t (equidistribution of the corner set at every scale tested); variance/mean tells how clumped the corners are. ~1 would be "independent real and 2-adic".')
OUT['A3'] = {f'{t},{n}': v for (t, n), v in thin.items()}
rec('')
rec('   Records as the extreme window test: the first survivor of K tests is m_K. If real position and 2-adic class were independent, the first survivor would arrive after')
rec('   about 4^K / 2 integers (W_0 ~ 4^K / 8 in W terms). log2 m_K - 2K by K:')
dl = [(K, math.log2(y) - 2*K) for K, y in sorted(recs.items())]
rec('   ' + ', '.join(f'K{K}: {d:+.2f}' for K, d in dl if K % 4 == 0 or K >= 76))
xs = [K for K, d in dl if K >= 20]; ys = [d for K, d in dl if K >= 20]
mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
slope = sum((a - mx)*(b - my) for a, b in zip(xs, ys)) / sum((a - mx)**2 for a in xs)
rec(f'   least-squares slope of (log2 m_K - 2K) against K for K >= 20: {slope:+.4f} bits per step (0 = exactly the 4^-t thinning rate; MEASURED, not a theorem)')
OUT['A3_records'] = dict(dev=dl, slope=slope)

open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1, default=str)
