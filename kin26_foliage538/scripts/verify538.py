"""Build 538 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).  usage: python3 -I -B kin26_foliage538/scripts/verify538.py"""
import os, sys, subprocess, time, re, json, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
tmp = tempfile.mkdtemp(); eng = os.path.join(tmp, 'kin538')
subprocess.run(['gcc', '-O3', '-fopenmp', '-o', eng, os.path.join(HERE, 'kin538.c'), '-lm'], check=True)
J498 = json.load(open(os.path.join(ROOT, 'kinlattice498', 'raw', 'E1_kin_T19_J18.json')))
def rows(txt): return {int(l.split()[4]): l.split() for l in txt.split('\n') if l.startswith('ROW')}
def wcells(txt): return {(int(l.split()[1]), int(l.split()[2]), int(l.split()[3])): (int(l.split()[4]), int(l.split()[5])) for l in txt.split('\n') if l.startswith('W ')}
for p in (5, 7):
    subprocess.run([eng, str(p), '19', '18', os.path.join(tmp, f'k{p}.txt')], check=True, env=dict(env, OMP_NUM_THREADS='4'))
    t = open(os.path.join(tmp, f'k{p}.txt')).read(); R = rows(t); ref = J498[str(p)]['rows']
    ok = all(int(R[tt][6]) == ref[str(tt)][0] and int(R[tt][8]) == ref[str(tt)][1] and abs(float(R[tt][12]) - ref[str(tt)][5]) < 0.05 for tt in range(2, 19))
    chk(ok, f'P0 regression p = {p}: the C engine reproduces 498\'s actual merges, word-pair bound and B469 for every t = 2..18')
    W = wcells(t); Wr = J498[str(p)]['W']; Wsr = J498[str(p)]['Ws']
    okW = all(W.get(tuple(map(int, k.split(','))), (0, 0)) == (v, Wsr[k]) for k, v in Wr.items())
    chk(okW, f'P0 regression p = {p}: every one of 498\'s {len(Wr)} W / W* cells (j <= 18) is reproduced exactly')
big = {5: open(os.path.join(RAW, 'E1_kin_p5_T26_J26.txt')).read(), 7: open(os.path.join(RAW, 'E1_kin_p7_T24_J24.txt')).read()}
for p, fn, top in ((5, 'E1_U5_t32.txt', 27), (7, 'E1_U7.txt', 25)):
    ref = {int(l.split()[1]): int(l.split()[3]) for l in open(os.path.join(ROOT, 'beta5merge443', 'raw', fn)) if l.startswith('t ')}
    got = {int(l.split()[4]): int(l.split()[6]) for l in big[p].split('\n') if l.startswith('SLOT')}
    chk(all(got[t] == ref[t] for t in range(1, top + 1) if t in ref) and max(got) == top, f'E1 p = {p}: U(t) equals 443 for every t <= {top}')
    R = rows(big[p]); tb = 26 if p == 5 else 24
    chk(all(float(R[t][8]) >= float(R[t][6]) for t in range(2, tb + 1)), f'E1 p = {p}: the word-pair bound is >= the actual merges at every t <= {tb} (it is a theorem; this is the sanity check)')
    rr = [float(R[t][14]) for t in range(19, tb + 1)]
    chk(max(rr) < 0.8465, f'E1 p = {p}: bound/B469 for t = 19..{tb}: ' + ', '.join(f'{x:.3f}' for x in rr) + ' (all under A* = 0.8465)')
E = {m: json.load(open(os.path.join(RAW, f'E2_m{m}.json'))) for m in (3, 7, 15, 31)}
O = {m: json.load(open(os.path.join(ROOT, 'kinlattice498', 'raw', f'E2_m{m}.json'))) for m in (7, 15)}
chk(all(abs(E[m]['meas']['128'] - O[m]['meansize']['128']) < 1e-9 for m in (7, 15)), 'E2 regression: the measured mean foliage size at age 128 equals 498 (3.680 for 15x+1, 1.496 for 7x+1)')
rho = {m: E[m]['rho'] for m in E}
chk(rho[15] > rho[31] > 1 > rho[7] > rho[3], 'E2: spectral radius order 15 > 31 > 1 > 7 > 3 (' + ', '.join(f'{m}: {rho[m]:.5f}' for m in (3, 7, 15, 31)) + ')')
chk(all(abs(E[m]['rho0'] - 1) < 1e-9 for m in E), 'E2 lethal: the lineage-free chain (child state from the pooled mix) has radius exactly 1 for every m, so all the excess lives in the lineage memory')
e15 = abs(E[15]['pred']['128'] - E[15]['meas']['128']); e15_0 = abs(E[15]['pred0']['128'] - E[15]['meas']['128'])
chk(e15 < e15_0 and E[15]['pred']['128'] > 2 * E[7]['pred']['128'] * 0.9, f'E2: the chain predicts 15x+1 foliage {E[15]["pred"]["128"]:.2f} at age 128 (measured 3.68; lineage-free 1.27), against {E[7]["pred"]["128"]:.2f} for 7x+1')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build538.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build538.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.normpath(os.path.join(dp, f_)) for b_ in ('kin26_foliage538', 'kinlattice498', 'beta5proof469', 'beta5merge443', 'fixtree434') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f_ in fs if f_.endswith('.pyc')]
bad = [x for x in pyc if '/kin26_foliage538/' in x or os.path.getmtime(x) >= CUT]
chk(not bad, f'no .pyc in kin26_foliage538 and none written into the read-only deps ({len(pyc)} pre-existing archive .pyc)')
L.append(f'\nverify538: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
