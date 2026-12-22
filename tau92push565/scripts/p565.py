# Build 565 analysis: reads raw/tau_push.txt (certifier log, freecap565.c via run_tau565.py), raw/cones/*.txt (per-cone checkpoints),
# raw/k6_test.txt (exact k = 6 table regression), and chains the rungs with realblock564's certified tau_87 = tau_88 = 54.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B tau92push565/scripts/p565.py   -> raw/B.txt, raw/B.json
import os, json, re, glob
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
def step(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def fr(y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
def check_word(m, digits, K):
    if len(digits) != m: return False, 'length'
    z = 0
    for d, t in enumerate(digits):
        c = (3 - z) % 4
        if t not in (c, c + 4): return False, f'coin at {d}'
        z = step(z + t * 9**d)
    Tn = sum(t * 8**d for d, t in enumerate(digits))
    if sum(pop(t) for t in digits) != K: return False, 'weight'
    if fr(Tn) < m: return False, 'freerun'
    return True, Tn
# previous rungs: 564's log (realblock564/raw/tau_push.txt) gives tau_87 = tau_88 = 54, 54 <= tau_89 <= 55
B564 = json.load(open(os.path.join(ROOT, 'realblock564', 'raw', 'B.json')))
cert0 = {int(k): v for k, v in B564['B1']['certified'].items()}
rec('B1 THE tau_m* PUSH FROM (89, 54) (COMPUTER-ASSISTED, exact). Certifier freecap565.c = 516\'s branch-and-bound (k <= 5 exact lookahead tables) with')
rec('   depth-18 cone frontier, per-cone checkpoints and a wall clock; 4 threads, compiled and run in /tmp. Starting rungs from realblock564: '
    + ', '.join(f'tau_{m} = {v}' for m, v in sorted(cert0.items()) if m >= 86) + ', 54 <= tau_89 <= 55.')
runs = []
for ln in open(os.path.join(RAW, 'tau_push.txt')):
    ln = ln.strip()
    mm = re.match(r'm (\d+) K (\d+) want SAT found (yes|no|open) cones (\d+)/(\d+) \(resumed (\d+)\) nodes (\d+) \(\+(\d+) before resume\) ([\d.]+)s(?: weight (\d+) digits ([\d ]+))?', ln)
    if mm:
        g = mm.groups(); r = dict(m=int(g[0]), K=int(g[1]), found=g[2], cones=int(g[3]), nf=int(g[4]), resumed=int(g[5]), nodes=int(g[6]) + int(g[7]), sec=float(g[8]))
        if g[2] == 'yes':
            dg = list(map(int, g[10].split())); ok, Tn = check_word(r['m'], dg, int(g[9])); r.update(weight=int(g[9]), digits=dg, witness_ok=ok, T=str(Tn) if ok else None)
        runs.append(r)
    elif ln: runs.append(dict(note=ln))
lower = {87: 54, 88: 54}; upper = {87: 54, 88: 54, 89: 55}
for r in runs:
    if 'm' not in r: continue
    if r['found'] == 'yes': upper[r['m']] = min(upper.get(r['m'], 10**9), r['weight'])
    elif r['found'] == 'no': lower[r['m']] = max(lower.get(r['m'], 0), r['K'] + 1)
Mx = max(set(lower) | set(upper)); lo = {}; up = {}
for m in range(87, Mx + 1):
    lo[m] = max([v for k, v in lower.items() if k <= m])
    up[m] = min([v for k, v in upper.items() if k >= m] + [10**9])
cert = {m: lo[m] for m in lo if lo[m] == up[m]}
for r in runs:
    if 'm' in r:
        s = f'   ({r["m"]}, {r["K"]}): found {r["found"]}, cones {r["cones"]}/{r["nf"]}, nodes {r["nodes"]:,}, {r["sec"]:.0f} s'
        if r['found'] == 'yes': s += f', witness weight {r["weight"]}, big-integer re-check {r["witness_ok"]}'
        rec(s)
    else: rec('   ' + r['note'])
rec('   bounds after chaining (monotone: a prefix of a survivor survives): ' + ', '.join(f'{lo[m]} <= tau_{m} <= {up[m] if up[m] < 10**9 else "?"}' for m in sorted(lo)))
rec('   certified new rungs: ' + (', '.join(f'tau_{m} = {v}' for m, v in sorted(cert.items()) if m >= 89) or 'none beyond tau_88 = 54'))
floor = max(lo.values())
rec(f'   all-d floor: tau_d* >= {floor} for every d >= {min(m for m in lo if lo[m] == floor)} (monotonicity of tau_d*)')
# cone checkpoints
cones = {}
for fn in glob.glob(os.path.join(RAW, 'cones', 'cones_m*_K*.txt')):
    mm = re.search(r'cones_m(\d+)_K(\d+)', fn); key = (int(mm.group(1)), int(mm.group(2))); done = {}; nf = None
    for ln in open(fn):
        p = re.match(r'cone (\d+) (\d+) (\d+)/(\d+) nodes (\d+)', ln)
        if p: done[int(p.group(3))] = int(p.group(5)); nf = int(p.group(4))
    cones[key] = dict(done=len(done), nf=nf, nodes=sum(done.values()))
    rec(f'   cone checkpoint ({key[0]}, {key[1]}): {len(done)}/{nf} depth-18 cones exhausted ({sum(done.values()):,} nodes); every finished cone is an exhaustive "no path" for its prefix')
OUT['B1'] = dict(runs=runs, lower=lo, upper={k: v for k, v in up.items() if v < 10**9}, certified=cert, floor=floor, cones={f'{a},{b}': v for (a, b), v in cones.items()})
# k6 table regression
p = os.path.join(RAW, 'k6_test.txt')
if os.path.exists(p):
    rec('B2 EXACT k = 6 LOOKAHEAD (tested, not adopted). Regression on known UNSAT instances (k5 = 516 tables, k6 = with the exact 2^31-entry table):')
    for ln in open(p): rec('   ' + ln.rstrip())
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1, default=str)
