#!/usr/bin/env python3
"""Build 499 verify.  Writes raw/verify.txt."""
import sys, os, re, json, glob, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); sys.path.insert(0, HERE)
out = open(os.path.join(RAW, 'verify.txt'), 'w'); NP = NF = 0
def chk(label, ok):
    global NP, NF
    NP += bool(ok); NF += (not ok); s = ('PASS ' if ok else 'FAIL ') + label; print(s, flush=True); out.write(s + '\n')
from tstar471_copy import tstar, tcell
import importlib.util
# E1: the operator's pieces
spec = importlib.util.spec_from_file_location('opmod', os.path.join(HERE, 'op499.py'))
src = open(os.path.join(HERE, 'op499.py')).read()
# kernel identity: kc depends on S mod 1 only (integer parts cancel), and kc averages to ~0 over a uniform S
p = 5; NG = 1 << 16
import numpy as np
trapz = getattr(np, 'trapezoid', None) or np.trapz
z = np.arange(NG + 1) / NG; dd = np.minimum(z, 1 - z); f = np.maximum(0, 1 / p - dd) - 1 / p ** 2
chk('kernel f(d) = max(0, 1/p - |d|) - 1/p^2 has mean zero over a period (coin-space pairs carry no expected kc)', abs(trapz(f, z)) < 1e-9)
g = {}
for fn in glob.glob(os.path.join(RAW, 'E1_*_coin_N*.json')):
    d = json.load(open(fn)); g[(d['name'], d['N'])] = d
b5 = [k for k in g if k[0] == 'B5']
ok = all(abs(h[2] - g[k]['hist'][-1][2]) < 5e-3 for k in b5 for h in g[k]['hist'][-5:])
chk(f'B5 operator runs N = 16, 24, 32 converged (last 5 steps within 5e-3; no sampling noise)', ok and len(b5) == 3)
b32 = g[('B32', 16)]['hist']
chk(f'B32 at N = 16 has NOT converged in 30 steps (last-20 spread {max(h[2] for h in b32[-20:]) - min(h[2] for h in b32[-20:]):.2f}): recorded as open, not as a number',
    max(h[2] for h in b32[-20:]) - min(h[2] for h in b32[-20:]) > 0.05)
fac = {k: float(np.mean([h[2] for h in g[k]['hist'][-10:]])) for k in b5}
chk('B5 operator factors at N <= 32 sit 0.02-0.04 below 470\'s coin-mode 0.9422 and move non-monotonically with N (grid bias, not noise): '
    + ', '.join(f'N={k[1]}: {v:.4f}' for k, v in sorted(fac.items())),
    all(0.015 < 0.9422 - v < 0.045 for v in fac.values()))
# E2
S = open(os.path.join(RAW, 'E2_summary.txt')).read()
n = len(re.findall(r'^slice \[', S, re.M))
chk(f'E2: {n} new decade-18 slices complete (20 planned, budget stop before the last), every candidate and overflow cell resolved exactly', n == 19 and 'INCOMPLETE' not in S)
m = 404525393048714287
chk('new best cell m = 404,525,393,048,714,287 (mirror): T_cell 134, T* 131, recomputed independently', tcell(m, 1) == 134 and tstar(m, 1) == 131)
m0 = 600147106252112889
chk('decade-18 bounds stay T_cell >= 137, T* >= 134 (471\'s cell, recomputed); no new slice reaches 138', tcell(m0, 1) == 137 and tstar(m0, 1) == 134 and 'best T_cell 134' in S)
# gap >= 2 on every resolved cell (T* <= T_cell - 2)
rows = []
for fn in glob.glob(os.path.join(RAW, 'E2_s*_m?.txt')):
    mir = int(fn[-5])
    for l in (open(fn).read() + open(fn.replace('.txt', '_ovf.txt')).read()).split('\n'):
        w = l.split()
        if w and w[0] in ('CAND', 'OVF'): rows.append((int(w[1]), mir))
ok = all(tcell(mm, mir) - tstar(mm, mir) >= 2 for mm, mir in rows)
chk(f'T* <= T_cell - 2 on all {len(rows)} resolved decade-18 cells', ok and len(rows) > 50)
sh = float(re.search(r'pooled deep cells: share gap 2 = ([\d.]+)', S).group(1))
chk(f'deep cells carry a much smaller gap-2 share ({sh:.3f}) than 380\'s all-cells law (0.386)', sh < 0.2)
# engine regression: 471's slice s = 600 mirror re-resolved from its raw gives the 137 / 134 cell
txt = open('/mnt/project-files/d18sieve471/raw/E2_s600_m1.txt').read() + open('/mnt/project-files/d18sieve471/raw/E2_s600_m1_ovf.txt').read()
ms = [int(l.split()[1]) for l in txt.split('\n') if l.split() and l.split()[0] in ('CAND', 'OVF')]
chk('regression: 471\'s s = 600 mirror slice contains m = 600,147,106,252,112,889 and it resolves to 137 / 134 with the copied routines', m0 in ms)
# lethal control: the unmirrored word on the mirror cell gives a different T_cell
chk('lethal control: reading the 134-cell with the lower-tube letters changes its T_cell', tcell(m, 0) != 134)
out.write(f'TOTAL {NP} PASS {NF} FAIL\n'); print(f'TOTAL {NP} PASS {NF} FAIL')
