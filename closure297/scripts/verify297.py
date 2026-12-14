"""Build 297 verification for #406 weight 12.
V1 coverage: walk the refinement tree from the root (level 0, no small exponents) and check every branch ends in a certificate
   from 287 / 290 / 297, or in the folded tail (level 20, no exponent <= 20), or (11 fixed exponents) in a direct exact check.
V2 cold-cache rerun of a sample of 297 certificates in a fresh process.
V3 planted control: c*2^n = 1 + sum of 11 powers of 3 with a known solution must come back ALIVE through the same lens.
V4 stage-1 tail period check: (j,[j]) and (j+144,[j+144]) give identical lens statistics.
usage: python3 -I verify297.py
"""
import sys, os, json, glob, random, time
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, fiber_run, mult_order
PF = '/mnt/project-files'; RAW = os.path.join(PF, 'closure297', 'raw')
out = []
def log(s): print(s, flush=True); out.append(str(s))
certs = {}
srcs = [f'{PF}/lens287/raw/w12_cert287.json'] + sorted(glob.glob(f'{PF}/dualsqueeze290/raw/w12_resume290*.json')) + sorted(glob.glob(f'{RAW}/w12_297_*.json')) + sorted(glob.glob(f'{RAW}/kill297_*.json'))
for f in srcs:
    d = json.load(open(f))
    for c in d['cert']: certs.setdefault((c['k'], tuple(c['E'])), (os.path.relpath(f, PF), c))
log(f'V1 certificates loaded: {len(certs)} distinct nodes from {len(srcs)} files')
tail_ok = all(r['killed_by_6481'] == r['base_survivors'] for r in json.load(open(f'{RAW}/tail297d_all.json')))
t1 = json.load(open(f'{RAW}/tail297_all.json'))['rows']
tail_ok &= len(t1) == 144 and {r['res'] for r in t1 if r['alive'] != 0} == {r['res'] for r in json.load(open(f'{RAW}/tail297d_all.json'))}
log(f'   tail fold (all j >= 21 via 144 residues + 6481 ghost killer) consistent: {tail_ok}')
used = {}; uncovered = []; direct = 0
def is_pow2(x): return x > 0 and x & (x - 1) == 0
def walk(k, E):
    global direct
    if (k, E) in certs: used[(k, E)] = certs[(k, E)][0]; return True
    if len(E) == 11:
        direct += 1; return not is_pow2(1 + sum(3 ** e for e in E))
    if k == 20 and E == () and tail_ok: used[(20, ())] = 'closure297/raw/tail297*'; return True
    if k >= 21: uncovered.append((k, E)); return False
    a = walk(k + 1, E); b = walk(k + 1, E + (k + 1,))
    return a and b
sys.setrecursionlimit(10000)
ok = walk(0, ())
from collections import Counter
log(f'   certificates used: {len(used)}; by source {dict(Counter(v.split("/")[0] for v in used.values()))}; direct 11-exponent checks {direct}')
log(f'   uncovered branches: {len(uncovered)} {uncovered[:12]}')
log(f'   V1 COVERAGE: {"COMPLETE" if ok else "INCOMPLETE"}')

POOL = harvest(5 * 10 ** 6)
for l in (39367, 52489, 17497, 139969, 487, 472393, 629857, 8503057, 19131877, 57395629, 86093443, 258280327, 11337409, 102036673):
    POOL.setdefault(l, (mult_order(2, l), mult_order(3, l)))
def rerun(c, K, cc=1):
    e = MEngine(c['primes'], c['J'], c['L'], POOL)
    r = 11 - len(c['E'])
    if c.get('extras'):
        return fiber_run(e, c['extras'], c['J'], c['Lx'], K, c['k'], r, c=cc, cap=300000)
    return e.alive(K, r, c['k']), None
random.seed(297)
mine = [(key, v) for key, v in certs.items() if v[0].startswith('closure297') and v[1].get('extras')]
sample = random.sample(mine, min(3, len(mine)))
for (k, E), (src, c) in sample:
    t0 = time.time(); n, st = rerun(c, 1 + sum(3 ** x for x in E))
    log(f'V2 cold rerun level {k} {list(E)} ({src}): alive {n} {st}  [{time.time()-t0:.0f}s]')
# V3 planted control: pick a cert's lens, plant c with a real solution in that leaf
for (k, E), (src, c0) in sample[:2]:
    rng = random.Random(k * 1000 + len(E))
    while True:
        free = sorted(rng.sample(range(k + 1, k + 60), 11 - len(E)))
        S = list(E) + free; tot = 1 + sum(3 ** x for x in S); v = (tot & -tot).bit_length() - 1
        if v >= 12: break
    cc = tot >> v
    n, st = rerun(c0, 1 + sum(3 ** x for x in E), cc)
    log(f'V3 planted c*2^{v} (c={cc}, free exps {free}) in leaf level {k} {list(E)}: alive {n} {st} -> {"PASS" if n else "FAIL"}')
# V4 stage-1 period check
sys.argv = ['x']
Lb, Lx = 48, 144
P = sorted(l for l, (o2, o3) in POOL.items() if Lb % o3 == 0 and vp(o2, 3) <= 12)
e = MEngine(P, 6, Lb, POOL)
for rho in (0, 3, 50, 99, 140):
    a = fiber_run(e, [37, 19], 6, Lx, 1 + 3 ** (144 + rho), 144 + rho, 10, cap=300000)
    b = fiber_run(e, [37, 19], 6, Lx, 1 + 3 ** (288 + rho), 288 + rho, 10, cap=300000)
    jl = 21 + (rho - 21) % 144
    c = fiber_run(e, [37, 19], 6, Lx, 1 + 3 ** jl, jl, 10, cap=300000)
    log(f'V4 residue {rho}: j={jl} {c}  j={144+rho} {a}  j={288+rho} {b}  same: {a == b == c}')
# V5 subgroup lens (kill297): cold rerun of its certificates + planted control
sys.argv = ['kill297']
sys.path.insert(0, os.path.join(PF, 'closure297', 'scripts'))
import kill297 as KL
kc = json.load(open(f'{RAW}/kill297_s2k.json'))['cert']
for c in kc:
    t0 = time.time(); dead, st = KL.try_leaf(c['k'], tuple(c['E']))
    log(f'V5 cold rerun subgroup lens level {c["k"]} {c["E"]}: dead {dead} {st}  [{time.time()-t0:.0f}s]')
for (k, E) in [(6, (2,)), (8, (2, 6)), (10, (2, 6, 8))]:
    rng = random.Random(k)
    while True:
        free = sorted(rng.sample(range(k + 1, k + 80), 11 - len(E)))
        tot = 1 + sum(3 ** x for x in list(E) + free); v = (tot & -tot).bit_length() - 1
        if v >= 8: break
    KL.C = tot >> v
    dead, st = KL.try_leaf(k, E)
    log(f'V5 planted c*2^{v} (free {free}) in leaf level {k} {list(E)}: dead {dead} {st} -> {"PASS" if not dead else "FAIL"}')
KL.C = 1
open(os.path.join(RAW, 'verify297.txt'), 'w').write('\n'.join(out) + '\n')
