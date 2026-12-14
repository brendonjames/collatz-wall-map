# Anatomy of the deepest near-survivors of the half-open [0,1/2) tube: for a cell k, run the exact one-piece chain and report
# the surviving x_0-interval at its last live step, the integer orbit k_t = ceil(3 k_(t-1)/2), and its parity word.
import sys
from fractions import Fraction as F
def chain(k):
    A, B, D, t = 0, 1, 2, 0; ks = [k]; par = ''
    hist = [(A, B, D)]
    while True:
        e = k & 1; par += str(e)
        A2, B2 = max(3*A - e*D, 0), min(3*B - e*D, D)
        if A2 >= B2: break
        A, B, D = A2, B2, 2*D; k = (3*k + e)//2; ks.append(k); t += 1; hist.append((A, B, D))
    # pull the last live piece back to x_0: x_t = k_t + delta, x_0 = x_t (2/3)^t
    lo = (ks[-1] + F(A, D)) * F(2, 3)**t; hi = (ks[-1] + F(B, D)) * F(2, 3)**t
    return t + 1, lo, hi, ks, par
for k in map(int, sys.argv[1:]):
    T, lo, hi, ks, par = chain(k)
    print(f'k = {k}: depth {T}; survivors of all {T-1}+1 checks lie in x_0 in [{float(lo):.15f}, {float(hi):.15f}) (width {float(hi-lo):.3e})')
    print(f'   parity word of k_t: {par}   (ones: {par.count("1")}, zeros: {par.count("0")})')
    print(f'   first k_t: {ks[:12]}')
