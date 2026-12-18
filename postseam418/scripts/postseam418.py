"""Build 418: the post-seam overrun ceiling (P0), its check on every champion we have plus an exhaustive census (E1a), the exit-born
defect census analysis (E1b, from exitdefect418.c), and the real-tube defect of the 227-bit champion against its negative twin (E2).
Chart: B32 pinned relay y = 3 mod 8 -> (9y+5)/8, y = 7 mod 8 -> (9y+9)/8; TWIN98 chart z = y + 7.
Reads (read-only): frontslice370/raw (86 s_min witnesses), twinexit401/raw/E1_exit_2p30.txt (top champions), digitsupply417/raw/E1_free_B32.txt."""
import sys, json, math, os; sys.dont_write_bytecode = True
import numpy as np
from mpmath import mp, mpf, floor as mfloor
PF = '/mnt/project-files'; ROOT = f'{PF}/postseam418'; RAW = f'{ROOT}/raw'; OUT = {}
def step(y, m='B32'):
    if y % 8 == 3: return (9 * y + 5) // 8
    if y % 8 == 7: return (9 * y + 9) // 8 if m == 'B32' else (9 * y - 7) // 8
    return None
def relay_len(y, cap=10 ** 5, m='B32'):
    L = 0
    while L < cap:
        y2 = step(y, m)
        if y2 is None: return L, y
        y = y2; L += 1
    return L, y
def free_len(y, cap=10 ** 5, m='B32'):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, m); k += 1
    return k
def noct(y): return (y.bit_length() + 2) // 3
f = open(f'{RAW}/P0.txt', 'w')
def pr(*a, fh=None):
    s = ' '.join(str(x) for x in a); print(s); (fh or f).write(s + '\n')
mk = {int(l.split()[1]): int(l.split()[3]) for l in open(f'{PF}/digitsupply417/raw/E1_free_B32.txt')}
def ladder_cap(y):
    """certified max free run of y (Build 417): largest K with m_K <= y; valid while y < m_35."""
    if y >= 2 ** 68: return None
    return max([0] + [K for K in mk if mk[K] <= y])
# ---------------------------------------------------------------- P0
pr('P0.1  digit-feed identity (PROVED): write y0 = r + 8^d q with r = y0 mod 8^d.  One relay step maps y + 8^d q to step(y) + 9 8^(d-1) q')
pr('      (same residue mod 8, same letter), so after d steps y_d = z_d + 9^d floor(y0 / 8^d), where z_d is the d-step image of the low part.')
pr('      Post-seam: once d >= n := number of octal digits of y0, floor(y0/8^d) = 0, the remaining input digits are all 0, and every further')
pr('      step must be a free step (y = 3 mod 4).  Hence, for every positive y0 whose relay reaches its last digit (L >= n):')
pr('          L(y0) - n(y0) = freerun(y_n)        (EXACT identity, no inequality)')
pr('      and by Build 417\'s ladder, freerun(y) <= max{K : m_K <= y} <= floor(log2(y)/1.5) for y < m_35 (~2^68).')
pr('P0.2  size of the post-seam state (PROVED): y_(t+1) + 9 <= (9/8)(y_t + 9) for both letters, so y_n <= (9/8)^n (y0 + 9) - 9.')
pr('      Ceiling in terms of y0:  L - n <= floor( [n log2(9/8) + log2(y0 + 9)] / 1.5 ),  n = ceil(bits(y0)/3)   (certified while y_n < 2^68).')
pr('      Asymptotically (ladder slope 2, HEURISTIC beyond K = 34): L - n <~ (1 + log2(9/8)/3) log2(y0) / 2 = 0.528 log2(y0).')
pr('      The brief hoped for log_8; the true ceiling is about log2(y0)/2, because free runs switch letters (Build 417 E1.2).')
y = 7; L7, _ = relay_len(7, 10000, 'B32P')
pr(f'P0.3  control B32P: y0 = 7 has n = 1 octal digit and relays {L7} steps (cap): overrun infinite, because 7 is a free fixed point.  CONFIRMED.')
# identity check on random y0
import random
rng = random.Random(418); bad = 0; tested = 0
for _ in range(20000):
    y0 = rng.getrandbits(rng.randrange(6, 200)) | 3
    y0 -= (y0 % 4) - 3
    d = rng.randrange(1, 12); yy = y0; ok = True
    for t in range(d):
        yy2 = step(yy)
        if yy2 is None: ok = False; break
        yy = yy2
    if not ok: continue
    r = y0 % 8 ** d; zz = r
    for t in range(d): zz = (9 * zz + (5 if (zz + 0) % 8 == 3 else 9)) // 8 if True else None
    tested += 1; bad += yy != zz + 9 ** d * (y0 // 8 ** d)
pr(f'      identity y_d = z_d + 9^d floor(y0/8^d) checked on {tested} random surviving (y0, d): {bad} failures')
OUT['ident_bad'] = bad; OUT['ident_n'] = tested
f.close()
# ---------------------------------------------------------------- E1a: champions
f = open(f'{RAW}/E1.txt', 'w')
pr('E1a  every champion we have: relay length L, octal digits n, overrun L - n, freerun of the post-digit state, certified ceiling', fh=f)
champs = []
for fn in ('P0_regress_B32_1_78.txt', 'E1_push_B32.txt'):
    for line in open(f'{PF}/frontslice370/raw/{fn}'):
        p = line.split()
        if p and p[0] == 'smin' and len(p) > 4:
            champs.append((f'smin{p[1]}', sum(int(t) * 8 ** i for i, t in enumerate(p[4:]))))
top = open(f'{PF}/twinexit401/raw/E1_exit_2p30.txt').read().split('top')[1].split()
champs += [(f'scan401_{i}', int(x.split(':')[0]) - 7) for i, x in enumerate(top)]
champs.append(('X227', 111209884854704220039493423012636946298849383006247334200693383927547))
rows = []; viol = 0; idfail = 0
for tag, y0 in champs:
    L, _ = relay_len(y0); n = noct(y0)
    if L >= n:
        yn = y0
        for _ in range(n): yn = step(yn)
        fr = free_len(yn); idfail += (L - n) != fr
        cap = ladder_cap(yn); capy0 = math.floor((n * math.log2(9 / 8) + math.log2(y0 + 9)) / 1.5)
        viol += cap is not None and fr > cap
        rows.append((tag, y0.bit_length(), L, n, L - n, fr, cap, capy0))
    else:
        rows.append((tag, y0.bit_length(), L, n, L - n, None, None, None))
for r in rows:
    pr(f'  {r[0]:12s} bits {r[1]:3d}  L {r[2]:3d}  n {r[3]:3d}  overrun {r[4]:+3d}  freerun(y_n) {r[5]}  ladder cap {r[6]}  cap from y0 {r[7]}', fh=f)
post = [r for r in rows if r[4] >= 0]
pr(f'  {len(rows)} champions; {len(post)} reach their last digit; identity overrun = freerun(y_n): {len(post) - idfail}/{len(post)}; ceiling violations: {viol}', fh=f)
ov = [r[4] for r in post]
pr(f'  overrun among those: max {max(ov)}, mean {np.mean(ov):.2f}; ceilings from y0 range {min(r[7] for r in post)}..{max(r[7] for r in post)}', fh=f)
OUT['champs'] = rows; OUT['idfail'] = idfail; OUT['viol'] = viol
# exhaustive census over y0 < 2^24 (numpy, int64 safe: (9/8)^40 2^24 < 2^31)
N = 1 << 24; y = np.arange(3, N, 4, dtype=np.int64); y0 = y.copy(); L = np.zeros(len(y), dtype=np.int64); alive = np.ones(len(y), bool)
nd = ((np.floor(np.log2(y0)).astype(np.int64) + 1) + 2) // 3
for t in range(60):
    r8 = y % 8; ok = alive & ((r8 == 3) | (r8 == 7))
    y = np.where(ok, np.where(r8 == 3, (9 * y + 5) // 8, (9 * y + 9) // 8), y); L += ok; alive = ok
over = L - nd; reach = over >= 0
hist = np.bincount(over[reach]); tot = reach.sum()
pr(f'\n  exhaustive census y0 < 2^24 (y0 = 3 mod 4, {len(y0)} seeds): {tot} reach their last octal digit', fh=f)
pr('  overrun k: count, share among those reaching, 4^-k   (free steps are independent quarter-coins, Build 401/417)', fh=f)
for k, c in enumerate(hist):
    pr(f'    k={k}: {c:8d}  {c / tot:.5f}  {(3 / 4) * 4.0 ** -k:.5f}', fh=f)
OUT['census'] = {'reach': int(tot), 'hist': hist.tolist()}
f.close()
# ---------------------------------------------------------------- E1b: exit-born defect
f = open(f'{RAW}/E1b.txt', 'w')
rec = {}
for line in open(f'{RAW}/E1_exitdefect_2p24.txt'):
    p = line.split()
    if p[0] == 'T': rec[(int(p[1]), int(p[3]))] = (int(p[5]), float(p[7]), float(p[9]), np.array([int(x) for x in p[11:]]))
    elif p[0] == 'SEEDS': seeds = int(p[1])
    elif p[0] == 'GMINUST': gl = [int(x) for x in p[1:]]
pr(f'E1b  exit-born defect E_T (definition in exitdefect418.c; truncated at the tube exit G), all {seeds} seeds z0 < 2^24', fh=f)
pr('  by exit residue R = z_T mod 8 (rows) and exit time T (mean, sd):', fh=f)
tvs = []
for R in (0, 1, 3, 4, 5, 7):
    row = [rec[(T, R)] for T in range(1, 7) if (T, R) in rec]
    base = rec[(1, R)][3] / rec[(1, R)][3].sum()
    for T in range(2, 6):
        if (T, R) in rec and rec[(T, R)][0] > 2000:
            h = rec[(T, R)][3] / rec[(T, R)][3].sum(); tvs.append((R, T, 0.5 * np.abs(h - base).sum(), rec[(T, R)][0]))
    pr(f'   R={R}: ' + '  '.join(f'T={T}: {rec[(T, R)][1]:+.4f} / {rec[(T, R)][2]:.4f} (n={rec[(T, R)][0]})' for T in range(1, 6) if (T, R) in rec), fh=f)
pr('  total-variation distance between the E_T histogram at exit time T and at T = 1 (same residue), with the sampling floor ~ sqrt(160/n):', fh=f)
for R, T, tv, n in tvs:
    pr(f'   R={R} T={T}: TV {tv:.4f}  (floor {math.sqrt(160 / n) / 2:.4f}, n = {n})', fh=f)
allh = sum(rec[k][3] for k in rec); p_all = allh / allh.sum(); unif_tv = 0.5 * np.abs(p_all - (p_all > 0) / (p_all > 0).sum()).sum()
occupied = (p_all > 0).sum()
pr(f'  pooled law: occupies {occupied}/160 bins of [-4, 4]; TV to uniform on its occupied bins {unif_tv:.3f}; mean {np.dot(p_all, np.linspace(-4 + 0.025, 4 - 0.025, 160)):+.4f}', fh=f)
gl = np.array(gl); pr(f'  tube exit after the integer exit, G - T: mean {np.dot(gl[:63], np.arange(63)) / gl[:63].sum():.1f} (over G - T < 63), share >= 63: {gl[63] / gl.sum():.4f}', fh=f)
OUT['E1b'] = {'tvs': tvs, 'occupied': int(occupied), 'unif_tv': float(unif_tv), 'means': {f'{k[0]}_{k[1]}': rec[k][1] for k in rec}}
f.close()
# ---------------------------------------------------------------- E2: real-tube defect, X vs negative twin
f = open(f'{RAW}/E2.txt', 'w'); mp.dps = 160
X = 111209884854704220039493423012636946298849383006247334200693383927547
def twin_d(z):
    d = (-9 * z) % 8; return d - 8 if d > 4 else d
def tube(z0, H=1400):
    zs = [z0]; ds = []
    for t in range(H): ds.append(twin_d(zs[-1])); zs.append((9 * zs[-1] + ds[-1]) // 8)
    De = [mpf(0)] * (H + 1)
    for s in range(H - 1, -1, -1): De[s] = mpf(ds[s]) / 9 + mpf(8) / 9 * De[s + 1]
    sig, n_ = [], []
    for s in range(H - 200):
        x = (zs[s] + De[s]) / 8; n = int(mfloor(x)); fr = x - n
        sig.append(-1 if fr <= mpf(4) / 9 else (1 if fr >= mpf(5) / 9 else 0)); n_.append(n)
    return zs, ds, De, sig, n_
A = tube(X + 7); B = tube(X - 8 ** 79 + 7)
LX, _ = relay_len(X); LB, _ = relay_len(X - 8 ** 79)
pr(f'E2  X (227 bits, Xi > 0) relays {LX} steps; negative twin X - 8^79 (Xi < 0) relays {LB} steps (same residue mod 8^79).', fh=f)
def Dt(T, t):
    zs, ds, De, sig, n_ = T
    if sig[t] == 0: return None, 'gap'
    # tau_t = (1/9) sum_j (8/9)^j 2 sigma_(t+j), truncated at the first gap (marked)
    tau = mpf(0); w = mpf(1) / 9; j = t; cut = False
    while j < len(sig):
        if sig[j] == 0: cut = True; break
        tau += w * 2 * sig[j]; w *= mpf(8) / 9; j += 1
    D = (zs[t] - (8 * n_[t] + 4 + 2 * sig[t])) + De[t] - tau
    return D, ('trunc@%d' % j if cut else '')
pr('   t   letter  D_t(X)        D_t(twin)     |difference|   (8/9)^(79-t) x 7    notes', fh=f)
dif = []
for t in range(0, 79):
    a, na = Dt(A, t); b, nb = Dt(B, t)
    if a is None or b is None:
        pr(f'  {t:2d}   {A[1][t]:+d}   {"gap" if a is None else float(a):>12}  {"gap" if b is None else float(b):>12}', fh=f); continue
    dd = abs(float(a - b)); dif.append((t, dd))
    if t % 6 == 0 or t >= 70:
        pr(f'  {t:2d}   {A[1][t]:+d}   {float(a):+.6e}  {float(b):+.6e}  {dd:.3e}      {7 * (8 / 9) ** (79 - t):.3e}   {na} {nb}', fh=f)
first_big = next((t for t, d in dif if d > 0.01), None)
within = all(d <= 2 * 7 * (8 / 9) ** (79 - t) + 1e-30 for t, d in dif)
pr(f'  letters agree for t < 79: {A[1][:79] == B[1][:79]}; |D_t(X) - D_t(twin)| <= 14 (8/9)^(79 - t) at every t: {within}; first t with difference > 0.01: {first_big}', fh=f)
OUT['E2'] = {'LX': LX, 'LB': LB, 'within': within, 'first_big': first_big, 'dif': dif}
f.close()
json.dump(OUT, open(f'{RAW}/post.json', 'w'), indent=0, default=str)
