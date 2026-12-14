"""Build 339: independent interval-arithmetic cross-check of the float cell engine tsup339.c.
(a) n = 4, every unit mu (up to sign), N = 32 cells per unit over theta in [0, 81): mpmath.iv encloses each factor
    |2cos(pi X/3^t)| for the interval X = theta-cell - mu A', sums the upper ends -> an independent rigorous bound.
    Compare with tsup339 at the same (n, N) and with a dense grid (a lower bound for the true sup).
(b) the argmax cells of the n = 8 (N = 64) and n = 10 (N = 256) runs at mu = 2: iv enclosure of the cell sup."""
import subprocess, itertools, math, sys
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
def fl(n, mu, th):
    return sum(math.prod(abs(2 * math.cos(math.pi * (th - mu * A) / 3**t)) for t in range(1, n + 1)) for A in Dn(n))
out = open('/mnt/project-files/fibercancel339/raw/IVCHECK.txt', 'w')
def say(s): print(s, flush=True); out.write(s + '\n')
n, N = 4, 32; M = 3**n
c = subprocess.run(['/tmp/b339/tsup', str(n), str(N), '1'], capture_output=True, text=True).stdout.split('\n')[0]
Cb = float(c.split()[7])
ivb = 0; ivarg = None; grid = 0
for mu in range(1, M // 2 + 1):
    if mu % 3 == 0: continue
    for i in range(M * N):
        u = ivcell(n, mu, mp.mpf(i) / N, mp.mpf(i + 1) / N).b
        if u > ivb: ivb, ivarg = u, (mu, i / N)
    for i in range(M * 256):
        g = fl(n, mu, i / 256)
        if g > grid: grid = g
say(f'(a) n = 4, N = 32, all mu: float cell engine T_upper = {Cb:.10f};  mpmath.iv cell bound = {float(ivb):.10f} at mu, theta = {ivarg};')
say(f'    dense grid (step 1/256) max = {grid:.10f}  (a lower bound for the true sup).  grid <= iv <= float? {grid <= float(ivb) <= Cb + 1e-9}')
for (n, N, cell) in ((8, 64, 419872), (10, 256, 15116416)):
    b = ivcell(n, 2, mp.mpf(cell) / N, mp.mpf(cell + 1) / N)
    say(f'(b) n = {n}, mu = 2, argmax cell [{cell/N}, {(cell+1)/N}): iv enclosure of the cell sup <= {float(b.b):.6f};  attained at theta = -1/2: {fl(n, 2, -0.5):.6f}')
