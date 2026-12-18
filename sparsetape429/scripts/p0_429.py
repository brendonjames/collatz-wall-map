"""P0 for 429: every non-integer rational a/D (D odd, reduced) has tape one-density
rho >= 1/log2(D+1), equality iff D = 2^k - 1 on the coset of 1.  Checks:
 (1) sign convention: direct 2-adic bits of a/D vs the r -> r/2 mod D walk;
 (2) exhaustive bound over every reduced coset for odd D <= N (C scan file);
 (3) equality cases; (4) where rho < 0.0783 first becomes possible."""
import sys, math
from fractions import Fraction
sys.dont_write_bytecode = True
fn = sys.argv[1]
out = []
P = out.append
# (1) sign convention, exact
bad = 0; tested = 0
for D in range(3, 400, 2):
    for a in range(1, 3*D):
        if math.gcd(a, D) != 1: continue
        n = 1
        while pow(2, n, D) != 1: n += 1
        L = 6*n + 40
        x = a * pow(D, -1, 1 << L) % (1 << L)          # a/D in Z_2, low L bits
        bits = [(x >> i) & 1 for i in range(L)]
        per = bits[L-2*n:L-n]                            # one full period deep in the tail
        r = (-a) % D                                     # walk start: -a/D tail -> r
        # run the walk from the tail state reached after L-2n steps
        rr = r; 
        for _ in range(L-2*n): rr = (rr + D) // 2 if rr & 1 else rr // 2
        walk = []
        for _ in range(n):
            walk.append(rr & 1); rr = (rr + D)//2 if rr & 1 else rr//2
        tested += 1
        if walk != per: bad += 1
P(f"(1) 2-adic bits of a/D vs walk r->r/2 mod D from r=-a: {tested} (a,D) pairs, D<400, mismatches {bad}")
# (2) bound, from the exhaustive C scan (min reduced coset density per D)
rows = [tuple(map(int, l.split())) for l in open(fn)]
viol = 0; eq = []; first = None; worst_below = (9, None)
for D, n, m, r in rows:
    rho = m / n
    b = 1 / math.log2(D + 1)
    if rho < b - 1e-15: viol += 1
    # exact equality test: m/n == 1/log2(D+1) <=> (D+1)^m == 2^n
    if (D + 1) ** m == 2 ** n: eq.append((D, n, m, r))
    if rho < 0.0783 and first is None: first = (D, n, m, r)
    if D < 8191 and rho < worst_below[0]: worst_below = (rho, (D, n, m, r))
P(f"(2) odd D in [3,{rows[-1][0]}]: {len(rows)} denominators, bound violations {viol}")
P(f"(3) equality cases (D+1)^m = 2^n: {[(D,n,m,r) for D,n,m,r in eq]}")
P(f"    all of the form 2^k-1, coset of 1: {all((D+1)&D==0 and m==1 and r in (1,) or (D+1)&D==0 for D,n,m,r in eq)}")
P(f"(4) bound alone: rho<0.0783 needs log2(D+1) > 1/0.0783 = {1/0.0783:.4f}, D >= {math.ceil(2**(1/0.0783)-1)}")
P(f"    thinnest tape with D < 8191: rho = {worst_below[0]:.6f} at (D,ord,ones,r) = {worst_below[1]}")
P(f"    first D with a coset of rho < 0.0783: {first}  rho = {first[2]/first[1]:.6f}")
# list of the sparsest tapes: rho < 1/5 for D <= 20000, distinct densities
sp = [(m/n, D, n, m, r) for D, n, m, r in rows if m/n < 0.2]
P(f"(5) denominators with a reduced coset of rho < 1/5: {len(sp)} (of {len(rows)})")
for t in sorted(sp)[:25]: P(f"    rho={t[0]:.5f} D={t[1]} ord={t[2]} ones={t[3]} r={t[4]}")
nonmers = [t for t in sp if (t[1]+1) & t[1] != 0]
P(f"    of those, D not of form 2^k-1: {len(nonmers)}; sparsest such: {sorted(nonmers)[:8]}")
print("\n".join(out))
