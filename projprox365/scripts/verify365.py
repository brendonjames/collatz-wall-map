# Build 365: exact checks on the greedy witnesses.
#  (1) all 2^(w+1) - 2 proper nonempty subsets of {X_0..X_(w-1), -X_sum} have nonzero sum (brute force, w <= 20)
#  (2) the divisor-proximity identity m_S = (w+1)h and m_S + h_K = +1*h, exactly (p0_365.check)
#  (3) negative control: a point with a non-{2,3}-unit coordinate breaks the identity
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p0_365 import check
from witness365 import decompose
out = []; bad = 0
def say(s): out.append(s); print(s, flush=True)
for n in (10, 20, 30, 50, 60, 80, 100):
    T = decompose(n); X = [t[0] for t in T]; w = len(X)
    vals = X + [-(2 ** n)]; m = len(vals)
    if m <= 21:
        zero = 0
        for mask in range(1, (1 << m) - 1):
            s = 0
            for i in range(m):
                if mask >> i & 1: s += vals[i]
            if s == 0: zero += 1
        say(f'n = {n}: w = {w}; vanishing proper subsums among {2 ** m - 2}: {zero}')
        bad += zero
    r = check(X, 2 ** n); ok = r['m_is_wplus1_h'] and r['lhs_is_h'] and r['n2_is_1'] and r['n3_is_1']; bad += not ok
    say(f'   identity: ||X||_2 = ||X||_3 = 1, m_S = (w+1)h, m_S + h_K = +1*h exactly: {ok}')
for n in (500, 2000, 10000):
    T = decompose(n); X = [t[0] for t in T]
    r = check(X, 2 ** n); ok = r['m_is_wplus1_h'] and r['lhs_is_h']; bad += not ok
    say(f'n = {n}: w = {len(X)}; identity m_S + h_K = +1*h exactly: {ok}')
# negative control: 1 + 2 + 5 = 8 (5 is not a {2,3}-unit): proximity at 5 is not captured by S, identity must fail
r = check([1, 2, 5], 8); say(f'negative control 1 + 2 + 5 = 8: identity holds? {r["lhs_is_h"]} (must be False)'); bad += r['lhs_is_h']
say(f'TOTAL errors: {bad}')
open('/mnt/project-files/projprox365/raw/E1_verify.txt', 'w').write('\n'.join(out) + '\n')
