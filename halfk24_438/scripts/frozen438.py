#!/usr/bin/env python3
"""Build 438 E1b: weight-capped class counts N[m][w] (w <= 18, every depth) and the small-rho frozen edge.
Z_m(rho) = sum_w N[m][w] rho^w.  Coin bulk: Z_{m+1}/Z_m -> (3/4)(1 + rho).  Frozen edge (388, HEURISTIC): for rho below
rho_f = c*/(1 - c*) = 0.0913 the sum should lock onto the sparse frontier s_min(m) ~ c* m, rate rho^(c*), c* = 0.083687.
Cap check: the share of Z_m(rho) carried by the top weight w = 18 is printed; rates are only quoted where it is < 1e-3.
usage: frozen438.py NMW_FILE"""
import sys, math
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
from collections import defaultdict
N = defaultdict(dict); W = 0; nodes = defaultdict(int)
for ln in open(sys.argv[1]):
    f = ln.split()
    if f and f[0] == 'N': m, w, c = int(f[1]), int(f[2]), int(f[3]); N[m][w] = c; W = max(W, w); nodes[w] += c
    if f and f[0] == 'w': nodes_387 = None
ref = [3, 9, 36, 154, 477, 1409, 4255, 13017, 38972, 116442, 349547, 1050671, 3147540, 9440182, 28323520, 84965800, 254864800 * 0 + 254872000, 764626497]
print(f"== N[m][w], w <= {W}, m up to {max(N)}")
print("sum_m N[m][w] = 387's nodes(w) for w = 1..10, 12, 14, 16, 18:",
      all(nodes[w] == v for w, v in [(1,3),(2,9),(3,36),(4,154),(5,477),(6,1409),(7,4255),(8,13017),(9,38972),(10,116442),(12,1050671),(14,9440182),(16,84965800),(18,764626497)]))
# 388 cross-check
bad = 0; n388 = 0
for ln in open('/mnt/project-files/halfsteer388/raw/P0_counts_m60.txt'):
    f = ln.split()
    if f[0] != 'N': continue
    m, w = int(f[1]), int(f[2])
    if w > W: continue
    n388 += 1; bad += N[m].get(w, 0) != sum(map(int, f[3:6]))
print(f"cross-check vs 388's class counts (m <= 60, w <= {W}): {n388 - bad} of {n388} cells agree")
cstar = 0.083687; rf = cstar / (1 - cstar)
smin = {m: min(N[m]) for m in N}
print(f"\nfrontier s_min(m) from the table (w <= {W}): first m reaching s:", {s: min(m for m in smin if smin[m] == s) for s in sorted(set(smin.values())) if s <= W})
print(f"\n rho  | window m | measured rate (Z_b/Z_a)^(1/(b-a)) | coin (3/4)(1+rho) | frozen rho^c* | top-weight share at m=b")
for rho in (Fr(1, 64), Fr(1, 32), Fr(1, 16), Fr(1, 12), Fr(2, 25), Fr(1, 10), Fr(1, 8)):
    Z = {m: sum(c * rho ** w for w, c in N[m].items()) for m in N if m >= 1}
    for a, b in ((20, 40), (40, 60), (60, 80), (40, 80)):
        top = N[b].get(W, 0) * rho ** W / Z[b]
        rate = (Z[b] / Z[a]) ** (1.0 / (b - a)) if False else math.exp((math.log(Z[b]) - math.log(Z[a])) / (b - a))
        print(f" {float(rho):.4f} | {a}..{b} | {rate:.5f} | {0.75 * (1 + float(rho)):.5f} | {float(rho) ** cstar:.5f} | {float(top):.1e}")
print(f"\nrho_f = c*/(1 - c*) = {rf:.4f}")
# frontier decomposition: share of Z_m(rho) in the lowest two weights
print("\nshare of Z_80(rho) held by the frontier weight s_min(80) and the next one:")
for rho in (Fr(1, 64), Fr(1, 32), Fr(1, 16), Fr(1, 10)):
    Z = sum(c * rho ** w for w, c in N[80].items()); s = smin[80]
    print(f"  rho = {float(rho):.4f}: s_min(80) = {s}, N[80][s] = {N[80][s]}, share {float(N[80][s]*rho**s/Z):.3f}, next {float(N[80].get(s+1,0)*rho**(s+1)/Z):.3f}")
# effective weight exponent: d log Z_m / d m  ~ log rho * ds/dm + d log N_front / dm
print("\nlocal decomposition over m = 40..80 at rho = 1/32: rate = rho^(Delta s / 40) * (frontier multiplicity growth)")
rho = Fr(1, 32)
def wbar(m): Z = sum(c * rho ** w for w, c in N[m].items()); return float(sum(w * c * rho ** w for w, c in N[m].items()) / Z)
print(f"  mean weight under rho = 1/32: m = 40: {wbar(40):.3f}, 60: {wbar(60):.3f}, 80: {wbar(80):.3f};  slope {(wbar(80) - wbar(40)) / 40:.5f} per step vs c* = {cstar}")
# frozen-edge test with the frontier's own slope: rate over [a, b] vs rho^((s_min(b) - s_min(a))/(b - a))
print("\nfrozen-edge test: measured rate vs rho^(slope of s_min over the same window)  (frontier jumps at the 'first m' values above)")
for a, b in ((36, 74), (36, 114), (36, 150), (36, 187), (47, 187)):
    sl = (smin[b] - smin[a]) / (b - a)
    for rho in (Fr(1, 256), Fr(1, 64), Fr(1, 32)):
        Za = sum(c * rho ** w for w, c in N[a].items()); Zb = sum(c * rho ** w for w, c in N[b].items())
        top = float(N[b].get(W, 0) * rho ** W / Zb)
        rate = math.exp((math.log(Zb) - math.log(Za)) / (b - a))
        print(f"  [{a},{b}] slope {sl:.4f} (1/slope {1/sl:.2f}) rho = 1/{int(1/rho)}: measured {rate:.5f}  rho^slope {float(rho) ** sl:.5f}  rho^c* {float(rho) ** cstar:.5f}  top-share {top:.1e}")
