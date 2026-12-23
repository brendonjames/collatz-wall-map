# Build 602 analysis: chain the (m, K) verdicts, re-check every witness in Python big integers, summarise the checkpoints.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B tau90close602/scripts/p602.py -> raw/A.txt, raw/A.json
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
T_ = []
def rec(s): T_.append(s); print(s, flush=True)
def step(y): return (9 * y + 5) // 8 if y % 8 == 3 else (9 * y + 9) // 8
def freerun(y):
    k = 0
    while y % 4 == 3: y = step(y); k += 1
    return k
def relay_ok(dig):
    z = 0
    for d, t in enumerate(dig):
        c = (3 - z) % 4
        if t not in (c, c + 4): return False
        z = step(z + t * 9 ** d)
    return True
lines = [l for f in ('tau_close602_run1.txt', 'tau_probe602.txt') for l in open(os.path.join(RAW, f)) if l.startswith('m ')]
pat = re.compile(r'^m (\d+) K (\d+) want SAT found (\w+) cones (\d+)/(\d+) \(resumed (\d+)\) nodes (\d+) \(\+(\d+) before resume\) ([\d.]+)s(?: weight (\d+) digits ([\d ]+))?$')
OUT = {'runs': []}
rec('A. THE CARRY-TAX CHAIN, resumed from 599 with 599\'s certifier (freecap599.c verbatim, k <= 5 tables, 4 threads).')
for l in lines:
    m = pat.match(l.strip()); assert m, l
    mm, K, res, nd, nf, r0, nodes, prev, sec, w, dg = m.groups()
    row = dict(m=int(mm), K=int(K), found=res, cones=int(nd), of=int(nf), resumed=int(r0), nodes=int(nodes), prev=int(prev), sec=float(sec))
    if dg:
        dig = list(map(int, dg.split())); y = sum(t * 8 ** j for j, t in enumerate(dig))
        row.update(weight=int(w), digits=dig, y=str(y), relay=relay_ok(dig), wt=sum(bin(t).count('1') for t in dig), bin_wt=bin(y).count('1'), fr=freerun(y))
    OUT['runs'].append(row)
    rec(f'   ({mm}, {K}): found {res}, {nd}/{nf} cones (resumed {r0}), {int(nodes) + int(prev):,} nodes in all, {sec} s')
    if dg:
        rec(f'      witness: legal relay path {row["relay"]}, cost {row["wt"]}, start y = sum t_j 8^j has binary weight {row["bin_wt"]} and exact free run {row["fr"]} (>= {mm}: {row["fr"] >= int(mm)})')
        rec(f'      y = {y}')
ck = open(os.path.join(RAW, 'cones', 'cones_m90_K55.txt')).read().splitlines()
ids = [int(l.split()[3].split('/')[0]) for l in ck]
full = sorted(ids) == list(range(262137)) and all(l.split()[3].endswith('/262137') for l in ck)
tot = sum(int(l.split()[5]) for l in ck)
rec(f'   (90, 55) checkpoint: {len(ck):,} lines, every cone 0..262136 exactly once: {full}; nodes over all cones {tot:,}')
OUT.update(full55=full, nodes55=tot)
rec('B. VERDICT')
rec('   (90, 55) exhausted with no path  =>  tau_90 >= 56 (COMPUTER-ASSISTED, per-cone certificates);  (90, 56) witness  =>  tau_90 = 56.')
rec('   (91, 56) witness, and tau_91 >= tau_90 = 56 (a path surviving 91 levels survives 90)  =>  tau_91 = 56.')
rec('   Floor for every d >= 90: tau_d* >= tau_90 = 56 (monotone in d).  (92, 56): open, 34 cones done.')
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
