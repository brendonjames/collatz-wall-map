"""Build 339 lethal controls.
C1 flat-phase fiber (E1): mu = 0 (non-unit) makes every factor read theta only; T_n(mu=0) = 4^n at theta = 0 -> rate 1.000 per trit.
   mu = 3 (non-unit, partly flat): the s = 1 factor freezes.  The <1 rate needs mu = beta a^-2 to be a UNIT, automatic in base 3.
C2 base-4 commensurable control: digits {0,1} base 4, M_s^(4)(alpha) = |sum_{x in C_s^(4)} e(alpha x / 4^s)| / 2^(s-1).
   At the 2-adic resonant alpha = 2^(2s-1) every term is e(x/2) = -1 (x odd): |M| = 1, rate 1.000.  The base-4 fiber sup over ALL mu
   (even mu allowed, because 2 is not a unit mod 4^n) also sits at the flat value 4^n.  Restricted to odd mu it decays.
C3 flat-phase pinned pool (E2): at alpha = 0 every pair sum S(B,B') = |P_k| > 0, so E = |P_k| 4^(2k-1) = sum_pairs |S|: the engine
   reports NO cancellation when there is none (checked on the stored FFT arrays k = 2..7).
C4 the theorem never dips below the truth: done in certify339 (s = 2..16)."""
import numpy as np, itertools, math, sys, os
sys.path.insert(0, os.path.dirname(__file__)); from lib339 import *
out = open('/mnt/project-files/fibercancel339/raw/CTRL.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
def fib(n, mu, th, base=3):
    D = np.zeros(1, dtype=np.int64)
    for i in range(n): D = np.concatenate([D, D + base**i])
    x = th - mu * D.astype(np.float64); p = np.ones(len(D))
    for s in range(1, n + 1): p *= np.abs(2 * np.cos(np.pi * x / base**s))
    return p.sum()
say('C1 flat-phase fiber, base 3')
for n in (4, 6, 8):
    say(f'  n = {n}: T(mu=0, theta=0) = {fib(n, 0, 0.0):.1f} = 4^n = {4**n}  -> rate 1.000;   mu = 3 grid sup = '
        f'{max(fib(n, 3, t / 16) for t in range(16 * 3**n // 3**(n-2) )):.1f};   unit mu = 2 at theta = -1/2: {fib(n, 2, -0.5):.1f}')
say('C2 base-4 commensurable control')
for s in (4, 6, 8, 10):
    C = 1 + 4 * np.array([sum(e * 4**i for i, e in enumerate(b)) for b in itertools.product((0, 1), repeat=s - 1)], dtype=np.int64)
    al = 2**(2 * s - 1); v = abs(np.exp(2j * np.pi * ((al * C) % 4**s) / 4**s).sum()) / 2**(s - 1)
    say(f'  s = {s}: |M_s^(4)| at alpha = 2^(2s-1) = {v:.6f}  (rate 1.000)')
for n in (3, 4, 5):
    best_all = 0; best_odd = 0
    for mu in range(0, 4**n):
        g = max(fib(n, mu, t / 8, base=4) for t in range(8 * 4**n))
        best_all = max(best_all, g)
        if mu % 2: best_odd = max(best_odd, g)
    say(f'  base-4 fiber n = {n}: sup over all mu = {best_all:.2f} (4^n = {4**n}, rate^(1/n) {best_all**(1/n):.4f});  odd mu only: {best_odd:.2f} (^(1/n) {best_odd**(1/n):.4f})')
say('C3 flat-phase pinned pool (alpha = 0)')
for k in range(2, 8):
    p = f'/tmp/b339/E_k{k}.npy'
    if not os.path.exists(p): continue
    E = np.load(p); nP = 2 * 3**(k - 1)
    say(f'  k = {k}: E(0) = {float(E[0]):.6g}  vs |P_k| 4^(2k-1) = {nP * 4**(2*k-1):.6g}  (ratio {float(E[0]) / (nP * 4**(2*k-1)):.6f})')
