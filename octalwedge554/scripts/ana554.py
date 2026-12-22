# Build 554 Part B: exact N_eff and k-step ratios to depth 36, the multi-step identity, and the cell / filtration certificate.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/ana554.py HISTDIR
# HISTDIR holds hist_B32.bin and hist_B32P.bin from scripts/tree554.c (HIST[d][u mod 2^14][S], u64, d = 0..36).
# Writes raw/B.txt, raw/B.json, raw/hist_mod32_<M>.txt.gz (all depths), raw/hist_k5_<M>_d<d>.txt.gz (selected depths), raw/hist_sha256.txt.
import os, sys, json, gzip, math, time, hashlib
import numpy as np
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
HD = sys.argv[1]
D = int(sys.argv[2]) if len(sys.argv) > 2 else 36; UB, SM = 14, 112
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
t0 = time.time()
RHOS = {'4/7': F(4, 7), '23/40': F(23, 40), '11/19': F(11, 19), '33/57': F(33, 57)}
STEP = {'B32': (9, 5, 9), 'B32P': (9, 5, -7)}; M64 = (1 << 64) - 1
def tables(m, k, h):
    """M_k(u; x) for u = 0 .. 2^(3k-1) - 1 at phase h: integer coefficient vectors (length 3k+1)."""
    a, e3, e7 = STEP[m]; memo = {}
    def st(y): return ((a*y + (e3 if y & 7 == 3 else e7)) & M64) >> 3
    def sub(u, hh, kk):
        if kk == 0: return (1,)
        msk = (1 << (3*kk - 1)) - 1; u &= msk; hh &= msk; key = (u, hh, kk)
        if key in memo: return memo[key]
        c = (3 - (u & 3)) & 3; out = [0] * (3*kk + 1)
        for t in (c, c + 4):
            ch = sub(st((u + t*hh) & msk), hh*a, kk - 1); pc = bin(t).count('1')
            for i, v in enumerate(ch): out[pc + i] += v
        memo[key] = tuple(out); return memo[key]
    n = 1 << (3*k - 1); return [sub(u, h, k) for u in range(n)]
def ev(c, w):
    s = F(0); p = F(1)
    for v in c:
        if v: s += int(v) * p
        p *= w
    return s
# 553 counts for the cross-check
def cnt553(m):
    C = {}
    with gzip.open(os.path.join(ROOT, 'drainbridge553', 'raw', f'counts_{m}.txt.gz'), 'rt') as g:
        for ln in g:
            t = ln.split()
            if t[0] in ('MAXZ', 'MINZ'): continue
            d, r, S, c, i = map(int, t); C[(d, S)] = C.get((d, S), 0) + c
    return C
H = {}; CNT = {}
sha = []
for m in ('B32', 'B32P'):
    p = os.path.join(HD, f'hist_{m}.bin')
    hh = hashlib.sha256(); f = open(p, 'rb')
    while True:
        b = f.read(1 << 24)
        if not b: break
        hh.update(b)
    sha.append(f'{hh.hexdigest()}  hist_{m}.bin  (HIST[d][u mod 2^14][S], u64 little-endian, d = 0..36, S = 0..111)')
    a = np.fromfile(p, dtype=np.uint64).reshape(D + 1, 1 << UB, SM)
    assert int(a.max()) < 2**62
    H[m] = a.astype(np.int64)
    CNT[m] = H[m].sum(axis=1)
    C = cnt553(m)
    ok = all(int(CNT[m][d, S]) == C.get((d, S), 0) for d in range(D + 1) for S in range(SM))
    tot = all(int(CNT[m][d].sum()) == 2**d for d in range(D + 1))
    rec(f'P0 {m}: sum over u of HIST[d][u][S] equals Build 553\'s Z_d coefficients at every d = 0..{D}, S (exact integers): {ok}; node totals 2^d: {tot}')
    OUT[f'P0|{m}'] = ok and tot
    # reduced storage
    with gzip.open(os.path.join(RAW, f'hist_mod32_{m}.txt.gz'), 'wt') as g:
        r32 = H[m].reshape(D + 1, 1 << (UB - 5), 32, SM).sum(axis=1)
        for d in range(D + 1):
            for u in range(32):
                for S in np.nonzero(r32[d, u])[0]: g.write(f'{d} {u} {S} {int(r32[d, u, S])}\n')
    for d in (24, 36) if D == 36 else (D,):
        with gzip.open(os.path.join(RAW, f'hist_k5_{m}_d{d}.txt.gz'), 'wt') as g:
            nz = np.nonzero(H[m][d])
            for u, S in zip(*nz): g.write(f'{u} {S} {int(H[m][d, u, S])}\n')
open(os.path.join(RAW, 'hist_sha256.txt'), 'w').write('\n'.join(sha) + '\n')
# ghost: B32P z = 7 with S = 3 at every depth d >= 1 (the start T = 7)
g7 = all(int(H['B32P'][d, 7, 3]) >= 1 for d in range(1, D + 1))
rec(f'P0 B32P ghost: the start T = 7 sits at (u = 7, S = 3) at every depth 1..{D} (coin 0 forever, image 7): {g7}; stripping it removes x^3 from Z_d and one count from that cell')
VAR = {'B32': ('B32', False), 'B32P': ('B32P', False), 'B32P-stripped': ('B32P', True)}
def Zc(v, d):
    m, s = VAR[v]; c = [int(x) for x in CNT[m][d]]
    if s and d >= 1: c[3] -= 1
    return c
def Hd(v, d):
    m, s = VAR[v]; a = H[m][d]
    if s and d >= 1: a = a.copy(); a[7, 3] -= 1
    return a
# ---------------- multi-step identity  Z_(d+k)(x) = sum_u L_d(u; x) M_k(u; x)
TAB = {}
for m in ('B32', 'B32P'):
    for k in range(1, 6):
        n = 1 << (3*k - 1)
        for d in range(0, D + 1):
            TAB[(m, k, d)] = np.array(tables(m, k, pow(9, d, n)), dtype=np.int64)
okI = True; nI = 0
for m in ('B32', 'B32P'):
    for k in range(1, 6):
        n = 1 << (3*k - 1)
        for d in range(0, D - k + 1):
            A = H[m][d].reshape((1 << UB) // n, n, SM).sum(axis=0)            # n x SM
            P = A.T @ TAB[(m, k, d)]                                           # SM x (3k+1)
            res = np.zeros(SM + 3*k + 1, dtype=np.int64)
            for j in range(3*k + 1): res[j:j + SM] += P[:, j]
            okI &= bool(np.all(res[:SM] == CNT[m][d + k]) and np.all(res[SM:] == 0)); nI += 1
rec(f'P1 multi-step identity Z_(d+k)(x) = sum_u L_d(u; x) M_k(u mod 2^(3k-1); x) at phase 9^d, coefficient by coefficient in exact integers, k = 1..5, d + k <= {D}, B32 and B32P: {nI} cases, all equal: {okI}')
OUT['identity'] = dict(n=nI, ok=okI)
# ---------------- exact N_eff and k-step ratios
NE = {}
for v in VAR:
    for rn, r in RHOS.items():
        Zr = [ev(Zc(v, d), r) for d in range(D + 1)]; Zr2 = [ev(Zc(v, d), r*r) for d in range(D + 1)]
        ne = [Zr[d]**2 / Zr2[d] for d in range(D + 1)]
        NE[(v, rn)] = ne
rec(f'E1 exact k-step ratios N_eff(d+k)/N_eff(d), N_eff(d) = Z_d(rho)^2 / Z_d(rho^2) (exact Fractions; min over d = 1..{D}-k, the depth where it sits, and the value at the deepest d):')
E1 = {}
for v in VAR:
    for rn in RHOS:
        ne = NE[(v, rn)]; line = []
        for k in range(1, 6):
            rs = [(ne[d + k] / ne[d], d) for d in range(1, D - k + 1)]
            mn = min(rs); last = rs[-1]
            E1[f'{v}|{rn}|{k}'] = dict(min=float(mn[0]), dmin=mn[1], last=float(last[0]), all_above_1=all(x > 1 for x, _ in rs),
                                     above_1_from=min((d for x, d in rs if all(y > 1 for y, dd in rs if dd >= d)), default=None), seq=[float(x) for x, _ in rs])
            line.append(f'k{k} min {float(mn[0]):.5f}@{mn[1]} last {float(last[0]):.5f}{"" if all(x > 1 for x, _ in rs) else " (dips <= 1)"}')
        rec(f'  {v:14s} rho {rn:5s}: N_eff({D}) = {float(ne[D]):.4e};  ' + ';  '.join(line))
OUT['E1'] = E1
# ---------------- cell / filtration certificate
def worst(aB, bB, delta, nc):
    """LP worst cases over cell laws within TV delta of uniform (each cell 1/nc): min sum nu a, max sum nu2 b (greedy = LP optimum)."""
    u = F(1, nc); abar = sum(aB) * u; bbar = sum(bB) * u
    amin = min(aB); left = delta; lo = abar
    for a in sorted(aB, reverse=True):
        mv = min(left, u); lo -= mv * (a - amin); left -= mv
        if left == 0: break
    bmax = max(bB); left = delta; hi = bbar
    for b in sorted(bB):
        mv = min(left, u); hi += mv * (bmax - b); left -= mv
        if left == 0: break
    return lo, hi
def dstar(aB, bB, nc):
    ok = lambda dl: (lambda lo, hi: lo > 0 and lo * lo > hi)(*worst(aB, bB, dl, nc))
    if not ok(F(0)): return F(0), False
    lo, hi = F(0), F(1)
    if ok(hi): return hi, True
    for _ in range(24):
        mid = (lo + hi) / 2
        if ok(mid): lo = mid
        else: hi = mid
    return lo, True
def dual_check(aB, bB, nc, dl):
    """explicit dual certificates at delta: mu = -amin, lambda = amax - amin gives sum nu a >= abar - lambda delta; same for b.
    Valid lower/upper bounds for every nu in the ball; certificate holds iff (abar - (amax-amin) dl)^2 > bbar + (bmax-bmin) dl (when dl <= 1/nc)."""
    u = F(1, nc); abar = sum(aB) * u; bbar = sum(bB) * u
    lo = abar - (max(aB) - min(aB)) * dl; hi = bbar + (max(bB) - min(bB)) * dl
    return lo > 0 and lo * lo > hi
CELL = {}; t1 = time.time()
for v in VAR:
    m = VAR[v][0]
    for k in range(2, 6):
        n = 1 << (3*k - 1)
        for rn, r in RHOS.items():
            r2 = r * r; rf = float(r)
            wr = rf ** np.arange(SM); wr2 = (rf * rf) ** np.arange(SM)
            for d in range(1, D + 1):
                tab = TAB[(m, k, d)]
                uniq, inv = np.unique(tab, axis=0, return_inverse=True); inv = inv.reshape(-1)
                Ur = [ev(c, r) for c in uniq]; Ur2 = [ev(c, r2) for c in uniq]
                key2 = sorted(range(len(uniq)), key=lambda i: Ur2[i]); rk = np.empty(len(uniq), dtype=np.int64); rk[key2] = np.arange(len(uniq))
                order = np.lexsort((np.arange(n), rk[inv]))
                A = Hd(v, d).reshape((1 << UB) // n, n, SM).sum(axis=0)
                lr = A @ wr; lr2 = A @ wr2; nu = lr / lr.sum(); nu2 = lr2 / lr2.sum()
                for nc in (8, 16, 32, 64):
                    if nc > n: continue
                    cell = np.empty(n, dtype=np.int64); cell[order] = np.arange(n) * nc // n
                    aB = []; bB = []
                    for B in range(nc):
                        ids = np.unique(inv[cell == B])
                        aB.append(min(Ur[i] for i in ids)); bB.append(max(Ur2[i] for i in ids))
                    ds, cert0 = dstar(aB, bB, nc)
                    dual = dual_check(aB, bB, nc, ds) if ds <= F(1, nc) else None
                    cB = np.array([nu[cell == B].sum() for B in range(nc)]); cB2 = np.array([nu2[cell == B].sum() for B in range(nc)])
                    tv = 0.5 * np.abs(cB - 1/nc).sum(); tv2 = 0.5 * np.abs(cB2 - 1/nc).sum()
                    direct = float((cB @ np.array([float(a) for a in aB]))**2 / (cB2 @ np.array([float(b) for b in bB])))
                    CELL[(v, k, rn, d, nc)] = dict(dstar=ds, tv=float(tv), tv2=float(tv2), dual=dual, uniform_ok=cert0, direct=direct)
    rec(f'  cells {v} done ({time.time() - t1:.0f}s)')
rec('E2 cell / filtration certificate: cells = nc equal-count buckets of residues u mod 2^(3k-1) sorted by M_k(u; rho^2) (exact order); a_B = min M_k(rho), b_B = max M_k(rho^2) on the cell.')
rec('   certificate at depth d: (sum nu_B a_B)^2 > sum nu2_B b_B  ==>  N_eff(d+k) > N_eff(d)  (nu, nu2 = the depth-d landing laws on the cells, tilted by rho and rho^2).')
rec('   delta* = largest rational (to 2^-24) with the LP worst case over every pair of cell laws within TV delta of uniform still certifying; the LP worst case is the greedy mass move and the dual multipliers')
rec(f'   (mu = -min a, lambda = max a - min a; the same on b) are checked exactly at delta* whenever delta* <= 1/nc.  Margin = delta* - max(TV, TV2) over d = 16..{D} (MEASURED, floats).')
E2 = {}
for v in VAR:
    for k in range(2, 6):
        for rn in RHOS:
            for nc in (8, 16, 32, 64):
                rows = [CELL[(v, k, rn, d, nc)] for d in range(1, D + 1) if (v, k, rn, d, nc) in CELL]
                if not rows: continue
                win = [CELL[(v, k, rn, d, nc)] | {'d': d} for d in range(min(16, D - 4), D + 1)]
                dmin = min(x['dstar'] for x in win); marg = [float(x['dstar']) - max(x['tv'], x['tv2']) for x in win]
                ncert = sum(1 for x in win if x['direct'] > 1); duals = all(x['dual'] is not False for x in win)
                E2[f'{v}|{k}|{rn}|{nc}'] = dict(dstar_min=str(dmin), dstar_min_f=float(dmin), margin_min=min(marg), margin_max=max(marg), inside=sum(1 for x in marg if x > 0),
                                               direct_cert=ncert, n=len(win), duals=duals, rows=[dict(d=x['d'], dstar=float(x['dstar']), tv=x['tv'], tv2=x['tv2'], direct=x['direct']) for x in win])
for k in range(2, 6):
    for rn in RHOS:
        parts = []
        for v in VAR:
            best = max((E2[f'{v}|{k}|{rn}|{nc}'] | {'nc': nc} for nc in (8, 16, 32, 64) if f'{v}|{k}|{rn}|{nc}' in E2), key=lambda x: x['margin_min'])
            parts.append(f"{v}: nc {best['nc']} delta* >= {best['dstar_min_f']:.4f}, margin [{best['margin_min']:+.4f}, {best['margin_max']:+.4f}], inside {best['inside']}/{best['n']}, direct cell test {best['direct_cert']}/{best['n']}")
        rec(f'  k {k} rho {rn:5s}  ' + ' | '.join(parts))
OUT['E2'] = E2
rec(f'wall {time.time() - t0:.0f}s')
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
