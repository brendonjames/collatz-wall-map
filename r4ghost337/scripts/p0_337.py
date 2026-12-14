"""Build 337 P0: (P0.1) 2-adic parity/valuation lemma + exact mod 2^16 table;  (P0.2) 3-adic root theorem + 100 planted recoveries.
Ghost:  2^9 (2^a - 1) = 3^a3 (3^c1 - 1) + 3^a4 (3^c2 - 1),  7 <= a3 < b3 = a3 + c1 < a4 < T = a4 + c2,  a = n - 8 >= 1."""
import sys, time, random
import numpy as np
sys.path.insert(0, '/mnt/project-files/r4ghost337/scripts')
from lib337 import dlog2_mod3k, _v
out = []
def say(*a):
    s = ' '.join(map(str, a)); print(s, flush=True); out.append(s)
t0 = time.time()
say('== P0.1  two-adic parity and valuation lemma ==')
# (a) v2(3^c - 1) = 1 (c odd), 2 + v2(c) (c even): exact check c <= 4000
bad = [c for c in range(1, 4001) if _v(3 ** c - 1, 2) != (1 if c % 2 else 2 + _v(c, 2))]
say(f'(a) v2(3^c - 1) = 1 for c odd and 2 + v2(c) for c even: checked exactly for c = 1..4000, failures {len(bad)}')
# (b) G1: a even, so 2^a - 1 odd, so v2(LHS) = 9 exactly. Opposite parities: v2(RHS) = 1.
say('(b) G1 gives 2*3^(a3-1) | a, so a is even and >= 1458; v2(2^9 (2^a - 1)) = 9 exactly; RHS = 2^(a+9) - 512 = -512 mod 2^(a+9), a + 9 >= 1467.')
say('    c1, c2 of opposite parity: one pair has v2 = 1, the other v2 >= 3, so v2(RHS) = 1 != 9. DEAD (PROVED).')
# (c) exact table mod 2^16 over exponents mod 2^14 (3 has order 2^14 mod 2^16), grouped by (v2 c1, v2 c2) classes
MOD = 1 << 16; PER = 1 << 14
p3 = np.array([pow(3, x, MOD) for x in range(PER)], dtype=np.int64)
def cls(c): return 14 if c == 0 else min(_v(c, 2), 14)   # c mod 2^14; class 14 = c = 0 mod 2^14 (pair vanishes mod 2^16)
D = np.zeros((15, MOD), dtype=np.int64)
for c in range(PER):
    vals = (p3 * ((int(p3[c]) - 1) % MOD)) % MOD
    D[cls(c)] += np.bincount(vals, minlength=MOD)
tgt = (-512) % MOD
idx = (tgt - np.arange(MOD)) % MOD
tot = 0; rows = []
for k1 in range(15):
    for k2 in range(15):
        s = int((D[k1] * D[k2][idx]).sum())
        if s: rows.append((k1, k2, s)); tot += s
say(f'(c) exact count of (a3, c1, a4, c2) mod 2^14 with 3^a3(3^c1 - 1) + 3^a4(3^c2 - 1) = -512 mod 2^16: {tot} of 2^56 = density {tot / 2**56 * 2**16:.4f} x 2^-16')
say('    surviving (v2 c1, v2 c2) classes, with v2 written "odd" for odd c and 14 meaning c = 0 mod 2^14:')
def nm(k): return 'odd' if k == 0 else str(k)
for k1, k2, s in rows:
    say(f'      v2(c1) {nm(k1):>3}  v2(c2) {nm(k2):>3}  :  {s}  ({s / tot:.4f} of survivors)')
# brief's branch claims, checked against the table
opp = sum(s for k1, k2, s in rows if (k1 == 0) != (k2 == 0))
unequal_even = [(k1, k2) for k1, k2, s in rows if k1 and k2 and k1 != k2]
say(f'    opposite-parity survivors: {opp}   (lemma says 0)')
say(f'    both even, unequal v2: classes {sorted(set(unequal_even))}  (lemma: min(v2 c1, v2 c2) = 7 exactly)')
eq_even = sorted(set(k1 for k1, k2, s in rows if k1 and k1 == k2))
say(f'    both even, equal v2 = j: j in {eq_even}  (sum of two v2 = 2 + j terms can reach v2 = 9 only if j <= 6)')
say(f'    both odd: {sum(s for k1,k2,s in rows if k1 == 0 and k2 == 0)} survivors')
say(f'[{time.time() - t0:.1f}s]')
say('')
say('== P0.2  three-adic root theorem ==')
say('Claim: for 7 <= a3 < b3, h := 1 + (3^b3 - 3^a3)/512 lies in 1 + 3^a3 Z3 with v3(h - 1) = a3 exactly; it has a unique exponent')
say('alpha(a3, b3) in Z3-with-parity, alpha in 2*3^(a3-1)*Z3 (v3 = a3 - 1 exactly), and every ghost solution with fourth boundary a4 has')
say('a = alpha(a3, b3) mod 2*3^(a4-1), because mod 3^a4 the ghost reads 512 * 2^a = 512 + 3^b3 - 3^a3.')
random.seed(337); ok = 0; t1 = time.time(); worst = 0
for i in range(100):
    a3 = random.randint(7, 40); b3 = a3 + random.randint(1, 60); a4 = b3 + random.randint(1, 80)
    t = random.choice([x for x in range(1, 10 ** 6) if x % 3][:5000]) if False else random.randrange(1, 10 ** 12)
    while t % 3 == 0: t += 1
    a = 2 * 3 ** (a3 - 1) * t
    # plant: replace the constant 512 by X with X (2^a - 1) = 3^b3 - 3^a3 mod 3^a4  (X determined mod 3^(a4 - a3))
    Dp = (3 ** b3 - 3 ** a3) // 3 ** a3; up = (pow(2, a, 3 ** (a4 + a3)) - 1) // 3 ** a3
    X = Dp * pow(up, -1, 3 ** (a4 - a3)) % 3 ** (a4 - a3)
    assert (X * (pow(2, a, 3 ** a4) - 1) - (3 ** b3 - 3 ** a3)) % 3 ** a4 == 0
    s = time.time()
    tgt = (1 + (3 ** b3 - 3 ** a3) * pow(X, -1, 3 ** a4)) % 3 ** a4
    r = dlog2_mod3k(tgt, a4)
    worst = max(worst, time.time() - s)
    if r == a % (2 * 3 ** (a4 - 1)) and _v(r, 3) == a3 - 1 and r % 2 == 0: ok += 1
say(f'planted 100 (a3, b3, a4, a) with a up to 2*3^39*10^12: exact recovery of a mod 2*3^(a4-1) and v3 = a3 - 1: {ok}/100; slowest {worst*1000:.2f} ms; total {time.time()-t1:.2f}s')
# the real alpha for small pairs: depth check
for a3, b3 in [(7, 8), (7, 9), (8, 10), (12, 30)]:
    r = dlog2_mod3k((1 + (3 ** b3 - 3 ** a3) * pow(512, -1, 3 ** 60)) % 3 ** 60, 60)
    say(f'  alpha({a3},{b3}) mod 2*3^59 = {r}  v3 = {_v(r, 3)} (expect {a3 - 1}), parity even: {r % 2 == 0}')
open('/mnt/project-files/r4ghost337/raw/P0.txt', 'w').write('\n'.join(out) + '\n')
