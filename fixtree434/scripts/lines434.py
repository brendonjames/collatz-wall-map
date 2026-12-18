"""P0c for fixtree434: split the fixed-point tree into LINES (nodes lying on a rational fixed point c*2^k, odd cores taken from
rat434's exhaustive search) and FOLIAGE (subtrees hanging off a line).  Each foliage subtree is labelled by its root (birth level j).
Haar model (fresh bits uniform): a foliage node splits with probability 1/2, so each subtree keeps expected size 1 at every level
(critical), and survives to age a with probability ~ c/a.  Model prediction: Fix(n) = L(n) + sum_{j<=n} R(j), R = roots born at j.
usage: lines434.py m NMAX core1 core2 ...  (cores as fractions, e.g. -1 1/3)"""
import sys
from fractions import Fraction
from collections import defaultdict
sys.dont_write_bytecode = True
m = int(sys.argv[1]); NMAX = int(sys.argv[2]); cores = [Fraction(c) for c in sys.argv[3:]]
MOD = 1 << (NMAX + 1)
def res(c): return (c.numerator * pow(c.denominator, -1, MOD)) % MOD
fam = {0}
for c in cores:
    if c == 0: continue
    r = res(c)
    for k in range(NMAX + 1): fam.add((r << k) % MOD)
def isline(x, n): return (x % (1 << n)) in LN[n]
LN = {n: {f % (1 << n) for f in fam} for n in range(1, NMAX + 1)}
def T(y): return (m*y + 1) >> 1 if y & 1 else y >> 1
lvl = [(0, 0, 0, -1), (1, T(1), 1, -1 if isline(1, 1) else 0)]
roots_born = defaultdict(int); alive = defaultdict(lambda: defaultdict(set)); nid = 0
rows = []
for n in range(1, NMAX + 1):
    L = sum(1 for z in lvl if z[3] == -1); Fo = len(lvl) - L; R = 0
    for z in lvl:
        if z[3] >= 0: alive[z[3] >> 20][n].add(z[3])
    rows.append((n, len(lvl), L, Fo))
    if n == NMAX: break
    nxt = []
    for x, Y, U, rid in lvl:
        if Y & 1: continue
        for b in (0, 1):
            xc = x + (b << n); Yc = T(Y + b * m**U); Uc = U + b
            if rid == -1:
                if isline(xc, n + 1): nxt.append((xc, Yc, Uc, -1))
                else:
                    nid += 1; roots_born[n + 1] += 1; nxt.append((xc, Yc, Uc, ((n + 1) << 20) | nid))
            else: nxt.append((xc, Yc, Uc, rid))
    lvl = nxt
cumR = 0; print(f"m = {m}, cores {[str(c) for c in cores]}")
print("   n    Fix   lines  foliage   model L + sum R   ratio Fix/model")
for n, F, L, Fo in rows:
    cumR += roots_born[n]
    if n <= 8 or n % 16 == 0 or n == NMAX: print(f"{n:4d} {F:7d} {L:6d} {Fo:8d}   {L + cumR:10d}       {F/(L+cumR):.3f}")
# survival of foliage subtrees by age, pooled over birth levels j <= NMAX/2
print("foliage survival: share of roots born at level j with a node alive at level j + a (pooled over j <= NMAX/2)")
print("   a   alive share   a * share")
for a in (1, 2, 4, 8, 16, 32, 64, 128):
    if a > NMAX // 2: break
    tot = al = 0; size = 0
    for j in range(2, NMAX // 2 + 1):
        nr = roots_born[j]
        if nr == 0 or j + a > NMAX: continue
        tot += nr; s = alive[j][j + a]; al += len(s)
    print(f" {a:4d}   {al/tot:.4f}      {a*al/tot:.3f}")
