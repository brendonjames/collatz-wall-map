#!/usr/bin/env python3
"""defect426.py -- E1 analysis: the one-trit defect.
  (1) The two-branch identity (PROVED, checked here numerically on random real theta):
      F_(d+1)(theta; 2 + u 3^d) = |2cos(pi theta/3)| F_d(theta/3; 2) + |2cos(pi(theta-2)/3)| F_d((theta-2)/3 - u 3^(d-1); 2)
      and the ridge is the same with u = 0.  So the defect is a shift of ONE branch by a third of F_d's period 3^d.
  (2) Table of rigorous caps from raw/E1_caps.txt: defect ratio, per-trit rate, margin to the ceiling.
  (3) Lethal controls on the engine: flat mu = 0 gives 4^n; exact ridge mu = 2 is never certified below the ceiling.
usage: defect426.py OUT"""
import sys, math, random, subprocess, itertools
sys.dont_write_bytecode = True
STAR = 3.18809263
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
def F(theta, mu, n):
    s = 0.0
    for e in itertools.product((0, 1), repeat=n):
        A = sum(ei * 3 ** i for i, ei in enumerate(e)); x = theta - mu * A; p = 1.0
        for t in range(1, n + 1): p *= abs(2 * math.cos(math.pi * x / 3 ** t))
        s += p
    return s
random.seed(426); worst = 0.0; nchk = 0
for d in range(2, 9):
    for u in (0, 1, 2):
        for _ in range(6):
            th = random.uniform(0, 3 ** (d + 1))
            lhs = F(th, 2 + u * 3 ** d, d + 1)
            rhs = abs(2 * math.cos(math.pi * th / 3)) * F(th / 3, 2, d) + abs(2 * math.cos(math.pi * (th - 2) / 3)) * F((th - 2) / 3 - u * 3 ** (d - 1), 2, d)
            worst = max(worst, abs(lhs - rhs) / max(1.0, lhs)); nchk += 1
w('== (1) two-branch identity, d = 2..8, u = 0, 1, 2, random real theta')
w(f'   {nchk} checks, max relative error {worst:.2e}')
w('   Proof: the shifts mu 3^i mod 3^(d+1) are 2*3^i for i >= 1 whatever u is; only the i = 0 shift carries u 3^d.  Every')
w('   shift 2*3^i (i >= 1) is a multiple of 6, which leaves |2cos(pi x/3)| unchanged, and f(x) = |2cos(pi x/3)| f_d(x/3).  QED.')
w()
caps = {}; cur = None
for line in open('/mnt/project-files/allones426/raw/E1_caps.txt'):
    if line.startswith('# d'): t = line.split(); cur = (int(t[2]), int(t[4]), int(t[6])); caps[cur] = {}; continue
    t = line.split()
    if len(t) >= 2 and cur: caps[cur][int(t[0])] = float(t[1])
w('== (2) rigorous caps (fast engine conv426, cells as in tsup403)')
w('   d   n    N   ridge T_n(2)        T_n[exact d] (max of 2 classes)   ratio     T^(1/n)    per trit   margin to 3.18809^n')
rows = []
for (d, n, N), v in sorted(caps.items()):
    off = [b for mu, b in v.items() if mu != 2]
    if len(off) < 2 or 2 not in v: continue
    c = max(off); r = c / v[2]; tau = c ** (1 / n)
    rows.append((d, n, N, v[2], c, r, tau))
    w(f'  {d:2d}  {n:2d}  {N:3d}  {v[2]:16.4f}  {c:16.4f}                  {r:.5f}  {tau:.6f}   {math.sqrt(tau / 4):.6f}   {c / STAR ** n:.4f}  {"BELOW" if c < STAR ** n else "ABOVE"}')
w()
w('   ridge alone: T_n(2)^(1/n) per row (must stay ABOVE the ceiling: the exact ridge can never be certified):')
w('   ' + ', '.join(f'n={n}: {rg ** (1 / n):.5f}' for d, n, N, rg, c, r, tau in rows))
w(f'   ridge above ceiling in every row: {all(rg ** (1 / n) > STAR for d, n, N, rg, c, r, tau in rows)}')
w()
w('== (3) engine lethal controls')
r = subprocess.run(['/tmp/conv426', '8', '16', '0'], capture_output=True, text=True).stdout.split()
w(f'   flat mu = 0, n = 8: bound {float(r[1]):.6f} vs 4^8 = {4 ** 8}  (ratio {float(r[1]) / 4 ** 8:.9f}; must be >= 1 and ~1)')
r = subprocess.run(['/tmp/conv426', '8', '256', '2', '2185'], capture_output=True, text=True).stdout.split('\n')
w(f'   regression vs 403/369 (n = 8, N = 256, mu = 2): {r[0].split()[1]} (target 11940.9354718952)')
r2 = subprocess.run(['/tmp/conv426', '8', '64', '2185'], capture_output=True, text=True).stdout.split()
w(f'   regression vs 369 (n = 8, N = 64, mu = 2185): {r2[1]} (target 10421.9440156775)')
r3 = subprocess.run(['/tmp/conv426', '9', '64', str(2 + 3 ** 9)], capture_output=True, text=True).stdout.split()
r4 = subprocess.run(['/tmp/conv426', '9', '64', '2'], capture_output=True, text=True).stdout.split()
w(f'   tamper: claiming "exact depth 9" with mu = 2 + 3^9 inside a 9-trit fiber gives {r3[1]} = the ridge {r4[1]}: {r3[1] == r4[1]} (the defect needs the missed trit inside the fiber)')
o.close()
