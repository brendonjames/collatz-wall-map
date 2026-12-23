# Build 607 analysis (p606.py adapted): threshold 46 = offray46_606/raw/th46_175.txt (45 cells) + this build's raw/th46_resume.txt (the rest);
# checks the cell list against offray7bit596/raw/cells175.txt, collects every verdict, and combines with 596's certificate on the 47 cell (>= 48).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B offray48_607/scripts/p607.py   -> raw/A.txt, raw/A.json
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
cells = [tuple(map(int, l.split())) for l in open(os.path.join(ROOT, 'offray7bit596', 'raw', 'cells175.txt')) if l.strip()]
B596 = json.load(open(os.path.join(ROOT, 'offray7bit596', 'raw', 'B.json')))
def parse(fn, TH):
    res = {}; cur = None; wall = {}
    for l in open(fn):
        m = re.match(r'cell c (\d+) t (\d+) TH (\d+):', l)
        if m: cur = (int(m.group(1)), int(m.group(2))); res[cur] = None if int(m.group(3)) == TH else 'wrongTH'
        m2 = re.search(r'=> NO SURVIVORS: floor >= (\d+)', l); m3 = re.search(r'=> SURVIVORS (\d+) residues, floor >= (\d+)', l)
        if cur and res.get(cur) is None and m2: res[cur] = ('dead', int(m2.group(1)))
        if cur and res.get(cur) is None and m3: res[cur] = ('alive', int(m3.group(1)), int(m3.group(2)))
        m4 = re.search(r'\(cell wall ([\d.]+) s\)', l)
        if m4 and cur: wall[cur] = float(m4.group(1))
    return res, wall
res, wall = parse(os.path.join(ROOT, 'offray46_606', 'raw', 'th46_175.txt'), 46); r2, w2 = parse(os.path.join(RAW, 'th46_resume.txt'), 46)
overlap = set(res) & set(r2); res.update(r2); wall.update(w2); TH = 46
inlist = all(c in cells for c in res); dead = [c for c in cells if res.get(c) and res[c][0] == 'dead' and res[c][1] == TH]
alive = {c: res[c] for c in cells if res.get(c) and res[c][0] == 'alive'}; todo = [c for c in cells if not res.get(c)]
rec(f'A46 threshold 46: 606 ran {len(res) - len(r2)} cells, this build {len(r2)} more (overlap {len(overlap)}); all from cells175.txt: {inlist}; '
    f'NO SURVIVORS {len(dead)}, SURVIVORS {len(alive)}, not run {len(todo)}; this build\'s engine wall {sum(w2.values()):.0f} s')
for c, v in alive.items(): rec(f'   cell {c}: {v[1]} residues survive L = 108, least joint bound {v[2]}')
full = len(dead) == len(cells)
if full: rec(f'   every one of the 175 cells ends NO SURVIVORS at threshold 46: each is certified >= 46 (COMPUTER-ASSISTED)')
OUT['46'] = dict(run=len(res), here=len(r2), overlap=len(overlap), dead=len(dead), alive={f'{a} {b}': v for (a, b), v in alive.items()}, todo=[list(c) for c in todo], full=full, inlist=inlist, wall=sum(w2.values()))
c47 = B596.get('closed') is True
rec(f'B the 47 cell (c, t) = (531,440, 62,157): certified >= 48 in offray7bit596 (B.json closed = {c47})')
g46 = OUT.get('46', {}).get('full') and c47
rec(f'B so: wt_3(2^n) <= D - 46 for every n > 8 off the 2^8 shadow ray: {bool(g46)}' + (' (COMPUTER-ASSISTED)' if g46 else ' (OPEN)'))
if False:
    rec(f'   threshold 48 started: {OUT["48"]["dead"]} of 175 cells certified >= 48 so far, {len(OUT["48"]["alive"])} with survivors, {len(OUT["48"]["todo"])} not yet run')
OUT['c47'] = c47; OUT['g46'] = bool(g46)
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
