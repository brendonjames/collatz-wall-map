"""Build 371 E1 lift: every L = 72 sub-class with bound <= 46 (n = a mod o72, inside class c) is split by n mod lcm(o72, o48, o54)
(24,928 lifts; o18, o24, o36 divide o72 so those residues are already fixed).  For each lift the joint bound is
  wt(K_c) + max over L in {18, 24, 36, 48, 54, 72} of S3(rep_L(2^n - K_c)),  rep_L in [1, 3^L - 1] (N' > 0 for every n > 8).
Each L gives a valid floor by carry-drop, so the max does.  Output: the new floor over the lifted sub-classes, and the histogram.
Orders are verified here with plain pow (2^o = 1 mod the odd part, and 2^(o/p) != 1 for each prime p | o)."""
import json, sys, time
from math import lcm
from multiprocessing import Pool
def S3(x):
    s = 0
    while x: x, d = divmod(x, 3); s += d
    return s
def odd(M):
    while M % 2 == 0: M //= 2
    return M
def primes_of(n):
    ps = []; p = 2
    while p * p <= n:
        if n % p == 0:
            ps.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: ps.append(n)
    return ps
ORD = {18: 756, 24: 1620, 36: 265356, 48: 51840, 54: 53003160, 72: 70607251260}
for L, o in ORD.items():
    Mo = odd(3**L - 1); assert pow(2, o, Mo) == 1 and all(pow(2, o // p, Mo) != 1 for p in primes_of(o)), L
KEEP = 48; LS = sorted(ORD); o72 = ORD[72]; LIFT = lcm(o72, ORD[48], ORD[54]) // o72
def rep(N, M):
    r = N % M; return M if r == 0 else r
def work(item):
    c, a = item; K = pow(2, c, 3**13); wk = S3(K)
    fixed = 0
    for L in (18, 24, 36, 72):
        M = 3**L - 1; fixed = max(fixed, S3(rep(pow(2, a + o72, M) - K, M)))      # a + o72 >= 9 keeps the 2-part honest
    S48 = {}; S54 = {}
    best = None; hist = {}; kept = []
    for j in range(LIFT):
        n = a + o72 * (j + 1)
        r48 = n % ORD[48]; r54 = n % ORD[54]
        if r48 not in S48: M = 3**48 - 1; S48[r48] = S3(rep(pow(2, n, M) - K, M))
        if r54 not in S54: M = 3**54 - 1; S54[r54] = S3(rep(pow(2, n, M) - K, M))
        b = wk + max(fixed, S48[r48], S54[r54]); hist[b] = hist.get(b, 0) + 1
        if b < KEEP: kept.append((b, c, n % (o72 * LIFT)))
        if best is None or b < best[0]: best = (b, n % (o72 * LIFT))
    return c, a, wk + fixed, best, hist, kept
if __name__ == '__main__':
    t0 = time.time()
    d = json.load(open('/mnt/project-files/carryjump371/raw/E1_hot_nodemap72.json'))
    items = [(x['c'], int(x['n_mod_o72'])) for x in d['low']]
    with Pool(4) as p: res = p.map(work, items, chunksize=4)
    H = {}; worst = []
    allkept = sorted(k for r in res for k in r[5]); json.dump(dict(modulus=str(o72 * LIFT), kept=[(b, c, str(n)) for b, c, n in allkept]), open('/mnt/project-files/carryjump371/raw/E1_lift_kept.json', 'w'))
    for c, a, b72, best, hist, kept in res:
        for k, v in hist.items(): H[k] = H.get(k, 0) + v
        worst.append((best[0], c, a, b72, best[1]))
    worst.sort()
    with open('/mnt/project-files/carryjump371/raw/E1_lift.txt', 'w') as f:
        f.write(f'lifted sub-classes {len(items)} x {LIFT} lifts each, {time.time()-t0:.0f} s\n')
        f.write(f'joint bound histogram over all lifts: {dict(sorted(H.items()))}\n')
        f.write(f'new floor over the lifted sub-classes: {worst[0][0]}  (every other sub-class already has L = 72 bound >= 48)\n')
        f.write('lowest 25 lifted sub-classes: joint, c, n mod o72, (wt K + fixed-L bound), n mod lcm\n')
        for w in worst[:25]: f.write(f'  {w}\n')
        lowc = {}
        for w in worst: lowc.setdefault(w[0], 0); lowc[w[0]] += 1
        f.write(f'per-sub-class minimum joint bound histogram: {dict(sorted(lowc.items()))}\n')
    print(open('/mnt/project-files/carryjump371/raw/E1_lift.txt').read())
