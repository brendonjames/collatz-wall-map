# Build 508 E1 table: reads raw/P0_ladder_B32.txt and raw/E1_ladder_B32.txt, writes raw/E1_table.txt and raw/E1_table.json.
import os, json, math
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
def step(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
rows = []
for f in ('P0_ladder_B32.txt', 'E1_ladder_B32.txt'):
    for l in open(os.path.join(RAW, f)):
        if not l.startswith('K '): continue
        t = l.split(); K = int(t[1]); m = int(t[3]); r2 = int(t[9]); r3 = int(t[11]); word = t[19]
        fr = freerun(m); sw = sum(1 for i in range(len(word) - 1) if word[i] != word[i + 1])
        runs = []; c = 1
        for i in range(1, len(word)):
            if word[i] == word[i - 1]: c += 1
            else: runs.append(c); c = 1
        runs.append(c)
        shadow = fr >= K + 1 and r2 == step(m)
        wall = float(l.split('wall')[1])
        rows.append(dict(K=K, m=m, slope=math.log2(m) / K, r2=r2, r3=r3, g2=r2 / m, g3=r3 / m, fr=fr, sw=sw, maxrun=max(runs), word=word, shadow=shadow, wall=wall, nbelow=int(t[13])))
L = []
for r in rows:
    L.append(f"K {r['K']:2d}  m_K {r['m']}  log2/K {r['slope']:.4f}  r2/m {r['g2']:.4f}  r3/m {r['g3']:.4f}  freerun(m_K) {r['fr']}  switches {r['sw']}  longest run {r['maxrun']}  r2 = step(m_K): {r['shadow']}  wall {r['wall']} s")
xs = [r['K'] for r in rows]; ys = [math.log2(r['m']) for r in rows]
n = len(xs); mx = sum(xs) / n; my = sum(ys) / n; b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx)**2 for x in xs); a = my - b * mx
L.append(f'fit log2 m_K = {b:.4f} K + {a:.3f} over K = {xs[0]}..{xs[-1]}')
sh = [r for r in rows if r['fr'] >= r['K'] + 1]
L.append(f"over-delivering records (freerun(m_K) >= K+1): {len(sh)}; of these r_(2) = step(m_K): {sum(r['shadow'] for r in sh)}")
L.append(f"switch rate of records K >= 45: {sum(r['sw'] for r in rows if r['K'] >= 45) / sum(r['K'] - 2 for r in rows if r['K'] >= 45):.3f} per step")
open(os.path.join(RAW, 'E1_table.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[-28:]))
json.dump(dict(rows=[{k: (str(v) if isinstance(v, int) and v > 2**53 else v) for k, v in r.items()} for r in rows], slope=b, icpt=a), open(os.path.join(RAW, 'E1_table.json'), 'w'), indent=0)
