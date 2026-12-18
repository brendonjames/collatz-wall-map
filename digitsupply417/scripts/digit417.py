"""Build 417: P0 the nilpotency radius M(w), E1 the free-run law and its refutation/repair, E2 the k-step digit supply.
Inputs (read-only): frontslice370/raw/P0_regress_B32_1_78.txt and E1_push_B32.txt (s_min to m = 86), skewring410/raw/
E2_relaytree_m30.txt (tau_m* to m = 30), key3golden415's count dump (/tmp/k415, min tilt exponent per depth),
raw/E1_free_*.txt (free417.c).  Writes raw/P0.txt, raw/E1.txt, raw/E2.txt, raw/digit.json."""
import sys, json, math, re, os; sys.dont_write_bytecode = True
import numpy as np
PF = '/mnt/project-files'; ROOT = f'{PF}/digitsupply417'; RAW = f'{ROOT}/raw'
OUT = {}
def step(y, m='B32'):
    if y % 8 == 3: return (9 * y + 5) // 8
    return (9 * y + 9) // 8 if m == 'B32' else (9 * y - 7) // 8
def pop(t): return bin(t).count('1')
f = open(f'{RAW}/P0.txt', 'w')
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n')
# ---------------------------------------------------------------- P0: s_min, tau*, M(w)
smin = {}
for fn in ('P0_regress_B32_1_78.txt', 'E1_push_B32.txt'):
    for line in open(f'{PF}/frontslice370/raw/{fn}'):
        p = line.split()
        if p and p[0] == 'smin':
            smin[int(p[1])] = int(p[2]); wit = [int(x) for x in p[4:]]
            if wit:   # re-run the witness: digits t_d, octal y0 = sum t_d 8^d; check its weight and that it survives m relay steps
                y0 = sum(t * 8 ** d for d, t in enumerate(wit)); assert sum(pop(t) for t in wit) == int(p[2]) == bin(y0).count('1')
                y = y0; ok = True
                for _ in range(int(p[1])):
                    if y % 4 != 3: ok = False; break
                    y = step(y)
                assert ok, ('witness fails', p[1])
tau = {}
for line in open(f'{PF}/skewring410/raw/E2_relaytree_m30.txt'):
    p = line.split()
    if p and p[0] == 'D': tau[int(p[2])] = int(p[4])
agree = all(smin[m] == tau[m] for m in tau)
pr(f'P0.1  s_min(m) (frontslice370, m = 1..86, every witness re-run as a positive integer through m relay steps) and tau_m* (relaytree410, m <= 30):')
pr(f'      identical on m = 1..30: {agree}.  They are the same quantity: the least binary weight of a positive integer that survives m steps.')
mint = {}
if os.path.exists('/tmp/k415/cnt_B32.bin'):
    C = np.fromfile('/tmp/k415/cnt_B32.bin', dtype=np.uint32).reshape(29, 85, 4096)
    for d in range(1, 29): mint[d] = int(np.nonzero(C[d].sum(1))[0].min())
    pr(f'      min tilt exponent over depth-d nodes of the key3golden415 tree equals s_min(d) for d = 1..28: {all(mint[d] == smin[d] for d in mint)}')
OUT['smin'] = smin; OUT['tau_agree'] = agree
M = {}
for w in range(1, 53):
    ms = [m for m in smin if smin[m] <= w]; M[w] = max(ms) if ms else 0
pr('\nP0.2  nilpotency radius M(w) = max{m : s_min(m) <= w} (a weight-w input survives at most M(w) steps):')
pr('      ' + '  '.join(f'{w}:{M[w]}' for w in range(1, 53)))
pr('      M(52) = 85 and s_min(86) = 53 (UNSAT certificate), so every M(w <= 52) is exact; s_min is non-decreasing (PROVED in 400).')
sl = [(M[w2] - M[w1]) / (w2 - w1) for w1, w2 in ((10, 20), (20, 30), (30, 40), (40, 52))]
pr('      steps per extra bit: w 10..20: %.2f, 20..30: %.2f, 30..40: %.2f, 40..52: %.2f   (overall M(52)/52 = %.3f)' % (*sl, M[52] / 52))
OUT['M'] = M; OUT['slopes'] = sl
# controls
y = 7; okp = all((y := step(y, 'B32P')) == 7 for _ in range(1000))
pr(f'\nP0.3  controls: B32P y0 = 7 (weight 3, digits 7,0,0,...) is a fixed point of the free 7-branch: 1000 steps {okp} -> M_B32P(3) = inf')
def twin(z):
    d = (-z) % 8; d = d - 8 if d > 4 else d; return (9 * z + d) // 8
okt = True
for k in range(2, 40):
    z = 2 ** k
    for _ in range(300):
        z2 = twin(z); okt &= z2 > z; z = z2
pr(f'      TWIN98: every z0 = 2^k (weight 1) increases forever (9z + d > 8z for z >= 4), checked k = 2..39 x 300 steps: {okt} -> M(1) = inf')
def full_b5(y): return y // 2 if y % 2 == 0 else (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4
cyc = [37]; y = 37
for _ in range(4): y = full_b5(y); cyc.append(y)
pr(f'      B5 (full map with halving): 37 -> {cyc[1:]} returns to 37: {cyc[-1] == 37}; weight(37) = 3 -> M_full(3) = inf')
OUT['controls'] = {'B32P': okp, 'TWIN98': okt, 'B5': cyc[-1] == 37}
f.close()
# ---------------------------------------------------------------- E1: free runs
f = open(f'{RAW}/E1.txt', 'w')
pr('E1.1  single-letter run law (PROVED): on the 3-branch, (9y+5)/8 + 5 = 9(y+5)/8, so g = y + 5 is multiplied by 9/8 and stays on the')
pr('      3-branch while 8 | g; likewise g = y + 9 on the 7-branch.  A run on one letter from g with v = v2(g) has length exactly floor(v/3).')
bad = 0; nchk = 0
for y in range(3, 1 << 20, 4):
    for e, br in ((5, 3), (9, 7)):
        if y % 8 == br:
            v = ((y + e) & -(y + e)).bit_length() - 1; a = 0; z = y
            while z % 8 == br: z = step(z); a += 1
            bad += a != v // 3; nchk += 1
pr(f'      checked on every y = 3 mod 4 below 2^20: {nchk} runs, {bad} exceptions')
pr('\nE1.2  the brief\'s ceiling "consecutive free steps <= floor(max(v2(y+5), v2(y+9))/3)" is FALSE once the letter may switch:')
def freelen(y, m='B32', cap=10 ** 6):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, m); k += 1
    return k
y = 23; pr(f'      y = 23: v2(28) = 2, v2(32) = 5, ceiling 1; actual free run {freelen(23)} (23 -> 27 -> 31 -> 36).')
viol = sum(1 for y in range(3, 1 << 16, 4) if freelen(y) > max(((y + 5) & -(y + 5)).bit_length() - 1, ((y + 9) & -(y + 9)).bit_length() - 1) // 3)
pr(f'      violations among y = 3 mod 4 below 2^16: {viol} of {(1 << 16) // 4}')
OUT['runlaw_bad'] = bad; OUT['brief_viol'] = viol
pr('\nE1.3  the exact free-run ladder (free417.c, branch and bound, u128): m_K = least positive y with K consecutive free steps')
mk = {}
for line in open(f'{RAW}/E1_free_B32.txt'):
    p = line.split(); mk[int(p[1])] = int(p[3])
worst = min(math.log2(mk[K]) / K for K in mk)
for K in sorted(mk):
    pr(f'      K={K:2d}  m_K = {mk[K]:>24d}  log2 = {math.log2(mk[K]):6.2f}  log2/K = {math.log2(mk[K]) / K:.3f}')
ok15 = all(mk[K] >= 2 ** (1.5 * K) for K in mk)
pr(f'      every K <= 34 has m_K >= 2^(1.5 K) (tight at K = 3: 23 >= 22.6): {ok15}.  Consequence (COMPUTER-ASSISTED):')
pr('      every positive y < m_35 runs at most floor(log2(y)/1.5) consecutive free steps.')
fit = np.polyfit(list(mk), [math.log2(mk[K]) for K in mk], 1)
pr(f'      least-squares log2 m_K = {fit[0]:.3f} K + {fit[1]:.2f}; the counting model (2^(K-1) classes among 2^(3K-1) residues) says slope 2.')
# class count check (free417 output)
cls = {int(l.split()[1]): int(l.split()[7]) for l in open(f'{RAW}/E1_free_B32.txt') if 'classes' in l}
pr(f'      |F_K mod 2^(3K-1)| = 2^(K-1) for K = 1..14: {all(cls[K] == 2 ** (K - 1) for K in cls)} (every class lifts to exactly 2 of 8)')
mp = [int(l.split()[3]) for l in open(f'{RAW}/E1_free_B32P.txt')]
pr(f'      control B32P: m_K = {mp} -> 7 for every K >= 2 (the positive ghost is free forever)')
# brute check of the ladder on small y
lim = 1 << 22; mx = {}
for y in range(3, lim, 4):
    k = freelen(y)
    if k not in mx: mx[k] = y
ge = {K: min(v for k, v in mx.items() if k >= K) for K in mk if any(k >= K for k in mx)}
brute_ok = all(ge[K] == mk[K] for K in ge) and len(ge) >= 10
pr(f'      brute force over y < 2^22 reproduces m_K for every K it reaches: {brute_ok}')
OUT['mk'] = {str(k): str(v) for k, v in mk.items()}; OUT['ok15'] = ok15; OUT['fit'] = fit.tolist(); OUT['brute_ok'] = brute_ok; OUT['b32p'] = mp
f.close()
# ---------------------------------------------------------------- E2: k-step digit supply over all residues
f = open(f'{RAW}/E2.txt', 'w')
pr('E2  k-step digit supply.  For an image z at depth d (phase h = 9^d), minimize over the 2^k digit words (t = c or c+4 each step)')
pr('    (a) the number of nonzero digits and (b) the binary weight.  Exact dynamic program over all residues z mod 2^(3k+2).')
def step_np(y): return np.where(y % 8 == 3, (9 * y + 5) // 8, (9 * y + 9) // 8)
E2 = {}
for d0 in (0, 13):
    for k in range(1, 9):
        # backward DP: level i (i steps left) is a function on residues mod 2^(3i+2)
        nz = np.zeros(4, dtype=np.int8); wt = np.zeros(4, dtype=np.int8)
        for i in range(1, k + 1):
            mod = 1 << (3 * i + 2); z = np.arange(mod, dtype=np.int64); c = (3 - z) % 4
            h = pow(9, d0 + k - i, mod); sub = 1 << (3 * (i - 1) + 2)
            best_nz = None; best_wt = None
            for q in (0, 1):
                t = c + 4 * q; nxt = step_np((z + t * h) % mod) % sub
                a = (t != 0).astype(np.int8) + nz[nxt]; b = np.array([0, 1, 1, 2, 1, 2, 2, 3], dtype=np.int8)[t] + wt[nxt]
                best_nz = a if best_nz is None else np.minimum(best_nz, a); best_wt = b if best_wt is None else np.minimum(best_wt, b)
            nz, wt = best_nz, best_wt
        hist = np.bincount(nz, minlength=k + 1) / len(nz)
        rec = {'zero_share': float(hist[0]), 'mean_nz': float(nz.mean()), 'max_nz': int(nz.max()), 'mean_wt': float(wt.mean()), 'max_wt': int(wt.max()),
               'min_wt': int(wt.min())}
        E2[f'{d0}_{k}'] = rec
        pr(f'  d0={d0:2d} k={k}: share with 0 forced nonzero digits {hist[0]:.6f} (4^-k = {4.0 ** -k:.6f})  mean forced nonzero {nz.mean():.3f}  max {nz.max()}'
           f'  | min weight: mean {wt.mean():.3f} ({wt.mean() / k:.3f}/step)  max {wt.max()}')
pr('\n  Reading: the worst residue is forced to pay at most `max` nonzero digits in k steps, and a 4^-k share pays nothing (the free cylinders).')
pr('  The typical cheapest continuation costs about the mean per step; this is the lookahead floor that s_min climbs above.')
OUT['E2'] = E2
f.close()
json.dump(OUT, open(f'{RAW}/digit.json', 'w'), indent=0, default=str)
