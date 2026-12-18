"""Build 449 P0 regression + E2 carry-debt anatomy (exact integers).
Reads raw/E1_bb_m1_63.txt, raw/E1_bb_m64plus.txt (bbtax449 output). Witness digits t_0..t_(m-1) are the octal digits of y0.
P0: tau_m* (m <= 30) against skewring410/raw/E2_relaytree_m30.txt; every m <= 78 against frontslice370's s_min.
E2: along each certified witness (m = 35..78): runs of zero digits (zero-cost = free steps), the longest one, and where it sits
relative to the seam; the free-run ladder (447) bounds a zero run of length k at depth d by the size of the image there."""
import json, math
from collections import Counter
W = {}
for f in ('raw/E1_bb_m1_63.txt', 'raw/E1_bb_m64plus.txt'):
    for l in open(f):
        t = l.split()
        if t and t[0] == 'm' and 'witness' in l:
            m = int(t[1]); s = int(t[3]); unsat = t[5] == 'yes'; sat = t[11] == 'yes'
            dig = [int(x) for x in l.split('digits')[1].split()]
            W[m] = {'s': s, 'unsat': unsat, 'sat': sat, 'dig': dig}
def step(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
L = []; out = {}
rt = {}
for l in open('/mnt/project-files/skewring410/raw/E2_relaytree_m30.txt'):
    t = l.split()
    if t[:2] == ['D', 'm']: rt[int(t[2])] = int(t[4])
fs = {int(a): int(b) for a, b in (l.split() for l in open('raw/incumbents_frontslice370.txt'))}
agree410 = sum(1 for m in rt if m in W and W[m]['s'] == rt[m] and W[m]['unsat'] and W[m]['sat'])
L.append(f'P0: tau_m* = s_min(m) independently certified (UNSAT at s-1 and SAT at s) for m = 1..{max(W)}; agrees with relaytree410 on {agree410}/{len(rt)} (m <= 30) and with frontslice370 on {sum(1 for m in W if W[m]["s"] == fs[m])}/{len(W)}')
# witness re-run
okw = 0
for m, v in W.items():
    y0 = sum(t * 8**d for d, t in enumerate(v['dig'])); y = y0; good = True
    # the relay with input digits: state y_d = image of y0 after d steps; survives iff y = 3 or 7 mod 8 each step
    for d in range(m):
        if y % 8 not in (3, 7): good = False; break
        y = step(y)
    okw += good and bin(y0).count('1') == v['s'] and y0 > 0
L.append(f'P0: witnesses re-run as positive integers through m relay steps with S_2(y0) = s: {okw}/{len(W)}')
out['P0'] = {'mmax': max(W), 'agree410': agree410, 'n410': len(rt), 'witness_ok': okw, 'n': len(W)}
# E2
rows = []
for m in range(35, max(W) + 1):
    dig = W[m]['dig']; runs = []; cur = 0; start = 0; best = (0, 0)
    for d, t in enumerate(dig):
        if t == 0:
            if cur == 0: start = d
            cur += 1
            if cur > best[0]: best = (cur, start)
        else:
            if cur: runs.append(cur)
            cur = 0
    if cur: runs.append(cur)
    # pre-seam: the witness is an integer with n = m octal digits exactly when its top digit is nonzero; trailing zeros are post-seam
    top = max(d for d, t in enumerate(dig) if t) + 1
    pre = dig[:top]; prerun = 0; c = 0
    for t in pre:
        c = c + 1 if t == 0 else 0; prerun = max(prerun, c)
    rows.append((m, W[m]['s'], best[0], best[1], prerun, top, m - top, sum(1 for t in dig if t == 0)))
L.append('E2: m | s | longest zero-digit run (start) | longest pre-seam run | octal digits n | post-seam tail m-n | zero digits')
for r in rows: L.append('  %2d | %2d | %2d (at %2d) | %2d | %2d | %2d | %2d' % r)
allpre = Counter(r[4] for r in rows)
L.append(f'E2: longest pre-seam zero run over m = 35..{max(W)}: max {max(r[4] for r in rows)}, histogram {dict(sorted(allpre.items()))}')
L.append(f'E2: zero-digit share of the witnesses: {sum(r[7] for r in rows)/sum(r[0] for r in rows):.3f}; mean post-seam tail {sum(r[6] for r in rows)/len(rows):.2f}')
out['E2'] = rows
json.dump(out, open('raw/E2.json', 'w'))
open('raw/E2.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:3] + L[-3:]))
