"""Build 448 E1 analysis of raw/E1_sweep.txt: per relay (e3, e7): sign quadrant, N_eff(22) = Z(1/2)^2/Z(1/4), its growth rate
n = 14..22, cheapest surviving input weight tau*(22) (min S), free ladder m_20, positive free cycles below 10^5."""
import json, math
M = {}; cur = None
for l in open('raw/E1_sweep.txt'):
    t = l.split()
    if t[0] == 'MACH': cur = (int(t[1]), int(t[2])); M[cur] = {'T': {}, 'lad': {}, 'cyc': []}
    elif t[0] == 'T': M[cur]['T'][int(t[1])] = (float(t[2]), float(t[3]), int(t[4]))
    elif t[0] == 'K': M[cur]['lad'][int(t[1])] = int(t[3])
    elif t[0] == 'CYCLE': M[cur]['cyc'].append([int(x) for x in t[4:]])
L = ['  e3  e7 quad | N_eff(22) | growth/lvl | tau*(22) | m_20 | ladder slope (log2 m_K / K, K = 20) | positive free cycles < 1e5']
out = {}
def quad(a, b): return ('+' if a > 0 else '-') + ('+' if b > 0 else '-')
for (a, b), v in sorted(M.items()):
    N = {n: v['T'][n][0] ** 2 / v['T'][n][1] for n in v['T']}
    g = (N[22] / N[14]) ** (1 / 8)
    m20 = v['lad'].get(20); sl = math.log2(m20) / 20 if m20 else None
    cyc = v['cyc']; q = quad(a, b)
    out[f'{a},{b}'] = {'quad': q, 'N22': N[22], 'g': g, 'tau22': v['T'][22][2], 'm20': m20, 'slope': sl, 'cycles': cyc, 'N': N, 'lad': v['lad']}
    L.append(f' {a:+4d} {b:+4d}  {q}  | {N[22]:10.1f} | {g:6.3f} | {v["T"][22][2]:3d} | {m20} | {sl:.3f} | {cyc[:4]}{" ..." if len(cyc) > 4 else ""}')
summ = {}
for q in ['++', '+-', '-+', '--']:
    s = [o for o in out.values() if o['quad'] == q]
    gh = [o for o in s if o['cycles']]
    summ[q] = (len(s), len(gh), min(o['g'] for o in s), max(o['g'] for o in s), min(o['slope'] for o in s), max(o['slope'] for o in s))
    L.append(f'quadrant {q}: {len(s)} relays, {len(gh)} with a positive free cycle; N_eff growth {summ[q][2]:.3f}..{summ[q][3]:.3f}; ladder slope {summ[q][4]:.3f}..{summ[q][5]:.3f}')
# law test: growth > 1.2 and slope > 1.5  <=>  no positive free cycle
agree = sum(1 for o in out.values() if ((o['g'] > 1.2 and o['slope'] > 1.5) == (not o['cycles'])))
L.append(f'law "N_eff grows (>1.2/lvl) and ladder climbs (>1.5 bits/step) iff no positive free cycle": {agree}/{len(out)} relays')
json.dump(out, open('raw/E1.json', 'w'), indent=1)
open('raw/E1.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
