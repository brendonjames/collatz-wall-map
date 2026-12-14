# Independent check of znumber321.c: generic exact interval tube with open/closed endpoint flags, no cell reduction.
# Pieces are (a, a_open, b, b_open) in x_t coordinates; allowed set per unit: [n, n + 1/2) (half-open) or [n, n + 1/2] (closed).
from fractions import Fraction as F
import math, sys, subprocess
def inter(p, lo, lo_open, hi, hi_open):
    a, ao, b, bo = p
    if lo > a or (lo == a and lo_open): a, ao = lo, lo_open
    if hi < b or (hi == b and hi_open): b, bo = hi, hi_open
    if a < b or (a == b and not ao and not bo): return (a, ao, b, bo)
    return None
def depth(k, closed, cap=200):
    P = [(F(k), False, F(k + 1), True)]; t = 0
    while P and t < cap:
        Q = []
        for p in P:
            for n in range(math.floor(p[0]) - 1, math.floor(p[2]) + 2):
                r = inter(p, F(n), False, F(n) + F(1, 2), not closed)
                if r: Q.append(r)
        if not Q: return t
        P = [(a * F(3, 2), ao, b * F(3, 2), bo) for a, ao, b, bo in Q]; t += 1
    return t
if __name__ == '__main__':
    K = int(sys.argv[1]); bad = 0; out = []
    for closed in (0, 1):
        D = [depth(k, closed) for k in range(1, K + 1)]
        cpp = subprocess.run(['/tmp/b321/znumber321', '1', str(K), str(closed)], capture_output=True, text=True).stdout.split('\n')
        hist = list(map(int, cpp[1].split()[1:]))
        h2 = [0] * (max(D) + 1)
        for d in D: h2[d] += 1
        out.append(f'closed={closed}: python max depth {max(D)} at k = {[k for k in range(1, K+1) if D[k-1] == max(D)]}; histograms equal: {h2 == hist}')
    print('\n'.join(out))
