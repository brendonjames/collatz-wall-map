"""Build 415 P0 + E1: the general-rho step law, landing tables, sharp thresholds, golden window, and the exact tree
measurements at rho in {1/2, 9/16, 4/7, 11/19} for n = 1..28 on B32, B52, B32P.
Inputs: /tmp/k415/cnt_<MACH>.bin (run_tree415.sh).  Output: raw/P0.txt, raw/E1.txt, raw/E1.json."""
import sys, json, math; sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib415 as L
from fractions import Fraction as Fr
import sympy as sp
out = {'P0': {}, 'E1': {}}
log = open(f'{L.RAW}/P0.txt', 'w')
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n'); log.flush()
r = sp.symbols('rho', positive=True); p0, p1, p2, p3 = sp.symbols('p0 p1 p2 p3')
# ------------------------------------------------------------------ P0.1 step law, symbolic
lhs = (1 + r) * (p0 + r * (p1 + p2) + r ** 2 * p3)
rhs = r * (1 + r) + (1 - r ** 2) * (p0 - r * p3)
d = sp.simplify(lhs.subs(p1 + p2, 1 - p0 - p3).subs(p2, 1 - p0 - p3 - p1) - rhs)
pr('P0.1  Z_(n+1)/Z_n = (1+rho)(p0 + rho(p1+p2) + rho^2 p3) with p1+p2 = 1-p0-p3  ==  rho(1+rho) + (1-rho^2)(p0 - rho p3):',
   'difference simplifies to', d)
assert d == 0
pr('  uniform coins: rho(1+rho) + (1-rho^2)(1-rho)/4 =', sp.factor(r * (1 + r) + (1 - r ** 2) * (1 - r) / 4), ' = mu(rho) = (1+rho)^3/4')
pr('  mu(rho) < 1  iff  rho < rho_c = 2^(2/3) - 1 =', sp.N(2 ** sp.Rational(2, 3) - 1, 12))
# golden window lower edge: g_eff(rho^2) = 1
s = sp.symbols('s', positive=True)
geq = sp.expand((1 + s) ** 6 - 4 * (1 + s * s) ** 3)
roots = [x for x in sp.Poly(geq, s).nroots(n=30) if x.is_real and 0 < x < 1]
s0 = roots[0]; lo_edge = sp.sqrt(s0)
pr(f'  g_eff(s) = (1+s)^6 / (4(1+s^2)^3) = 1 at s = {sp.N(s0, 15)} (the only root in (0,1)); g_eff(s) > 1 iff s > s0.')
pr(f'  golden window: g_eff(rho^2) > 1 and mu(rho) < 1  <=>  rho in ({sp.N(lo_edge, 10)}, {sp.N(2 ** sp.Rational(2, 3) - 1, 10)})')
pr('  equivalently (1+s)^2 = 2^(2/3)(1+s^2) at the edge.  Queue said (0.56970, 0.58740): CONFIRMED.')
out['P0']['window'] = [float(lo_edge), float(2 ** (2 / 3) - 1)]
pr('\n  the four test tilts:')
for rho in L.RHOS:
    inside = float(lo_edge) < rho < 2 ** (2 / 3) - 1
    pr(f'   rho={str(rho):6s}={float(rho):.5f}  mu={L.fv(L.mu(rho), 6)}  g_eff(rho)={L.fv(L.geff(rho), 6)}  g_eff(rho^2)={L.fv(L.geff(rho * rho), 6)}'
       f'  g_eff(rho^4)={L.fv(L.geff(rho ** 4), 4)}  {"INSIDE window" if inside else "outside window"}')
    out['P0'][str(rho)] = {'mu': float(L.mu(rho)), 'g': float(L.geff(rho)), 'g2': float(L.geff(rho * rho)), 'inside': inside}
# ------------------------------------------------------------------ P0.2 tables, thresholds
pr('\nP0.2  phase-free landing table x^(sig)(b) = [g(c\'(b)) + sig g(c\'(b+1))]/(1+sig), g(c) = [c=0] - sig[c=3]')
for m in L.MS:
    cp = L.child_coins(m)
    xs = [(sp.Integer(int(cp[b] == 0)) - r * int(cp[b] == 3) + r * (int(cp[(b + 1) % 8] == 0) - r * int(cp[(b + 1) % 8] == 3))) / (1 + r) for b in range(8)]
    xs = [sp.simplify(x) for x in xs]
    pr(f'  {m}: c\'(b) = {cp};  x(b) = {xs};  uniform mean = {sp.simplify(sum(xs) / 8)}')
    for rho in L.RHOS + [Fr(1, 4)]:
        x = L.xtab(m, rho); assert [sp.Rational(str(t)) for t in x] == [sp.nsimplify(xx.subs(r, sp.Rational(rho.numerator, rho.denominator))) for xx in xs]
P = {}
pr('\n  sharp Z-contraction bar theta3(rho) = (X*(rho) - E_U x)/(max x - min x), X* = (1 - rho - rho^2)/(1 - rho^2):')
for m in L.MS:
    cp = L.child_coins(m)
    for rho in L.RHOS:
        th = L.theta3(m, rho); k, cv2 = L.kappa_cv2(rho)
        # C5 threshold: k s/(1 - cv s) < th  <=>  s < th/(k + cv th);  C* = s^2 (cv irrational: rational lower bracket)
        cvlo, cvhi = L.sqrt_bracket(cv2); sC = th / (k + cvhi * th) if th > 0 else Fr(0); Cstar = sC * sC
        x = L.xtab(m, rho); x2 = L.xtab(m, rho * rho)
        mx, rx = sum(x) / 8, max(x) - min(x); m2, r2 = sum(x2) / 8, max(x2) - min(x2)
        # N_eff^(rho) growth: worst (R_rho(mx - d rx))^2 > R_rho2(m2 + d r2)
        def worst(dl): return L.ratio_of(rho, mx - dl * rx) ** 2 / L.ratio_of(rho * rho, m2 + dl * r2)
        lo, hi = Fr(0), Fr(1, 8)
        if worst(Fr(0)) > 1:
            for _ in range(50):
                mid = (lo + hi) / 2
                if worst(mid) > 1: lo = mid
                else: hi = mid
        else: lo = hi = Fr(0)
        P[(m, rho)] = {'theta3': th, 'Cstar': Cstar, 'dstar': lo, 'kappa': k, 'cv2': cv2}
        pr(f'   {m:4s} rho={str(rho):5s}: theta3 = {th} = {L.fv(th)};  k1 constants kappa = {k}, CV^2 = {cv2};'
           f'  C5 bar C* >= {L.fv(Cstar)};  N_eff growth bar delta* in [{L.fv(lo, 7)}, {L.fv(hi, 7)}]')
        out['P0'][f'{m}_{rho}'] = {'theta3': str(th), 'theta3f': float(th), 'Cstar': float(Cstar), 'dstar': float(lo)}
pr('  (rho = 1/2: theta3 = 5/36 and kappa = 5/9, CV^2 = 19/81, delta* = 0.075166: Builds 407, 413, 414 reproduced.)')
assert L.theta3('B32', Fr(1, 2)) == Fr(5, 36) and L.kappa_cv2(Fr(1, 2)) == (Fr(5, 9), Fr(19, 81))
assert abs(float(P[('B32', Fr(1, 2))]['dstar']) - 0.075166) < 1e-6
log.close()
# ------------------------------------------------------------------ E1
log = open(f'{L.RAW}/E1.txt', 'w')
E = {}
for m in L.MS:
    pr(f'\n================ {m} ================')
    for rho in L.RHOS:
        r2, r4 = rho * rho, rho ** 4
        Zr = [L.Z(m, n, rho) for n in range(29)]; Z2 = [L.Z(m, n, r2) for n in range(29)]; Z4 = [L.Z(m, n, r4) for n in range(29)]
        th, Cs, ds = P[(m, rho)]['theta3'], P[(m, rho)]['Cstar'], P[(m, rho)]['dstar']
        x = L.xtab(m, rho); x2 = L.xtab(m, r2)
        rows = []; nstep = nland = 0
        for n in range(29):
            v, _ = L.law(m, n, rho); w, _ = L.law(m, n, r2)
            nu = L.landing(m, n, rho, v); nu2 = L.landing(m, n, r2, w)
            pc = L.coinlaw(v); pc2 = L.coinlaw(w)
            row = {'n': n, 'Z': Zr[n], 'N1': Zr[n] ** 2 / Z2[n], 'N2': Z2[n] ** 2 / Z4[n], 'tv': L.tv(nu), 'tv2': L.tv(nu2), 'C5': L.C5(v),
                   'X': pc[0] - rho * pc[3], 'X2': pc2[0] - r2 * pc2[3], 'predX': sum(a * b for a, b in zip(nu, x)), 'predX2': sum(a * b for a, b in zip(nu2, x2))}
            if n < 28:
                nstep += (Zr[n + 1] / Zr[n] == L.ratio_of(rho, row['X'])) + (Z2[n + 1] / Z2[n] == L.ratio_of(r2, row['X2']))
            if n >= 1:
                nland += (rows[-1]['predX'] == row['X']) + (rows[-1]['predX2'] == row['X2'])
            rows.append(row)
        # certification counts over n = 1..27 (landing law at n predicts the ratio Z_(n+2)/Z_(n+1))
        certZ = [n for n in range(1, 28) if rows[n]['tv'] < th]
        certZc = [n for n in range(1, 28) if th > 0 and rows[n]['C5'] < Cs]
        actZ = [n for n in range(1, 28) if Zr[n + 1] < Zr[n]]
        certN = [n for n in range(1, 28) if max(rows[n]['tv'], rows[n]['tv2']) < ds]
        actN = [n for n in range(1, 28) if rows[n + 1]['N1'] > rows[n]['N1']]
        # step identity check counts
        pr(f'\n-- {m} rho={rho} (theta3={L.fv(th, 4)}, C*={L.fv(Cs, 4)}, delta*={L.fv(ds, 4)}): exact step law {nstep}/56, landing-table identity {nland}/56')
        pr('   n   Z_n(rho)     N_eff^(rho)  N_eff^(rho^2)  TV3(rho)  TV3(rho^2)  C5(rho)    Z ratio   N1 ratio  N2 ratio')
        for n in range(1, 29):
            rw = rows[n]; zr = float(Zr[n] / Zr[n - 1]); n1r = float(rw['N1'] / rows[n - 1]['N1']); n2r = float(rw['N2'] / rows[n - 1]['N2'])
            pr(f'  {n:2d}  {float(rw["Z"]):.4e}  {float(rw["N1"]):11.1f}  {float(rw["N2"]):11.3f}   {float(rw["tv"]):.4f}    {float(rw["tv2"]):.4f}    {float(rw["C5"]):.5f}   x{zr:.4f}   x{n1r:.4f}  x{n2r:.4f}'
               + ('  Zcert' if n in certZ else '') + ('  Ncert' if n in certN else ''))
        lg = lambda a, b, key: math.exp((math.log(float(rows[b][key])) - math.log(float(rows[a][key]))) / (b - a))
        rec = {'certZ_tv': len(certZ), 'certZ_C5': len(certZc), 'actZ': len(actZ), 'certN': len(certN), 'actN': len(actN),
               'firstZ': certZ[0] if certZ else None, 'allZfrom': next((n for n in range(1, 28) if all(k in certZ for k in range(n, 28))), None),
               'N1_28': float(rows[28]['N1']), 'N2_28': float(rows[28]['N2']), 'N1rate': lg(14, 28, 'N1'), 'N2rate': lg(14, 28, 'N2'),
               'Zrate': lg(14, 28, 'Z'), 'tv_28': float(rows[28]['tv']), 'tv2_28': float(rows[28]['tv2']), 'tvrate': lg(14, 28, 'tv'),
               'tv2rate': lg(14, 28, 'tv2'), 'C5_28': float(rows[28]['C5']), 'nstep': nstep, 'nland': nland,
               'tv': [float(rows[n]['tv']) for n in range(29)], 'tv2': [float(rows[n]['tv2']) for n in range(29)],
               'N1': [float(rows[n]['N1']) for n in range(29)], 'N2': [float(rows[n]['N2']) for n in range(29)], 'C5': [float(rows[n]['C5']) for n in range(29)],
               'certZlist': certZ, 'certNlist': certN, 'Zexact28': str(Zr[28])}
        E[f'{m}_{rho}'] = rec
        pr(f'   SUMMARY: Z-contraction certified (TV3 < theta3) {len(certZ)}/27 [all n >= {rec["allZfrom"]}], via C5 < C* {len(certZc)}/27, actual Z decrease {len(actZ)}/27;'
           f'  N_eff growth certified {len(certN)}/27, actual {len(actN)}/27')
        pr(f'            rates n=14..28: Z x{rec["Zrate"]:.4f} (mu {float(L.mu(rho)):.4f}), N_eff^(rho) x{rec["N1rate"]:.4f} (mean-field {float(L.geff(rho)):.4f}),'
           f' N_eff^(rho^2) x{rec["N2rate"]:.4f} (mean-field {float(L.geff(r2)):.4f}), TV3 x{rec["tvrate"]:.4f}, TV3(rho^2) x{rec["tv2rate"]:.4f}')
out['E1'] = E
json.dump(out, open(f'{L.RAW}/E1.json', 'w'), indent=0, default=str)
