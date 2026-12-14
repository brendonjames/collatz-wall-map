"""Build 372: tables from NEST_k2_10.jsonl (sup over the alphas run at each k).  Rate per trit = (Lambda/32)^(1/6) (0.9253 <-> 20.09, 0.8978 <-> 16.76)."""
import json, math
rows = [json.loads(l) for l in open('/mnt/project-files/nestedblock372/raw/NEST_k2_10.jsonl')]
def sup(k, f): return max(f(d) for d in rows if d['k'] == k)
rate = lambda L: (L / 32) ** (1 / 6)
out = ['k | E | BLK (r=k-1) | CS_BLK | low: j=1,2,3 bundled trits (r=k-1-j) | top: j=1,2,3 | CS / (2 sqrt288^(k-1))']
prev = {}
for k in range(2, 11):
    e = sup(k, lambda d: d['E_12k']); b = sup(k, lambda d: d['BLK_low'][str(k - 1)]); c = sup(k, lambda d: d['CS_12k'])
    lo = [sup(k, lambda d, j=j: d['BLK_low'][str(k - 1 - j)]) if k - 1 - j >= 0 else None for j in (1, 2, 3)]
    tp = [sup(k, lambda d, j=j: d['BLK_top'][str(k - 1 - j)]) if k - 1 - j >= 0 else None for j in (1, 2, 3)]
    cr = sup(k, lambda d: d['CS_12k'] * 12**d['k'] / (2 * math.sqrt(288)**(d['k'] - 1)))
    f = lambda v: '—' if v is None else f'{v:.4f}'
    out.append(f'{k} | {e:.4f} | {b:.4f} | {c:.4f} | ' + ', '.join(f(v) for v in lo) + ' | ' + ', '.join(f(v) for v in tp) + f' | {cr:.4f}')
    prev[k] = dict(E=e, BLK=b, CS=c, lo=lo, tp=tp)
out.append('growth Lambda = 12 * (value_k / value_(k-1)) averaged over k = 4..8 (worst-E alpha available there) and 6..10:')
for name, get in (('E', lambda k: prev[k]['E']), ('BLK', lambda k: prev[k]['BLK']), ('CS_BLK', lambda k: prev[k]['CS']),
                  ('low j=1', lambda k: prev[k]['lo'][0]), ('low j=2', lambda k: prev[k]['lo'][1]), ('low j=3', lambda k: prev[k]['lo'][2]),
                  ('top j=1', lambda k: prev[k]['tp'][0]), ('top j=2', lambda k: prev[k]['tp'][1]), ('top j=3', lambda k: prev[k]['tp'][2])):
    for a, z in ((4, 8), (6, 10)):
        try:
            L = 12 * (get(z) / get(a)) ** (1 / (z - a)); out.append(f'  {name:8s} k = {a}..{z}: Lambda {L:.2f}, per trit {rate(L):.4f}')
        except TypeError: pass
out.append(f'reference: sqrt(288) = {math.sqrt(288):.4f}, per trit {rate(math.sqrt(288)):.5f}; 0.8978 <-> Lambda {32 * 0.897791**6:.3f}')
open('/mnt/project-files/nestedblock372/raw/TABLE372.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
