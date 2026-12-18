# Build 518 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify518.py
import os, sys, json, subprocess, collections
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
J = json.load(open(os.path.join(RAW, 'ana.json')))
B = {k: v for k, v in J.items() if k != 'E2'}
chk('P0: fuel-state bound >= exact max in every one of 36 cases (valid upper bound)', len(B) == 36 and all(v['fuel'] >= v['exact'] - 1e-12 for v in B.values()))
chk('P0: fuel-state bound < 1 in every case (a genuine contraction)', all(v['fuel'] < 1 for v in B.values()))
both = [v for v in B.values() if v['run'] is not None]
chk(f'E1: fuel state never beats 476 run state by more than 0.02 ({len(both)} comparable cases): the gauge buys nothing', all(v['fuel'] >= v["run"] - 0.02 for v in both))
chk('E1: no separation: at rho = 1/2, k = 8, H = 12 the fuel bound is larger on B32 (0.897) than on B32P (0.774)', B['B32|0|8|12']['fuel'] > B['B32P|0|8|12']['fuel'])
# Build 476 cross-check: the exact Q maxima in this tree equal 476's archived table (same tree, same code path)
A = json.load(open(os.path.join(ROOT, 'horizonfree476', 'raw', 'ana.json')))
ok = True
for m in ('B32', 'B52', 'B32P'):
    for r in (0, 1):
        for k, H in [(6, 8), (6, 12), (8, 12), (8, 16), (8, 18)]:
            ok &= abs(max(A[m][f'{k},{H},{r}']['max']) - B[f'{m}|{r}|{k}|{H}']['exact']) < 1e-9
chk('regression: exact max_v Q_k(v;H) reproduces Build 476 on all 30 shared cases', ok)
# fresh check of the fuel rule: the cheap child of a fueled node has fuel exactly f - 1 (B32, B32P), on 20,000 random images
import random
def step(y, e7): return (9*y + 5) // 8 if y % 8 == 3 else (9*y + e7) // 8
def fuel(z, e7, cap=10):
    k = 0
    while k < cap and z % 4 == 3: z = step(z, e7); k += 1
    return k
random.seed(518); ok = True
for e7 in (9, -7):
    for _ in range(10000):
        z = random.randrange(1, 1 << 80); f = fuel(z, e7, 12)
        if 1 <= f <= 11: ok &= fuel(step(z, e7), e7, 12) == f - 1
chk('P0: fuel strictly drops by one along every free step (20,000 random images, both machines)', ok)
chk('P0 lethal control: the ghost 7 on B32P has fuel 10 (cap) and its free child is 7 again', fuel(7, -7) == 10 and step(7, -7) == 7)
E2 = J['E2']
def col(m, r, key): return [x[key] for x in E2[f'{m}|{r}']]
chk(f"E2: R_H(d) on B32P >= 1.44 at every depth 0..10 (rho = 1/2), >= 1.73 (rho = 4/7)", min(col('B32P', 0, 'RH')) >= 1.44 and min(col('B32P', 1, 'RH')) >= 1.73)
chk(f"E2: R_H(d) on B32/B52 <= 1.43 at every depth (rho = 1/2) and <= 1.20 (rho = 4/7)", max(col('B32', 0, 'RH') + col('B52', 0, 'RH')) <= 1.43 and max(col('B32', 1, 'RH') + col('B52', 1, 'RH')) <= 1.20)
chk('E2: node-wise max [Q6(v;18) - Q6(v;10)] separates at every depth: honest <= 0.23, ghost >= 0.26', max(col('B32', 0, 'node_diff') + col('B52', 0, 'node_diff') + col('B32', 1, 'node_diff') + col('B52', 1, 'node_diff')) <= 0.23 and min(col('B32P', 0, 'node_diff') + col('B32P', 1, 'node_diff')) >= 0.26)
chk('E2: node-wise max RATIO does not separate (honest machines reach >= 2.5 at d = 10)', max(col('B32', 0, 'node_ratio')) >= 2.5)
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build518.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build518.md: 0 hits', 'NAME SCAN CLEAN' in ns)
L.append(f'\nverify518: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
