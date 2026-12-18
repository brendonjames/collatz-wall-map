"""Build 446 P0: the resonance calendar. Reads raw/cal_<M>.txt (cov446 cal), finds the exact minimal period of
Dbar_j(d)/Tbar_j(d) in d, the resonant phase set (ratio > 1/2) and the zero-collision phase set (ratio = -1 exactly),
per machine and age j.  Writes raw/P0_calendar.txt and raw/P0_calendar.json."""
import json, sys
from collections import Counter
out = {}; L = []
for M in ['B32', 'B52', 'B32P']:
    rows = {}
    for line in open(f'raw/cal_{M}.txt'):
        t = line.split(); j, ordr, d = int(t[1]), int(t[2]), int(t[3]); rows.setdefault(j, {})[d] = (float(t[5]), float(t[6]), float(t[7]), int(t[4]))
    out[M] = {}
    for j in sorted(rows):
        R = rows[j]; n = len(R); seq = [R[d][2] for d in range(n)]
        per = next(p for p in range(1, n + 1) if n % p == 0 and all(abs(seq[d] - seq[d % p]) < 1e-12 for d in range(n)))
        res = [d for d in range(per) if seq[d] > 0.5]; zero = [d for d in range(per) if seq[d] == -1.0]
        mean = sum(seq[:per]) / per
        vals = Counter(round(seq[d], 6) for d in range(per))
        out[M][j] = {'order': n, 'period': per, 'resonant': res, 'n_res': len(res), 'n_zero': len(zero), 'mean_ratio': mean,
                     'max': max(seq[:per]), 'argmax': seq.index(max(seq[:per])), 'n_distinct': len(vals)}
        L.append(f'{M} j={j}: phase orbit {n}, exact period of Dbar/Tbar = {per}; resonant (>1/2): {len(res)} = {len(res)/per:.4f} of phases;'
                 f' never-collide (=-1): {len(zero)} = {len(zero)/per:.4f}; mean over period {mean:+.6f}; max {max(seq[:per]):.4f} at d={out[M][j]["argmax"]}; distinct values {len(vals)}')
        if len(res) <= 40: L.append(f'      resonant phases mod {per}: {res}')
        else: L.append(f'      resonant phases mod {per}: {res[:40]} ...')
json.dump(out, open('raw/P0_calendar.json', 'w'), indent=1)
open('raw/P0_calendar.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
