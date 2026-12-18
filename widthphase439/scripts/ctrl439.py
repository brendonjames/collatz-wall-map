#!/usr/bin/env python3
"""Lethal controls for widthphase439.
 C1: the general engine (tube439) reproduces 392's automaton S_open, S_closed for n <= 30 (independent code paths).
 C2: memo-free brute force (every word, full live set, no reduction) equals the engine for w in {13/27, 1/2, 5/9, 0.56},
     closed and open, n <= 11; and for p/q = 5/4, 5/3, n <= 7.
 C3: P0 identity: pattern formula = 392 drip on n <= 200 and 62/27 - (2/9) S_101(2/3) = 392's ratio (55 decimals).
 C4: lethal plants. (a) nudging a resonant width (13/27 + 10^-6, 1/2 - 10^-6) must make closed = open;
     (b) reducing pieces mod q^(r-1) instead of q^r in the memo key must change some count;
     (c) dropping the beta3 term from y must break the agreement with 392's automaton.
usage: ctrl439.py"""
import sys, math
sys.dont_write_bytecode = True
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/widthphase439/scripts'); sys.path.insert(0, '/mnt/project-files/closeddrip392/scripts')
import tube439
from tube439 import counts
from words392 import dp_counts, greedy
ok = True
So, Sc = dp_counts(30)[:2]
c1 = counts(3, 2, F(1, 2), False, 30)[0] == So and counts(3, 2, F(1, 2), True, 30)[0] == Sc
print(f'C1: engine = 392 automaton for S_open and S_closed, n <= 30: {c1}'); ok &= c1
def brute(p, q, w, closed, N):
    w = F(w); res = [0] * (N + 1)
    def cut(lo, hi, lc, hc):
        out = []
        for d in range(math.floor(lo) - 1, math.floor(hi) + 1):
            a, b = F(d), d + w
            if lo > a: L, Lc = lo, lc
            elif lo == a: L, Lc = a, lc
            else: L, Lc = a, True
            if hi < b: H, Hc = hi, hc
            elif hi == b: H, Hc = b, hc and closed
            else: H, Hc = b, closed
            if L < H or (L == H and Lc and Hc): out.append((L, H, Lc, Hc))
        return out
    def dfs(pc, n):
        res[n] += 1
        if n == N: return
        for e in range(q):
            nx = [x for lo, hi, lc, hc in pc for x in cut((p * lo - e) / q, (p * hi - e) / q, lc, hc)]
            if nx: dfs(nx, n + 1)
    dfs([(F(0), w, True, bool(closed))], 0); return res
bad = 0; tot = 0
for (p, q, w, N) in [(3, 2, '13/27', 11), (3, 2, '1/2', 11), (3, 2, '5/9', 11), (3, 2, '0.56', 11), (5, 4, '1/2', 7), (5, 3, '1/2', 7)]:
    for cl in (False, True):
        tot += 1; bad += brute(p, q, w, cl, N) != counts(p, q, F(w), cl, N)[0]
print(f'C2: memo-free brute force = engine on {tot - bad} of {tot} (width/ratio, open/closed) cases'); ok &= bad == 0
g = greedy(260); l = lambda n: g[n - 1] if n >= 1 else 0
def pat(P, n): return all(l(n - len(P) + 1 + i) == int(c) for i, c in enumerate(P))
So2, Sc2, P2 = dp_counts(200)[:3]
Def = [So2[n] + P2[n] - Sc2[n] for n in range(201)]
ya = [Def[n] - sum(Def[n - j] for j in range(1, n + 1) if g[j - 1]) for n in range(201)]
yf = [pat('1', n) + pat('10', n) + pat('101', n) + pat('100', n) + pat('101', n - 1) for n in range(201)]
S101 = sum(F(int(pat('101', n))) * F(2, 3) ** n for n in range(250))
ref = F('2.2302271283334100994575157126805814290616406947320103908')
c3 = ya == yf and abs(F(62, 27) - F(2, 9) * S101 - ref) < F(1, 10 ** 54)
print(f'C3: pattern formula = 392 drip (n <= 200) and 62/27 - (2/9) S_101 = 392 ratio to 54 decimals: {c3}'); ok &= c3
c4a = all(counts(3, 2, F(w), False, 24)[0] == counts(3, 2, F(w), True, 24)[0] for w in (F(13, 27) + F(1, 10 ** 6), F(1, 2) - F(1, 10 ** 6)))
print(f'C4a: off-resonance nudges (13/27 + 1e-6, 1/2 - 1e-6) give closed = open: {c4a}'); ok &= c4a
src = open('/mnt/project-files/widthphase439/scripts/tube439.py').read().replace('M = q ** r; out = []', 'M = q ** max(r - 1, 0); out = []')
ns = {}; exec(compile(src.replace("if __name__ == '__main__':", "if False:"), 'planted', 'exec'), ns)
c4b = ns['counts'](3, 2, F(1, 2), True, 30)[0] != Sc
print(f'C4b: planted memo key mod q^(r-1) changes the closed counts: {c4b}'); ok &= c4b
yb = [pat('1', n) + pat('10', n) + pat('101', n) + pat('100', n) for n in range(201)]
c4c = yb != ya
print(f'C4c: dropping beta3 breaks agreement with the automaton ({sum(a != b for a, b in zip(ya, yb))} positions): {c4c}'); ok &= c4c
print('CONTROLS', 'ALL PASS' if ok else 'FAILED')
