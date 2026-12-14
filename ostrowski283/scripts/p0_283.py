"""Build 283 P0: exact continued fraction of log_3 2, convergent signs, digit runs; non-degeneracy."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cf283 import *
from mpmath import mp, log, mpf, floor
out = []
def log_(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
mp.dps = 400
th = log(2) / log(3)
# float-free reference CF from 400-digit theta
x = th; ref = []
for _ in range(30):
    ai = int(floor(x)); ref.append(ai); x = 1 / (x - ai)
a, P, Q = exact_cf(200000)
log_('# P0.1 continued fraction of log_3 2')
log_(f'  exact (integer comparisons 3^p vs 2^q only, q <= 200,000): a = {a}')
log_(f'  400-digit reference: a = {ref[:22]}')
assert a == ref[:len(a)]
# extend convergents with the reference quotients (and check the sign law exactly while q is small enough)
p0, q0, p1, q1 = 0, 1, 1, 1; conv = [(0, 1), (1, 1)]
for k in range(2, 22):
    p0, q0, p1, q1 = p1, q1, ref[k]*p1 + p0, ref[k]*q1 + q0; conv.append((p1, q1))
for k, (p, q) in enumerate(conv):
    assert q > 10**6 or (k % 2 == 0) == below(p, q)
    if k >= 1: assert abs(conv[k][0]*conv[k-1][1] - conv[k-1][0]*conv[k][1]) == 1
log_('  k : a_k : p_k/q_k : side (exact) for k <= 21; side checked by 3^p vs 2^q for q <= 10^6')
for k, (p, q) in enumerate(conv):
    side = ('2^q > 3^p (below)' if k % 2 == 0 else '2^q < 3^p (above)') + (' [exact]' if q <= 10**6 else ' [alternation]')
    log_(f'   k={k:2d} a_k={ref[k]:3d}  {p}/{q}  {side}')
i23 = ref.index(23); i55 = ref.index(55)
log_(f'  a = 23 sits at index {i23} (so q_{i23} = {conv[i23][1]} = 23*q_{i23-1} + q_{i23-2}); the near-miss it makes is at q_{i23-1} = {conv[i23-1][1]}')
log_(f'  a = 55 sits at index {i55}: q_{i55} = {conv[i55][1]}; its near-miss is at q_{i55-1} = {conv[i55-1][1]}')
log_(f'  2^8 - 3^5 = {2**8 - 3**5}')

log_('# P0.1b top-of-number structure at each convergent, exact')
log_('  odd k (3^p > 2^q): 2^q = 3^p - d; trits of 2^q below p are 2 - trits(d-1): leading 2-run = p - len3(d-1)')
log_('  even k (2^q > 3^p): 2^q = 3^p + d; top trit 1 at p, then zeros: zero-desert = p - len3(d)')
for k in range(2, 13):
    p, q = conv[k]; d = (1 << q) - 3**p; t = trits(1 << q)
    if d < 0:
        run = 0
        for j in range(len(t) - 1, -1, -1):
            if t[j] == 2: run += 1
            else: break
        assert len(t) == p and run == p - len(trits(-d - 1))
        pred = math.log(conv[k+1][1] / math.log(3), 3)
        log_(f'   k={k:2d} q={q:6d} p={p:6d}: 2^q < 3^p, top trit at {p-1} is 2, leading run of 2s = {run}  (log3(q_(k+1)/ln3) = {pred:.2f})')
    else:
        z = 0
        for j in range(len(t) - 2, -1, -1):
            if t[j] == 0: z += 1
            else: break
        assert len(t) == p + 1 and t[-1] == 1 and z == p - len(trits(d))
        pred = math.log(conv[k+1][1] / math.log(3), 3)
        log_(f'   k={k:2d} q={q:6d} p={p:6d}: 2^q > 3^p, top trit 1 at {p}, then zero-desert of {z} trits  (log3(q_(k+1)/ln3) = {pred:.2f}); d/3^p = {d/3**p:.3e}')
p, q = 41, 65; d = 2**65 - 3**41
log_(f'  brief check k=6: delta/3^41 = {d/3**41:.5f} (brief: 0.0258); log3(delta) = {math.log(d,3):.2f}; zero trits at positions {[j for j in range(len(trits(2**65))-1) if j >= len(trits(d))]}')
log_('  every odd k >= 3 has 2^q/3^p in (2/3, 1): checked k = 3, 5, 7, 9, 11 above (top trit 2).')

log_('# P0.2 non-degeneracy of 2^n - sum 3^(a_i) = 0  (PROVED, 4 lines)')
log_('  A vanishing proper subsum Z would leave its complement Z\' vanishing too. One of Z, Z\' omits the term 2^n,')
log_('  so it is a nonempty sum of terms -3^(a_i), all negative: never 0. Contradiction. The terms also have gcd 1 (3^0 = 1 is one of them).')
open(os.path.join(os.path.dirname(__file__), '..', 'raw', 'P0.txt'), 'w').write('\n'.join(out) + '\n')
