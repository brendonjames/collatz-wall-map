"""Build 283 E2: convergent decoupling lemma and the multi-scale top-trit sieve on #406."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cf283 import exact_cf, trits
from mpmath import mp, mpf, log, floor, power
out = []
def log_(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
a, P, Q = exact_cf(130000)
conv = list(zip(P, Q))
def inC3(x): return all(t < 2 for t in trits(x))
log_('# E2.1 decoupling lemma (PROVED: uniqueness of division by 3^p)')
log_('  even K: 2^(q+r) = 2^r * 3^p + 2^r d  with 0 < 2^r d < 3^p  =>  trits >= p are those of 2^r, trits < p are those of 2^r d.')
log_('  odd  K: 2^(q+r) = (2^r - 1) * 3^p + (3^p - 2^r d)  with 0 < 2^r d <= 3^p  =>  upper block 2^r - 1, lower block 3^p - 2^r d.')
for k in range(2, 13):
    p, q = conv[k]; d = (1 << q) - 3**p
    rows = []; r = 0
    while True:
        if d > 0 and (1 << r) * d >= 3**p: break
        if d < 0 and (1 << r) * (-d) > 3**p: break
        n = q + r; x = 1 << n; t = trits(x)
        if d > 0:
            up, lo = 1 << r, (1 << r) * d
        else:
            up, lo = (1 << r) - 1, 3**p - (1 << r) * (-d)
        tu, tl = trits(up), trits(lo)
        assert t[p:] == tu and t[:p] == tl + [0] * (p - len(tl))          # the split, exactly
        alive = inC3(x)
        assert alive == (inC3(up) and inC3(lo))
        why = 'ALIVE' if alive else ('upper block' if not inC3(up) else 'lower block')
        rows.append(f'r={r}:{why}')
        r += 1
    log_(f'  K={k:2d} ({"even" if d > 0 else "odd "}, q={q}): window r = 0..{r-1}: ' + ', '.join(rows))
log_('  -> only n = 2 and n = 8 survive any window; inside every even window the upper block 2^r must itself be in C3 (r in {0,2,8}),')
log_('     and in every odd window the lower block 3^p - 2^r|d| starts with the 2-run of P0.1b.')
log_('  window sizes ~ log2(q_(K+1)): the windows cover a vanishing share of n (about log2 q_(K+1) values per convergent).')

log_('# E2.2 the decoupling lemma IS the top-trit sieve: upper block = floor(2^n / 3^p) = the top trits of 2^n')
log_('  Multi-scale sieve: keep n only if the top j trits of 2^n are all 0/1. Measured on n in [9, 100000] vs exact log-measure.')
mp.dps = 60
th = log(2) / log(3)
J = 14
def topj(n, j):
    f = n * th; fr = f - floor(f)
    m = power(3, fr)           # mantissa in [1,3): 2^n = m * 3^d
    v = int(floor(m * mpf(3)**(j - 1)))
    return v
# exact cross-check for n <= 3000
for n in range(9, 3001):
    x = 1 << n; t = trits(x)
    for j in (1, 5, 10):
        if len(t) >= j:
            v = 0
            for tt in reversed(t[-j:]): v = 3*v + tt
            v2 = topj(n, j)
            assert v == v2, (n, j)
log_('  top-trit extraction cross-checked against exact integers for n <= 3000, j = 1, 5, 10.')
surv = [0] * (J + 1); N0, N1 = 9, 100000
for n in range(N0, N1 + 1):
    v = topj(n, J); s = 0
    tt = trits(v)[::-1]                    # top J trits, MSB first
    for j in range(1, J + 1):
        if tt[j - 1] == 2: break
        surv[j] += 1
def logmeasure(j):
    # mantissa intervals [v, v+1)/3^(j-1) with v having j trits in {0,1}, top trit 1
    tot = 0.0
    for b in range(2**(j - 1)):
        v = 3**(j - 1) + int(bin(b)[2:].zfill(j - 1) if j > 1 else '0', 3) if j > 1 else 1
        tot += math.log((v + 1) / v, 3)
    return tot
tot = N1 - N0 + 1
for j in range(1, J + 1):
    lm = logmeasure(j)
    log_(f'   top {j:2d} trits in {{0,1}}: survivors {surv[j]:6d} / {tot} = {surv[j]/tot:.5f}   exact log-measure {lm:.5f}   (2/3)^j-scale ratio {lm/(2/3)**j:.4f}')
log_('  The surviving share falls like (2/3)^j: every extra trit read costs a factor 2/3. Killing every n <= N needs j ~ log3 N,')
log_('  which is the standing count 2N^(log3 2) again. The convergent windows add nothing beyond reading top trits.')
open(os.path.join(os.path.dirname(__file__), '..', 'raw', 'E2.txt'), 'w').write('\n'.join(out) + '\n')
