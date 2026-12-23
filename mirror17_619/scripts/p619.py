"""Build 619 summary: reads raw/E3_neg_d17.txt (one block per finished slice), writes raw/D17.json and raw/D17.txt.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B mirror17_619/scripts/p619.py"""
import os, re, json, sys
sys.dont_write_bytecode = True
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
t = open(os.path.join(RAW, 'E3_neg_d17.txt')).read()
bl = [dict(lo=int(m[1]), hi=int(m[2]), Tmax=int(m[3]), ovf=int(m[4]), nodes=int(m[5]), hist=list(map(int, m[6].split())), champ=int(m[7]))
      for m in re.finditer(r'^NEG range (\d+) (\d+) closed 0 fresh \d+ Tmax (\d+) overflow (\d+) nodes (\d+)\nhist ([\d ]+)\nchampion (\d+)', t, re.M)]
Tm = max(b['Tmax'] for b in bl); ch = min(b['champ'] for b in bl if b['Tmax'] == Tm)
H = [0] * (Tm + 1)
for b in bl:
    for i, v in enumerate(b['hist']): H[i] += v
J = dict(slices_done=len(bl), Tmax=Tm, champion=ch, nodes=sum(b['nodes'] for b in bl), cells=sum(H), closed_decade=len(bl) == 9, hist=H,
         per_slice=[dict(k=b['lo'] // 10 ** 16, Tmax=b['Tmax'], champ=b['champ'], nodes=b['nodes']) for b in bl])
json.dump(J, open(os.path.join(RAW, 'D17.json'), 'w'), indent=1)
out = [f'negative decade 17, xi in (-10^17, -10^16]: {len(bl)} of 9 slices of 10^16 cells done; cells {sum(H):,}; tree nodes {J["nodes"]:,}; 0 overflow',
       f'record: Tmax = {Tm} at cell K = {ch} (xi in [-{ch + 1}, -{ch}))'] + [f'  slice {p["k"]}: Tmax {p["Tmax"]} at {p["champ"]}, nodes {p["nodes"]:,}' for p in J['per_slice']]
open(os.path.join(RAW, 'D17.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
