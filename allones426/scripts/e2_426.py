#!/usr/bin/env python3
"""e2_426.py -- E2 part 1: the 3-group picture on the champion beta = -1/2, measured exactly (from raw/P0.json).
  groups: off-ridge (exact depth d <= 7), exact depth (8 <= d < m), pinned spine (d = m, the single all-ones base).
  Measures each group's growth, the per-depth decay of the deep groups against 2/3.18809, and the spine's value
  |G_m(1)| (beta * a^-1 = 1 on the spine, so the spine is the explicit product prod_t |2cos(pi/3^t)|).
usage: e2_426.py OUT"""
import sys, json, math
sys.dont_write_bytecode = True
STAR = 3.18809263
P = json.load(open('/mnt/project-files/allones426/raw/P0.json'))
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
ms = sorted(int(k) for k in P)
G = {}
for m in ms:
    s = {int(d): v for d, v in P[str(m)]['split'].items()}
    G[m] = (sum(v for d, v in s.items() if d <= 7), sum(v for d, v in s.items() if 8 <= d < m), P[str(m)]['spine'], P[str(m)]['V'])
w('== E2.1 three groups on beta = -1/2 (exact sums)')
w('   m    off-ridge(d<=7)   exact-depth(8<=d<m)   spine(d=m)     V_m        shares (off / exact / spine)')
for m in ms:
    a, b, c, V = G[m]; w(f'  {m:2d}  {a:16.3f}  {b:18.3f}  {c:12.4f}  {V:14.3f}   {a / V:.4f} / {b / V:.4f} / {c / V:.4f}')
w()
w('   two-step growth (m -> m+2, square-rooted, to iron out the parity wobble):')
for m in ms:
    if m + 2 in G and m >= 8:
        g = [math.sqrt(G[m + 2][k] / G[m][k]) if G[m][k] > 0 else float('nan') for k in range(4)]
        w(f'     m = {m:2d}: off {g[0]:.4f}  exact {g[1]:.4f}  spine {g[2]:.4f}  total {g[3]:.4f}   (ceiling {STAR})')
w()
w('== E2.2 per-depth decay of the deep groups at m = 18: mass(d+1)/mass(d), against 2/3.18809 = %.5f' % (2 / STAR))
s = {int(d): v for d, v in P['18']['split'].items()}
w('   ' + ', '.join(f'd={d}->{d + 1}: {s[d + 1] / s[d]:.4f}' for d in range(9, 17)))
w('   reading: each extra exact-depth trit halves the head count and multiplies the per-base mass by ~1.25 = 3.188/2.55;')
w('   the deep groups decay like (2/ceiling)^d, so the series over depths converges geometrically on this beta.')
w()
w('== E2.3 the pinned spine is explicit')
for m in (6, 10, 14, 18):
    sp = 1.0
    for t in range(1, m + 1): sp *= abs(2 * math.cos(math.pi / 3 ** t))
    w(f'   m = {m:2d}: prod_t |2cos(pi/3^t)| = {sp:.4f}; P0 spine value {P[str(m)]["spine"]:.4f}; match {abs(sp - P[str(m)]["spine"]) < 1e-6 * sp}; spine/2^m = {sp / 2 ** m:.5f}')
w('   the spine grows at exactly 2 per trit (its value tends to c * 2^m, c = prod_t cos(pi/3^t) = %.6f), far below 3.18809:' % math.prod(math.cos(math.pi / 3 ** t) for t in range(1, 60)))
w('   the all-ones base is the LEAST dangerous point of its own cylinder.  Its danger is its children, not itself.')
o.close()
