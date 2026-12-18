# Build 477 E2: exact integer resonance calendar, ages 2..5 (raw/cal_<M>_j<j>.txt from cov477 cal).
# Exact period (least p | order with the (sumD, sumT) sequence p-periodic), exact phase sum of Dbar over one period,
# resonant phases (Dbar/Tbar > 1/2), never-collide phases (Dbar = -Tbar). Cross-checks j <= 4 against ballcov446's P0_calendar.json.
import os, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'ballcov446')): ARCH = '/mnt/project-files'
old = json.load(open(os.path.join(ARCH, 'ballcov446', 'raw', 'P0_calendar.json')))
out = {}; L = []
def p(s): L.append(s); print(s)
p('Build 477 E2: exact integer calendar (weights 2^(3j-S) as integers; sums over all u mod 2^(3j))')
for M in ('B32', 'B52', 'B32P'):
    out[M] = {}
    for j in (2, 3, 4, 5):
        f = os.path.join(RAW, f'cal_{M}_j{j}.txt')
        if not os.path.exists(f): continue
        seq = []; ordv = None
        for l in open(f):
            t = l.split()
            if t[0] == 'ORD': ordv = int(t[2])
            else: seq.append((int(t[4]), int(t[5])))
        if len(seq) != ordv: p(f'{M} j={j}: incomplete ({len(seq)}/{ordv})'); continue
        per = None
        for q in sorted(x for x in range(1, ordv + 1) if ordv % x == 0):
            if all(seq[i] == seq[i % q] for i in range(ordv)): per = q; break
        one = seq[:per]
        sumD = sum(a for a, b in one)
        res = [d for d, (a, b) in enumerate(one) if 2 * a > b]
        never = [d for d, (a, b) in enumerate(one) if a == -b]
        mx = max(a / b for a, b in one)
        rec = dict(order=ordv, period=per, period_is_8j=(per == 8**j), phase_sum_zero=(sumD == 0), n_res=len(res), n_never=len(never),
                   max_ratio=mx, resonant_first=res[:12])
        if str(j) in old[M]:
            o = old[M][str(j)]
            rec['match446'] = (o['period'] == per and o['n_res'] == len(res) and o['n_zero'] == len(never) and o['resonant'] == res and abs(o['max'] - mx) < 1e-9)
        out[M][j] = rec
        p(f'{M:5s} j={j}: order {ordv:6d}  period {per:6d} (= 8^j: {per == 8**j})  sum of Dbar over one period = {sumD} (exactly 0: {sumD == 0})  '
          f'resonant {len(res)} = {100*len(res)/per:.1f}%  never-collide {len(never)}  max Dbar/Tbar {mx:.3f}' + (f'  matches 446: {rec["match446"]}' if 'match446' in rec else ''))
json.dump(out, open(os.path.join(RAW, 'E2_calendar.json'), 'w'), indent=1)
open(os.path.join(RAW, 'E2_calendar.txt'), 'w').write('\n'.join(L) + '\n')
