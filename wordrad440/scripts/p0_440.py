#!/usr/bin/env python3
"""Build 440 P0: split-lap triples, where the word stays in.
Shortcut map T_p: x -> (p x + 1)/2 (x odd, letter 1), x -> x/2 (letter 0), on rationals with odd denominator (2-adic parity).
A prefix of j letters with u ones from x0 gives the exact identity  p^u x0 + C = 2^j x_j  (C from the word).  On a full lap
x_j = x0 and x0 cancels (396: the triple forgets the cycle).  Cut the lap in the middle and it does NOT cancel:
with x0 = N/D, x_j = N_j/D (same odd D):   p^u N + D C = 2^j N_j.   Reduce by the gcd, make all three terms positive
(a + b = c), quality q = log c / log rad(abc).
Families: 3x+1 integer cycles 1, -1, -5, -17; 5x+1 cycles 1, 13, 17; every 3x+1 rational cycle with (L, U) = (8, 5)
(all C(8,5) words: each word is the parity word of exactly one odd-denominator rational, so every word is a genuine cycle),
and (19, 12) (3^12 > 2^19: negative rationals), one start per cycle, every split.
usage: p0_440.py"""
import sys, math, itertools
sys.dont_write_bytecode = True
from fractions import Fraction as F
from sympy import factorint
from functools import lru_cache
@lru_cache(maxsize=None)
def radi(n):
    r = 1
    for q in factorint(n): r *= q
    return r
def rad3(a, b, c):
    return math.lcm(radi(a), radi(b), radi(c))
def T(p, x):
    return (p * x + 1) / 2 if x.numerator % 2 else x / 2
def word_of(p, x0):
    w = []; y = x0
    for _ in range(10000):
        w.append(y.numerator % 2); y = T(p, y)
        if y == x0: return w
    raise RuntimeError
def triple(p, x0, w, j):
    """prefix j of word w from x0: returns positive (a, b, c) after gcd reduction"""
    u = 0; C = 0; y = x0
    for i in range(j):
        if w[i]: C = p * C + 2 ** i; u += 1
        y = T(p, y)
    assert p ** u * x0 + C == 2 ** j * y
    D = x0.denominator; assert y.denominator == D or D % y.denominator == 0
    A, Bt, Ct = p ** u * x0.numerator, D * C, 2 ** j * (y * D).numerator
    assert A + Bt == Ct
    g = math.gcd(math.gcd(A, Bt), Ct); A, Bt, Ct = A // g, Bt // g, Ct // g
    t = sorted([abs(A), abs(Bt), abs(Ct)])
    assert t[0] + t[1] == t[2] or t[0] == 0
    return t, u
def q_of(t):
    a, b, c = t
    if a == 0: return None
    r = rad3(a, b, c)
    return math.log(c) / math.log(r) if r > 1 else None
out = []
def say(s): out.append(s); print(s, flush=True)
say("== P0 split-lap triples: p^u N + D C = 2^j N_j (reduced, positive), every split point j of every start")
say("family | cycle | L | U | full-lap q | best split q (start, j) | half-lap q (j = L//2) | share of splits with q > 1")
def family(name, p, x0):
    w = word_of(p, x0); L = len(w); U = sum(w)
    full = q_of(sorted([p ** U, abs(2 ** L - p ** U), 2 ** L]))
    best = (-1, None, None, (0, 0, 0)); n1 = 0; nt = 0; halfq = None
    y = x0
    for s in range(L):                       # every rotation = every start on the cycle
        ws = w[s:] + w[:s]
        for j in range(1, L):
            t, u = triple(p, y, ws, j); q = q_of(t)
            if q is None: continue
            nt += 1; n1 += q > 1
            if q > best[0]: best = (q, y, j, t)
            if s == 0 and j == L // 2: halfq = q
        y = T(p, y)
    return L, U, full, best, halfq, n1, nt
for name, p, xs in [('3x+1', 3, [1, -1, -5, -17]), ('5x+1', 5, [1, 13, 17])]:
    for x in xs:
        L, U, full, best, halfq, n1, nt = family(name, p, F(x))
        if nt == 0: say(f"{name} | {x} | {L} | {U} | {full:.4f} | (one-letter lap, no split) | - | 0/0"); continue
        say(f"{name} | {x} | {L} | {U} | {full:.4f} | {best[0]:.4f} (x = {best[1]}, j = {best[2]}, {best[3][0]} + {best[3][1]} = {best[3][2]}) | {halfq if halfq is None else round(halfq, 4)} | {n1}/{nt}")
for L, U in [(8, 5), (19, 12)]:
    B = 2 ** L - 3 ** U; seen = set(); qs = []; halfs = []; best = (-1,); full = q_of(sorted([3 ** U, abs(B), 2 ** L]))
    ncyc = 0
    for pos in itertools.combinations(range(L), U):
        w = [1 if i in pos else 0 for i in range(L)]
        rot = min(tuple(w[s:] + w[:s]) for s in range(L))
        if rot in seen: continue
        seen.add(rot); w = list(rot); ncyc += 1
        C = 0
        for i in range(L):
            if w[i]: C = 3 * C + 2 ** i
        x0 = F(-C, 3 ** U - 2 ** L)               # 3^U x0 + C = 2^L x0
        assert word_of(3, x0) == w
        for j in range(1, L):
            t, u = triple(3, x0, w, j); q = q_of(t)
            if q is None: continue
            qs.append(q)
            if j == L // 2: halfs.append(q)
            if q > best[0]: best = (q, x0, j, t)
    say(f"3x+1 rational ({L},{U}) | {ncyc} cycles (B = {B}) | {L} | {U} | {full:.4f} | {best[0]:.4f} (x0 = {best[1]}, j = {best[2]}, {best[3][0]} + {best[3][1]} = {best[3][2]}) | "
        f"half-lap: mean {sum(halfs)/len(halfs):.4f} max {max(halfs):.4f} | {sum(q > 1 for q in qs)}/{len(qs)}; mean split q {sum(qs)/len(qs):.4f}")
say("\nreading: a split triple keeps N (the cycle's own numerator) and N_j in the radical; its quality is the size of a word-specific"
    " identity, not of the universal lap identity.")
open('/mnt/project-files/wordrad440/raw/P0_splits.txt', 'w').write('\n'.join(out) + '\n')
