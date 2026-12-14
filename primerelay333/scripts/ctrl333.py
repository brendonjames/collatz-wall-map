#!/usr/bin/env python3
"""Build 333 lethal controls: every engine must KEEP a planted solution, and the commensurable base 4 must stay infinite."""
import sys
sys.set_int_max_str_digits(0)
sys.path.insert(0, '/mnt/project-files/primerelay333/scripts')
from math import gcd
out = []; P = out.append
# 1. expsolve on planted large solutions
from expsolve333 import expsolve
for (A, C, B, q, want) in [(1, 3 ** 40 - 2 ** 50, 1, 3, (50, 40)), (1, 7 * 5 ** 30 - 2 ** 60, 7, 5, (60, 30)), (7, 11 * 3 ** 33 - 7 * 2 ** 70, 11, 3, (70, 33))]:
    s, c = expsolve(A, C, B, q)
    ok = (want in s) or (not c['closed'])
    P(f"C1 expsolve planted {A}*2^k + C = {B}*{q}^v with (k, v) = {want} beyond the small-k/small-v ranges: sieve closed = {c['closed']} (k classes left {c['k_left']}, v classes left {c['v_left']}) -> {'KEPT (the sieve refuses to close over a real solution)' if ok else 'LOST (FAIL)'}")
# 2. jbound on a planted three-bit identity with j >= 18 (offset E)
import jbound333 as JB
for (i, j, k, a, b) in [(1, 25, 40, 6, 30), (2, 19, 33, 9, 21), (1, 40, 41, 0, 26)]:
    E = 2 ** i + 2 ** j + 2 ** k - 3 ** a - 3 ** b
    surv, killer, n = JB.sweep(E=E, only=(i, a))
    ok = False
    for (ii, aa, L, nj, npairs, st) in surv:
        if (j % L) in st and ((k - j) % L) in st[j % L]: ok = True
    P(f"C2 jbound planted (i,j,k,a,b) = {(i, j, k, a, b)} via offset E: cell survives with the planted (j, k-j) -> {'KEPT' if ok else 'LOST (FAIL)'}")
# 3. abound on a planted large a (fake bottom constant C)
import importlib.util
spec = importlib.util.spec_from_file_location('ab', '/mnt/project-files/primerelay333/scripts/abound333.py')
src = open('/mnt/project-files/primerelay333/scripts/abound333.py').read().split('allsol = set()')[0]
ns = {}; exec(compile(src, 'abound_head', 'exec'), ns)
for (a, b, k) in [(8, 20, 30), (11, 13, 50), (6, 40, 64)]:
    C = 3 ** a + 3 ** b - 2 ** k
    r = ns['pairs_alive'](C)
    P(f"C3 abound planted C = 3^{a} + 3^{b} - 2^{k} (a = {a} >= 6): {'KEPT (no prime kills it)' if r is None else 'LOST at p=' + str(r) + ' (FAIL)'}")
# 4. lens on a planted base-5 {0,1} value of weight 5 at m = 777
from lensB5_333 import lens
m = 777; N = 5 ** 3 + 5 ** 40 + 5 ** 100 + 5 ** 200 + 5 ** 300; E = 1 + 2 ** m - N
w, M, sols, longest = lens(0, 5, 18, E)
P(f"C4 lens planted 1 + 2^777 - E = 5^3 + 5^40 + 5^100 + 5^200 + 5^300: solutions {sols} -> {'KEPT' if any(s[0] == 777 for s in sols) else 'LOST (FAIL)'}")
# 5. commensurable base 4
def inC(n, q, W=None):
    ws = 0
    while n:
        d = n % q
        if d > 1: return None
        ws += d; n //= q
    return ws
fam = [(i, j) for i in range(200) for j in range(i + 1, 200) if inC(2 ** i + 2 ** j, 4) == 2]
P(f"C5 base 4: 2^i + 2^j in C_4 with weight 2, j < 200: {len(fam)} pairs, all with i, j even: {all(i % 2 == 0 and j % 2 == 0 for i, j in fam)} (the infinite family 4^a + 4^b)")
P("C5 base 4: 2^i + 2^j + 2^k = 4^a + 4^b has NO solutions: the left side has binary weight 3, the right side binary weight 2 (PROVED, one line).")
P("   So the brief's 'infinite base-4 family' for the three-bit form is a premise slip; the two-bit base-4 form is the live commensurable control.")
P("   Where the engines die on base 4: every step needs the other base to be a UNIT (3 or 5 at the prime 2, 2 at the prime 3 or 5).")
P("   4 is not a 2-adic unit, so 4^v = C (mod 2^K0) pins nothing once 2v >= K0 (C = 0 passes for every large v), and the")
P("   2-adic logarithm behind jbound333 does not exist.  expsolve333 refuses q = 4 (assert q odd prime).")
try:
    expsolve(1, 0, 1, 4); P("   expsolve(q=4) ran (FAIL: should refuse)")
except Exception as e: P(f"   expsolve(q=4) refused: {type(e).__name__}")
print("\n".join(out))
