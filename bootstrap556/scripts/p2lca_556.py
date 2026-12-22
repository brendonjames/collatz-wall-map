# Build 556 Stage P2b: Omega_5(d) split by the age j of the lowest common ancestor, and the calendar.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/p2lca_556.py LCADIR
# LCADIR holds lca_B32.txt, lca_B32P.txt from scripts/lca556.c. Reads raw/traj.json. Writes raw/P2b.txt, raw/P2b.json.
# Identity (PROVED): Omega_m(d) = N_eff C_m - (2^m - 1) = (2 / Z_d(rho^2)) sum_(j=1..d) sum_(ancestors a at depth d-j) rho^(2 S_a) D_j(a; rho),
# D_j(a) = 2^m sum_r side_0[r] side_1[r] - tot_0 tot_1 (the two children's subtrees, j - 1 more levels, rho-weighted, landing mod 2^m).
import os, sys, json
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
LD = sys.argv[1]
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
TR = json.load(open(os.path.join(RAW, 'traj.json')))
def ev(c, w):
    s = F(0); p = F(1)
    for v in c:
        if v: s += v * p
        p *= w
    return s
def parse(m):
    P = {}; U = {}; CAL = {}
    for ln in open(os.path.join(LD, f'lca_{m}.txt')):
        t = ln.split()
        if t[0] == 'P': P[(int(t[1]), int(t[2]))] = [int(a) for a in t[3:]]
        elif t[0] == 'U': U[(int(t[1]), int(t[2]))] = [int(a) for a in t[3:]]
        elif t[0] == 'CAL': CAL[int(t[1])] = [int(a) for a in t[2:]]
    return P, U, CAL
M64 = (1 << 64) - 1
def stp(m, y):
    if y & 7 == 3: return ((9*y + 5) & M64) >> 3
    return ((9*y + 9) & M64) >> 3 if m == 'B32' else ((9*y - 7) & M64) >> 3
def Dj(m, u, h, j, x):
    """D_j(u; h) at weight x, in exact Fractions (for the single ghost cell)."""
    def leaves(y, hh, kk, s, side):
        if kk == 0: side[y & 31] = side.get(y & 31, 0) + x**s; return
        c = (3 - (y & 3)) & 3
        for t in (c, c + 4): leaves(stp(m, y + t*hh), hh*9, kk - 1, s + bin(t).count('1'), side)
    c = (3 - (u & 3)) & 3; s0 = {}; s1 = {}
    leaves(stp(m, u + c*h), h*9, j - 1, bin(c).count('1'), s0); leaves(stp(m, u + (c + 4)*h), h*9, j - 1, bin(c + 4).count('1'), s1)
    return s0, s1
def ghost_corr(j, h, x):
    """the ghost ancestor (image 7, coin 0): its digit-0 child carries the ghost chain, whose one leaf (image 7, weight x^0) is removed
    when T = 7 is stripped. D_j changes by exactly 32 side_1[7] - tot_1."""
    s0, s1 = Dj('B32P', 7, h, j, x)
    assert s0.get(7, 0) >= 1
    return 32*s1.get(7, 0) - sum(s1.values())
def root_corr(j, x):
    """the root (image 0, coin 3): its digit-7 child is the ghost (image 7) and its chain leaf has relative weight x^3 at image 7."""
    s0, s1 = Dj('B32P', 0, 1, j, x)
    assert s1.get(7, 0) >= x**3
    return x**3 * (32*s0.get(7, 0) - sum(s0.values()))
for m in ('B32', 'B32P'):
    P, U, CAL = parse(m)
    rec(f'P2b {m}: calendar, full phase period, uniform cells, polynomial in the weight x: j = 1: {"zero" if not any(CAL[1]) else "NONZERO " + str([v for v in CAL[1] if v][:4])}; '
        f'j = 2: {"identically zero" if not any(CAL[2]) else "NONZERO"}; j = 3: {"identically zero" if not any(CAL[3]) else "NONZERO"}')
    OUT[f'cal|{m}'] = {j: CAL[j] for j in CAL}
    for v, strip in ((m, False),) + (((m + ' stripped'), True),) * (m == 'B32P'):
        for rn, rho in (('4/7', F(4, 7)), ('11/19', F(11, 19))):
            rows = TR[f'{v}|{rn}']; okd = True; res = []
            for row in rows:
                d = row['d']; Z2 = F(row['Z2']); Om = F(row['Om']['5'])
                terms = {}; unif = {}
                for j in range(1, min(4, d) + 1):
                    e = d - j; val = ev(P[(e, j)], rho)
                    if strip and e >= 1: val -= rho**6 * ghost_corr(j, pow(9, e, 1 << 20), rho)
                    if strip and e == 0: val -= root_corr(j, rho)
                    terms[j] = 2 * val / Z2
                    Ze2 = F(rows[e - 1]['Z2']) if e >= 1 else F(1)
                    unif[j] = 2 * Ze2 * ev(U[(e, j)], rho) / (1 << 14) / Z2
                rest = Om - sum(terms.values())
                if d <= 4: okd &= rest == 0
                res.append(dict(d=d, Om=float(Om), terms={j: float(t) for j, t in terms.items()}, unif={j: float(t) for j, t in unif.items()}, rest=float(rest)))
            OUT[f'{v}|{rn}'] = res
            rec(f'  {v:14s} rho {rn:5s}: the split identity closes exactly at d = 1..4 (all ages present): {okd}')
            for r in res:
                if r['d'] in (8, 12, 16, 20, 24, 28, 32, 36):
                    rec(f'     d {r["d"]:2d}: Omega_5 {r["Om"]:+9.3f} = ages 1..4 ' + ' '.join(f'{r["terms"][j]:+8.3f}' for j in (1, 2, 3, 4)) +
                        f'  + ages >= 5 {r["rest"]:+9.3f};  uniform-ancestor part of ages 1..4: ' + ' '.join(f'{r["unif"][j]:+8.3f}' for j in (1, 2, 3, 4)))
open(os.path.join(RAW, 'P2b.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'P2b.json'), 'w'), indent=1)
