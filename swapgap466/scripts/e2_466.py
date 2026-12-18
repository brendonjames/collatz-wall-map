#!/usr/bin/env python3
"""Build 466 E2: the calibrated cycle yardstick of 428, pushed from L = 34 to L = 38 (L = 40 on 3x+1).
Per slice (L, U) of the m x + 1 ring with D = 2^L - m^U != 0:
  coin       = necklaces(L, U) / |D|
  calibrated = necklaces * P(|D| | N), where P is EXACT (DP over positions, non-primitive words removed) for every prime power
               <= QMAX dividing |D| (jointly exact when |D| <= QMAX), times 1/R for the leftover large part R.
  'exact part' = slices with R = 1; 'model part' = slices that keep a large cofactor (the only place a model is used).
Necklace counts and the DP are re-implemented here (nothing imported from older builds).
Found counts are 379's exhaustive scans, which stop at L = 34 (3x+1 positive 0, negative 2; 5x+1 3 / 0; ...).
usage: e2_466.py"""
import sys, os, math, json, itertools, time
sys.dont_write_bytecode = True
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
QMAX = 20000
primes = [p for p in range(3, QMAX + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
def mob(n):
    r = 1; p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            r = -r
        p += 1
    return -r if n > 1 else r
def NECK(L, U):
    g = math.gcd(L, U); return sum(mob(d) * math.comb(L // d, U // d) for d in range(1, g + 1) if g % d == 0) // L
def NU(w, m):
    N = 0
    for k, c in enumerate(w):
        if c: N = m * N + 2 ** k
    return N
def nonprim(L, U, m, q):
    tot = 0; hit = 0; seen = set()
    for d in range(2, L + 1):
        if L % d or U % d: continue
        l, u = L // d, U // d
        for pos in itertools.combinations(range(l), u):
            v = [0] * l
            for x in pos: v[x] = 1
            wd = tuple(v * d)
            if wd in seen: continue
            seen.add(wd); tot += 1; hit += (NU(wd, m) % q == 0)
    return tot, hit
def p_exact(L, U, m, q):
    """share of primitive weight-U words with q | N.  int64 counts (C(40,20) < 2^63); N -> m N + 2^k is a permutation mod q."""
    cur = np.zeros((U + 1, q), dtype=np.int64); cur[0, 0] = 1
    ar = np.arange(q, dtype=np.int64)
    for k in range(L):
        nxt = cur.copy(); t = pow(2, k, q); idx = (ar * m + t) % q
        lo = max(0, U - (L - k)); hi = min(U, k + 1)
        for i in range(lo, hi):
            nxt[i + 1, idx] += cur[i]
        cur = nxt
    t, hh = nonprim(L, U, m, q)
    return (int(cur[U, 0]) - hh) / (math.comb(L, U) - t)
RINGS = {3: (40, {'P': 0, 'N': 2}), 5: (38, {'P': 3, 'N': 0}), 7: (38, {'P': 1, 'N': 0}), 9: (38, {'P': 0, 'N': 1}),
         11: (38, {'P': 0, 'N': 0}), 13: (38, {'P': 0, 'N': 0}), 15: (38, {'P': 1, 'N': 0}), 17: (38, {'P': 0, 'N': 1})}
o = open(os.path.join(RAW, 'E2_yardstick38.txt'), 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
w('E2: calibrated yardstick per ring and side, split by L band.  exact = slices whose |D| factors fully over primes <= 20000;')
w('    model = slices that keep a large cofactor R (expectation nk * P(small part) / R).  found = 379 scans (L <= 34 only).')
res = {}; t0 = time.time()
for m, (LM, found) in RINGS.items():
    for side in 'PN':
        band = {}
        for L in range(3, LM + 1):
            for U in range(1, L + 1):
                D = 2 ** L - m ** U
                if (D > 0) != (side == 'P') or D == 0: continue
                A = abs(D); nk = NECK(L, U)
                if nk == 0: continue
                c = nk / A; R = 1
                if A == 1: pc = 1.0
                elif A <= QMAX: pc = p_exact(L, U, m, A)
                else:
                    R = A; pc = 1.0
                    for p in primes:
                        if p * p > R and R < QMAX:
                            if 1 < R <= QMAX: pc *= p_exact(L, U, m, R); R = 1
                            break
                        if R % p == 0:
                            q = 1
                            while R % p == 0: R //= p; q *= p
                            pc *= p_exact(L, U, m, q) if q <= QMAX else 1 / q
                    if R > 1: pc /= R
                ca = nk * pc
                key = 'L<=34' if L <= 34 else f'L={L}'
                b = band.setdefault(key, dict(coin=0.0, cal=0.0, exact=0.0, model=0.0, model_coin=0.0))
                b['coin'] += c; b['cal'] += ca
                if R == 1: b['exact'] += ca
                else: b['model'] += ca; b['model_coin'] += c
        res[f'{m}{side}'] = band
        w(f'--- {m}x+1 {side} (found to L = 34: {found[side]})   [{time.time() - t0:.0f} s]')
        for k, b in band.items():
            w(f'    {k:7s} coin {b["coin"]:8.4f}  calibrated {b["cal"]:8.4f}  exact part {b["exact"]:8.4f}  model part {b["model"]:8.5f} (coin on model slices {b["model_coin"]:8.5f})')
json.dump(res, open(os.path.join(RAW, 'E2_yardstick38.json'), 'w'), indent=1)
w(f'wall {time.time() - t0:.0f} s')
