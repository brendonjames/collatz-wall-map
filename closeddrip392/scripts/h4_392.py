#!/usr/bin/env python3
"""h4_392.py -- H4 exact-half cross-check, word by word, independent of the automaton logic.
For each carry word eps_0..eps_{n-1}, the real offset delta_t (point = formal integer k_t + delta_t) obeys
delta_{t+1} = (3 delta_t - eps_t)/2, so delta_t = (3/2)^t delta_0 - c_t exactly.  The word survives the closed tube [0,1/2]
iff some delta_0 in [0,1/2] keeps (delta_t mod 1) in [0,1/2] for t = 0..n; the open tube uses [0,1/2).  We keep the exact
set of good delta_0 as a list of closed/half-open rational intervals and compare per word with the automaton rule
(open window alive, or a born point whose ages all read U).  usage: h4_392.py OUTDIR NMAX"""
import sys, itertools, math
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/closeddrip392/scripts')
from fractions import Fraction as F
from words392 import point_word, step_open

def survive(word, closed):
    # intervals of delta_t: list of (lo, hi, lo_closed, hi_closed); start [0, 1/2] or [0, 1/2)
    iv = [(F(0), F(1, 2), True, closed)]
    for e in word:
        new = []
        for lo, hi, lc, hc in iv:
            lo2, hi2 = (3 * lo - e) / 2, (3 * hi - e) / 2
            for m in range(math.floor(lo2) - 1, math.floor(hi2) + 2):   # windows [m, m + 1/2] (closed) or [m, m + 1/2)
                a, b = F(m), F(m) + F(1, 2)
                L = max(lo2, a); H = min(hi2, b)
                lcl = (lc if lo2 >= a else True) if L == lo2 else True
                if L == lo2 and lo2 == a: lcl = lc
                hcl = closed if H == b and (hi2 > b or hc) else (hc if H == hi2 else closed)
                if H == hi2 and hi2 < b: hcl = hc
                if H == b and hi2 == b: hcl = hc and closed
                if L < H or (L == H and lcl and hcl): new.append((L, H, lcl, hcl))
        iv = new
        if not iv: return False
    return True

def auto(word, U):
    b = F(1, 2); ages = []
    for x in word:
        nb = step_open(b, x) if b is not None else None
        na = [r + 1 for r in ages if U[r] == x]
        if b is not None and x == 1: na.append(0)
        b, ages = nb, na
        if b is None and not ages: return False, False
    return b is not None, True

NMAX = int(sys.argv[2]); U = point_word(NMAX + 2)[0]
o = open(sys.argv[1] + '/CTRL_H4.txt', 'w')
tot_bad = 0
for n in range(1, NMAX + 1):
    so = sc = bad = 0
    for word in itertools.product((0, 1), repeat=n):
        ao, ac = auto(word, U); bo, bc = survive(word, False), survive(word, True)
        so += bo; sc += bc; bad += (ao != bo) + (ac != bc)
    tot_bad += bad
    o.write(f'n={n:2d}  brute S_open={so:6d}  S_closed={sc:6d}  per-word disagreements with automaton: {bad}\n')
o.write(f'H4 TOTAL per-word disagreements (n <= {NMAX}): {tot_bad}\n'); o.close()
print(open(sys.argv[1] + '/CTRL_H4.txt').read())
