# Build 462 P0: exact structure facts for the door hunt and the tie seam.
# usage: python3 -I -B p0_462.py OUT
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as F
from mpmath import mp, mpf, log
mp.dps = 50
OUT = sys.argv[1]; out = []
def say(s): out.append(s); print(s, flush=True)
L = log(3) / log(2)
def nxt(x):
    y = 3 * x + 1
    while y % 2 == 0: y //= 2
    return y
# A. doors: the last odd value before 1 satisfies 3v + 1 = 2^K, so K even and v = (4^k - 1)/3; v = 1 + 4 + ... + 4^(k-1) = k mod 3
doors = [(k, (4 ** k - 1) // 3) for k in range(1, 16)]
okA = all(v % 3 == k % 3 for k, v in doors)
say('P0.A doors v_k = (4^k - 1)/3 = 1 + 4 + ... + 4^(k-1) = k (mod 3): ' + str(okA))
say('   doors that are multiples of 3 (k = 0 mod 3) have NO odd predecessor (3x + 1 is never a multiple of 3), so they are leaves: '
    + str([v for k, v in doors if k % 3 == 0][:4]) + '  [PROVED]')
say('   so 87381 = v_9 is a dead door: only the seeds 87381 * 2^j land through it; the live doors above 5461 are 21845 (k=8), 349525 (k=10), 1398101 (k=11), 22369621 (k=13), ...')
# brute check: last odd value before 1 is always a door, for odd x < 2*10^5
bad = 0
for x in range(3, 200001, 2):
    v = x
    while nxt(v) != 1: v = nxt(v)
    t = 3 * v + 1
    if t & (t - 1) or (t.bit_length() - 1) % 2: bad += 1
say(f'   brute check odd x < 2*10^5: the last odd value before 1 is always (4^k - 1)/3: {bad == 0}')
# B. 3-smooth seeds never use a k = 0 mod 3 door, and never start on a door
say('P0.B a seed 3^b (b >= 1) can only use a dead door if 3^b is itself that door: 3^(b+1) + 1 = 4^k has no solution with b >= 1 '
    '(mod 8: 3^(b+1) + 1 is 4 or 2, never 0 for k >= 2; k = 1 gives b = 0)  [PROVED]: ' + str(all((3 ** (b + 1) + 1) % 8 in (2, 4) for b in range(1, 200))))
# C. predecessors of 5461 and of 21845: x = (v * 2^j - 1)/3 needs v * 2^j = 1 mod 3
def preds(v, J=12):
    return [((v << j) - 1) // 3 for j in range(1, J + 1) if ((v << j) - 1) % 3 == 0]
for v in (341, 5461, 21845):
    ps = preds(v)
    say(f'P0.C predecessors of {v}: ' + ', '.join(f'{p}{"(leaf)" if p % 3 == 0 else ""}' for p in ps[:6]))
# every orbit entering 5461 from above passes one of its predecessors; the smallest live one is 29125
say('   so every seed x != 5461 using the 5461 door passes a predecessor p in {7281, 29125, 116501, ...} = (5461 * 4^j - 1)/3 and pays at least (1 + 1/16383)(1 + 1/(3p)); the door fee 1/16383 is the only forced charge, the next one can be made as small as we like by entering high  [PROVED]')
# D. drift budgets of the rungs n = 306 + 665 j, and which doors they can afford
say('P0.D rungs (n, K) = (306 + 665 j, 485 + 1054 j): P - 1 = 2^eps - 1 against the door cost 1/(4^k - 1)')
for j in range(0, 26):
    n, K = 306 + 665 * j, 485 + 1054 * j
    e = K - n * L; Pm1 = mpf(2) ** e - 1
    if e <= 0:
        say(f'   j={j} ({n},{K}) eps {mp.nstr(e, 6)} <= 0: not a landing (P < 1 impossible)'); continue
    afford = [v for k, v in doors if k % 3 and k >= 2 and mpf(1) / (4 ** k - 1) < Pm1]
    rest5461 = (mpf(2) ** e) / (1 + mpf(1) / 16383) - 1
    if j < 6 or j % 4 == 0 or j > 20:
        say(f'   j={j} ({n},{K}) P-1 {mp.nstr(Pm1, 6)} rest after 341: {mp.nstr((mpf(2) ** e) / (1 + mpf(1) / 1023) - 1, 4)}, after 5461: {mp.nstr(rest5461, 4)}; smallest affordable live door {afford[0] if afford else None}')
# E. tie seam algebra
def dlet(z):
    r = (-z) % 8
    return r - 8 if r > 4 else r
def f(z): return (9 * z + dlet(z)) // 8
inc = all(f(z + 1) > f(z) for z in range(-5000, 5000))
say('P0.E twin map f(z) = (9z + d)/8 is strictly increasing on the integers (9z + d ranges over a window of width 7 < 9): ' + str(inc) + '  [PROVED]')
say('   so the gap e_t = f^t(z0 + 1) - f^t(z0) is the gap between CONSECUTIVE elements of the set f^t(Z) at position z0  [PROVED]')
img = sorted({f(z) % 9 for z in range(-9 * 8 * 50, 9 * 8 * 50)})
say(f'   image residues mod 9: {img}; missing: {[r for r in range(9) if r not in img]}  (9a = 8 f - d, d in {{-3..4}} covers 8 of the 9 classes)  [PROVED]')
def dens(t, R):
    S = set(range(-R, R));
    for _ in range(t): S = {f(z) for z in S}
    lo, hi = -R // 2, R // 2
    return sum(1 for z in S if lo <= z < hi) / (hi - lo)
say('   density of f^t(Z) (measured in a central window): ' + ', '.join(f't={t}: {dens(t, 200000):.5f} vs (8/9)^t = {(8 / 9) ** t:.5f}' for t in (1, 2, 3, 5)))
mir = all(f(-z - 1) == -f(z) - 1 for z in range(-20000, 20000))
say('P0.F mirror: f(-z - 1) = -f(z) - 1 for every integer z (d(-z - 1) = 1 - d(z) stays in {-3..4}): ' + str(mir) + '  [PROVED]')
say('   so the pair (z0, z0 + 1) and the pair (-z0 - 2, -z0 - 1) have the same gap sequence: a tail of 0s and a tail of 7s are exact mirror twins')
open(OUT, 'w').write('\n'.join(out) + '\n')
