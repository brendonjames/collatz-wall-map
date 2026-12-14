"""Build 282 E3.1: cross-verify the sumset engine against Build 281's pinsieve281 (w = 4, w = 6, planted controls)."""
import sys, os, time, itertools, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', '..', 'emptycell281', 'scripts'))
from sieve282 import Engine, patterns
import pinsieve281, verify_w6
out = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
t0 = time.time()
log('# E3.1a the 19 rows of the W6 certificate: new engine vs pinsieve281 vs verify_w6')
for k, E, P, J in verify_w6.CERT:
    K = 1 + sum(3**e for e in E); r = 5 - len(E)
    e = Engine(P, J, k); old = pinsieve281.Sieve(P, J, k)
    assert e.targets(K) == old.targets(K) and e.L == old.L and e.M == old.M
    a = e.alive(K, r)
    log(f'  level {k} {str(E):16s} free {r} primes {P} J={J} M={e.M} |A|={len(e.A)}: reachable targets {a}  (281: {old.count(K, r)})')
    assert a == 0
log('  all 19 rows dead in the new engine too; targets, L and M identical to pinsieve281 row by row.')

log('# E3.1b pattern-by-pattern agreement on full runs (w = 4, 6, 8 shallow levels), every (pattern, primes, J) where 281 can answer')
tests = 0; mism = 0
menus = {2: [([5, 73], 4), ([7, 73], 3), ([5, 7, 13, 73], 8), ([5, 7, 13, 73], 9), ([13, 73], 5)],
         5: [([13], 0), ([73], 3), ([5], 3), ([3889], 0), ([109, 3889], 0), ([13, 109, 3889], 0), ([7, 73, 163], 4), ([13, 73], 4)],
         6: [([487, 13], 0), ([487, 37, 163], 3), ([487, 13, 73], 0)]}
for w in (4, 6, 8):
    alive = [()]; prev = 0
    for k in (2, 5, 6):
        nxt = []
        for E in alive:
            for F in patterns(w, k, E, prev + 1):
                K = 1 + sum(3**e for e in F); r = w - 1 - len(F); dead = False
                for P, J in menus[k]:
                    e = Engine(P, J, k)
                    if not e.feasible(r): continue
                    a = e.alive(K, r)
                    old = pinsieve281.Sieve(P, J, k)
                    if old.M <= 4 * 10**7 or r <= 3:
                        b = old.count(K, r); tests += 1
                        if (a > 0) != (b > 0): mism += 1; log('  MISMATCH', w, k, F, P, J, a, b)
                    if a == 0: dead = True; break
                if not dead: nxt.append(F)
        log(f'  w={w} level {k}: alive {len(nxt)} {nxt[:12]}')
        alive = nxt; prev = k
log(f'  {tests} (pattern, primes, J) verdicts compared with pinsieve281: {mism} mismatches')
assert mism == 0

log('# E3.1c weight-4 control through the new engine only (moduli kept bitset-sized)')
for J in (8, 9):
    alive = [()]; prev = 0
    sched = [(2, [5, 7, 13, 73], J), (5, [73, 3889], J), (6, [487, 13], J), (6, [487, 13, 73], J)]
    for (k, P, JJ) in sched:
        e = Engine(P, JJ, k); nxt = []
        for E in alive:
            for F in patterns(4, k, E, prev + 1):
                K = 1 + sum(3**x for x in F)
                if e.alive(K, 3 - len(F)): nxt.append(F)
        log(f'  J={J} level {k} primes {P} M={e.M}: alive {nxt}')
        alive = nxt; prev = k
    if J == 8: assert (1, 2, 5) in alive
    if J == 9: assert alive == []
log('  J = 8 keeps exactly the true solution 2^8 = 1+3+9+243 alive; J = 9 kills everything. Same as Build 281.')

log('# E3.1d planted solutions c*2^n = 1 + (w-1) distinct powers of 3, w = 6 and 8: must never die')
def ones(x):
    t = []; i = 0
    while x:
        d = x % 3
        if d == 2: return None
        if d == 1: t.append(i)
        x //= 3; i += 1
    return t
cnt = {6: 0, 8: 0}; checks = 0
tests_menu = [(2, [5, 73], 4), (2, [7, 73], 3), (5, [13, 109, 3889], 0), (5, [73], 4), (5, [3889], 0), (6, [487, 37, 163], 3), (6, [487, 13], 0), (8, [17497, 13], 0)]
for c in range(1, 60000, 2):
    if c % 3 == 0: continue
    for n in range(4, 34):
        o = ones(c * 2**n)
        if o and len(o) in (6, 8) and o[0] == 0:
            w = len(o); A = o[1:]; cnt[w] += 1
            for (k, P, J) in tests_menu:
                if J > n: continue
                E = tuple(a for a in A if a <= k)
                e = Engine(P, J, k, c=c)
                if not e.feasible(w - 1 - len(E)): continue
                assert e.alive(1 + sum(3**x for x in E), w - 1 - len(E)) > 0, (c, n, A, k, P, J)
                checks += 1
log(f'  {cnt[6]} weight-6 and {cnt[8]} weight-8 planted solutions (c < 60000, n < 34), {checks} engine tests: every one survives.')
log(f'  time {time.time()-t0:.0f}s')
open(os.path.join(HERE, '..', 'raw', 'E3_verify.txt'), 'w').write('\n'.join(out) + '\n')
