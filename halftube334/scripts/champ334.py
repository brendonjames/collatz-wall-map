#!/usr/bin/env python3
"""Exact big-integer stepping of single cells (no size cap), for overflow fallbacks and record anatomy.
Same rules as sievedz334.c / znumber321.c.  Prints T, the parity word of the branch that lived longest, its 1-density, the
surviving xi-interval at the last alive step (pulled back exactly with Fractions), and the fatal tail.
usage: champ334.py closed k0 [k0 ...]"""
import sys
from fractions import Fraction as F
sys.setrecursionlimit(10000)
def run(k0, closed):
    # branch: (k, A, B, t, word)  with D = 2^(t+1)
    best = None
    stack = [(k0, 0, 1, 0, '')]
    while stack:
        k, A, B, t, w = stack.pop()
        while True:
            D = 1 << (t + 1); eps = k & 1
            if closed and eps == 1 and A == 0:
                stack.append(((3 * k - 1) // 2, D, D, t + 1, w + '1*'))
            A2 = max(3 * A - eps * D, 0); B2 = min(3 * B - eps * D, D)
            last = (k, A, B, t, w)
            k = (3 * k + eps) // 2; t += 1; A, B = A2, B2; w += str(eps)
            if (A > B) if closed else (A >= B):
                if best is None or t > best[0]: best = (t, last, w)
                break
    return best
def anatomy(k0, closed):
    T, (k, A, B, t, w), fullw = run(k0, closed)
    word = w.replace('*', '')
    # pull back the interval [A/D, B/D) at step t (alive) to xi: delta_0 = (2/3)^t (delta_t + sum_s eps_s (3/2)^(t-1-s) / 2)
    # (for a point-branch word the '1*' marks the birth step; the pull-back formula is the same affine map with eps = 1 there,
    #  but the point's delta is exactly 1/2 at birth: we pull back along the recorded epsilons, which reproduces it exactly)
    D = 1 << (t + 1)
    shift = sum(F(int(e), 2) * F(3, 2) ** (t - 1 - s) for s, e in enumerate(word[:t]))
    lo = F(2, 3) ** t * (F(A, D) + shift); hi = F(2, 3) ** t * (F(B, D) + shift)
    ones = word.count('1')
    tails = [sum(int(word[s + u]) * F(2, 3) ** u for u in range(len(word) - s)) for s in range(len(word))]
    return T, word, ones / len(word), (k0 + lo, k0 + hi), fullw[-12:], max(tails)
if __name__ == '__main__':
    closed = int(sys.argv[1])
    for a in sys.argv[2:]:
        k0 = int(a); T, word, dens, (lo, hi), fatal, mt = anatomy(k0, closed)
        print(f"k0 {k0} closed {closed}: T = {T}; 1-density {dens:.4f}; word {word}")
        print(f"    surviving xi interval at the last alive step: k0 + [{float(lo-k0):.18f}, {float(hi-k0):.18f}{']' if closed else ')'} (width {float(hi - lo):.3e}); fatal tail ...{fatal}; max tail sum {float(mt):.4f}")
