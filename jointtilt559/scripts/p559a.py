# Build 559 Stage A: the rung-2 tilt y = rho^2. Trajectories, k-step shell caps (k = 1..6), the two-sided pairing cell radius, fractional tilts.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B jointtilt559/scripts/p559a.py SCRATCH
# SCRATCH holds shellk559 outputs (sk_B32.txt, sk_B32P.txt: k = 1..5 exhaustive; sk6_B32.txt: k = 6 on 16 sampled phases)
# and walk559 outputs (w_r3_B32.txt, w_r3_B32P.txt: root-filtered trees to d = 32). Writes raw/A.txt, raw/A.json.
import os, sys, json, gzip, math
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
SC = sys.argv[1]
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
TILTS = [F(4, 7), F(23, 40), F(11, 19), F(29, 50)]
def h32(m):
    h = {}
    for ln in gzip.open(os.path.join(ROOT, 'octalwedge554', 'raw', f'hist_mod32_{m}.txt.gz'), 'rt'):
        d, u, S, c = map(int, ln.split())
        if d >= 1: h.setdefault(d, []).append((u, S, c))
    return h
def hwalk(fn):
    h = {}
    for ln in open(os.path.join(SC, fn)):
        a = ln.split()
        if a[0] == 'H': h.setdefault(int(a[1]), []).append((int(a[2]), int(a[3]), int(a[4])))
    return h
VAR = {'B32': h32('B32'), 'B32P': h32('B32P'), 'B32 root 3': hwalk('w_r3_B32.txt'), 'B32P halo-stripped': hwalk('w_r3_B32P.txt')}
def Z(rows, x): return sum(c * x**S for u, S, c in rows)
def Cm(rows, x, m):
    acc = {}
    for u, S, c in rows: acc[u % 2**m] = acc.get(u % 2**m, 0) + c * x**S
    z = sum(acc.values()); return 2**m * sum(v*v for v in acc.values()) / (z*z) - 1
STEP = lambda y: (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def fr_res(u, bits, cap, mach='B32'):
    k = 0
    while k < cap and bits >= 2 and u % 4 == 3:
        u = (((9*u + 5) if u % 8 == 3 else (9*u + (9 if mach == 'B32' else -7))) // 8) % 2**(bits - 3); bits -= 3; k += 1
    return k
def shellmass(rows, x, k, bits, mach):
    acc = [F(0)]*(k + 1)
    for u, S, c in rows: acc[min(fr_res(u, bits, k, mach), k)] += c * x**S
    z = sum(acc); return [a / z for a in acc]
# ======================= A1 trajectories at tilt y = rho^2 =======================
rec('A1 rung-2 trajectories (exact Fractions from the 554 histograms for B32 and B32P, d = 1..36, and from walk559 for the root-3 trees, d = 1..32):')
rec('   N2(d) = Z_d(rho^2)^2 / Z_d(rho^4), C_2 of the rho^2-law, Omega2 = N2 C_2 - 3, and the k-step ratios N2(d + k)/N2(d).')
TRJ = {}
for name, h in VAR.items():
    Dm = max(h)
    for rho in TILTS:
        y = rho*rho; rows = []
        for d in range(1, Dm + 1):
            Ne = Z(h[d], y)**2 / Z(h[d], y*y); c2 = Cm(h[d], y, 2)
            rows.append(dict(d=d, N2=Ne, C2=c2, Om=Ne*c2 - 3))
        TRJ[(name, rho)] = rows
        if rho in (F(4, 7), F(11, 19), F(29, 50)):
            rk = {}
            for k in range(1, 7):
                rs = [rows[d - 1 + k]['N2'] / rows[d - 1]['N2'] for d in range(16, Dm - k + 1)]
                rk[k] = (float(min(rs)), float(max(rs)), sum(1 for r in rs if r > 1), len(rs))
            om = [float(r['Om']) for r in rows if r['d'] >= 13]
            rec(f'   {name:19s} rho {str(rho):5s}: N2 at d = 16, 24, {Dm} = {float(rows[15]["N2"]):.1f}, {float(rows[23]["N2"]):.1f}, {float(rows[Dm-1]["N2"]):.1f}; Omega2 over d >= 13 in [{min(om):.2f}, {max(om):.2f}]; '
                + 'k-step ratio over d >= 16 (min, max, #>1/#): ' + ', '.join(f'k{k} ({a:.3f}, {b:.3f}, {n}/{t})' for k, (a, b, n, t) in rk.items()))
OUT['A1'] = {f'{n}|{r}': [dict(d=x['d'], N2=str(x['N2']), C2=str(x['C2'])) for x in rows] for (n, r), rows in TRJ.items()}
# ======================= A2 exact k-step profiles =======================
def loadprof(fn):
    S = {}; Mp = {}; Qp = {}
    for ln in open(os.path.join(SC, fn)):
        a = ln.split()
        if a[0] == 'S': S.setdefault(int(a[1]), {}).setdefault(int(a[2]), []).append(tuple(map(int, a[3:])))
        elif a[0] == 'M': Mp.setdefault(int(a[1]), {})[int(a[2])] = list(map(int, a[3:]))
        elif a[0] == 'Q': Qp.setdefault(int(a[1]), {})[int(a[2])] = list(map(int, a[3:]))
    return S, Mp, Qp
PR = {'B32': loadprof('sk_B32.txt'), 'B32P': loadprof('sk_B32P.txt')}
P6 = loadprof('sk6_B32.txt')
def pv(cv, x): return sum(c * x**i for i, c in enumerate(cv))
def mmax(Sd, k, x): return [max(pv(cv, x) for cv in Sd[k][r]) for r in range(k + 1)]
def abar(Mp, k, x):
    n = 3*k - 1; vals = set(pv(v, x) / 2**n for v in Mp[k].values()); return vals
def Vmax(Mp, Qp, k, x):
    n = 3*k - 1; out = F(0)
    for e in Qp[k]:
        m = pv(Mp[k][e], x) / 2**n; q = pv(Qp[k][e], x) / 2**n; out = max(out, q - m*m)
    return out
rec('A2 exact k-step subtree profiles at every residue mod 2^(3k-1) and every phase (k = 1..5; k = 6 on 16 sampled phases, so its maxima are lower bounds):')
A2 = {}
for rho in (F(4, 7), F(11, 19), F(29, 50)):
    y = rho*rho; x = y*y
    for m in ('B32', 'B32P'):
        Sd, Mp, Qp = PR[m]
        for k in range(1, 6):
            ab = abar(Mp, k, y); abx = abar(Mp, k, x)
            assert len(ab) == 1 and ab == {((1 + y)**3 / 4)**k} and abx == {((1 + x)**3 / 4)**k}
            Mx = mmax(Sd, k, x); num = ((1 + y)**3 / 4)**(2*k)
            A2[(m, rho, k)] = dict(Mx=Mx, num=num, Vy=Vmax(Mp, Qp, k, y), Vx=Vmax(Mp, Qp, k, x), abx=((1 + x)**3 / 4)**k)
        if m == 'B32':
            Sd6 = P6[0]; Mx6 = [max(pv(cv, x) for cv in Sd6[6][r]) for r in range(7) if r in Sd6[6]]
            A2[(m, rho, 6)] = dict(Mx=Mx6, num=((1 + y)**3 / 4)**12, lower=True)
    for m in ('B32', 'B32P'):
        rec(f'   {m:4s} rho {str(rho):5s} (y = rho^2, x = rho^4): ' + '; '.join(
            f'k{k}: abar(y)^2k = {float(A2[(m, rho, k)]["num"]):.5f}, M^max_(k,r)(x) r = 0..{k} = [' + ', '.join(f'{float(v):.4f}' for v in A2[(m, rho, k)]['Mx']) + ']'
            for k in range(1, 6 if m == 'B32P' else 7) if (m, rho, k) in A2))
rec('   The uniform mean of M_k(u; y) is ((1+y)^3/4)^k at every phase (exact, both machines, both tilts y and x).')
# ======================= Test A1: shell cap at tilt rho^2 on the true shell vector =======================
H5 = {}
for m in ('B32', 'B32P'):
    for d in (24, 36):
        H5[(m, d)] = [tuple(map(int, ln.split())) for ln in gzip.open(os.path.join(ROOT, 'octalwedge554', 'raw', f'hist_k5_{m}_d{d}.txt.gz'), 'rt')]
rec('A3 Test A1 (shell cap at tilt y = rho^2): the cap certifies growth only if abar(y)^(2k) > sum_r pi^(x)(shell r) M^max_(k,r)(x) (best case C = 0). On the true shell vectors:')
TA1 = {}
for rho in (F(4, 7), F(11, 19), F(29, 50)):
    y = rho*rho; x = y*y
    for m in ('B32', 'B32P'):
        out = []
        for k in range(1, 6):
            M_ = A2[(m, rho, k)]['Mx']; num = A2[(m, rho, k)]['num']
            res = []
            for d in (24, 36):
                rows = [(u, S, c) for u, S, c in H5[(m, d)]]
                sm = shellmass(rows, x, k, 14, m); den = sum(a*b for a, b in zip(sm, M_))
                res.append((d, float(den), float(num / den)))
            minM = min(M_)
            out.append((k, float(num), float(minM), res))
            TA1[f'{m}|{rho}|{k}'] = dict(num=float(num), minM=float(minM), res=res)
        rec(f'   {m:4s} rho {str(rho):5s}: ' + '; '.join(f'k{k}: best numerator {nu:.5f}, smallest shell max {mm:.5f}, (d, cap, ratio bound) = ' + ', '.join(f'({d}, {de:.4f}, {r:.3f})' for d, de, r in rs) for k, nu, mm, rs in out))
rec('   Every ratio bound is below 1 on B32 at every k <= 5 and both depths: the k-step shell cap does NOT carry tilt rho^2. Even the smallest shell maximum M^max_(k,0)(x) sits above abar(y)^(2k) for k >= 2,')
rec('   so no shell vector at all can rescue it (PROVED: the cap is a convex combination of the shell maxima). The k = 6 lower bounds (16 sampled phases) only make it worse.')
okA1 = all(min(A2[('B32', r_, k)]['Mx']) > A2[('B32', r_, k)]['num'] for r_ in (F(4, 7), F(11, 19), F(29, 50)) for k in range(2, 7))
rec(f'   check: min_r M^max_(k,r)(rho^4) > abar(rho^2)^(2k) for every k = 2..6 and rho in {{4/7, 11/19, 29/50}} on B32: {okA1}')
OUT['TA1'] = TA1; OUT['A1_noshell'] = okA1
# ======================= Test A2: two-sided pairing cell radius =======================
rec('A4 Test A2 (two-sided pairing certificate). Bound BOTH sides by the pairing inequality at resolution 2^(3k-1): E_(pi^y) M_k(y) >= abar_k(y) - sqrt(C V_k(y)) and E_(pi^x) M_k(x) <= abar_k(x) + sqrt(C\' V_k(x)).')
rec('   Growth N2(d+k) > N2(d) is certified when (abar_k(y) - sqrt(C V_y))^2 > abar_k(x) + sqrt(C\' V_x). delta* = largest common C = C\' that works (exact rational, found by halving, checked in squared form).')
def ok_delta(dl, ab, Vy, abx, Vx):
    # need sqrt(dl Vy) < ab and (ab - sqrt(dl Vy))^2 > abx + sqrt(dl Vx): use rational outer bounds of the square roots
    sy = F(math.isqrt(int(dl * Vy * 10**30)) + 1, 10**15); sx = F(math.isqrt(int(dl * Vx * 10**30)) + 1, 10**15)
    return sy < ab and (ab - sy)**2 > abx + sx
TA2 = {}
for rho in (F(4, 7), F(11, 19), F(29, 50)):
    y = rho*rho; x = y*y
    for m in ('B32', 'B32P'):
        row = []
        for k in range(1, 6):
            a = A2[(m, rho, k)]; ab = ((1 + y)**3 / 4)**k
            if not ok_delta(F(0), ab, a['Vy'], a['abx'], a['Vx']): row.append((k, None, None)); TA2[f'{m}|{rho}|{k}'] = None; continue
            lo, hi = F(0), F(1)
            for _ in range(60):
                mid = (lo + hi) / 2
                if ok_delta(mid, ab, a['Vy'], a['abx'], a['Vx']): lo = mid
                else: hi = mid
            lo = F(int(lo * 10**12), 10**12); assert ok_delta(lo, ab, a['Vy'], a['abx'], a['Vx'])
            n = 3*k - 1; cnt = None
            if n <= 5:
                hh = VAR[m]; cnt = sum(1 for d in range(16, 37) if max(Cm(hh[d], y, n), Cm(hh[d], x, n)) < lo)
                tot = 21
            else:
                cs = []
                for d in (24, 36):
                    rows = [(u, S, c) for u, S, c in H5[(m, d)]]
                    cs.append(max(Cm(rows, y, n), Cm(rows, x, n)))
                cnt = sum(1 for c in cs if c < lo); tot = 2
            row.append((k, lo, (cnt, tot))); TA2[f'{m}|{rho}|{k}'] = dict(delta=str(lo), inside=cnt, of=tot)
        rec(f'   {m:4s} rho {str(rho):5s}: ' + '; '.join(f'k{k}: ' + ('infeasible even at C = 0' if dl is None else f'delta* = {float(dl):.3e}, depths inside {c[0]}/{c[1]}' + (' (d = 16..36)' if c[1] == 21 else ' (d = 24, 36)')) for k, dl, c in row))
annealed = {str(r_): [float((((1 + r_*r_)**3 / 4)**2 / ((1 + r_**4)**3 / 4))**k) for k in range(1, 7)] for r_ in (F(4, 7), F(11, 19), F(29, 50))}
rec(f'   annealed rung-2 gain abar(y)^(2k)/abar(y^2)^k, k = 1..6: ' + '; '.join(f'rho {r_}: ' + ', '.join(f'{v:.4f}' for v in vs) for r_, vs in annealed.items()))
rec('   The annealed gain is real (1.005^k at 4/7, 1.03^k at 29/50), but it is a margin of 0.5..3% per step, so delta* is tiny and the measured character energies at resolution 2^(3k-1) sit far outside it.')
OUT['TA2'] = TA2; OUT['annealed'] = annealed
# ======================= Test A3: fractional tilts =======================
rec('A5 Test A3 (intermediate tilts y = rho^s, rational stand-ins: the nearest fraction with denominator <= 1000). k = 1 cap at tilt y: growth of N^(y) needs pi^(y^2)(F_1) < tau1*(y) = (abar(y)^2 - y^2(1+y^2)) / ((1+y^2) - y^2(1+y^2)) at C = 0.')
TA3 = {}
for rho in (F(4, 7), F(11, 19), F(29, 50)):
    parts = []
    for s in (F(1), F(5, 4), F(4, 3), F(3, 2), F(2)):
        y = F(float(rho)**float(s)).limit_denominator(1000) if s.denominator != 1 else rho**int(s)
        ab = (1 + y)**3 / 4; ab2 = (1 + y*y)**3 / 4; gain = ab*ab / ab2
        M0 = y*y*(1 + y*y); M1 = 1 + y*y; tau = (ab*ab - M0) / (M1 - M0)
        hh = VAR['B32']
        pf = [sum(c * (y*y)**S for u, S, c in hh[d] if u % 4 == 3) / Z(hh[d], y*y) for d in range(16, 37)]
        Nr = [ (Z(hh[d + 1], y)**2 / Z(hh[d + 1], y*y)) / (Z(hh[d], y)**2 / Z(hh[d], y*y)) for d in range(16, 36)]
        cert = sum(1 for p in pf if p < tau)
        TA3[f'{rho}|{s}'] = dict(y=str(y), gain=float(gain), tau=float(tau), pF1=[float(min(pf)), float(max(pf))], cert=cert, ratio=[float(min(Nr)), float(max(Nr))])
        parts.append(f's {s}: y = {y} ({float(y):.4f}), annealed gain {float(gain):.4f}, tau1* {float(tau):.4f}, B32 pi^(y^2)(F_1) in [{float(min(pf)):.3f}, {float(max(pf)):.3f}] -> under tau at {cert}/21 depths; measured 1-step N^(y) ratio in [{float(min(Nr)):.3f}, {float(max(Nr)):.3f}]')
    rec(f'   rho {rho}:'); [rec('      ' + p) for p in parts]
rec('   Read: the intermediate tilts keep a usable k = 1 threshold (tau1* well above 1/4) and the measured F_1 mass sits under it at every depth, so the C = 0 necessary condition passes there (a full certificate still needs the character-energy term),')
rec('   as at tilt rho, and the measured 1-step N^(y) ratios stay above 1 for s <= 3/2 (MEASURED). But the ladder still has to reach rho^2 (that is what (H1\') is about), and from rho^(4/3) one more squaring lands at rho^(8/3) < rho^2: the intermediate rung does not close the chain, it only shows where the k = 1 cap stops working (between s = 3/2 and s = 2).')
OUT['TA3'] = TA3
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1, default=str)
