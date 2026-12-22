# Build 556 Stage P0: the cube-to-tree factorization and the B32P 7-halo.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/p0_556.py
# Writes raw/P0.txt, raw/P0.json.
import os, json, gzip, itertools, random
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
os.makedirs(RAW, exist_ok=True)
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
def fr(m, y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(m, y); k += 1
    return k
def cube(d, mult=1):
    M = 8**(d - 1); G = [(mult * -(8**t) * pow(9, -(t + 1), M)) % M for t in range(d - 1)]; S = [0]
    for g in G: S = S + [(x + g) % M for x in S]
    return M, S
def cnt553(m):
    C = {}
    with gzip.open(os.path.join(ROOT, 'drainbridge553', 'raw', f'counts_{m}.txt.gz'), 'rt') as g:
        for ln in g:
            t = ln.split()
            if t[0] in ('MAXZ', 'MINZ'): continue
            d, r, S, c, i = map(int, t); C[(d, r, S)] = C.get((d, r, S), 0) + c
    return C
C32 = cnt553('B32')
def Zpoly(C, d, r=0):
    p = [0]*112
    for (dd, rr, S), c in C.items():
        if dd == d and rr >= r: p[S] += c
    return p
# ---------------- factorization from the cube, d = 2..14
ok = True; okS = True; okB = True; one_out = True
for d in range(2, 15):
    M, F = cube(d)
    Fs = set(F); one_out &= 1 not in Fs
    p = [0]*112
    for w in F:
        if w == 0: p[3*d - 2] += 1; p[3*d - 1] += 1
        else:
            assert w >= 2
            p[2 + pop(w - 2)] += 1; p[3 + pop(w - 2)] += 1
            okB &= pop(w - 2) == pop(w) + ((w - (w & 1)) & -(w - (w & 1))).bit_length() - 1 - 2 and pop(w - 2) >= pop(w) - 1
    ok &= p == Zpoly(C32, d)
    # complement: mask <-> not mask gives w + w' = M - 1, so popcounts add to 3d - 3
    okS &= all(pop(w) + pop(M - 1 - w) == 3*d - 3 and (M - 1 - w) in Fs for w in F)
rec(f'P0.1 cube-to-tree factorization Z_d(x) = x^2 (1+x) (x^(3d-4) + sum_(w in cube, w != 0) x^(S2(w-2))), built from the cube alone and compared with 553\'s Z_d, d = 2..14: {ok}; '
    f'1 is never a corner: {one_out}; S2(w) + S2(not w) = 3d - 3 and not-w in the cube: {okS}; borrow law S2(w-2) = S2(w) + v2(w - (w mod 2)) - 2 >= S2(w) - 1: {okB}')
# (1 + x) divides Z_d for every d = 2..36 (553 counts): alternating sum vanishes
div = all(sum((-1)**S * c for S, c in enumerate(Zpoly(C32, d))) == 0 for d in range(2, 37))
rec(f'P0.1 (1 + x) | Z_d(x) for every d = 2..36 on B32 (553 counts, Z_d(-1) = 0): {div}')
top = None
OUT['P0.1'] = dict(fact=ok, one_out=one_out, compl=okS, borrow=okB, div36=div)
# shell slice: Z_d(x; F_r) = x^2 sum over w in cube_(d+r) with 2 <= w <= 2 8^(d-1) + 1 of x^(S2(w-2))
oks = True; n = 0
for d in range(1, 11):
    for r in range(1, 6):
        if d + r > 15: continue
        M, F = cube(d + r); p = [0]*112
        for w in F:
            if 2 <= w <= 2*8**(d - 1) + 1: p[2 + pop(w - 2)] += 1
        oks &= p == Zpoly(C32, d, r); n += 1
rec(f'P0.1 shell slice Z_d(x; F_r) = x^2 sum_(w in cube_(d+r), 2 <= w <= 2 8^(d-1) + 1) x^(S2(w-2)) against 553 counts, {n} (d, r) pairs with d + r <= 15: {oks}')
OUT['P0.1slice'] = dict(ok=oks, n=n)
# ---------------- B32P: dilate law, strict climb, halo
okD = True
for d in range(2, 12):
    M, F = cube(d); M2, F2 = cube(d, -3)
    Fp = set(F2)
    okD &= Fp == set((-3*w) % M for w in F)
    if d <= 7:   # direct scan of the B32P W-chart: survive iff W mod 8 in {0, 3}; 8 W' = 9 W - 3 eps
        surv = set()
        for W in range(M):
            w = W; good = True
            for _ in range(d - 1):
                if w % 8 == 0: w = 9*w//8
                elif w % 8 == 3: w = (9*w - 3)//8
                else: good = False; break
            if good: surv.add(W)
        okD &= surv == Fp
# B32P W-chart agrees with the y chart
okW = all((step('B32P', 4*W - 5) + 5) % 4 == 0 and (step('B32P', 4*W - 5) + 5)//4 == ((9*W) // 8 if W % 8 == 0 else (9*W - 3)//8) for W in range(2, 5000) if W % 8 in (0, 3))
rec(f'P0.2 modular dilate law: the B32P cube equals (-3) x the B32 cube mod 8^(d-1), d = 2..11 (and equals the directly scanned B32P survivors, d <= 7): {okD}; B32P W-chart 8 W\' = 9 W - 3 eps matches the y chart: {okW}')
okc = all(8*(((9*W)//8 if W % 8 == 0 else (9*W - 3)//8) - W) >= 1 for W in range(4, 200000) if W % 8 in (0, 3))
rec(f'P0.2 strict climb: for W >= 4 (T >= 11, every start above the ghost), 8 (W\' - W) = W - 3 eps >= 1 at every surviving step (checked W < 2*10^5): {okc}; so the orbit can never come back down to 7')
OUT['P0.2'] = dict(dilate=okD, wchart=okW, climb=okc)
# halo. The prompt's family 7 + 4 * 8^m is NOT a depth-d survivor for m < d - 1: it free-runs exactly m + 1 steps.
fam = {m: fr('B32P', 7 + 4*8**m) for m in range(1, 40)}
rec(f'P0.3 T = 7 + 4 * 8^m free-runs exactly m + 1 steps on B32P (m = 1..39): {all(v == m + 1 for m, v in fam.items())}. '
    f'So inside the depth-d tree only m = d - 1 survives: the paid top-shell leaf T_d = 7 + 4 * 8^(d-1), weight 4, at EVERY depth.')
rec('      proof: y = 7 + 4 * 9^s * 8^(d-1-s) is 7 mod 8 while d-1-s >= 1, and the 7-branch maps it to 7 + 4 * 9^(s+1) * 8^(d-2-s); at s = d-1 it is 7 + 4 * 9^(d-1) = 3 mod 8, one more free step.')
d = 12; rows = []
for r in range(0, 4):
    tot = 0; surv = 0
    for ms in itertools.combinations(range(1, d), r):
        T = 7 + 4*sum(8**m for m in ms); tot += 1
        if fr('B32P', T) >= d: surv += 1
    rows.append((r, tot, surv))
rec(f'P0.3 the r-fold family 7 + 4 sum 8^(m_i) at d = 12 (r, C(11, r) candidates, survivors of 12 steps): {rows}; the C(d-1, r) count in the prompt does not hold')
# the real bounded-weight family: low-weight leaves are 7, then zeros, then a short word at the TOP of the octal window
C32P = cnt553('B32P')
low = {m: [[Zpoly(C, d)[S] for S in range(3, 10)] for d in (8, 16, 24, 30, 36)] for m, C in (('B32', C32), ('B32P', C32P))}
rec(f'P0.3 depth-d leaves of weight S = 3..9 (rows d = 8, 16, 24, 30, 36): B32P {low["B32P"]}; B32 {low["B32"]}')
rng = {S: (min(Zpoly(C32P, d)[S] for d in range(8, 37)), max(Zpoly(C32P, d)[S] for d in range(8, 37))) for S in range(3, 10)}
stable = all(Zpoly(C32P, d)[S] == 1 for d in range(3, 37) for S in (3, 4))
rec(f'P0.3 on B32P, at every depth d = 3..36 there is exactly one leaf of weight 3 (the ghost) and one of weight 4 (the top-injected 7-rider) ({stable}); range over d = 8..36 of the count at weight S: {rng}.')
rec('      That is the halo: a bounded, d-independent cloud of 7-riders injected at the top of the octal window. It keeps Z_d(rho^2) >= rho^6 + rho^8 for ever (and >= rho^8 after stripping T = 7).')
rec('      On B32 the ghosts have all-7 octal tails, so nothing light can hang off them: the lightest leaf weight grows with d.')
minS = {d: min(S for S in range(112) if Zpoly(C32, d)[S]) for d in range(2, 37, 2)}
rec(f'P0.3 B32 lightest leaf weight by depth: {minS}')
OUT['P0.3'] = dict(family_exact=all(v == m + 1 for m, v in fam.items()), multi=rows, low=low, one_each_345=stable, ranges={str(k): v for k, v in rng.items()}, minS_B32=minS)
# B32 has no low-weight halo: the ghosts' octal expansions
def octal_low(n, k):
    M = 8**k; return [(n % M) >> (3*i) & 7 for i in range(k)]
rec(f'P0.3 B32 ghosts in octal (low 8 digits): -5 -> {octal_low(-5, 8)}, -9 -> {octal_low(-9, 8)}; their truncations are heavy (about 3 bits per octal digit)')
open(os.path.join(RAW, 'P0.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'P0.json'), 'w'), indent=1)
