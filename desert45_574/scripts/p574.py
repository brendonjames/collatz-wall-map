# Build 574 merger/analysis: sums the shard checkpoint raw/shards_R<R>.txt and the top levels raw/top_R<R>.txt of desert574,
# checks levels 0..40 against realblock564/raw/desert_R40.txt, re-derives tau_d* from scratch (no lookahead tables), and states the all-size bound.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B desert45_574/scripts/p574.py   -> raw/B.txt, raw/B.json
import os, json, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
def fr(y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8; k += 1
    return k
ck = sorted(glob.glob(os.path.join(RAW, 'shards_R*.txt')))[-1]; R = int(re.search(r'R(\d+)', ck).group(1))
top = open(os.path.join(RAW, f'top_R{R}.txt')).read().split('\n'); head = top[0]; FL = int(head.split()[4]); NF = int(head.split()[6])
nodes = {}; M = {}; arg = {}; best = {}
for ln in top[1:]:
    p = ln.split()
    if p and p[0] == 'L': q = int(p[1]); nodes[q] = int(p[3]); M[q] = int(p[5]); arg[q] = int(p[7], 16)
    if p and p[0] == 'best':
        for d, v in enumerate(map(int, p[1:]), 1):
            if v >= 0: best[d] = min(best.get(d, 10**9), v)
done = {}; ovf = 0
for ln in open(ck):
    p = ln.split()
    if not p or p[0] != 'S': continue
    i = int(p[1]); done[i] = 1; ovf |= int(p[7]); k = 9
    nl = R - FL + 1
    nd = list(map(int, p[k:k + nl])); k += nl + 1; Ms = list(map(int, p[k:k + nl])); k += nl + 1; ag = [int(v, 16) for v in p[k:k + nl]]; k += nl + 1; bs = list(map(int, p[k:]))
    for j, q in enumerate(range(FL, R + 1)):
        nodes[q] = nodes.get(q, 0) + nd[j]
        if nd[j] and (Ms[j] > M.get(q, -1) or (Ms[j] == M.get(q, -1) and ag[j] < arg[q])): M[q] = Ms[j]; arg[q] = ag[j]
    for d, v in enumerate(bs, 1):
        if v >= 0: best[d] = min(best.get(d, 10**9), v)
complete = len(done) == NF
rec(f'B1 BIT-DESERT TREE TO LEVEL R = {R} (weight {R + 2}) (COMPUTER-ASSISTED, exact 256-bit). {head}')
rec(f'   shards finished: {len(done)}/{NF} (frontier = level {FL}); overflow flag {ovf}; complete: {complete}')
old = {}
for ln in open(os.path.join(ROOT, 'realblock564', 'raw', 'desert_R40.txt')):
    p = ln.split()
    if p and p[0] == 'L': old[int(p[1])] = (int(p[5]), int(p[7]), int(p[11], 16))
agree = all(nodes[q] == old[q][0] and M[q] == old[q][1] and arg[q] == old[q][2] for q in range(0, min(R, 40) + 1)) if complete else None
rec(f'   levels 0..{min(R, 40)} (nodes, M(r), smallest argmax) equal realblock564/raw/desert_R40.txt exactly: {agree}')
Dm = 0; tab = {}
for q in range(R + 1):
    Dm = max(Dm, M[q]); tab[q] = dict(nodes=nodes[q], M=M[q], Dmax=Dm, arg=str(arg[q]))
    if q >= 36: rec(f'   level {q:2d} (weight {q + 2}): nodes {nodes[q]:>14,}  M(r) = {M[q]}  D_max = {Dm}  argmax T = {arg[q]} (weight {pop(arg[q])}, free run {fr(arg[q])})')
okarg = all(pop(arg[q]) == q + 2 and fr(arg[q]) == M[q] for q in range(R + 1))
rec(f'   every level\'s smallest argmax start has binary weight r + 2 and free run M(r) (big-integer re-check): {okarg}')
inc = {int(a): int(b) for a, b in (ln.split() for ln in open(os.path.join(ROOT, 'freecap8_478', 'raw', 'incumbents_frontslice370.txt')) if ln.strip())}
tau = {d: best[d] + 2 for d in sorted(best)}
dmax = max(d for d in tau) if complete else None
agree_tau = all(tau[d] == inc[d] for d in tau if d in inc)
rec(f'   tau_d* re-derived from the tree alone (least level reaching free run >= d, plus 2), d = 1..{dmax}: equal to the archived table: {agree_tau}')
rec('   ' + ' '.join(f'{d}:{tau[d]}' for d in sorted(tau) if d >= 60))
if complete:
    rec(f'   ALL-SIZE THEOREM (COMPUTER-ASSISTED, exact): no positive start of binary weight <= {R + 2} free-runs more than D_max = {Dm} steps, at any size.')
    rec(f'   (The tree is exactly the set of weight-(r+2) starts that can matter, by 562\'s prefix lemma; every node\'s free run is exact.)')
    rec(f'   Hence tau_d* >= {R + 3} for every d > {Dm}: a start free-running d > {Dm} steps needs weight >= {R + 3}.')
OUT['B1'] = dict(R=R, FL=FL, shards=len(done), NF=NF, complete=complete, overflow=ovf, agree564=agree, levels=tab, tau=tau, agree_tau=agree_tau, Dmax=Dm, argok=okarg)
json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n')
