#!/usr/bin/env python3
"""e2_428.py -- E2: (a) a small-prime calibrated yardstick for the expected number of integer necklaces, against 379's
coin-flip yardstick (sum over slices of necklaces / |D|) and the counts found by 379's exhaustive scans.
  Calibrated: for each slice (L, U), split |D| = Q * R with Q = its prime-power part over primes <= QMAX and R the rest;
  P(D | N) ~= prod_{q^e || Q} P_exact(q^e | N) * (1/R), where P_exact is the EXACT share of weight-U words with q^e | N,
  by a DP over positions (state: ones so far, N mod q^e).  Independence across different primes is the only model step.
  Slices with |D| = 1 are exact (every word).  Found counts and L ranges are 379's (raw/CTRL_yardstick.txt, build379.md).
(b) On (19, 12): the slice's swap walk and residue 0 -- see build428.md for what is and is not well defined.
usage: e2_428.py OUT"""
import sys, math, json
sys.dont_write_bytecode = True
import numpy as np
sys.path.insert(0, '/mnt/project-files/divgap379/scripts')
from e1an379_lib import P as NECK
QMAX = 20000
primes = [p for p in range(3, QMAX + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
def NU(w, m):
    N = 0
    for k, c in enumerate(w):
        if c: N = m * N + 2 ** k
    return N
def nonprim(L, U, m, q):
    """(number of non-primitive weight-U words of length L, how many of them have q | N): enumerated directly"""
    import itertools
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
    """share of PRIMITIVE weight-U words of length L with N = 0 mod q (DP over all words, minus the enumerated non-primitive ones)"""
    cur = np.zeros((U + 1, q), dtype=object); cur[0, 0] = 1
    for k in range(L):
        nxt = cur.copy()                                   # letter 0: unchanged
        t = pow(2, k, q)
        for i in range(U):
            row = cur[i]
            if not any(row): continue
            idx = (np.arange(q) * m + t) % q              # N -> m N + 2^k
            add = np.zeros(q, dtype=object); np.add.at(add, idx, row); nxt[i + 1] += add
        cur = nxt
    t, hh = nonprim(L, U, m, q)
    return (cur[U, 0] - hh) / (math.comb(L, U) - t)
RINGS = {3: (34, {'P': 0, 'N': 2}), 5: (34, {'P': 3, 'N': 0}), 7: (30, {'P': 1, 'N': 0}), 9: (30, {'P': 0, 'N': 1}),
         11: (28, {'P': 0, 'N': 0}), 13: (27, {'P': 0, 'N': 0}), 15: (25, {'P': 1, 'N': 0}), 17: (24, {'P': 0, 'N': 1})}
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
w(f'== (a) coin-flip vs small-prime calibrated yardstick (exact DP for every prime power <= {QMAX} dividing D)')
w('   ring side  L-range   coin-flip   calibrated   found   | biggest calibrated corrections (L, U, |D|, coin, calibrated)')
res = {}; tot = dict(coin=0, cal=0, found=0); tot_ctrl = dict(coin=0, cal=0, found=0)
for m, (LM, found) in RINGS.items():
    for side in 'PN':
        coin = 0.0; cal = 0.0; corr = []; ex = 0.0; mod = 0.0; mod_coin = 0.0
        for L in range(3, LM + 1):
            for U in range(1, L + 1):
                D = 2 ** L - m ** U
                if (D > 0) != (side == 'P') or D == 0: continue
                A = abs(D); nk = NECK(L, U)
                if nk == 0: continue
                c = nk / A; coin += c
                R = 1
                if A == 1: pc = 1.0
                elif A <= QMAX: pc = float(p_exact(L, U, m, A))      # fully exact (joint, not a product)
                else:
                    R = A; pc = 1.0
                    for p in primes:
                        if p * p > R and R < QMAX:
                            if R > 1 and R <= QMAX: pc *= float(p_exact(L, U, m, R)); R = 1
                            break
                        if R % p == 0:
                            q = 1
                            while R % p == 0: R //= p; q *= p
                            pc *= float(p_exact(L, U, m, q)) if q <= QMAX else 1 / q
                    if R > 1: pc /= R
                ca = nk * pc; cal += ca; corr.append((abs(ca - c), L, U, A, c, ca))
                if A == 1 or R == 1: ex += ca
                else: mod += ca; mod_coin += c
        corr.sort(reverse=True)
        res[f'{m}{side}'] = dict(coin=coin, cal=cal, found=found[side], exact=ex, model=mod, model_coin=mod_coin)
        tgt = tot if m in (3,) and side == 'P' else tot_ctrl
        tgt['coin'] += coin; tgt['cal'] += cal; tgt['found'] += found[side]
        w(f'   {m:2d}x+1  {side}   3..{LM}    {coin:8.3f}    {cal:8.3f}     {found[side]}    exact part {ex:6.3f}  model part {mod:6.3f} (coin on the same slices {mod_coin:6.3f}) | ' + '; '.join(f'({L},{U},{A}: {c:.2f}->{ca:.2f})' for _, L, U, A, c, ca in corr[:3]))
w()
w(f'   controls pooled (everything except 3x+1 positive): coin {tot_ctrl["coin"]:.2f}, calibrated {tot_ctrl["cal"]:.2f}, found {tot_ctrl["found"]}')
w(f'   found / coin = {tot_ctrl["found"] / tot_ctrl["coin"]:.3f} (379: about 0.55);  found / calibrated = {tot_ctrl["found"] / tot_ctrl["cal"]:.3f}')
E = res['3P']['cal']
tm = sum(v['model'] for k, v in res.items() if k != '3P'); te = sum(v['exact'] for k, v in res.items() if k != '3P'); tmc = sum(v['model_coin'] for k, v in res.items() if k != '3P')
w(f'   controls: exact slices (|D| fully factored over primes <= {QMAX}) carry {te:.2f} expected = the exact primitive count there; model slices carry {tm:.2f} (coin-flip on the same slices: {tmc:.2f})')
w(f'   3x+1 positive: exact part {res["3P"]["exact"]:.3f}, model part {res["3P"]["model"]:.3f}')
w(f'   3x+1 positive side: coin {res["3P"]["coin"]:.3f}, calibrated {E:.3f}, found 0: chance of 0 if independent = exp(-{E:.3f}) = {math.exp(-E):.3f}')
json.dump(res, open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
o.close()
