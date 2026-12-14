"""Build 405 E2.1: the off-ray co-weight floor.  371's cold sweep left 19 non-shadow sub-classes (mod o72) with co-weight bound 34..36.
Lift each through L = 78 (22,607 lifts), then the low survivors through L = 48 (32) and L = 54 (1558).  Joint bound for a lift:
  min over D of max over L of [(13 - wt K) + S3((Q^L_e - (2^n - K)) mod 3^L - 1)],  e_L = D - 13 mod 2L,  residue 0 counted as 0 (371's convention).
D runs over a full period of lcm(2L).  Hot Python big integers; cross-checked against 371's printed bound at L = 72 for every cell."""
import sys, json, math
import numpy as np
from math import lcm
R = '/mnt/project-files/raykiller405/raw/'
out = open(R + 'E2_coweight.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
TB = bytes(sum(int(d) for d in np.base_repr(r, 3)) if r else 0 for r in range(3**10))
def s3(x):
    s = 0
    while x: x, r = divmod(x, 59049); s += TB[r]
    return s
O = {72: 70607251260, 78: 27032094180, 48: 51840, 54: 53003160}
g = 2 * 3**12; P13 = 3**13
def wt(x):
    s = 0
    while x: x, r = divmod(x, 3); s += r
    return s
def Bvec(L, n, K, wk):
    M = 3**L - 1; X = pow(2, n, M); Y = (X - K) % M
    return np.array([(13 - wk) + (lambda V: 0 if V == 0 else s3(V))((P13 * ((pow(3, e, 2 * M) - 1) // 2) - Y) % M) for e in range(2 * L)], dtype=np.int16)
def joint(vecs):
    Ls = list(vecs); per = 1
    for L in Ls: per = lcm(per, 2 * L)
    m = None
    for L in Ls:
        t = np.tile(vecs[L], per // (2 * L)); m = t if m is None else np.maximum(m, t)
    return int(m.min()), int(m.argmin())
cells = []
if len(sys.argv) > 3 and sys.argv[2] == 'list':
    # stragglers: cells whose cold L = 72 + 78 joint bound is below TH (lines 'c t bz' in sys.argv[3])
    for line in open(sys.argv[3]):
        c, t, bz = map(int, line.split()); cells.append((c, t, bz))
    out = open(R + 'E2_coweight_stragglers.txt', 'w')
elif len(sys.argv) > 2 and sys.argv[2] == 'sweep':
    # hot cross-check of the wider sweep: every non-shadow cell with Bz <= 38, plus a random sample of 60 cells with Bz in 39..43
    import random; random.seed(4052); lo = []; hi = []
    for line in open(R + 'E2_sweep72_TH43.txt'):
        w = line.split()
        if w and w[0] == 'cell' and not (w[2] == '8' and w[4] == '0'):
            (lo if int(w[6]) <= 38 else hi).append((int(w[2]), int(w[4]), int(w[6])))
    cells = lo + random.sample(hi, 60)
    out = open(R + 'E2_coweight_hot_sweep.txt', 'w')
else:
  for line in open('/mnt/project-files/carryjump371/raw/E12_cold_z36.txt'):
    w = line.split()
    if w[0] == 'cell' and int(w[8]) <= 36 and not (w[2] == '8' and w[4] == '0'):
        cells.append((int(w[2]), int(w[4]), int(w[8])))
say(f'{len(cells)} non-shadow sub-classes (L = 72 bound listed per cell)')
TH = int(sys.argv[1]) if len(sys.argv) > 1 else 40
summary = []
for c, t, bz in cells:
    K = pow(2, c, P13); wk = wt(K); n0 = c + O[72] + g * t
    v72 = Bvec(72, n0, K, wk); b72 = int(v72.min())
    assert b72 == bz, (c, t, b72, bz)
    # stage 1: L = 78
    F = lcm(O[72], O[78]) // O[72]; mn = 10**9; keep = []
    for k in range(F):
        n = n0 + O[72] * k
        b, _ = joint({72: v72, 78: Bvec(78, n, K, wk)})
        mn = min(mn, b)
        if b < TH: keep.append(n)
    s1 = mn
    # stage 2: L = 48 then 54 on the low survivors
    mod = lcm(O[72], O[78]); mn2 = 10**9; keep2 = []
    for n in keep:
        F2 = lcm(mod, O[48]) // mod
        v78 = Bvec(78, n, K, wk)
        for k2 in range(F2):
            n2 = n + mod * k2; b, _ = joint({72: v72, 78: v78, 48: Bvec(48, n2, K, wk)})
            if b < TH: keep2.append((n2, v78))
            mn2 = min(mn2, b)
    mod2 = lcm(mod, O[48]); mn3 = 10**9 if keep2 else None
    for n2, v78 in keep2:
        F3 = lcm(mod2, O[54]) // mod2; v48 = Bvec(48, n2, K, wk)
        for k3 in range(F3):
            n3 = n2 + mod2 * k3; b, _ = joint({72: v72, 78: v78, 48: v48, 54: Bvec(54, n3, K, wk)})
            mn3 = min(mn3, b)
    final = s1 if not keep else (mn2 if not keep2 else mn3)
    summary.append(final)
    say(f'  cell c = {c:8d} t = {t:6d}: L=72 bound {b72}; +L=78 ({F} lifts): min {s1}, lifts below {TH}: {len(keep)}; +L=48: min {mn2 if keep else "-"}, below {TH}: {len(keep2)}; +L=54: min {mn3 if keep2 else "-"}  => cell floor >= {final}')
say(f'NEW floor over these {len(cells)} cells: {min(summary)}  (every other non-shadow sub-class had 371 bound >= 37)')
