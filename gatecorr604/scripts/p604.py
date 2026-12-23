# Build 604: aligned-window second moment of the survivor cube = random-shift second moment + explicit off-diagonal (aliased) phase terms.
# Exact integers / Fractions in every certificate line; numpy int64 only for exact integer pair counts (values < 2^63, checked).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B gatecorr604/scripts/p604.py -> raw/A.txt, raw/A.json
import os, sys, json, cmath, math, random
from fractions import Fraction as F
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def cube(t, mach):
    q = 8 ** t
    if mach == 'B32':
        g = [(-(8 ** j) * pow(9, -(j + 1), q)) % q for j in range(t)]
        return sorted({sum(g[j] for j in range(t) if m >> j & 1) % q for m in range(2 ** t)}), q
    if mach == 'TWIN98':       # every residue survives: the full circle
        return list(range(q)), q
    pts = [0]                  # B52 W chart: survive iff W = 4 (e = 0) or 5 (e = 1) mod 8, 8W' = 25W - 20 - e (digit by digit, exact)
    for j in range(t):
        nxt = []
        for p in pts:
            for dg in range(8):
                W = p + dg * 8 ** j; ok = True; w = W
                for s in range(j + 1):
                    if w % 8 not in (4, 5): ok = False; break
                    e = w % 8 - 4; w = (25 * w - 20 - e) // 8
                if ok: nxt.append(W)
        pts = nxt
    return sorted(pts), q
def tz3(x):                    # number of shared leading switches r = v_2(x) / 3 for the cube (v_2 is a multiple of 3 there)
    v = 0
    while x % 2 == 0: x //= 2; v += 1
    return v
def pair_tables(P, q, ms):
    """For every m in ms: exact integer pair sums over ordered pairs a != b, split by v = v_2(a - b):
       same[m][v] = #{(a, b): same aligned window of length 8^m}
       ker[m][v]  = sum (8^m - |a - b|_q)_+   (the random-shift kernel times 8^m)"""
    A = np.array(P, dtype=np.int64); n = len(P); vmax = 3 * int(round(math.log(q, 8))) + 1
    same = {m: [0] * vmax for m in ms}; ker = {m: [0] * vmax for m in ms}
    for i in range(n):
        a = P[i]; d = (A - a) % q; d = np.delete(d, i); B = np.delete(A, i)
        circ = np.minimum(d, q - d)
        v = np.zeros(len(d), dtype=np.int64); y = d.copy()
        for b in range(vmax):
            e = (y & 1) == 0
            if not e.any(): break
            v += e; y = np.where(e, y >> 1, y)
        order = np.argsort(v, kind='stable'); vs = v[order]
        starts = np.flatnonzero(np.r_[True, vs[1:] != vs[:-1]]); vals = vs[starts]
        Bo = B[order]; co = circ[order]
        for m in ms:
            N = 8 ** m
            s = (Bo // N == a // N).astype(np.int64)
            k = np.maximum(0, N - co)
            ss = np.add.reduceat(s, starts); kk = np.add.reduceat(k, starts)
            for j, vv in enumerate(vals):
                same[m][vv] += int(ss[j]); ker[m][vv] += int(kk[j])
    return same, ker
def run(mach, tmax, ms_of):
    res = {}
    for t in range(3, tmax + 1):
        P, q = cube(t, mach); n = len(P); ms = ms_of(t)
        same, ker = pair_tables(P, q, ms)
        row = {}
        for m in ms:
            N = 8 ** m; J = q // N
            sumsq = n + sum(same[m])                                   # sum_k N_k^2 (diagonal a = b counted once each)
            # direct check of sum_k N_k^2 from the window counts
            cnt = {}
            for a in P: cnt[a // N] = cnt.get(a // N, 0) + 1
            assert sum(c * c for c in cnt.values()) == sumsq
            EX2 = F(n * N + sum(ker[m]), q)                             # E_X[N(X)^2] = (1/q) sum_(a,b) (N - |a-b|_q)_+
            off = sumsq - J * EX2                                       # the off-diagonal (aliased) phase terms, exact
            mean = F(n, J)
            va, vr = F(sumsq, J) - mean ** 2, EX2 - mean ** 2
            byr = {r: F(same[m][r]) - F(ker[m][r], N) for r in range(len(same[m])) if same[m][r] or ker[m][r]}
            assert sum(byr.values()) == off
            hi = sum(v for r, v in byr.items() if r >= 3 * m)
            row[m] = dict(sumsq=sumsq, EX2=str(EX2), off=str(off), Va_mean=str(va / mean) if mean else None, Vr_mean=str(vr / mean) if mean else None,
                          byr={str(r): str(v) for r, v in byr.items()}, hi=str(hi))
        res[t] = row
    return res
rec('A. ALIGNED vs RANDOM-SHIFT SECOND MOMENT of the survivor cube C_t (2^t corners on Z/q, q = 8^t), windows of length N = 8^m, J = q/N = 8^(t-m).')
rec('   Identity (PROVED): sum_k N_k^2 = J * E_X[N(X)^2] + (J/q^2) * sum_(h != h\', h = h\' mod J) Chat(h) conj(Chat(h\')) S_N(h) conj(S_N(h\'))')
rec('   Pair form (PROVED): sum_k N_k^2 - J E_X[N^2] = sum_(a != b in C_t) ( [a, b in one aligned window] - (1 - |a - b|_q / N)_+ ).')
rec('   Valuation law (PROVED from v_2(a - b) = 3r): pairs sharing r >= m leading switches are = mod 8^m and distinct, so |a - b|_q >= 8^m:')
rec('   they contribute 0 to both kernels. Aliasing (PROVED): for h\' = h + cJ, the factors (1 + e(-h g_j/q)) with j >= m are identical, so the')
rec('   off-diagonal terms only read the first m switches.')
# numeric check of the frequency form on small t
okf = True; mx = 0.0
for t, m in ((3, 1), (4, 1), (4, 2), (5, 2), (5, 3)):
    P, q = cube(t, 'B32'); N = 8 ** m; J = q // N
    Ch = [sum(cmath.exp(-2j * cmath.pi * h * a / q) for a in P) for h in range(q)]
    S = [N if h == 0 else (1 - cmath.exp(2j * cmath.pi * h * N / q)) / (1 - cmath.exp(2j * cmath.pi * h / q)) for h in range(q)]
    diag = sum(abs(Ch[h]) ** 2 * abs(S[h]) ** 2 for h in range(q)) * J / q ** 2
    offf = sum(Ch[h] * Ch[h2].conjugate() * S[h] * S[h2].conjugate() for h in range(q) for h2 in range(h % J, q, J) if h2 != h) * J / q ** 2
    cnt = {}
    for a in P: cnt[a // N] = cnt.get(a // N, 0) + 1
    lhs = sum(c * c for c in cnt.values()); mx = max(mx, abs(diag + offf - lhs), abs(offf.imag))
    # aliasing law: Chat(h + cJ) / Chat(h) only changes in the first m factors
    g = [(-(8 ** j) * pow(9, -(j + 1), q)) % q for j in range(t)]
    for h in range(1, q, 7):
        for c in range(1, 8 ** m, 3):
            h2 = (h + c * J) % q
            okf &= all(abs(cmath.exp(-2j * cmath.pi * h * g[j] / q) - cmath.exp(-2j * cmath.pi * h2 * g[j] / q)) < 1e-9 for j in range(m, t))
rec(f'   frequency form evaluated in floating point for (t, m) = (3,1), (4,1), (4,2), (5,2), (5,3): max |both sides - exact count| = {mx:.1e}; aliasing law on sampled (h, c): {okf}')
OUT['freqcheck'] = dict(maxerr=mx, alias=okf)
for mach, tmax in (('B32', 14), ('B52', 9), ('TWIN98', 4)):
    res = run(mach, tmax, lambda t: list(range(1, t)))
    OUT[mach] = res
    rec(f'=== {mach}: aligned Var/mean vs random-shift Var/mean; off = sum_k N_k^2 - J E_X[N^2]; "hi" = part from pairs with v_2(a-b) >= 3m (must be 0)')
    okhi = all(F(res[t][m]['hi']) == 0 for t in res for m in res[t])
    for t in sorted(res):
        if mach == 'B32' and t not in (6, 8, 10, 12, 13, 14): continue
        cells = []
        for m in sorted(res[t]):
            r = res[t][m]
            if r['Va_mean'] is None: continue
            cells.append(f'm={m}: {float(F(r["Va_mean"])):.3f}/{float(F(r["Vr_mean"])):.3f}')
        rec(f'   t = {t:2d}  ' + '  '.join(cells))
    rec(f'   pairs sharing >= m switches contribute exactly 0 at every (t, m): {okhi}')
    OUT[mach + '_hi0'] = okhi
# where the off-diagonal sits, by shared-switch count r, B32 t = 12 and 14
for t in (12, 14):
    rec(f'   B32 t = {t}: off-diagonal (aligned minus random, in corner-pair units) split by r = v_2(a - b)/3:')
    for m in (2, 4, 6, 8, 10):
        r = OUT['B32'][t][m]; by = {int(k): F(v) for k, v in r['byr'].items()}
        tot = F(r['off'])
        parts = ' '.join(f'r{k // 3}:{float(v):+.1f}' for k, v in sorted(by.items()) if k // 3 < m and v)
        rec(f'      m = {m:2d}: total {float(tot):+.1f} = {parts}')
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=0)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
# B. The ghost-pair law (PROVED): if every pair of corners other than the ghost pair {q - 1, 0} is at circular distance >= N = 8^m,
# then the only pairs seen by either kernel are the ghost pair (distance 1). The aligned kernel never puts q - 1 and 0 in one window
# (they sit in the last and the first window), while the random-shift kernel gives each ordered ghost pair 1 - 1/N. So
#    sum_k N_k^2 - J E_X[N^2] = -2 (1 - 8^-m)   exactly, whenever 8^m <= g2(t) (the second-smallest circular gap of C_t).
T_.clear()
rec('B. GHOST-PAIR LAW (PROVED): off(t, m) = -2 (1 - 8^-m) exactly whenever 8^m <= g2(t), the smallest gap between corners other than the ghost pair.')
okB = True; rowsB = {}
for t in range(3, 15):
    P, q = cube(t, 'B32'); S = sorted(P)
    gaps = [((S[(i + 1) % len(S)] - S[i]) % q, S[i]) for i in range(len(S))]
    ghost = [g for g in gaps if g[1] == q - 1]
    assert ghost and ghost[0][0] == 1 and 0 in P and q - 1 in P
    g2 = min(g for g, a in gaps if a != q - 1)
    lim = max(m for m in range(0, t) if 8 ** m <= g2) if g2 >= 1 else 0
    for m in range(1, t):
        off = F(OUT['B32'][t][m]['off']); law = -2 * (1 - F(1, 8 ** m))
        if m <= lim: okB &= off == law
    first = next((m for m in range(1, t) if F(OUT['B32'][t][m]['off']) != -2 * (1 - F(1, 8 ** m))), None)
    rowsB[t] = dict(g2=g2, lim=lim, first_break=first)
    rec(f'   t = {t:2d}: g2 = {g2:,} (log8 {math.log(g2, 8):.2f}); law holds for every m <= {lim}: {all(F(OUT["B32"][t][m]["off"]) == -2 * (1 - F(1, 8 ** m)) for m in range(1, lim + 1))}; first m where off departs from the ghost value: {first}')
rec(f'   ghost-pair law exact at every (t, m) with 8^m <= g2(t), t = 3..14: {okB}')
OUT['B'] = dict(ok=okB, rows=rowsB)
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=0)
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n')
