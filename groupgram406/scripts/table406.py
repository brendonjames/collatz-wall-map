"""Build 406 E2 table: worst CS_r and diagonal floor per (kind, j, k); k <= 7 from full unit sweeps (raw/E2_sweep_k*.txt), k >= 8 max over the
fixed alphas in raw/E2_fixed.jsonl (372's alphas + lifts + random).  Normalization: value / 12^k; sqrt288/12 = sqrt2, so a quantity growing at
sqrt288 has value / sqrt2^(k-1) flat.  Checks: FL >= proved floor (low: Qmin_j, top: lambda(j, s) by the entrywise-product argument), CS_r <= CS_BLK."""
import json, os, glob, math
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
QMIN = {1: 2.0, 2: 4.91114312, 3: 11.00937829, 4: 25.70524871}
lam = json.load(open(R + 'E1_top_lambda.json'))
def lam_top(j, r):
    best = 0.0
    for key, v in lam.items():
        jj, s = map(int, key.split(','))
        if jj == j and s <= r: best = max(best, v['lam'] - 1e-8)
    return best
def proved(kind, j, k):
    r = k - 1 - j
    if kind == 'low':
        if k < 2 * j + 1: return None
        l = QMIN[j] / 4**j
    else:
        if r < j: return None
        l = lam_top(j, r)
    return 2 * 2**r * 2**(k - 1) * l * 18**((k - 1) / 2) / 12**k
tab = {}
for f in sorted(glob.glob(R + 'E2_sweep_k*.txt')):
    k = int(f.split('_k')[1].split('.')[0])
    for line in open(f):
        p = line.split()
        if p[0] not in ('low', 'top'): continue
        j = int(p[1][2:]); tab[(p[0], j, k)] = dict(CS=float(p[3]), FLmin=float(p[21]) if len(p) > 21 and p[20] == 'minFL' else None,
                                                    Rmax=float(p[15]), Rmin=float(p[19]), src='sweep')
fx = [json.loads(l) for l in open(R + 'E2_fixed.jsonl')]
viol = []; csblk = 0
for x in fx:
    k = x['k']
    for key, v in x['rows'].items():
        kind, j = key[:3], int(key[3:])
        if j > 0 and v['CS'] > x['rows']['low0']['CS'] * (1 + 1e-12): viol.append(('CS_r > CS_BLK', k, x['alpha'], key))
        if j > 0:
            pf = proved(kind, j, k)
            if pf and v['FL'] < pf * (1 - 1e-12): viol.append(('FL < proved', k, x['alpha'], key))
        if k < 8 or j == 0: continue
        t = tab.setdefault((kind, j, k), dict(CS=0, FLmin=1e9, Rmax=0, Rmin=1e9, src='fixed', n=0))
        t['CS'] = max(t['CS'], v['CS']); t['FLmin'] = min(t['FLmin'], v['FL']); t['Rmax'] = max(t['Rmax'], v['ratio_max']); t['Rmin'] = min(t['Rmin'], v['ratio_min']); t['n'] += 1
L = []
def say(s): print(s); L.append(s)
ks = sorted({k for (_, _, k) in tab})
for kind in ('low', 'top'):
    for j in (1, 2, 3, 4):
        say(f'--- {kind} j = {j}  (k: worst CS_r/12^k | CS/sqrt2^(k-1) | local Lambda = 12 CS_k/CS_(k-1) | min floor FL | proved floor | Tr/D range)')
        prev = None
        for k in ks:
            t = tab.get((kind, j, k))
            if not t: continue
            pf = proved(kind, j, k); lamb = 12 * t['CS'] / prev if prev else None; prev = t['CS']
            say(f"  k={k:2d} [{t['src']}{'' if t['src']=='sweep' else ' n=%d' % t['n']}]  {t['CS']:.6f}  {t['CS']/2**((k-1)/2):.5f}  "
                f"{'%.3f' % lamb if lamb else '   -  '}  {t['FLmin'] if t['FLmin'] is None else round(t['FLmin'], 6)}  {'%.6f' % pf if pf else '-'}  [{t['Rmin']:.3f}, {t['Rmax']:.3f}]")
say(f'checks over {len(fx)} fixed-alpha records: violations {len(viol)} {viol[:5]}')
say('sweep rows: FLmin is the min over ALL units; every sweep FLmin >= proved floor: ' +
    str(all(t['FLmin'] is None or proved(kd, j, k) is None or t['FLmin'] >= proved(kd, j, k) * (1 - 1e-12) for (kd, j, k), t in tab.items() if t['src'] == 'sweep')))
open(R + 'E2_table.txt', 'w').write('\n'.join(L) + '\n')
