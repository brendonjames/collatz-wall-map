# Build 514 P0 + E2 on the depth-30 trees written by occupancylock512/scripts/tree512.c (rebuilt in /tmp, 8 s per machine).
# P0: the slack-factor drain theorem and the true per-step ratios gamma_d = Z_(d+1)(x)/Z_d(x) (exact rationals);
#     the unconditional worst-cell floor (1+x) x^2 and the measured k-step worst-cell floors from inj514 floor.
# E2: the k = 2 (and 3) 8-cell profile certificate as an occupancy condition: robustness radius delta* per phase,
#     against the measured cell-occupancy deviations on B32, B52, B32P.
# usage: python3 -I -B scripts/ana514.py TREEDIR
import os, sys, json, math
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
TD = sys.argv[1] if len(sys.argv) > 1 else '/tmp'
MAXD, RC, SM, UB = 30, 40, 96, 11
OUT = []; J = {}
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
def load(m):
    a = np.fromfile(os.path.join(TD, f'tree_{m}.bin'), dtype=np.uint64); n1 = (MAXD + 1) * (RC + 1) * SM
    cnt = a[:n1].reshape(MAXD + 1, RC + 1, SM); inj = a[n1:2*n1].reshape(MAXD + 1, RC + 1, SM); W = a[2*n1:].reshape(MAXD + 1, 1 << UB, SM)
    return cnt, inj, W
MS = ['B32', 'B52', 'B32P']; T = {m: load(m) for m in MS}
def ev(c, w):
    s = Fr(0); p = Fr(1)
    for v in c:
        if v: s += int(v) * p
        p *= w
    return s
XS = {'1/4': Fr(1, 4), '16/49': Fr(16, 49)}
P('=== P0  the slack-factor drain theorem')
P('  telescoped drain (512):  pi_d(F_r) = x 4^(-r) sum_{j=0}^{d-1} c_{d-j}(r+j) 4^(-j) Z_{d-j-1}/Z_d')
P('  if c_d(r) <= C theta^r and Z_{e+1}/Z_e >= gamma for every e, then Z_{d-j-1}/Z_d <= gamma^(-(j+1)) and')
P('     pi_d(F_r) <= (C x / gamma) (theta/4)^r sum_j (theta/(4 gamma))^j <= (C x / (gamma - theta/4)) (theta/4)^r   whenever theta < theta* = 4 gamma.')
P('  So theta* = 4 gamma exactly: any injection growth theta < 4 gamma gives a d-uniform geometric shell law (theta/4)^r.\n')
ratios = {}
for m in MS:
    cnt = T[m][0]
    for xn, x in XS.items():
        Z = [ev(cnt[d].sum(axis=0), x) for d in range(MAXD + 1)]
        g = [Z[d+1] / Z[d] for d in range(MAXD)]
        ratios[(m, xn)] = [float(v) for v in g]
        P(f'  {m:5s} x = {xn:5s}: gamma_d = Z_(d+1)/Z_d  min over d=0..29 {float(min(g)):.6f} (d = {g.index(min(g))}), d >= 10 min {float(min(g[10:])):.6f}, max {float(max(g)):.6f};  theta* = 4 gamma_min = {4*float(min(g)):.4f}')
for xn, x in XS.items():
    P(f'  uniform-coin mean (1+x)^3/4 at x = {xn}: {float((1+x)**3/4):.6f};  unconditional worst cell (1+x) x^2 = {float((1+x)*x*x):.6f}, theta* = {4*float((1+x)*x*x):.4f}')
J['gamma'] = {f'{m}|{xn}': v for (m, xn), v in ratios.items()}
# the d-uniform bound with the measured constants, B32 at x = 1/4: C = 3.94, theta = 1, against truth
cnt, inj, W = T['B32']; x = Fr(1, 4)
Z = [ev(cnt[d].sum(axis=0), x) for d in range(MAXD + 1)]; gmin = min(Z[d+1]/Z[d] for d in range(MAXD))
P('\n  The early depths carry the worst ratios (the root has coin 3: Z_1/Z_0 = (1+x) x^2 exactly). They only cost a constant:')
P('  the drain sum S_d(theta) = sum_j (theta/4)^j Z_{d-j-1}/Z_d, computed exactly; bounded in d  <=>  the d-uniform law (theta/4)^r with constant C x sup_d S_d.')
rows = []
for m in MS:
    cnt = T[m][0]
    for xn, x in XS.items():
        Z = [ev(cnt[d].sum(axis=0), x) for d in range(MAXD + 1)]
        for th in (1, 2):
            S = [float(sum(Fr(th, 4)**j * Z[d-j-1] / Z[d] for j in range(d))) for d in range(1, MAXD + 1)]
            rows.append(dict(m=m, x=xn, theta=th, S=S))
            P(f'  {m:5s} x = {xn:5s} theta = {th}: S_d at d = 5, 10, 20, 30: {S[4]:.3f} {S[9]:.3f} {S[19]:.3f} {S[29]:.3f};  max over d <= 30 {max(S):.3f};  last-5 growth factor {S[29]/S[24]:.3f}')
J['drain_sums'] = rows
# injection growth exponent measured: c_{d+1}(r) maxima by r -> fit theta
P('\n  measured injection constants c_{d+1}(r) = I_{d+1}(F_r) / (x Z_d 4^(-r)), max over d, by r (exact rationals -> float):')
J['cmax'] = {}
for m in MS:
    cnt, inj, W = T[m]
    for xn, x in XS.items():
        Z = [ev(cnt[d].sum(axis=0), x) for d in range(MAXD + 1)]
        cm = []
        for r in range(1, 16):
            best = 0.0
            for d in range(0, MAXD):
                I = ev(inj[d+1, r:, :].sum(axis=0), x)
                if I: best = max(best, float(I / (x * Z[d] * Fr(1, 4**r))))
            cm.append(best)
        nz = [(r, c) for r, c in zip(range(1, 16), cm) if c > 0]
        th = math.exp(np.polyfit([r for r, c in nz], [math.log(c) for r, c in nz], 1)[0]) if len(nz) > 2 else float('nan')
        J['cmax'][f'{m}|{xn}'] = cm
        P(f'  {m:5s} x = {xn:5s}: c_max(r), r=1..15: ' + ' '.join(f'{c:.3g}' for c in cm) + f'   fitted theta = {th:.3f}')
# ---------------- E2 ----------------
P('\n=== E2  the 8-cell profile certificate as an occupancy condition (Build 512 E1, rho = 4/7, k = 2 and 3)')
P('  certificate: (sum_B nu(B) a_B)^2 > sum_B nu2(B) b_B,  a_B = min_B M_k(rho), b_B = max_B M_k(rho^2), cells = 8 equal-count buckets of M_k(u; rho^2)')
P('  robustness radius delta*: every pair of cell laws within TV delta* of the uniform cell law (1/8 each) certifies:')
P('     (abar - delta* (amax - amin))^2 = bbar + delta* (bmax - bmin)')
STEP = {'B32': (9, 5, 9), 'B32P': (9, 5, -7), 'B52': (25, 5, 1)}; M64 = (1 << 64) - 1
def tables(m, k, h):
    a, e3, e7 = STEP[m]; st = lambda y: ((a*y + (e3 if y & 7 == 3 else e7)) & M64) >> 3; memo = {}
    def sub(u, h, kk):
        if kk == 0: return np.array([1.0])
        msk = (1 << (3*kk - 1)) - 1; u &= msk; h &= msk; key = (u, h, kk)
        if key in memo: return memo[key]
        c = (3 - (u & 3)) & 3; out = np.zeros(3*kk + 1)
        for t in (c, c + 4):
            ch = sub(st((u + t*h) & msk), h*a, kk - 1); pc = bin(t).count('1'); out[pc:pc + len(ch)] += ch
        memo[key] = out; return out
    n = 1 << (3*k - 1); return [sub(u, h, k) for u in range(n)]
rho = 4/7; E2 = {}
for k in (2, 3):
    n = 1 << (3*k - 1)
    for m in MS:
        cnt, inj, W = T[m]; PP = STEP[m][0]
        wr = rho ** np.arange(SM); wr2 = (rho*rho) ** np.arange(SM); Wf = W.astype(np.float64)
        rows = []
        for d in range(1, 29 - k):
            h = pow(PP, d, n); polys = tables(m, k, h)
            Mr = np.array([np.polyval(p[::-1], rho) for p in polys]); Mr2 = np.array([np.polyval(p[::-1], rho*rho) for p in polys])
            order = np.argsort(Mr2, kind='stable'); q8 = np.empty(n, dtype=np.int64); q8[order] = np.arange(n) * 8 // n
            aB = np.array([Mr[q8 == b].min() for b in range(8)]); bB = np.array([Mr2[q8 == b].max() for b in range(8)])
            abar, bbar = aB.mean(), bB.mean(); Da, Db = aB.max() - aB.min(), bB.max() - bB.min()
            # solve (abar - t Da)^2 = bbar + t Db for the smallest t >= 0
            A_, B_, C_ = Da*Da, -(2*abar*Da + Db), abar*abar - bbar
            disc = B_*B_ - 4*A_*C_; dstar = (-B_ - math.sqrt(disc)) / (2*A_) if C_ > 0 else 0.0
            lr = (Wf[d] @ wr).reshape(-1, n).sum(axis=0); lr2 = (Wf[d] @ wr2).reshape(-1, n).sum(axis=0)
            nu = lr / lr.sum(); nu2 = lr2 / lr2.sum()
            cB = np.array([nu[q8 == b].sum() for b in range(8)]); cB2 = np.array([nu2[q8 == b].sum() for b in range(8)])
            tv = 0.5*np.abs(cB - 1/8).sum(); tv2 = 0.5*np.abs(cB2 - 1/8).sum()
            cert = (cB @ aB)**2 > (cB2 @ bB) * (1 + 1e-9)
            rows.append(dict(d=d, dstar=float(dstar), tv=float(tv), tv2=float(tv2), within=bool(max(tv, tv2) <= dstar), cert=bool(cert), uniform_margin=float(abar*abar/bbar)))
        E2[f'{m}|{k}'] = rows
        nin = sum(r['within'] for r in rows); ncert = sum(r['cert'] for r in rows)
        P(f'  k = {k} {m:5s}: delta* min {min(r["dstar"] for r in rows):.4f} max {max(r["dstar"] for r in rows):.4f};  uniform margin {min(r["uniform_margin"] for r in rows):.4f};  '
          f'measured max(TV, TV2) range [{min(max(r["tv"], r["tv2"]) for r in rows):.4f}, {max(max(r["tv"], r["tv2"]) for r in rows):.4f}];  inside radius {nin}/{len(rows)};  certified {ncert}/{len(rows)}')
        P('      d: ' + ' '.join(f'{r["d"]}:{max(r["tv"], r["tv2"]):.3f}{"*" if r["within"] else ""}' for r in rows))
J['E2'] = E2
open(os.path.join(RAW, 'P0_E2.txt'), 'w').write('\n'.join(OUT) + '\n'); json.dump(J, open(os.path.join(RAW, 'ana.json'), 'w'), indent=1)
