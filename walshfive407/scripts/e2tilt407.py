"""Build 407 E2b: what the mirror-odd part is made of.  At rho = 1 the counts mod 32 are mirror-symmetric up to 4 (the ghost words), so with
cnt(u) = cnt(u'), pi-(u)/pi+(u) = tanh( (ln L(u) - ln L(u')) / 2 ),  L(u) = E_count[rho^S | z = u] (the tilt's Laplace transform of the weight law at u).
Exact identity wherever cnt(u) = cnt(u').  First order: ln L(u) - ln L(u') ~ -ln2 * (mean S at u - mean S at u').  Measured: the correlation of
pi-/pi+ with the mean-weight gap, the share of |pi-|_1 carried by the ghost residues and their mirror partners, n = 8..27."""
import sys, os, json, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib407 import MACH
from treeio407 import counts
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
L = []
def say(s): print(s, flush=True); L.append(s)
GH = {'B32': (-5, -9), 'B32P': (7, -5), 'B52': (-5 * pow(17, -1, 32), -pow(17, -1, 32))}
def mirror(m, h, u):
    if m == 'B32': return (h - 14 - u) % 32
    if m == 'B32P': return (h + 2 - u) % 32
    return (h - 6 * pow(17, -1, 32) - u) % 32
for m in ('B32', 'B32P', 'B52'):
    P = MACH[m][0]; say(f'=== {m}: n | tanh identity max error (where counts match) | corr(pi-/pi+, -ln2 * mean-weight gap) | slope | ghost + partner share of |pi-|_1')
    for n in range(8, 28):
        h = pow(P, n, 32); A = counts(m)[n].reshape(90, -1, 32).sum(1).astype(float)   # w x u
        w = np.arange(90); cnt = np.maximum(A.sum(0), 1); Lp = (A * 0.5**w[:, None]).sum(0) / cnt; mw = (A * w[:, None]).sum(0) / cnt
        pt = (A * 0.5**w[:, None]).sum(0); pi = pt / pt.sum(); mi = np.array([mirror(m, h, u) for u in range(32)])
        pp = (pi + pi[mi]) / 2; pm = (pi - pi[mi]) / 2
        same = (cnt == cnt[mi]) & (A.sum(0) > 0); err = np.abs(pm[same] / pp[same] - np.tanh((np.log(Lp[same]) - np.log(Lp[mi][same])) / 2)).max() if same.any() else float('nan')
        nsame = int(same.sum())
        x = -np.log(2) * (mw - mw[mi]); y = pm / pp; cor = np.corrcoef(x, y)[0, 1]; sl = np.polyfit(x, y, 1)[0]
        gh = set()
        for g in GH[m]: gh.add(g % 32); gh.add(int(mi[g % 32]))
        share = np.abs(pm[list(gh)]).sum() / np.abs(pm).sum()
        say(f'  {n:2d} | {err:.1e} ({nsame}/32 residues with equal counts) | {cor:+.4f} | {sl:.3f} | {share:.3f}')
open(R + 'E2_tilt.txt', 'w').write('\n'.join(L) + '\n')
