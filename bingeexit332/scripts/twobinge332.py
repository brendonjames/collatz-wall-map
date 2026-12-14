#!/usr/bin/env python3
"""E2.2 two-binge reach.  Exact letter tree on the full machine (B32: H y/2 | S (3y+1)/4 on 1 mod 4 | L (9y+5)/8 on 3 mod 8 |
L' (9y+9)/8 on 7 mod 8;  B5: H | L (5y+1)/4 on 3 mod 4 | L' (5y+3)/4 on 1 mod 4).
A node is a letter word w with least residue r (all seeds X = r mod 2^k(w) read w), image Y = f_w(r), multiplier A = P^#long.
Appending a letter of width k', residue e: t0 = (e - Y) * A^-1 mod 2^k', r' = r + 2^k t0, weight S2(r') = S2(r) + S2(t0).
Words must open with a long letter (binge 1 at the root, as in Build 319's M(K)); then any gap of H/S letters (at most GMAX);
then binge 2; a third binge is cut.  M1(K) = max long letters with one binge, M2(K) = max over words with <= 2 binges.
usage: twobinge332.py B32|B5 KMAX GMAX"""
import sys
sys.setrecursionlimit(100000)
mac, KMAX, GMAX = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
if mac == 'B32':
    LET = {'H': (1, 0, 1, 0, 0), 'S': (2, 1, 3, 1, 0), 'L': (3, 3, 9, 5, 1), "L'": (3, 7, 9, 9, 1)}
else:
    LET = {'H': (1, 0, 1, 0, 0), 'L': (2, 3, 5, 1, 1), "L'": (2, 1, 5, 3, 1)}
LONGS = ('L', "L'")
def S2(n): return bin(n).count('1')
best1 = [0] * (KMAX + 1); best2 = [0] * (KMAX + 1); arg2 = [None] * (KMAX + 1); nodes = [0]
def rec(r, k, Y, A, w, nb, inb, gap, nl, word):
    nodes[0] += 1
    # record (weight w counts for every K >= w)
    if nb == 1 and nl > best1[w]: best1[w] = nl
    if nl > best2[w]: best2[w] = nl; arg2[w] = (r, word)
    for name, (kk, e, mult, c, islong) in LET.items():
        if islong:
            if not inb and nb == 2: continue            # would open binge 3
            nb2 = nb if inb else nb + 1; inb2 = True; gap2 = 0
        else:
            if nb == 0: continue                          # binge 1 opens at the root
            if gap + 1 > GMAX: continue
            nb2 = nb; inb2 = False; gap2 = gap + 1
        mod = 1 << kk
        t0 = ((e - Y) * pow(A, -1, mod)) % mod
        w2 = w + S2(t0)
        if w2 > KMAX: continue
        Yt = Y + A * t0
        r2 = r + (t0 << k); Y2 = (mult * Yt + c) >> kk
        assert (mult * Yt + c) % mod == 0
        rec(r2, k + kk, Y2, A * mult, w2, nb2, inb2, gap2, nl + islong, word + [name])
rec(0, 0, 0, 1, 0, 0, False, 0, 0, [])
# cumulative maxima over weight <= K
m1 = m2 = 0
print(f"machine {mac} KMAX {KMAX} GMAX {GMAX} nodes {nodes[0]}")
print(f"{'K':>3} {'M1':>4} {'M2':>4} {'M2-M1':>5} {'M2/M1':>6}  witness for M2 (least residue, binge depths)")
for K in range(1, KMAX + 1):
    if best1[K] > m1: m1 = best1[K]
    if best2[K] > m2: m2 = best2[K]; wit = arg2[K]
    if K >= 2:
        r, word = wit; runs = []; cur = 0
        for x in word:
            if x in ('L', "L'"): cur += 1
            elif cur: runs.append(cur); cur = 0
        if cur: runs.append(cur)
        ngap = sum(1 for x in word if x not in LONGS)
        print(f"{K:>3} {m1:>4} {m2:>4} {m2-m1:>5} {m2/m1:>6.3f}  X={r} binges {runs} gap letters {ngap}")
