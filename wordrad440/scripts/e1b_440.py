#!/usr/bin/env python3
"""Build 440 E1b: the factor-free lower bound on the kappa = 1 ratio along ALL lower mediants of log2 3 to L ~ 10^40.
PROVED: rad(3^U B 2^L) = 6 rad(B) <= 6B, and x / ln x is increasing for x > e, so
   Q = 2^L / (rad ln rad) >= Q_free := 2^L / (6 B ln(6 B)),   with 2^L/B = 1/(1 - 2^-g),  g = L - U log2 3.
Q_free needs only the gap, so it runs far past any factoring.  Heuristic size: Q_free ~ 1/(6 (ln 2)^2 g L).
Lower mediants of the walk toward log2 3 from below in U/L... (pairs with 3^U < 2^L and record gap) are generated from the
continued fraction: between convergents, the semiconvergents on the correct side.  Cross-checked against e1_440's brute
record list for L <= 10^6.
usage: e1b_440.py"""
import sys
sys.dont_write_bytecode = True
import mpmath as mp
mp.mp.dps = 120
x = mp.log(3) / mp.log(2)                 # log2 3; pairs U/L just below 1/x ... we need L/U just above x: 2^L > 3^U
# continued fraction of x
a = []; y = x
for _ in range(80):
    ai = int(mp.floor(y)); a.append(ai); y = 1 / (y - ai)
# convergents h/k of x: h = L, k = U (L/U -> log2 3)
h = [1, a[0]]; k = [0, 1]
for ai in a[1:]: h.append(ai * h[-1] + h[-2]); k.append(ai * k[-1] + k[-2])
cands = set()
for n in range(0, len(a) - 1):
    for t in range(0, a[n + 1] + 1):       # semiconvergents (h_{n-1} + t h_n)/(k_{n-1} + t k_n)
        L = h[n] + t * h[n + 1]; U = k[n] + t * k[n + 1]
        if U > 0 and L - U * x > 0: cands.add((L, U))
recs = []; best = mp.mpf(10)
for L, U in sorted(cands):
    g = L - U * x
    if g < best and L >= 8: best = g; recs.append((L, U, g))
print(f"partial quotients of log2 3: {a[:40]}")
brute = [int(l.split('|')[0]) for l in open('/mnt/project-files/wordrad440/raw/E1_mediants.txt') if l.strip()[:1].isdigit()]
print(f"record list from the continued fraction = brute-force record list for L <= 10^6: {[r[0] for r in recs if r[0] <= 10 ** 6] == brute}")
print(" L (digits) | U | gap | Q_free (proved lower bound on Q) | 1/(6 ln2^2 g L)")
mx = (0, None)
for L, U, g in recs:
    if L > 10 ** 40: break
    r = 1 / (1 - mp.mpf(2) ** (-g)); lnB = L * mp.log(2) - mp.log(r)
    Qf = r / (6 * (mp.log(6) + lnB))
    if Qf > mx[0]: mx = (Qf, L)
    print(f" {L} ({len(str(L))}) | {U} | {mp.nstr(g, 5)} | {mp.nstr(Qf, 6)} | {mp.nstr(1 / (6 * mp.log(2) ** 2 * g * L), 6)}")
print(f"largest Q_free for L <= 10^40: {mp.nstr(mx[0], 6)} at L = {mx[1]}")
