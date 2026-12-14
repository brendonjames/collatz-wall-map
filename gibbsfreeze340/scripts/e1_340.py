"""Build 340 P0.2 + E1 + E2.1: freezing algebra, rigorous Z_m(rho) intervals, the rho = 1/4 drift split, R(m, w), s_min residual,
and the phase diagram.  Exact integers throughout; intervals in exact rationals (Fraction); floats only for printed ratios/logs."""
import sys, os, json, math
from fractions import Fraction as Fr
from math import comb
import mpmath as mp
sys.path.insert(0, os.path.dirname(__file__)); from spec340 import *
mp.mp.dps = 40
R = '/mnt/project-files/gibbsfreeze340/raw/'
out = open(R + 'E1.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
def Hb(x): return -x * mp.log(x, 2) - (1 - x) * mp.log(1 - x, 2)
def Hinv(y): return mp.findroot(lambda x: Hb(x) - y, (mp.mpf('1e-6'), mp.mpf('0.5')), solver='bisect')
MACH = {}
for name, pre, Kmax, b, hfull in (('B32', 'tree', 49, 3, R + 'h_B32_m30.txt'), ('B5', 'B5', 26, 2, R + 'h_B5_m32.txt')):
    if not os.path.exists(hfull) or os.path.getsize(hfull) == 0: hfull = '/mnt/project-files/physpart327/raw/' + ('h_B32.txt' if name == 'B32' else 'h_B5.txt')
    Hf = load_hist(hfull)
    N = json.load(open(R + f'N_{"B32" if name == "B32" else "B5"}.json'))
    h = Hinv(mp.mpf(b - 1) / b)          # zero entropy: b H(x) = 1 bit per step (2 children)
    c = b * h; rf = h / (1 - h); rc = mp.mpf(2)**(mp.mpf(b - 1) / b) - 1
    MACH[name] = dict(N=N, Hf=Hf, Kmax=Kmax, b=b, c=c, rf=rf, rc=rc, mfull=max(Hf))
say('# Build 340 P0.2: the coin model, exact algebra')
for name, M in MACH.items():
    b = M['b']; th = -mp.log(M['rf'])
    say(f'  {name}: b = {b} bits/step, 2 children.  E_coin N_m(w) = 2^m C(bm, w)/2^(bm) = C({b}m, w)/{2**(b-1)}^m;  G(rho) = (1+rho)^{b}/{2**(b-1)}')
    say(f'    zero-entropy floor c_step = {b} H^-1({b-1}/{b}) = {mp.nstr(M["c"], 12)} bits/step;  saddle w*/m = {b} rho/(1+rho);')
    say(f'    freezing rho_f = h/(1-h) = {mp.nstr(M["rf"], 12)} (h = {mp.nstr(M["c"]/b, 12)});  G(rho_c) = 1 at rho_c = 2^({b-1}/{b}) - 1 = {mp.nstr(M["rc"], 12)}')
    say(f'    check: log G(rho_f) = {mp.nstr(mp.log((1+M["rf"])**b / 2**(b-1)), 15)}  vs  c_step log rho_f = {mp.nstr(M["c"]*mp.log(M["rf"]), 15)} (equal: the two branches meet)')
    say(f'    log-correction slope prediction (front of a two-child walk): (3/2)/ln(1/rho_f) = {mp.nstr(1.5/th, 6)} bits per unit ln m')
say()
say('## Truncation bound (PROVED): Z^(<=K)_m <= Z_m <= Z^(<=K)_m + (2^m - sum_(w<=K) N_m(w)) rho^(K+1)')
RHOS = [('1/16', Fr(1, 16)), ('1/8', Fr(1, 8)), ('0.18', Fr(9, 50)), ('0.21061', Fr(21061, 100000)), ('1/4', Fr(1, 4)), ('1/3', Fr(1, 3)), ('1/2', Fr(1, 2))]
def Zint(M, m, rho):
    if m in M['Hf']:
        z = sum(Fr(v) * rho**w for w, v in M['Hf'][m].items()); return z, z
    N = M['N']; K = M['Kmax']
    lo = sum(Fr(N[m][w]) * rho**w for w in range(K + 1)); rest = 2**m - sum(N[m]); return lo, lo + rest * rho**(K + 1)
JS = {}
for name, M in MACH.items():
    b = M['b']; mmax = len(M['N']) - 1
    say(f'\n## E1.1 {name}: rigorous Z_m(rho) (exact for m <= {M["mfull"]}, truncation interval beyond).  Columns: Z_lo, rel. width, Z/G^m')
    tight = {}
    for lab, rho in RHOS:
        G = (1 + rho)**b / 2**(b - 1); last = 0
        rows = []
        for m in range(1, mmax + 1):
            lo, hi = Zint(M, m, rho); wdt = float((hi - lo) / lo)
            if wdt < 1e-3: last = m
            rows.append((m, float(lo), wdt, float(lo / G**m)))
        tight[lab] = last
        sel = [r for r in rows if r[0] in (10, 20, 26, 30, 40, 50, 60, 70, 78, 90, 98) and r[0] <= mmax]
        say(f'  rho = {lab}: last m with rel. width < 1e-3: {last};  ' + ';  '.join(f'm={r[0]}: {r[1]:.4e} (w {r[2]:.1e}) Z/G^m={r[3]:.4e}' for r in sel))
        JS[(name, lab)] = rows
    M['tight'] = tight
# drift split at rho = 1/4 (B32) and the analogous rho on B5
say('\n## E1.1 the rho = 1/4 drift on B3,2: Z_m/G^m = [coin mass above the frontier] x [carry factor]')
say('  coin-above-frontier F_m = sum_(w >= s_min(m)) C(3m,w)/4^m rho^w / G^m ;  carry factor X_m = (Z_m/G^m)/F_m')
M = MACH['B32']; rho = Fr(1, 4); G = Fr(125, 256)
smin = [next(w for w in range(50) if M['N'][m][w]) for m in range(len(M['N']))]
prev = None; rowsD = []
for m in range(2, M['tight']['1/4'] + 1):
    lo, hi = Zint(M, m, rho); A = lo / G**m
    F = sum(Fr(comb(3 * m, w), 4**m) * rho**w for w in range(smin[m], 3 * m + 1)) / G**m
    X = A / F; rowsD.append((m, float(A), float(F), float(X)))
for i, (m, A, F, X) in enumerate(rowsD):
    if m in (4, 8, 12, 16, 20, 24, 26, 30, 35, 40, 45, 50, 55, 60) or m == rowsD[-1][0]:
        if i > 0:
            pA, pF, pX = rowsD[i - 1][1:]
            say(f'  m = {m:2d}: Z/G^m = {A:.4e}  F_m = {F:.4e}  X_m = {X:.4f}   step: total {A/pA:.4f} = frontier {F/pF:.4f} x carry {X/pX:.4f}')
def gm(v): return math.exp(sum(math.log(x) for x in v) / len(v))
for lo_, hi_ in ((10, 26), (26, rowsD[-1][0])):
    sub = [(rowsD[i][1] / rowsD[i-1][1], rowsD[i][2] / rowsD[i-1][2], rowsD[i][3] / rowsD[i-1][3]) for i in range(1, len(rowsD)) if lo_ < rowsD[i][0] <= hi_]
    if sub:
        say(f'  geometric-mean step over m in ({lo_}, {hi_}]: total {gm([s[0] for s in sub]):.4f}, frontier {gm([s[1] for s in sub]):.4f}, carry {gm([s[2] for s in sub]):.4f}')
json.dump(rowsD, open(R + 'E1_drift_quarter.json', 'w'))
# R(m, w)
for name, M in MACH.items():
    b = M['b']; N = M['N']; K = M['Kmax']
    say(f'\n## E1.2 {name}: carry multiplier R(m,w) = N_m(w) / [C({b}m,w)/{2**(b-1)}^m]')
    sm = [next(w for w in range(K + 1) if N[m][w]) if any(N[m]) else None for m in range(len(N))]
    for m in ([10, 16, 20, 26, 30, 40, 50, 60, 70, 78] if name == 'B32' else [10, 20, 30, 40, 60, 80, 98]):
        if m >= len(N): continue
        Es = lambda w: Fr(comb(b * m, w), 2**((b - 1) * m))
        cells = []
        for w in range(sm[m], min(K, sm[m] + 10) + 1):
            cells.append(f'{w}:{float(N[m][w] / Es(w)):.3g}')
        say(f'  m = {m}: s_min = {sm[m]},  E_coin N at s_min = {float(Es(sm[m])):.3g};  R from the frontier up: ' + ' '.join(cells))
    if name == 'B32':
        say('  bulk (full histograms): R(m, w) at w = round(m) (the rho = 1/2 saddle) and at w = 1.5 m (the mean)')
        for m in (12, 16, 20, 24, 26, 28, 30):
            if m not in M['Hf']: continue
            Hm = M['Hf'][m]; Es = lambda w: Fr(comb(3 * m, w), 4**m)
            say(f'    m = {m}: R(m, m) = {float(Hm.get(m, 0) / Es(m)):.4f}   R(m, 1.5m) = {float(Hm.get(round(1.5*m), 0) / Es(round(1.5*m))):.4f}   '
                f'R(m, m-3) = {float(Hm.get(m-3, 0) / Es(m-3)):.4f}   R(m, 2m) = {float(Hm.get(2*m, 0) / Es(2*m)):.4f}')
    # s_min residual
    ms = [m for m in range(10, len(N))]
    xs = [math.log(m) for m in ms]; ys = [sm[m] - float(M['c']) * m for m in ms]
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    a = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx)**2 for x in xs); bb = my - a * mx
    th = -math.log(float(M['rf']))
    res = max(abs(y - (a * x + bb)) for x, y in zip(xs, ys))
    # fixed-slope fit
    a0 = 1.5 / th; b0 = sum(y - a0 * x for x, y in zip(xs, ys)) / n; res0 = max(abs(y - (a0 * x + b0)) for x, y in zip(xs, ys))
    lin = sum((m - sum(ms)/n) * (y - my) for m, y in zip(ms, ys)) / sum((m - sum(ms)/n)**2 for m in ms)
    say(f'  s_min(m) - c_step m, m = 10..{len(N)-1}: free fit a ln m + b: a = {a:.3f}, b = {bb:.3f}, max residual {res:.2f};  '
        f'slope fixed at (3/2)/ln(1/rho_f) = {a0:.3f}: b = {b0:.3f}, max residual {res0:.2f};  linear-in-m slope of the residual {lin:.4f} bits/step')
    say(f'  residual at the last depths: ' + ', '.join(f'm={m}: {sm[m] - float(M["c"])*m:.2f}' for m in ms[-5:]))
    M['smin'] = sm
# phase diagram
say('\n## E2.1 phase diagram: f_m(rho) = (1/m) ln Z_m(rho) at the deepest tight m, vs annealed ln G and frozen c ln rho (nats/step)')
grid = [0.02, 0.05, 0.08, 0.1, 0.12, 0.15, 0.18, 0.21, 0.25, 0.3, 0.35, 0.4, 0.5, 0.6]
GP = load_hist(R + 'h_B32P_m28.txt') if os.path.exists(R + 'h_B32P_m28.txt') and os.path.getsize(R + 'h_B32P_m28.txt') else load_hist('/mnt/project-files/physpart327/raw/h_B32P.txt')
mP = max(GP)
for name, M in MACH.items():
    b = M['b']; say(f'  {name} (rho_f = {float(M["rf"]):.5f}):')
    for r in grid:
        rho = Fr(r).limit_denominator(1000)
        best = None
        for m in range(len(M['N']) - 1, 0, -1):
            lo, hi = Zint(M, m, rho)
            if float((hi - lo) / lo) < 1e-3: best = (m, lo); break
        m, lo = best
        ann = b * math.log(1 + r) - (b - 1) * math.log(2); fro = float(M['c']) * math.log(2) * math.log(r) / math.log(2)
        theory = ann if r >= float(M['rf']) else float(M['c']) * math.log(r)
        lo_s = sum(Fr(v) * rho**w for w, v in M['Hf'][M['mfull']].items()) if True else None
        say(f'    rho = {r:<5}: m = {m:2d}  f_m = {math.log(float(lo))/m:+.4f}   annealed ln G = {ann:+.4f}   frozen c ln rho = {float(M["c"])*math.log(r):+.4f}'
            f'   coin-limit = {theory:+.4f}   gap f_m - limit = {math.log(float(lo))/m - theory:+.4f}')
say(f'  positive ghost B3,2P (exact to m = {mP}): f_m(rho) = ' + ', '.join(f'{r}: {math.log(float(sum(Fr(v)*Fr(r).limit_denominator(1000)**w for w, v in GP[mP].items())))/mP:+.4f}' for r in grid)
    + f';  ln(rho^3)/m at m = {mP} for rho = 0.1: {3*math.log(0.1)/mP:+.4f} (-> 0)')
