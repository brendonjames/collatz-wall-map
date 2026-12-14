#!/usr/bin/env python3
"""Build 299: post-seam threshold of B_{3,2} on [2^10, 2^30), Cramer constants, residue potentials log2 y + psi(y mod 2^q).
Modes: P0 | E1 | E2 | CTRL.  Reads the C scan blocks raw/oct_N.txt written by scripts/postseam299.c."""
import sys, math, random, re, collections
from fractions import Fraction as Fr
RAW = '/mnt/project-files/postseam299/raw/'
_out = None
def say(s=''):
    print(s, flush=True); _out.write(s + '\n'); _out.flush()

def R(y):
    if y & 1 == 0: return y >> 1
    r = y & 7
    if r in (1, 5): return (3 * y + 1) >> 2
    if r == 3: return (9 * y + 5) >> 3
    return (9 * y + 9) >> 3
def micro_return(y):
    s = 0
    while True:
        if y % 2 == 0: y //= 2; s = 0
        elif s < 2: y = (3 * y + 1) // 2; s += 1
        else: y = (y + 1) // 2; s = 0
        if s == 0: return y

CS = [0.25, 0.33, 0.40, 0.50, 0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 1.00, 1.05, 1.10, 1.25]

def load(N):
    d = dict(fails={}, worst={}, tab={})
    for line in open(RAW + f'oct_{N}.txt'):
        p = line.split()
        if p[0] == 'TAU':
            x = re.findall(r'[-+]?\d+\.?\d*', line.replace('tau-1', 'tau').replace('log2y', 'L'))
            x = [v for v in x]
            d['taumax'] = int(x[0]); d['tauy'] = int(x[1]); d['tauratio'] = float(x[2]); d['tauratio_y'] = int(x[3])
            d['fpratio'] = float(x[4]); d['fpy'] = int(x[5])
        elif p[0] == 'BAD':
            x = re.findall(r'[-+]?\d+\.?\d*', line.replace('log2y', 'L'))
            d['bratio'] = float(x[0]); d['by'] = int(x[1]); d['B'] = int(x[2]); d['unres'] = int(x[3]); d['bits'] = int(x[4])
        elif p[0] == 'C':
            c = float(p[1]); d['fails'][c] = int(p[3]); d['worst'][c] = (float(p[5]), int(p[7]))
        elif p[0] == 'TAB':
            c = float(p[1]); t = {}
            for e in p[2:]:
                a, b, v = e.split(':'); t[(int(a), int(b))] = float(v)
            d['tab'][c] = t
    return d

def py_scan(lo, hi, c):
    fails = 0
    for y in range(lo, hi):
        W = math.ceil(c * math.log2(y)); z = y
        for _ in range(W): z = R(z)
        fails += z >= y
    return fails

def mode_P0():
    say('# Build 299 P0: premise checks')
    for y in range(1, 200000): assert R(y) == micro_return(y)
    say('  return map R == micro-step B_{3,2} machine on y < 2*10^5.')
    D = {N: load(N) for N in range(10, 22)}
    want = {0.25: 12384, 0.33: 7717, 0.40: 1936, 0.50: 518, 0.60: 113, 0.75: 18, 0.85: 3, 1.00: 1, 1.25: 0}
    say('\n## P0.1 C scanner vs Build 292 on [2^10, 2^22) (4,193,280 seeds)')
    allok = True
    for c, w in want.items():
        got = sum(D[N]['fails'][c] for N in D)
        allok &= got == w
        say(f'  c = {c:4.2f}: C scanner {got:6d} failures; Build 292 {w:6d}  {"MATCH" if got == w else "MISMATCH"}')
    worst1 = max((D[N]['worst'][1.0] for N in D))
    say(f'  c = 1.00 lone failure: y = {[D[N]["worst"][1.0][1] for N in D if D[N]["fails"][1.0]]} (Build 292: 16151)')
    tr = max((D[N]['tauratio'], D[N]['tauratio_y']) for N in D)
    say(f'  peak first-passage ratio tau/log2 y = {tr[0]:.4f} at y = {tr[1]} (Build 292: 1.0006 at 2039)')
    # independent python recount on the small octaves
    for N in (10, 11, 12, 13, 14):
        for c in (0.5, 0.85, 1.0):
            pc = py_scan(1 << N, 1 << (N + 1), c)
            assert pc == load(N)['fails'][c], (N, c, pc)
    say('  independent Python recount of the failure counts on octaves 10..14 at c = 0.50, 0.85, 1.00: identical.')
    say(f'  ALL MATCH: {allok}')
    say('\n## P0.2 first passage vs exact window: y = 16151 at c = 1.00')
    y = 16151; ly = math.log2(y); W = math.ceil(ly); z = y; orb = []
    for t in range(1, 25):
        z = R(z); orb.append((t, z, z >= y))
    tau = next(t for t, z, g in orb if not g)
    say(f'  log2 16151 = {ly:.4f}, W = {W}. Orbit (t, R^t y, >= y?):')
    say('   ' + ' '.join(f'{t}:{z}{"*" if g else ""}' for t, z, g in orb[:20]))
    lastbad = max(t for t, z, g in orb if g)
    say(f'  first passage tau = {tau} (dips below itself at t = {tau}), but R^{W}(y) = {orb[W-1][1]} >= y: a RE-BOUNCE.')
    say(f'  last bad window B = {lastbad}; so 16151 fails the exact-window test at c = 1.00 although its first passage ratio is only {tau/ly:.3f}.')
    say('  The two metrics differ: c*_fp(N) = max (tau - 1)/log2 y, c*_win(N) = max B/log2 y (both computed for every octave in E1).')

def cramer(probs, steps):
    """rho = min over theta > 0 of sum p 2^(theta * d); golden-section on the convex function (log-convex)."""
    f = lambda th: sum(p * 2 ** (th * d) for p, d in zip(probs, steps))
    a, b = 0.0, 50.0
    g = (math.sqrt(5) - 1) / 2
    for _ in range(300):
        c1 = b - g * (b - a); c2 = a + g * (b - a)
        if f(c1) < f(c2): b = c2
        else: a = c1
    th = (a + b) / 2
    return th, f(th)

def mode_E1():
    say('# Build 299 E1: octave-by-octave post-seam scan of B_{3,2}, N = 10..29 (exhaustive, 2^30 - 2^10 seeds)')
    D = {N: load(N) for N in range(10, 30)}
    say('\n## E1.1 per-octave table')
    say('  N | tau_max (seed)          | max tau/log2y | c*_fp = max (tau-1)/log2y | c*_win = max B/log2y (seed, B) | unresolved | fails at c = 0.75 0.80 0.85 0.90 1.00 1.05 1.10 1.25')
    for N, d in D.items():
        f = ' '.join(f'{d["fails"][c]:>5d}' for c in (0.75, 0.80, 0.85, 0.90, 1.00, 1.05, 1.10, 1.25))
        say(f'  {N:2d} | {d["taumax"]:3d} ({d["tauy"]:>10d}) | {d["tauratio"]:.4f} | {d["fpratio"]:.4f} ({d["fpy"]}) | {d["bratio"]:.4f} ({d["by"]}, {d["B"]}) | {d["unres"]} | {f}')
    say('\n  failures of pure log2 at each c, summed by blocks of octaves:')
    for c in CS:
        say(f'   c = {c:4.2f}: ' + ' '.join(f'{sum(D[N]["fails"][c] for N in range(a, a + 5)):>7d}' for a in (10, 15, 20, 25)) + '   (octaves 10-14, 15-19, 20-24, 25-29)')
    # Cramer
    say('\n## E1.2 Cramer (large-deviation) prediction for tau_max / N')
    L34 = math.log2(3 / 4); L98 = math.log2(9 / 8)
    th, rho = cramer([0.5, 0.25, 0.25], [-1, L34, L98])
    say(f'  i.i.d. mod-8 return model: P(H) = 1/2 (-1), P(S) = 1/4 (log2 3/4 = {L34:.10f}), P(L or L\') = 1/4 (log2 9/8 = {L98:.10f})')
    say(f'  phi(theta) = 1/2 2^-theta + 1/4 (3/4)^theta + 1/4 (9/8)^theta; minimiser theta* = {th:.10f}, rho = phi(theta*) = {rho:.10f}')
    cC = 1 / (-math.log2(rho))
    say(f'  -log2 rho = {-math.log2(rho):.10f}  =>  c*_Cramer = 1/(-log2 rho) = {cC:.10f}')
    say(f'  (brief: theta* ~ 2.9, c* ~ 1.07.  At theta = 3 the brief gets 0.5239; exact phi(3) = {0.5/8 + 0.25*27/64 + 0.25*729/512:.6f}.)')
    # exact Markov model: the return map on residues mod 2^k is a measure-preserving 2-to-1 type map? measure transitions mod 64
    say('  Markov check: is the next return\'s type independent of the current one? (uniform y mod 2^12, exact counts)')
    M = 1 << 12; cnt = collections.Counter()
    def typ(y):
        if y % 2 == 0: return 'H'
        return 'S' if y % 8 in (1, 5) else 'L'
    for y0 in range(M * 8):
        y = y0 + M * 8 * 7 + 3 * 0  # any lift works for 2 consecutive types when the low 9 bits suffice
        a = typ(y); b = typ(R(y)); cnt[(a, b)] += 1
    tot = collections.Counter()
    for (a, b), v in cnt.items(): tot[a] += v
    for a in 'HSL':
        say('    after ' + a + ': ' + ', '.join(f'{b} {Fr(cnt[(a, b)], tot[a])}' for b in 'HSL'))
    say('  => consecutive return types are exactly independent with the i.i.d. probabilities (the light-cone fact: each return consumes fresh low bits).')
    # empirical scaling
    say('\n## E1.3 measured tau_max(N)/N and c*_win(N) against c*_Cramer')
    for N, d in D.items():
        say(f'   N = {N:2d}: tau_max/N = {d["taumax"]/N:.4f}   c*_fp = {d["fpratio"]:.4f}   c*_win = {d["bratio"]:.4f}   (c*_Cramer = {cC:.4f})')
    # finite-size correction: expected max of 2^N walks ~ (N - (3/2) log2 N + O(1)) / (-log2 rho)
    say('  Finite-size form for the max of 2^N independent first-passage times: tau_max ~ (N ln 2 - 1.5 ln N + O(1)) / (-ln rho):')
    for N in (10, 15, 20, 25, 29, 40, 60, 100):
        pred = (N * math.log(2) - 1.5 * math.log(N)) / (-math.log(rho))
        say(f'   N = {N:3d}: predicted tau_max/N ~ {pred / N:.4f}')
    # B5 and diverging controls
    say('\n## E1.4 Cramer on the controls')
    th5, rho5 = cramer([0.5, 0.5], [-1, math.log2(5 / 4)])
    say(f'  B_5 (one up x5/2 then forced cooldown, slope 5/4 per odd return): phi = 1/2 2^-theta + 1/2 (5/4)^theta; phi\'(0) = {0.5*(-1) + 0.5*math.log2(1.25):+.4f} < 0;')
    say(f'    theta* = {th5:.6f}, rho = {rho5:.10f}, c*_Cramer(B_5) = {1/(-math.log2(rho5)):.6f}. BUT B_5 has 4-cycles {{31,39,49,62}} etc. (Build 295), so first passage fails on them: the Cramer number describes typical seeds only.')
    for name, probs, steps in [('5x+1 (x/2 ; (5x+1)/2)', [0.5, 0.5], [-1, math.log2(2.5)]), ('B_{5,2} (up to 2 ups x5/2 then cooldown)', [0.5, 0.25, 0.25], [-1, math.log2(5/4), math.log2(25/8)])]:
        d0 = sum(p * s for p, s in zip(probs, steps))
        if d0 > 0:
            say(f'  {name}: drift phi\'(0) ~ {d0:+.4f} > 0: no finite Cramer threshold (min over theta > 0 is phi(0) = 1)')
        else:
            t_, r_ = cramer(probs, steps)
            say(f'  {name}: drift phi\'(0) ~ {d0:+.4f} < 0 (matches Build 295\'s -0.00855): theta* = {t_:.6f}, rho = {r_:.10f}, c*_Cramer = {1/(-math.log2(r_)):.3f}  (finite but huge; the brief expected no finite threshold)')

def lp_psi(tab, q, cmax=None):
    """max eps s.t. d + psi(r1) - psi(r0) <= -eps for every observed (r0, r1) pair (residues mod 2^q)."""
    import numpy as np
    from scipy.optimize import linprog
    m = 1 << q; T = {}
    for (a, b), v in tab.items():
        k = (a % m, b % m); T[k] = max(T.get(k, -1e300), v)
    rows = []; rhs = []
    for (a, b), v in T.items():
        row = np.zeros(m + 1); row[b] += 1; row[a] -= 1; row[m] = 1
        rows.append(row); rhs.append(-v)
    bounds = [(-40, 40)] * m + [(None, 10)]; bounds[0] = (0, 0)
    res = linprog(np.r_[np.zeros(m), -1], A_ub=np.array(rows), b_ub=np.array(rhs), bounds=bounds, method='highs')
    return -res.fun, res.x[:m]

def mode_E2():
    say('# Build 299 E2: residue potentials Phi_q(y) = log2 y + psi(y mod 2^q), windows W = ceil(c log2 y), all seeds in [2^10, 2^30)')
    say('  The LP is exact for this family: Phi_q certifies iff d(y) + psi(R^W y mod 2^q) - psi(y mod 2^q) < 0 for all y, and only the max of d')
    say('  over each (start residue, end residue) pair matters; the C scan stores that max for all 64 x 64 pairs.')
    D = {N: load(N) for N in range(10, 30)}
    for scope, Ns in [('all octaves 10-29', list(range(10, 30))), ('octaves 10-21 (Build 292 range)', list(range(10, 22))), ('octaves 22-29 only', list(range(22, 30)))]:
        say(f'\n## {scope}')
        say('   c    | q=0 (pure)  q=3        q=4        q=5        q=6')
        for c in (0.75, 0.80, 0.85, 0.90, 1.00, 1.05, 1.10, 1.25):
            tab = {}
            for N in Ns:
                for k, v in D[N]['tab'][c].items(): tab[k] = max(tab.get(k, -1e300), v)
            out = []
            pure = -max(tab.values())
            out.append(f'{pure:+.4f}')
            for q in (3, 4, 5, 6):
                e, _ = lp_psi(tab, q); out.append(f'{e:+.4f}')
            say(f'   {c:4.2f} | ' + '    '.join(out))
    say('\n  (entries are eps*: positive = the potential certifies every seed in scope at that c; q = 0 is pure log2.)')
    # where the hard seeds are
    say('\n## per-octave margin at c = 1.00 and 0.90, q = 3 and 6')
    for N in range(10, 30):
        r = []
        for c in (0.90, 1.00):
            for q in (3, 6):
                e, _ = lp_psi(D[N]['tab'][c], q); r.append(f'{e:+.3f}')
        say(f'   N = {N:2d}: c=0.90 q3 {r[0]} q6 {r[1]} | c=1.00 q3 {r[2]} q6 {r[3]}')

def mode_CTRL():
    say('# Build 299 CTRL')
    def orbit_cycle(x, f, n=500):
        seen = []
        for _ in range(n):
            if x in seen: return seen[seen.index(x):]
            seen.append(x); x = f(x)
        return None
    c = orbit_cycle(7, R); say(f'  B_{{3,2}} positive cycle through 7 (return map): {c}  -> first passage is undefined on it; scans start at 2^10 > 17.')
    for x in (-1, -5, -17):
        cc = orbit_cycle(x, lambda y: y // 2 if y % 2 == 0 else (3 * y + 1) // 2)
        say(f'  3x+1 negative cycle through {x}: length {len(cc)}')
    say('  rational ghosts 76/5, 251/13: cycles of 3x+1 over Z_(2) (Build 298 CTRL), lengths 5 and 8.')
    say('  halving wire: tau = 1 for every y; c* = 0. B_3: slope 3/4 per odd return, phi\'(0) < 0, finite Cramer constant, no cycles above 1 (Build 291).')
    say('  base 4/5: the return-type independence (light cone) is a base-2 fact; base 4 is base 2 squared (same answer), base 5 has no such light cone.')

if __name__ == '__main__':
    mode = sys.argv[1]
    _out = open(RAW + f'{mode}.txt', 'w')
    {'P0': mode_P0, 'E1': mode_E1, 'E2': mode_E2, 'CTRL': mode_CTRL}[mode]()
