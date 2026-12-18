#!/usr/bin/env python3
"""Build 439 E1: open [0, w) vs closed [0, w] on base 3/2 across widths, exact (tube439 engine).
Prints S_open(N), S_closed(N), the ratio sequence, growth rate; then
 (a) the resonance law for 1/3 < w < 1/2 (derived in build439.md): the open window is [0, b) and the closed one [0, b];
     they differ only when letter 1 is read at b = 1/3 exactly, after which the closed set is the single point {0}, which
     survives on letter 0 only, forever.  Hence S_closed(n) = S_open(n) + sum_{t<n} E(t), E(t) = # open words at step t
     whose window top is exactly 1/3.  Checked against the engine.  Resonant widths = those whose top orbit hits 1/3:
     13/27 (13/27 -1-> 2/9 -0-> 1/3), 35/81 (-1-> 4/27 -0-> 2/9 -0-> 1/3); generic widths (12/25, 2/5, 4/9) give S_closed = S_open.
 (b) the 'no 11' lemma.  On the MAIN window alone, after a 1 the top is (3b - 1)/2 <= (3w - 1)/2 and a second 1 needs
     that > 1/3, i.e. w > 5/9.  But for w > 1/2 the letter 1 also leaves a SECOND piece [1/2, w) (fractions) one integer
     below, whose bottom 1/2 > 1/3 can take 1 at once.  So '11' appears for every w > 1/2 (the count below), and the
     lemma's true critical width is w = 1/2.
usage: e1_439.py"""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/widthphase439/scripts')
from tube439 import counts
from fractions import Fraction as F
import math
print("== E1 width sweep, base 3/2, tube [0, w) vs [0, w]")
print(" w | N | S_open(N) | S_closed(N) | ratio at N-8, N-6, ..., N | open growth (last 6) | type")
ROWS = [('1/3', 40), ('2/5', 40), ('35/81', 40), ('4/9', 40), ('12/25', 40), ('13/27', 40), ('1/2', 40), ('0.52', 30),
        ('5/9', 30), ('0.56', 26), ('7/12', 22), ('3/5', 22), ('2/3', 18)]
for w, N in ROWS:
    so, _ = counts(3, 2, F(w), False, N); sc, _ = counts(3, 2, F(w), True, N)
    rat = ' '.join(f"{sc[n] / so[n]:.5f}" for n in range(N - 8, N + 1, 2))
    typ = 'closed = open' if so == sc else ('degenerate: open is one word' if so[N] == 1 else 'resonant')
    print(f" {w} | {N} | {so[N]} | {sc[N]} | {rat} | {(so[N] / so[N - 6]) ** (1 / 6):.4f} | {typ}", flush=True)
# (a) resonance law for 1/3 < w < 1/2
print("\n== (a) resonance law S_closed(n) = S_open(n) + sum_{t<n} E(t), 1/3 < w < 1/2")
def window_E(w, N):
    st = {F(w): 1}; E = []; So = []
    for t in range(N + 1):
        So.append(sum(st.values())); E.append(st.get(F(1, 3), 0))
        ns = {}
        for b, c in st.items():
            nb = min(3 * b / 2, F(w)); ns[nb] = ns.get(nb, 0) + c
            if 3 * b > 1: nb = (3 * b - 1) / 2; ns[nb] = ns.get(nb, 0) + c
        st = ns
    return So, E
for w in ('13/27', '35/81', '12/25', '2/5', '4/9', '0.45', '0.4'):
    N = 40; so, sc = counts(3, 2, F(w), False, N)[0], counts(3, 2, F(w), True, N)[0]
    So, E = window_E(F(w), N)
    pred = [So[n] + sum(E[:n]) for n in range(N + 1)]
    print(f"  w = {w}: window DP = engine S_open: {So == so}; prediction = engine S_closed: {pred == sc}; first resonance hits E(t): {[(t, e) for t, e in enumerate(E) if e][:4]}")
# (b) no-11
print("\n== (b) open words containing '11' (n = 14), and the bound (3w - 1)/2 vs 1/3")
def has11(w, N):
    w = F(w)
    def cut(lo, hi, lc, hc):
        out = []
        for d in range(math.floor(lo) - 1, math.floor(hi) + 1):
            a, b = F(d), d + w
            L, Lc = (lo, lc) if lo > a else (a, True if lo < a else lc)
            H, Hc = (hi, hc) if hi < b else (b, False)
            if L < H or (L == H and Lc and Hc): out.append((L, H, Lc, Hc))
        return out
    cnt = 0
    def dfs(pieces, n, last):
        nonlocal cnt
        if n == N: return
        for e in (0, 1):
            nx = [x for lo, hi, lc, hc in pieces for x in cut((3 * lo - e) / 2, (3 * hi - e) / 2, lc, hc)]
            if not nx: continue
            if e == 1 and last == 1: cnt += 1; continue
            dfs(nx, n + 1, e)
    dfs([(F(0), w, True, False)], 0, 0); return cnt
for w in ('1/2', '0.55', '5/9', '0.56', '3/5', '2/3'):
    print(f"  w = {w}: (3w-1)/2 = {float((3 * F(w) - 1) / 2):.4f} {'>' if (3 * F(w) - 1) / 2 > F(1, 3) else '<='} 1/3;  first-'11' words found up to n = 14: {has11(w, 14)}")
