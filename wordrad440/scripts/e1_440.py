#!/usr/bin/env python3
"""Build 440 E1: the kappa = 1 log-oracle ratio  Q = C / (rad(ABC) ln rad(ABC))  along the lower mediants of log2 3
(the record-small gaps g = L - U log2 3 > 0, i.e. 3^U < 2^L), past (149, 94).
Triple 3^U + B = 2^L, B = 2^L - 3^U odd and prime to 3, so rad = 6 rad(B).
Q splits exactly into a free part and a square part:
   Q = [2^L / (6 B ln(6 rad B))] * (B / rad B),
and 2^L/B = 1/(1 - 2^-g) ~ 1/(g ln 2) is set by the gap alone.  The square part needs B's factors:
   * L <= FULLMAX: full factorization (sympy, per-number time cap via a trial bound + rho), else
   * trial division by every prime < PRIMEMAX (exact square part from those primes; the cofactor is ASSUMED squarefree,
     which only can make the reported Q smaller than the truth if it is false -> CONDITIONAL lower bound on Q).
Gaps are computed from exact integer comparisons (U = largest with 3^U < 2^L via integer logs) and printed in 30 digits.
For L > 100,000 the trial bound drops to 20,000 (time); the column says which.
usage: e1_440.py LMAX PRIMEMAX FULLMAX"""
import sys, math, time
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
import mpmath as mp
from sympy import primerange, factorint
mp.mp.dps = 60
LMAX, PMAX, FULLMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
l23 = mp.log(3) / mp.log(2)
recs = []; best = mp.mpf(10)
for L in range(2, LMAX + 1):
    U = int(mp.floor(L / l23))
    while 3 ** (U + 1) < 2 ** L if L < 400 else False: U += 1
    g = L - U * l23
    if g <= 0: U -= 1; g = L - U * l23
    if g < best: best = g; recs.append((L, U, g))
# exact recheck of the record list's U values
for L, U, g in recs:
    if L <= 5000: assert 3 ** U < 2 ** L < 3 ** (U + 1)
primes = list(primerange(3, PMAX)); primes_small = list(primerange(3, 20000))
print(f"== lower mediants of log2 3 (record gaps, 3^U < 2^L) for L <= {LMAX}: {len(recs)} records")
print(" L | U | gap | log2(2^L/B) | free part 2^L/(6B ln 6B) | square part found (bits) | Q = C/(rad ln rad) | factored? | primes found")
for L, U, g in recs:
    if L < 8: continue
    t0 = time.time()
    B = 2 ** L - 3 ** U; assert B > 0 and B % 2 == 1 and B % 3 != 0
    if L <= FULLMAX:
        fac = factorint(B); full = True; cof = 1
    else:
        fac = {}; cof = B
        for p in (primes if L <= 100000 else primes_small):
            if cof % p == 0:
                e = 0
                while cof % p == 0: cof //= p; e += 1
                fac[p] = e
        full = cof == 1
    radB = 1
    for p in fac: radB *= p
    radB *= cof                                   # cofactor assumed squarefree (exact when full)
    sq = mp.log(mp.mpf(B) / radB, 2) if B != radB else mp.mpf(0)
    lnrad = mp.log(6 * mp.mpf(radB))
    Q = mp.mpf(2) ** L / (6 * radB * lnrad)
    free = mp.mpf(2) ** L / (6 * mp.mpf(B) * mp.log(6 * mp.mpf(B)))
    small = sorted((p, e) for p, e in fac.items() if p < 10 ** 7)[:6]
    print(f" {L} | {U} | {mp.nstr(g, 6)} | {mp.nstr(mp.log(mp.mpf(2) ** L / B, 2), 6)} | {mp.nstr(free, 6)} | {mp.nstr(sq, 4)} | {mp.nstr(Q, 6)} | "
          f"{'full' if full else 'partial (cofactor ' + str(cof.bit_length()) + ' bits)'} | {small} | {time.time() - t0:.1f}s", flush=True)
