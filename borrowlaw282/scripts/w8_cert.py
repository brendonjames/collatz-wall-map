"""Build 282 E3.3: the weight-8 certificate, checked four ways.
 1. coverage: the 12 patterns partition every exponent set;
 2. every row re-run from scratch; rows small enough also re-run through Build 281's pinsieve281 (independent code);
 3. the big tail row re-run with the two keys swapped and a different meet-in-the-middle split;
 4. planted-solution control: weight-8 solutions of c*2^n = 1 + seven powers of 3 survive their rows (both engines);
 5. brute force n <= 3000."""
import sys, os, time, itertools, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', '..', 'emptycell281', 'scripts'))
from sieve282 import Engine, BigEngine, alive_peel
import pinsieve281
out = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
t0 = time.time()
SMALL = [  # (level k, pattern E, primes, J)  -- from raw/w8_run_driver.txt (driver run), pruned
    (2, (), [5, 7, 13, 73], 0), (2, (1,), [5, 7, 13, 19, 37, 73], 3),
    (4, (2,), [13, 109, 433, 3889], 0), (4, (2, 4), [7, 13], 3), (4, (2, 3), [13, 109, 433, 3889], 0), (4, (2, 3, 4), [7, 13], 3),
    (4, (1, 2, 3), [13, 109, 433, 3889], 0), (4, (1, 2, 3, 4), [13, 109, 433, 3889], 0), (4, (1, 2, 4), [13, 109, 433, 3889], 0),
    (5, (1, 2, 5), [5, 7, 13, 19, 37, 73], 3), (6, (1, 2, 6), [5, 7, 13, 19, 37, 73], 3)]
TAIL = (6, (1, 2), [3889, 1297, 163, 109, 37, 7, 5], [139969, 487, 433, 73, 19, 13], 4)
W = 8
log('# coverage')
rows = [(k, E) for k, E, P, J in SMALL] + [(TAIL[0], TAIL[1])]
for N in (14, 16):
    for A in itertools.combinations(range(1, N + 1), W - 1):
        hits = sum(1 for k, E in rows if tuple(a for a in A if a <= k) == E)
        assert hits == 1, (A, hits)
log('  every 7-subset of {1..16} matches exactly one of the 12 rows: the rows partition all exponent sets.')
log('# small rows: sumset engine and pinsieve281')
for k, E, P, J in SMALL:
    K = 1 + sum(3**e for e in E); r = W - 1 - len(E)
    e = Engine(P, J, k); a = e.alive(K, r)
    old = pinsieve281.Sieve(P, J, k)
    b = old.count(K, r) if (old.M <= 4 * 10**7 or r <= 3) else 'n/a'
    if b == 'n/a' and r == 4 and not old.big: b = old.count(K, r)
    log(f'  level {k} {str(E):14s} free {r} primes {P} J={J} L={e.L} M={e.M}: reachable {a}; pinsieve281: {b}')
    assert a == 0 and b in (0, 'n/a')
log('# the tail row (level 6, pattern {1,2}, five free exponents)')
k, E, P1, P2, J = TAIL; K = 1 + sum(3**e for e in E)
be = BigEngine(P1, P2, J, k)
log(f'  primes {sorted(P1 + P2)}, J={J}, L={be.L}, modulus ~2^{(be.M1 * be.M2).bit_length()}, targets {len(be.targets(K))}')
n1, w1 = alive_peel(be, K, 5); log(f'  run A (keys as given, peel 1 + 2|2): reachable targets {n1}')
be2 = BigEngine([139969, 3889, 13, 19, 37], [1297, 487, 163, 433, 109, 73, 7, 5], J, k)
n2, w2 = alive_peel(be2, K, 5); log(f'  run B (primes re-split between the keys {be2.E1.key[0]} | {be2.E2.key[0]}): reachable targets {n2}')
assert n1 == 0 and n2 == 0
log('# planted control: c*2^n = 1 + seven distinct powers of 3 must survive the row it falls in')
def ones(x):
    t = []; i = 0
    while x:
        d = x % 3
        if d == 2: return None
        if d == 1: t.append(i)
        x //= 3; i += 1
    return t
planted = []
for c in range(1, 400000, 2):
    if c % 3 == 0: continue
    for n in range(4, 40):
        o = ones(c * 2**n)
        if o and len(o) == 8 and o[0] == 0: planted.append((c, n, tuple(o[1:])))
used = {}; ntest = 0
for c, n, A in planted:
    for k, E in rows:
        if tuple(a for a in A if a <= k) != E: continue
        if (k, E) == (TAIL[0], TAIL[1]):
            if n < TAIL[4] or used.get('tail', 0) >= 6: break
            used['tail'] = used.get('tail', 0) + 1
            bc = BigEngine(TAIL[2], TAIL[3], TAIL[4], k, c=c)
            h, wt = alive_peel(bc, 1 + sum(3**e for e in E), 5)
            assert h > 0, (c, n, A); ntest += 1
            log(f'   planted tail case c={c} n={n} exps={A}: survives ({h} target(s)); witness residues {wt[0][1]}')
        else:
            k_, E_, P, J = next(x for x in SMALL if (x[0], x[1]) == (k, E))
            if n < J or used.get((k, E), 0) >= 6: break
            used[(k, E)] = used.get((k, E), 0) + 1
            assert Engine(P, J, k, c=c).alive(1 + sum(3**e for e in E), W - 1 - len(E)) > 0, (c, n, A); ntest += 1
        break
log(f'  {len(planted)} planted weight-8 solutions (c < 4e5, n < 40); {ntest} row tests run, {len(used)} of 12 rows exercised: every one survives.')
log('# brute force')
for n in range(0, 3001):
    x = 2**n; ok = True
    while x:
        if x % 3 == 2: ok = False; break
        x //= 3
    if ok: assert n in (0, 2, 8)
log('  2^n has only trits 0,1 for n <= 3000 exactly at n = 0, 2, 8 (weights 1, 2, 4).')
log(f'THEOREM W8: no 2^n equals 1 + seven distinct powers of 3 (rows need n >= 4; smaller n are covered by brute force). time {time.time()-t0:.0f}s')
open(os.path.join(HERE, '..', 'raw', 'W8_cert.txt'), 'w').write('\n'.join(out) + '\n')
