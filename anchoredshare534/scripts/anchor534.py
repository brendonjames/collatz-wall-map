#!/usr/bin/env python3
"""Build 534 P0/E1: twin-letter anchoring on the open tube (w = 1/2), p/q = 5/4 or 9/8 (one piece per word, 494).
DFS = 494's pieces494.py enumeration (same integer scaling), extended:
  * at every birth (a word's single live interval [a, b) whose left end lands exactly on d' + 1/2 under letter e) the TWIN letter
    e' = (e + q/2) mod q is applied to the same word; its image is the birth image shifted by +-1/2, so its left end sits on an INTEGER
    and its live set is the anchored piece [d'', d'' + min(1/2, (p/q)(b - a))).  Checked exactly for every birth.
  * per step t: births B_t, twin widths (min, geometric mean, share >= 1/16), S_open(t);
  * the closed-side excess  X(n) = sum_t B_t (q/2)^(n-t) / S_open(n)  (494: S_closed - S_open <= that sum, so X bounded <=> ratio bounded);
  * anchored continuation counts A(delta, m) = number of surviving words of length m from [0, delta), delta = 2^-j.
usage: anchor534.py p q N M OUT.txt OUT.json"""
import sys, json, math
from fractions import Fraction as F
sys.dont_write_bytecode = True
p, q, N, MM = map(int, sys.argv[1:5]); out = []; say = lambda s: (print(s, flush=True), out.append(s))
S = [0] * (N + 1); B = [0] * (N + 1); wmin = [None] * (N + 1); wlog = [0.0] * (N + 1); wbig = [0] * (N + 1); twin_ok = [0]; twin_bad = [0]
def dfs(pieces, Sc, t):
    S[t] += 1
    if t == N: return
    S2 = q * Sc; h = S2 // 2
    for e in range(q):
        nxt = []
        for a, b in pieces:
            A, Bb = p * a - e * Sc, p * b - e * Sc
            if A % S2 == h:                                   # birth: left end on d' + 1/2
                B[t + 1] += 1
                e2 = (e + q // 2) % q; A2, B2 = p * a - e2 * Sc, p * b - e2 * Sc
                d2 = A2 // S2
                anchored = A2 % S2 == 0
                width = F(min(B2 - A2, h), S2)                # the anchored piece [d'', d'' + min(W, 1/2))
                if anchored and width == min(F(p, q) * F(b - a, Sc), F(1, 2)): twin_ok[0] += 1
                else: twin_bad[0] += 1
                wl = math.log2(width); wlog[t + 1] += wl
                wmin[t + 1] = width if wmin[t + 1] is None else min(wmin[t + 1], width)
                if width >= F(1, 16): wbig[t + 1] += 1
            d = A // S2
            while d * S2 < Bb:
                lo = max(A, d * S2); hi = min(Bb, d * S2 + h)
                if lo < hi: nxt.append((lo, hi))
                d += 1
        if nxt: dfs(nxt, S2, t + 1)
dfs([(0, 1)], 2, 0)
say(f'p/q = {p}/{q}, open tube w = 1/2 from [0, 1/2), exact to n = {N}')
say(f'twin-letter anchoring: {twin_ok[0]} births, every twin image anchored at an integer with width min((p/q)(b - a), 1/2): {twin_bad[0] == 0} (failures {twin_bad[0]})')
say(' t  S_open      births B_t  B_t/S_open(t-1)  min twin width   geo-mean width   share >= 1/16   excess X(t)')
X = []
for n in range(N + 1):
    xn = sum(B[t] * F(q, 2) ** (n - t) for t in range(1, n + 1)) / S[n]; X.append(float(xn))
    if n == 0: continue
    gm = 2 ** (wlog[n] / B[n]) if B[n] else 0
    say(f'{n:2d}  {S[n]:10d}  {B[n]:10d}  {B[n] / S[n - 1]:.4f}          {float(wmin[n]) if wmin[n] else 0:.3e}      {gm:.4e}       {wbig[n] / B[n] if B[n] else 0:.4f}         {float(xn):.5f}')
# anchored continuation counts
def count_from(delta_num, delta_den, m):
    cnt = [0] * (m + 1)
    def go(pieces, Sc, t):
        cnt[t] += 1
        if t == m: return
        S2 = q * Sc; h = S2 // 2
        for e in range(q):
            nxt = []
            for a, b in pieces:
                A, Bb = p * a - e * Sc, p * b - e * Sc; d = A // S2
                while d * S2 < Bb:
                    lo = max(A, d * S2); hi = min(Bb, d * S2 + h)
                    if lo < hi: nxt.append((lo, hi))
                    d += 1
            if nxt: go(nxt, S2, t + 1)
    go([(0, delta_num)], delta_den, 0); return cnt
say(f'anchored continuations A(2^-j, m) from [0, 2^-j), m = 0..{MM}  (the point bound is (q/2)^m = {(q // 2) ** MM} at m = {MM})')
A = {}
for j in range(1, 9):
    c = count_from(1, 2 ** j, MM); A[j] = c
    say(f'  j = {j}: ' + ' '.join(map(str, c)) + f'   A/(q/2)^m at m = {MM}: {c[MM] / (q // 2) ** MM:.3f}')
json.dump(dict(p=p, q=q, N=N, S=S, B=B, twin_ok=twin_ok[0], twin_bad=twin_bad[0], wmin=[float(x) if x else None for x in wmin], X=X, A=A), open(sys.argv[6], 'w'), indent=1)
open(sys.argv[5], 'w').write('\n'.join(out) + '\n')
