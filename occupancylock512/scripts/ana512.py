# Build 512 P0 + E2: the Lock 5a -> Lock 5b occupancy bridge and the one-step F_r recursion, on the exact depth-30 tree counts
# written by tree512 (raw/tree_<M>.bin, raw/tree_<M>.txt). Exact integers / Fractions for every identity and every occupancy.
# usage: python3 -I -B scripts/ana512.py TREEDIR   -> raw/P0.txt, raw/E2.txt, raw/ana.json
import os, sys, json, math
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
TD = sys.argv[1] if len(sys.argv) > 1 else '/tmp'
MAXD, RC, SM, UB = 30, 40, 96, 11
J = {}
def load(m):
    a = np.fromfile(os.path.join(TD, f'tree_{m}.bin'), dtype=np.uint64)
    n1 = (MAXD + 1) * (RC + 1) * SM
    cnt = a[:n1].reshape(MAXD + 1, RC + 1, SM); inj = a[n1:2*n1].reshape(MAXD + 1, RC + 1, SM)
    minz = {}; maxz = {}
    for ln in open(os.path.join(TD, f'tree_{m}.txt')):
        t = ln.split()
        if t[0] == 'MAXZ': maxz[int(t[1])] = (int(t[2], 16) << 64) | int(t[3], 16)
        if t[0] == 'MINZ': minz[(int(t[1]), int(t[2]))] = (int(t[3], 16) << 64) | int(t[4], 16)
    return cnt, inj, minz, maxz
MS = ['B32', 'B52', 'B32P']; D = {m: load(m) for m in MS}
def poly(arr): return [int(x) for x in arr]
def ev(c, w):   # exact sum_S c[S] w^S
    s = Fr(0); p = Fr(1)
    for x in c:
        if x: s += x * p
        p *= w
    return s
def ge(cnt, d, r): return np.sum(cnt[d, r:, :], axis=0, dtype=np.uint64)       # F_r = free run >= r
LAD = {1: 3}
for fn in (os.path.join(ROOT, 'hypercarry510', 'raw', 'E1_small_ladder.txt'), os.path.join(ROOT, 'cubemitm508', 'raw', 'P0_ladder_B32.txt'),
           os.path.join(ROOT, 'cubemitm508', 'raw', 'E1_ladder_B32.txt')):
    for ln in open(fn):
        t = ln.split()
        if ln.startswith('K ') and t[2] == 'm_K': LAD[int(t[1])] = int(t[3])
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
# ------------------------------------------------------------------ P0: the bridge
P('=== P0  the Lock 5a -> Lock 5b occupancy bridge (B32)')
P('  a depth-d node is the d-step image z of an input Y = sum t_j 8^j < 8^d; z + 9 <= (9/8)^d (Y + 9), so z <= 9^d + 8 (9/8)^d - 9.')
P('  z in F_r (r >= 1) means z = 3 mod 4, so z >= 3 > 0, so z >= m_r. Hence F_r is EMPTY at depth d once m_r > 9^d + 8 (9/8)^d - 9.')
cnt, inj, minz, maxz = D['B32']; rows = []; ok_min = ok_max = ok_r = True
for d in range(1, MAXD + 1):
    bound = Fr(9**d * (8**d + 8), 8**d) - 9
    rmax = max(r for r in LAD if LAD[r] <= bound)
    meas = max(r for r in range(RC + 1) if cnt[d, r, :].sum() > 0)
    ok_max &= maxz[d] <= bound; ok_r &= meas <= rmax
    for r in range(1, RC + 1):
        zs = [minz[(d, rr)] for rr in range(r, RC + 1) if (d, rr) in minz]
        if zs: ok_min &= min(zs) >= LAD[r]
    rows.append([d, rmax, meas, math.log2(bound)])
    if d % 3 == 0 or d <= 3: P(f'  d {d:2d}: largest image <= 2^{math.log2(bound):6.2f};  Lock 5a cutoff r_max(d) = {rmax:2d} (m_(r_max+1) > bound);  measured deepest shell {meas:2d}')
P(f'  every depth-d node in F_r has z >= m_r (d = 1..30, r = 1..40): {ok_min};  max image <= bound: {ok_max};  deepest shell <= r_max(d): {ok_r}')
J['bridge'] = dict(rows=rows, ok_min=ok_min, ok_max=ok_max, ok_r=ok_r)
P('  => pi_d^(w)(F_r) = 0 IDENTICALLY for r > r_max(d), every tilt w (PROVED from the ladder, which is exact to r = 60).')
P('     r_max(d) ~ 1.58 d (9^d against m_r ~ 4^r): the bridge empties the deep shells but says nothing about r <= 1.58 d.')
P('  B32P: m_r = 7 for every r (the ghost), so the bridge gives nothing, as it must.')
# occupancy tables
P('\n=== P0  squared-tilt occupancy pi_d^(rho^2)(F_r) = Z_d(rho^2; F_r) / Z_d(rho^2)  (exact rationals, shown as decimals)')
occ = {}
for m in MS:
    cnt = D[m][0]
    for rho in (Fr(1, 2), Fr(4, 7)):
        w = rho * rho; tab = {}
        for d in range(1, MAXD + 1):
            Zd = ev(poly(cnt[d].sum(axis=0)), w)
            for r in range(1, 13): tab[(d, r)] = ev(poly(ge(cnt, d, r)), w) / Zd
        occ[(m, rho)] = tab
        P(f'--- {m}, rho = {rho}')
        for d in (5, 10, 15, 20, 25, 28, 30):
            P(f'   d {d:2d}: ' + ' '.join(f'{float(tab[(d, r)]):.2e}' for r in range(1, 13)))
J['occ'] = {f'{m}|{rho}': {f'{d},{r}': float(v) for (d, r), v in t.items()} for (m, rho), t in occ.items()}
# premium over the plain node fraction, and the S-stratification
P('\n=== P0  where the F_r mass sits in input weight S (B32, rho = 1/2, d = 30): premium = pi^(rho^2)(F_r) / (node fraction of F_r)')
cnt = D['B32'][0]; d = 30; allc = cnt[d].sum(axis=0)
for r in (1, 2, 3, 4, 6, 8, 10):
    f = ge(cnt, d, r); nf = int(f.sum()) / int(allc.sum())
    P(f'   r {r:2d}: node fraction {nf:.3e} (4^-r = {4.0**-r:.3e});  premium {float(occ[("B32", Fr(1, 2))][(d, r)]) / nf if nf else float("nan"):6.2f}')
P('   on B32 the squared tilt does NOT favour deep shells at d = 30: the premium is <= 1 and falls with r (deep cells are reached by paid digits).')
# ------------------------------------------------------------------ E2: the one-step recursion
E = []
def Q(*a):
    s = ' '.join(str(x) for x in a); E.append(s); print(s, flush=True)
Q('=== E2  one-step occupancy recursion, exact as integer polynomials in the tilt x:')
Q('    Z_(d+1)(x; F_r) = 1 * Z_d(x; F_(r+1)) + I_(d+1)(x; F_r),   I = paid (t != 0) children landing in F_r, each carrying x^(S_v + popcount t), popcount t >= 1')
Q('    (a node with free run >= r+1 has its t = 0 child at free run exactly one less; nodes with free run 0 have no t = 0 child)')
for m in MS:
    cnt, inj, _, _ = D[m]; rcap = 39 if m != 'B52' else 12; nok = ntot = 0
    for d in range(0, MAXD):
        for r in range(0, rcap + 1):
            lhs = ge(cnt, d + 1, r); rhs = ge(cnt, d, r + 1) + ge(inj, d + 1, r); ntot += 1; nok += bool(np.array_equal(lhs, rhs))
    Q(f'  {m}: recursion holds coefficient-by-coefficient on {nok}/{ntot} (d, r) pairs (d = 0..29, r = 0..{rcap})')
    J[f'rec_{m}'] = [nok, ntot]
    # telescoping: Z_d(F_r) = sum_(j < d) I_(d-j)(F_(r+j))
    nok = ntot = 0
    for d in range(1, MAXD + 1):
        for r in range(1, 13):
            if r + d - 1 > rcap: continue
            acc = np.zeros(SM, dtype=np.uint64)
            for j in range(d): acc = acc + ge(inj, d - j, r + j)
            ntot += 1; nok += bool(np.array_equal(acc, ge(cnt, d, r)))
    Q(f'  {m}: telescoped ladder Z_d(F_r) = sum_(j<d) I_(d-j)(F_(r+j)) holds on {nok}/{ntot} (d, r) pairs')
    J[f'tel_{m}'] = [nok, ntot]
Q('\n  So the F_r mass at depth d is a sum of injections made j steps earlier into F_(r+j), each then drained down the ladder at weight 1.')
Q('  On B32 the ladder is cut by Lock 5a: I_(d-j)(F_(r+j)) = 0 once r + j > r_max(d - j).')
# injection density
Q('\n=== E2  injection density: c_(d+1)(r) = I_(d+1)(w; F_r) / (w * Z_d(w) * 4^-r)   (w = rho^2; a fair landing would give c ~ 2 * mean paid share)')
for m in MS:
    cnt, inj, _, _ = D[m]
    for rho in (Fr(1, 2), Fr(4, 7)):
        w = rho * rho; cs = {}
        for d in range(4, MAXD):
            Zd = ev(poly(cnt[d].sum(axis=0)), w)
            for r in range(1, 11): cs[(d, r)] = float(ev(poly(ge(inj, d + 1, r)), w) / (w * Zd) * 4**r)
        J[f'inj_{m}|{rho}'] = {f'{d},{r}': v for (d, r), v in cs.items()}
        full = (0.0, None)
        for d in range(0, MAXD):
            Zd = ev(poly(cnt[d].sum(axis=0)), w)
            for r in range(1, (39 if m != 'B52' else 12) + 1):
                v = float(ev(poly(ge(inj, d + 1, r)), w) / (w * Zd)) * 4.0**r
                if v > full[0]: full = (v, (d + 1, r))
        J[f'injfull_{m}|{rho}'] = [full[0], list(full[1])]
        Q(f'--- {m}, rho = {rho}: c(r) at d+1 = 29, r = 1..10: ' + ' '.join(f'{cs[(28, r)]:.2f}' for r in range(1, 11)) +
          f'   bulk max (d = 5..29, r = 1..10): {max(cs.values()):.2f};  whole triangle (d = 1..30, r <= {39 if m != "B52" else 12}): {full[0]:.3g} at (d, r) = {full[1]}')
# the telescoping bound
Q('\n=== E2  the telescoping r-ladder bound with the measured injection constant C = max c(r):')
Q('    pi_d(F_r) <= C * w * 4^-r * sum_(j<d) 4^-j * Z_(d-j-1)(w) / Z_d(w),  truncated at r + j <= r_max(d - j) (B32)')
for m in MS:
    cnt, inj, _, _ = D[m]
    for rho in (Fr(1, 2),):
        w = rho * rho; Z = [ev(poly(cnt[d].sum(axis=0)), w) for d in range(MAXD + 1)]
        cs = J[f'inj_{m}|{rho}']; C = max(cs.values())
        line = []
        for r in (1, 2, 4, 6, 8, 10):
            d = 30; b = 0.0
            for j in range(d):
                if m == 'B32':
                    rm = max(rr for rr in LAD if LAD[rr] <= Fr(9**(d - j) * (8**(d - j) + 8), 8**(d - j)) - 9) if d - j >= 1 else 0
                    if r + j > rm: break
                b += C * float(w) * 4.0**-(r + j) * float(Z[d - j - 1] / Z[d])
            line.append(f'r={r}: bound {b:.2e} vs true {float(occ[(m, rho)][(30, r)]):.2e}')
        Q(f'  {m} (C = {C:.2f}), d = 30: ' + ';  '.join(line))
Q('  B32P: the bulk injection is even SMALLER than on B32 (c ~ 0 for r >= 2). The ghost mass is not injected in the bulk at all:')
Q('  it is injected ONCE, at depth <= 2, into the infinite shell (z = 7 has infinite free run, so that one paid landing counts in every F_r,')
Q('  with c ~ 4^r over the whole triangle), and then the weight-1 drain 7 -> 7 carries it forever. The drain never empties because the top rung is infinite.')
# the ghost chain explicitly
cnt = D['B32P'][0]
Q('  B32P free run >= 40 (capped) mass share at rho = 1/2: ' + ' '.join(f'd{d}:{float(ev(poly(cnt[d, 40, :]), Fr(1, 4)) / ev(poly(cnt[d].sum(axis=0)), Fr(1, 4))):.3f}' for d in (5, 10, 15, 20, 25, 30)))
open(os.path.join(RAW, 'P0.txt'), 'w').write('\n'.join(OUT) + '\n'); open(os.path.join(RAW, 'E2.txt'), 'w').write('\n'.join(E) + '\n')
json.dump(J, open(os.path.join(RAW, 'ana.json'), 'w'), indent=1)
