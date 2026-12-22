# Build 572: the exponential-phase discrepancy identity for the rounded-real gate chain (realblock564's next weld), exact.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B roundedgate572/scripts/p572.py  -> raw/A.txt, raw/A.json
# Counts are exact integers / Fractions. The Fourier side is only used (in floating point, as a numerical check of a PROVED identity)
# at t <= 5, where all 8^t frequencies can be summed.
import os, json, math, cmath, random
import numpy as np
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def cube(t, mach='B32'):
    q = 8**t
    if mach == 'B32':
        g = [(-(8**j) * pow(9, -(j + 1), q)) % q for j in range(t)]; r0 = 0
    else:                                     # B52 W-chart: survive iff W = 4 (e=0) or 5 (e=1) mod 8, 8W' = 25W - 20 - e
        # brute force the 2^t surviving residues digit by digit (exact), r0 = the all-zero word, g = differences
        pts = [0]
        for j in range(t):
            nxt = []
            for p in pts:
                for dgt in range(8):
                    W = p + dgt * 8**j
                    ok = True; w = W
                    for s in range(j + 1):
                        if w % 8 not in (4, 5): ok = False; break
                        e = w % 8 - 4; w = (25*w - 20 - e) // 8
                    if ok: nxt.append(W)
            pts = nxt
        return sorted(pts), q, None
    pts = sorted({(r0 + sum(g[j] for j in range(t) if m >> j & 1)) % q for m in range(2**t)})
    return pts, q, g
def survives(W, t):
    for _ in range(t):
        if W % 8 not in (0, 7): return False
        W = (9*W + W % 2)//8
    return True
rec('A1 THE SURVIVOR SET IS A PROJECTED CUBE (PROVED, recalled + checked). In the W-chart a start W_0 passes t tests iff W_0 mod 8^t lies in')
rec('   C_t = { sum_j eps_j g_j mod 8^t : eps in {0,1}^t },  g_j = -8^j 9^-(j+1) mod 8^t, and the 2^t corners are distinct (density 4^-t).')
ok = True
for t in range(1, 6):
    C, q, g = cube(t); ok &= len(C) == 2**t and C == [W for W in range(q) if survives(W, t)]
rec(f'   brute force over every W < 8^t, t = 1..5: {ok}')
OUT['A1'] = ok
rec('')
rec('A2 THE DISCREPANCY IDENTITY (PROVED). For any window [X, X + N) with N <= 8^t, writing e(u) = exp(2 pi i u), q = 8^t:')
rec('     #{W in [X, X+N) : W mod q in C_t}  =  N 4^-t  +  (1/q) sum_(h = 1..q-1) Chat_t(h) e(hX/q) S_N(h),')
rec('     Chat_t(h) = sum_(a in C_t) e(-ha/q) = prod_(j<t) (1 + e(-h g_j / q))     (the cube factorises: distinct corners, one per word),')
rec('     S_N(h) = sum_(n<N) e(hn/q) = (1 - e(hN/q)) / (1 - e(h/q)).')
rec('   Proof: expand the indicator of a residue class by the finite orthogonality (1/q) sum_h e(h(W - a)/q) and sum the geometric series in W.')
rec('   The h = 0 term is the main term N 2^t / 8^t. Everything else is an explicit finite exponential-phase sum.')
rec('   Through the real place: beta = (W_0 + theta)/8 with theta in [0, 1) (Build 564), so a beta-window [b0, b0 + Delta) is the W-window')
rec('   [8 b0 - theta, 8 b0 + 8 Delta - theta): the same identity with N = 8 Delta, up to one boundary integer at each end.')
rng = random.Random(572); worst = 0.0
for t in range(1, 6):
    C, q, g = cube(t)
    for _ in range(40):
        X = rng.randrange(q); N = rng.randrange(1, q + 1)
        exact = sum(1 for a in C for W in [((a - X) % q)] if W < N)
        s = N * 2**t / q
        for h in range(1, q):
            Ch = 1
            for gj in g: Ch *= 1 + cmath.exp(-2j * math.pi * h * gj / q)
            SN = (1 - cmath.exp(2j * math.pi * h * N / q)) / (1 - cmath.exp(2j * math.pi * h / q))
            s += (Ch * cmath.exp(2j * math.pi * h * X / q) * SN).real / q
        worst = max(worst, abs(s - exact))
rec(f'   numerical check of the identity (both sides, 40 random (X, N) per t, t = 1..5): max |difference| = {worst:.2e}')
OUT['A2'] = worst
rec('')
rec('A3 THE VARIANCE IDENTITY (PROVED). Over a uniformly random start X mod q and N <= q/2, the count has mean N 4^-t and')
rec('     Var = (1/q) sum_(a, b in C_t) max(0, N - |a - b|_q)  -  (N 4^-t)^2  =  (1/q^2) sum_(h != 0) |Chat_t(h)|^2 |S_N(h)|^2,')
rec('   |Chat_t(h)|^2 = prod_j 4 cos^2(pi h g_j / q). The left form is an exact pair sum (two corners within distance N), the right is Parseval in X.')
rec('   A set of 2^t independent uniform points would give Var/mean = 1 - 1/... ~ 1 - N/q (binomial). Below: the exact ratio Var/mean for the corners.')
VR = {}
for mach in ('B32', 'B52'):
    for t in range(4, 13 if mach == 'B32' else 10):
        C, q, g = cube(t, mach); A = np.array(C, dtype=np.int64); row = {}
        for k in sorted(set(range(2, 3*t, 2)) | {3*t - 3}):
            N = 2**k; S = 0
            for i0 in range(0, len(A), 1024):
                d = (A[None, :] - A[i0:i0 + 1024, None]) % q; d = np.minimum(d, q - d); S += int(np.maximum(0, N - d).sum())
            mean = F(N * len(C), q); var = F(S, q) - mean**2; row[k] = str(var / mean)
        VR[f'{mach}|{t}'] = row
        rec(f'   {mach} t = {t:2d}: Var/mean at N = 2^k, k = 2, 4, ..: ' + ' '.join(f'{k}:{float(F(v)):.3f}' for k, v in row.items()))
OUT['A3'] = VR
rec('   Windows of length exactly q/8 = 8^(t-1) (Build 564 measured 0.002 at t = 18): ' + ', '.join(f't={t}: {float(F(VR[f"B32|{t}"][3*t-3])):.4f}' for t in range(4, 13)))
rec('   (a window of length 8^(t-1) holds exactly one lift of each residue mod 8^(t-1), and each residue has exactly 2 corner lifts out of 8,')
rec('   so the count is a sum of 2^(t-1) dependent 1-in-4 events; the exact ratio above shows how far below independent random points that sum sits.)')
rec('   Reading (exact numbers): for windows much shorter than the period the ratio is ~1 (locally the corners look random), it dips below 1 at')
rec('   intermediate N, and for N within a few octaves of q it can go EITHER way: B32 t = 10 reaches 4.4 at N = 2^28 = q/4. So sub-random variance is')
rec('   NOT a theorem for every (t, N); it is a property of where |Chat_t(h)|^2 puts its mass against |S_N(h)|^2.')
rec('')
rec('A4 WHERE THE MASS OF |Chat|^2 SITS (exact for t <= 8): the largest nontrivial |Chat_t(h)|^2 / 4^t and its frequency.')
TOP = {}
for t in range(2, 9):
    C, q, g = cube(t); best = (0, 0)
    hs = np.arange(1, q, dtype=np.float64); P = np.ones(q - 1)
    for gj in g: P *= 4*np.cos(np.pi * hs * gj / q)**2
    i = int(np.argmax(P)); best = (int(hs[i]), float(P[i] / 4**t))
    TOP[t] = dict(h=best[0], ratio=best[1], h_val=f'{best[0]} = {best[0] // 8**max(0, int(math.log(best[0], 8)))}*8^..'); 
    rec(f'   t = {t}: max_h |Chat(h)|^2/4^t = {best[1]:.4f} at h = {best[0]} (h / q = {best[0] / q:.6f}), sum_h |Chat|^2 = q 2^t (Parseval)')
rec('   Closed form of that peak (PROVED): at h = q/8 every g_j with j >= 1 is 0 mod 8 and contributes |1 + 1|^2 = 4, while g_0 = -9^-1 = 7 mod 8, so')
rec('   |Chat_t(q/8)|^2 = 4^(t-1) |1 + e(-7/8)|^2 = 4^t (2 + sqrt 2)/4 = 0.8536 4^t at every t. More generally a frequency h = c q/8^j only reads the corners')
rec('   mod 8^j: |Chat_t(c q/8^j)|^2 = 4^(t-j) |Chat_j(c)|^2. The coarse classes (two of eight residues per octal digit) carry the big frequency mass, and')
rec('   they are what makes windows of length near q/8^j over- or under-dispersed. It is lattice structure, not randomness, in both directions.')
ok4 = True
for t in range(2, 9):
    ok4 &= abs(TOP[t]['ratio'] - (2 + math.sqrt(2))/4) < 1e-9
rec(f'   peak = (2 + sqrt 2)/4 for t = 2..8: {ok4}')
OUT['A4'] = TOP
rec('')
rec('A5 THE RECORDS AS THE DISCREPANCY AT THE GHOST. m_K is the first nonzero corner of C_K, so on the window [1, m_K) the count is 0 while its main term')
rec('   is (m_K - 1)/4^K. The exponential sum must cancel the main term exactly there. Audit of log2 m_K - 2K on every record K = 2..80 (MEASURED):')
recs = {int(k): int(v) for k, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'records.json'))).items()}
for fn in (('diffautomaton560', 'raw', 'B.json'), ('blockjump561', 'raw', 'B.json')):
    for k, v in json.load(open(os.path.join(ROOT, *fn)))['new_records'].items():
        if v is not None: recs[int(k)] = int(v)
dev = {K: math.log2(m) - 2*K for K, m in sorted(recs.items())}
rec('   ' + ' '.join(f'{K}:{v:+.2f}' for K, v in dev.items() if K % 4 == 0 or K >= 76))
mm = max(dev.values()); mn = min(dev.values())
rec(f'   range [{mn:+.2f}, {mm:+.2f}]: the main term at the record is between 2^{mn:.2f} and 2^{mm:.2f}, so the phase sum cancels a main term of')
rec(f'   up to {2**mm:.1f} expected corners. Independent random points would leave a gap that large next to a fixed point with probability about e^-{2**mm:.1f}.')
rec('   The ghost W = 0 is itself a corner (all eps = 0). Its neighbours are the corners with few switches, which are pushed away from 0 by the')
rec('   real-place growth (9/8)^t: a corner near the ghost needs its first switch late. That is the structural reason the gap at 0 is wide.')
OUT['A5'] = dict(dev={str(K): v for K, v in dev.items()}, min=mn, max=mm)
rec('')
rec('A6 CONTROLS. TWIN98: every residue survives (C_t = Z/8^t), Chat(h) = 0 for h != 0, the count is exactly N: no discrepancy, no thinning, no record')
rec('   ladder; any thinning claim is rejected. B52: its corner set is also 2^t residues of 8^t (density 4^-t), and the same identity holds verbatim;')
rec('   its variance ratios (above) are of the same type. So the identity is machine-blind, as an identity must be; it separates nothing by itself.')
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
