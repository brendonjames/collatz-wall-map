"""Build 369: mpmath interval enclosure of the argmax cells for the depth-class maxima at n = 8 (mu = 1: depth 1; 1460: depth 6;
2185: depth 7), cross-checking the float cell engine's per-mu bounds used by the class chain.  Also the depth-1 attained value."""
import itertools, math
from mpmath import iv, mp
iv.dps = 30
def Dn(n): return [sum(e * 3**i for i, e in enumerate(b)) for b in itertools.product((0, 1), repeat=n)]
def ivcell(n, mu, lo, hi):
    X0 = iv.mpf([lo, hi]); s = iv.mpf(0)
    for A in Dn(n):
        X = X0 - mu * A; p = iv.mpf(1)
        for t in range(1, n + 1): p *= abs(2 * iv.cos(iv.pi * X / 3**t))
        s += p
    return s
import sys
N = 64
for arg in sys.argv[1:]:
    mu, th, fb = arg.split(':'); mu = int(mu); th = float(th); fb = float(fb); cell = round(th * N)
    b = ivcell(8, mu, mp.mpf(cell) / N, mp.mpf(cell + 1) / N)
    print(f'n = 8, mu = {mu}, argmax cell [{cell/N}, {(cell+1)/N}): iv cell sup <= {float(b.b):.10f}; float engine {fb:.10f}; iv <= float: {float(b.b) <= fb * (1 + 1e-12)}', flush=True)
