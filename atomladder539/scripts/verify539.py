#!/usr/bin/env python3
"""Build 539 verify.  Writes raw/verify.txt, raw/harness.txt and raw/namescan.txt.  usage: python3 -I -B atomladder539/scripts/verify539.py
Compiles atomop539.c into a temp dir, replays two short operator runs live, re-reads the E1 logs, and re-resolves the E2 champions."""
import sys, os, re, subprocess, tempfile, time, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from tstar471_copy import tstar, tcell
L = []; NP = NF = 0
def chk(ok, label):
    global NP, NF
    NP += bool(ok); NF += (not ok); L.append(('[PASS] ' if ok else '[FAIL] ') + label); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
tmp = tempfile.mkdtemp(); eng = os.path.join(tmp, 'atomop539')
c = subprocess.run(['gcc', '-O3', '-march=native', '-o', eng, os.path.join(HERE, 'atomop539.c'), '-lm'], capture_output=True, text=True)
chk(c.returncode == 0, 'atomop539.c compiles into a temp dir')
def fam(txt):
    m = re.search(r'FAMILY FACTOR \(mean of last 20 steps\) = ([\d.]+) \(spread ([\d.e+-]+)\)', txt); return (float(m.group(1)), float(m.group(2))) if m else (None, None)
def run(name, p, q, a, N, MAXA, steps, **e):
    out = os.path.join(tmp, f'{name}_{N}_{len(e)}.txt')
    subprocess.run([eng, name, str(p), str(q), str(a), str(N), str(MAXA), '1', str(steps), out], capture_output=True, env=dict(env, **{k: str(v) for k, v in e.items()}))
    return open(out).read()
# P0: grid mode against 499's operator at N = 16
g16 = run('B5', 5, 4, 2, 16, 100000, 40, GRIDL=16, PRUNE='1e-10')
r499 = open(os.path.join(ROOT, 'exactgrid499', 'raw', 'E1_B5_coin_N16.txt')).read()
st = re.findall(r'states (\d+)', g16)[-1]; st499 = re.search(r'states (\d+)', r499.split('FAMILY FACTOR')[1]).group(1)
f16 = fam(g16)[0]; f499 = float(re.search(r'FAMILY FACTOR \(mean of last 20 steps\) = ([\d.]+)', r499).group(1))
chk(st == '7765' and st499 == '8312' and abs(f16 - f499) < 0.01, f'P0 grid mode, N = 16, live: {st} states against 499\'s {st499} (the aggregated fallback closure merges coin-space neighbours); factor {f16:.5f} against 499\'s {f499:.5f}, within {abs(f16 - f499):.4f}')
# E1: the stored grid runs
E = {k: open(os.path.join(RAW, f)).read() for k, f in (('B5_32', 'E1_B5_coin_grid32.txt'), ('B5_64', 'E1_B5_coin_grid64.txt'), ('B32_32', 'E1_B32_coin_grid32.txt'))}
F = {k: fam(v) for k, v in E.items()}
chk(all(F[k][1] is not None and F[k][1] < 1e-3 for k in F), 'E1: all three grid runs settled over their last 20 steps (spreads ' + ', '.join(f'{F[k][1]:.1e}' for k in F) + ')')
chk(F['B5_32'][0] == 0.91936 and F['B5_64'][0] == 0.93319, f'E1 B5: factor {F["B5_32"][0]} at N = 32 and {F["B5_64"][0]} at N = 64 (target 0.9422 coin chain, 0.9448 carry)')
gap32, gap64 = 0.9422 - F['B5_32'][0], 0.9422 - F['B5_64'][0]
chk(gap64 < gap32 / 2 and gap64 < 0.9422 - 0.9205, f'E1 B5: the gap to 0.9422 falls from {gap32:.4f} (N = 32) to {gap64:.4f} (N = 64), smaller than every 499 grid (best 0.9205 at N = 24)')
rich = 2 * F['B5_64'][0] - F['B5_32'][0]
chk(0.94 < rich < 0.95, f'E1 B5: a first-order extrapolation in 1/N gives {rich:.4f}, inside the 0.9422-0.9448 bracket of the two targets give or take 0.003 (HEURISTIC)')
chk(F['B32_32'][0] == 0.89201 and 'steps 100' in E['B32_32'], f'E1 B3,2: settled at N = 32 to {F["B32_32"][0]} (499 could not settle it at N = 16); 0.9167 coin target, so still {0.9167 - F["B32_32"][0]:.4f} short')
s32 = int(re.findall(r'states (\d+)', E['B5_32'])[-1]); s64 = int(re.findall(r'states (\d+)', E['B5_64'])[-1])
chk(s64 > 10 * s32, f'E1: the state count is what limits N: {s32:,} states at N = 32, {s64:,} at N = 64; N = 128 passed 4.5 million by step 6 and was stopped (raw/*_killed.txt)')
A = open(os.path.join(RAW, 'E1_B5_atom_N256_M128.txt')).read()
seen = [int(x) for x in re.findall(r'atoms seen (\d+)', A)]; moved = [float(x) for x in re.findall(r'moved weight ([\d.e+-]+)', A)]
chk(seen[-1] == 17490 and moved[-1] > 0.8, f'E1 atom mode (N = 256, top 128 atoms): the distinct lengths explode ({", ".join(map(str, seen))}) and the top 128 must absorb {moved[-1]:.0%} of the weight by step 4: the exact ladder is not sparse (MEASURED failure)')
a32 = run('B5', 5, 4, 2, 32, 128, 5, PRUNE='1e-10')
mv = [float(x) for x in re.findall(r'moved weight ([\d.e+-]+)', a32)]
chk(mv and mv[-1] > 0.5, f'E1 atom mode live at N = 32, 5 steps: the top 128 atoms absorb {mv[-1]:.0%} of the weight at step 5')
bad = run('B5', 5, 4, 0, 16, 100000, 40, GRIDL=16, PRUNE='1e-10')
chk(abs(fam(bad)[0] - f16) > 0.02, f'lethal control: the wrong gap position (a = 0 instead of 2) moves the N = 16 factor to {fam(bad)[0]:.5f}')
# E2: the decade-18 slices
log = open(os.path.join(RAW, 'E2_log.txt')).read(); S = open(os.path.join(RAW, 'E2_summary.txt')).read()
done = re.findall(r's=(\d+) mir=(\d) done', log)
chk(len(done) == 20 and 'INCOMPLETE' not in S, f'E2: {len(done)} slices of width 10^15 ran to completion (10 lower + 10 mirror), none incomplete')
starts = {int(s) for s, _ in done}; old = {100 + 125 * i for i in range(7)} | {143 + 87 * i for i in range(10)}
chk(not (starts & old) and len(starts) == 10, f'E2: the starts {sorted(starts)} are disjoint from 471\'s and 499\'s')
rows = []
for s, mir in done:
    txt = open(os.path.join(RAW, f'E2_s{s}_m{mir}.txt')).read() + open(os.path.join(RAW, f'E2_s{s}_m{mir}_ovf.txt')).read()
    for l in txt.split('\n'):
        w = l.split()
        if w and w[0] in ('CAND', 'OVF'): rows.append((int(w[1]), int(mir), int(s)))
chk(all(int(s) * 10 ** 15 <= m < (int(s) + 1) * 10 ** 15 for m, mir, s in rows), f'E2: every one of the {len(rows)} candidate / overflow cells lies inside its slice')
best = re.search(r'new slices: best T_cell (\d+) \(m (\d+), mir (\d)\), best T\* (\d+) \(m (\d+), mir (\d)\)', S)
bc, bm, bmir, bt, btm, btmir = map(int, best.groups())
chk(tcell(bm, bmir) == bc and tstar(btm, btmir) == bt, f'E2 live re-resolution: the best new cell has T_cell {bc} and the best new T* is {bt}, recomputed now from the integer brackets')
gaps = [tcell(m, mir) - tstar(m, mir) for m, mir, s in rows]
chk(min(gaps) >= 2, f'E2: T* <= T_cell - 2 on all {len(rows)} new cells (min gap {min(gaps)})')
chk('decade-18 certified lower bounds after 471 + 499 + 539: T_cell >= 137, T* >= 134' in S, 'E2: the decade-18 bounds stand at T_cell >= 137, T* >= 134 (no new slice beats them)')
chk('pooled deep cells: share gap 2 = ' in S and float(re.search(r'pooled deep cells: share gap 2 = ([\d.]+)', S).group(1)) < 0.386, 'E2: deep cells stay away from the minimum gap: pooled share at gap 2 below the 0.386 all-cells baseline')
hs = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(hs.stdout[-3000:]); chk('SELFTEST PASSED' in hs.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build539.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build539.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.join(dp, f_) for b_ in ('atomladder539', 'exactgrid499', 'pairtrans470', 'd18sieve471', 'pairchain432') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f_ in fs if f_.endswith('.pyc') or dp.endswith('__pycache__')]
chk(not [x for x in pyc if '/atomladder539/' in x or os.path.getmtime(x) >= CUT], 'no .pyc in atomladder539 and none written into the read-only deps')
L.append(f'\nverify539: {NP} PASS, {NF} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
