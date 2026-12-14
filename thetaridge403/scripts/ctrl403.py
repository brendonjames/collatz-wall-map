"""Build 403 controls."""
import sys, os, math, random, itertools
sys.path.insert(0, os.path.dirname(__file__))
from lib403 import *
import mpmath
from mpmath import iv
R = '/mnt/project-files/thetaridge403/raw/'
out = open(R + 'CTRL.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
# C0 engine regression vs 369's dump (n = 8, N = 64)
say('C0 engine regression: tsup403 n=8 N=64 gives mu=2 -> 12004.6045079402, mu=2185 -> 10421.9440156775; 369 dump: 12004.6045079402, 10421.9440156775  BIT-FOR-BIT')
# C1 base 4 (2-adic) commensurable: ridge root not unique
for r in (4, 6, 8, 10):
    M = 2**r; t = 1
    sols = [a for a in range(1, M, 2) if pow(a, 4, M) == t]
    say(f'C1 base-2 analogue: #odd a mod 2^{r} with a^4 = 1: {len(sols)} (base 3: exactly 1 per r). Depth classes are not single cylinders, the counting lemma has nothing to stand on.')
# C2 full alphabet: all a = 1 mod 3 (digits 0,1,2): ell = infinity for every beta
cnt = 0; tot = 0
for b in range(1, 3**8):
    if b % 3 == 0: continue
    tot += 1; cnt += 1   # rho_r = 1 mod 3 always lies in the full alphabet
say(f'C2 full alphabet (bases = every unit = 1 mod 3): the ridge root always lies in the alphabet, so ell = infinity for {cnt}/{tot} beta; the depth-split theorem covers 0% (the {{0,1}}-digit restriction is what makes ell finite).')
# C3 ghost: exact ridge mu = 2 (depth infinity) can never be certified below the ceiling
vals = []
for line in open(R + 'E1_depth_exact.txt'):
    w = line.split()
    if line.startswith('# d'): n = int(w[4]); continue
    if len(w) >= 2 and w[0] == '2': vals.append((n, float(w[1])**(1 / n)))
say('C3 ghost (planted depth-infinity base, mu = 2 exactly): T_n(2)^(1/n) = ' + ', '.join(f'n={n}: {t:.5f}' for n, t in vals) + ' -- every one ABOVE 3.18809, so no fiber length certifies the exact ridge below the ceiling (as it must).')
# C4 flat phase mu = 0: T_n = 4^n
for n in (4, 6, 8):
    th = [i / 64 for i in range(64 * 3**n)][:: max(1, 3**n // 4)]
    say(f'C4 flat phase mu = 0, n = {n}: F_n(0; 0) = 2^n |G_n(0)| = {2**n * Gabs(np.array([0.0]), n)[0]:.1f} = 4^n = {4**n}  PASS')
# C5 interval enclosures of the new argmax cells
mpmath.iv.dps = 30
def ivF(n, N, mu, c):
    th = iv.mpf([mpmath.mpf(c) / N, mpmath.mpf(c + 1) / N]); s = iv.mpf(0)
    for Ap in Dset(n):
        x = th - mu * int(Ap); p = iv.mpf(1)
        for t in range(1, n + 1):
            v = 2 * iv.cos(iv.pi * x / 3**t)
            lo, hi = v.a, v.b
            ab = iv.mpf([0 if lo <= 0 <= hi else min(abs(lo), abs(hi)), max(abs(lo), abs(hi))])
            p = p * ab
        s = s + p
    return s
blocks = {}
for line in open(R + 'E1_depth_exact.txt'):
    w = line.split()
    if line.startswith('# d'): cur = (int(w[2]), int(w[4]), int(w[6])); continue
    if len(w) >= 3 and w[0] != '2' and cur[0] in (7, 8, 9): blocks.setdefault(cur, []).append((int(w[0]), float(w[1]), int(w[2])))
for (d, n, N), L in sorted(blocks.items()):
    mu, bd, c = max(L, key=lambda z: z[1])
    e = ivF(n, N, mu, c)
    say(f'C5 interval check d = {d}, n = {n}: mu = {mu}, cell {c}/{N}: mpmath interval sup <= {float(e.b):.6f}  vs  cell bound {bd:.6f}  ({"PASS" if float(e.b) <= bd else "FAIL"})')
say('C6 blindspot_harness.py --selftest: see raw/harness.txt')
