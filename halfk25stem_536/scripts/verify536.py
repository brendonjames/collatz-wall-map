"""Build 536 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).  usage: python3 -I -B halfk25stem_536/scripts/verify536.py"""
import os, sys, subprocess, time, re, json, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import e1_536
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
rd = lambda f: open(os.path.join(RAW, f)).read()
p0 = rd('P0_bounds_K16.txt')
chk('CHAIN bound T(r) + sum P*(j): (node, s) pairs 15937680; false prunes 0;' in p0, 'P0: the chain bound makes 0 false prunes over all 15,937,680 (node, s) pairs of the exact K = 16 tree')
chk('false prunes 286' in p0 and 'hide a deeper leaf 208 times' in p0, 'P0 lethal: the fitted gain bound (493 style) makes 286 false prunes and its record hunt hides a deeper leaf 208 times')
chk('CHAIN walks 665588 of 28319533 leaves (0.0235)' in p0, 'P0: a record hunt at weight 16 with the chain bound walks only 2.35% of the leaves')
tmp = tempfile.mkdtemp(); eng = os.path.join(tmp, 'k25')
subprocess.run(['gcc', '-O3', '-fopenmp', '-o', eng, os.path.join(ROOT, 'halfk24close_505', 'scripts', 'k24close505.c')], check=True)
o = subprocess.run([eng, '16', '8', '0'], capture_output=True, text=True, env=dict(env, OMP_NUM_THREADS='4')).stdout
eng_rows = {int(l.split()[1]): (int(l.split()[3]), int(l.split()[5]), int(l.split()[7])) for l in o.split('\n') if l.startswith('w ')}
py_rows = {int(l.split()[1]): (int(l.split()[3]), int(l.split()[5]), int(l.split()[7])) for l in p0.split('\n') if l.startswith('w ')}
chk(eng_rows == py_rows and len(py_rows) == 16, 'P0 regression: the integer-only Python tree equals 505\'s C engine on every row w = 1..16 (ints, nodes, H)')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'p0_536.py'), '11', os.path.join(tmp, 'p11.txt')], capture_output=True, env=env, check=True)
r11 = open(os.path.join(tmp, 'p11.txt')).read()
chk('false prunes 0;' in r11.split('CHAIN')[1].split('\n')[0], 'P0: fresh rerun at K = 11, chain bound again 0 false prunes')
e1_536.main(os.path.join(RAW, 'E1_beam_W32768_K26.txt'), os.path.join(tmp, 'w.txt')); w = open(os.path.join(tmp, 'w.txt')).read()
chk('K 25: beam L = 279' in w and 'popcount 25; exact Fraction walk T = 279; every prefix outlives its next bit: True' in w,
    'E1: beam W = 32,768 weight-25 incumbent L_inc(25) = 279, re-walked in exact Fractions, a genuine tree member')
chk('K 24: beam L = 275' in w and 'T = 275' in w, 'E1: the same beam reproduces the proved H_max(24) = 275 witness')
bits = [0, 2, 4, 5, 24, 37, 61, 70, 75, 90, 93, 106, 115, 121, 126, 159, 164, 179, 201, 211, 213, 216, 218, 222, 272]
chk(e1_536.T_of(sum(1 << b for b in bits)) != 279, 'lethal: moving the witness\'s top bit from 273 to 272 changes its T')
s = rd('E2_K25_stem.txt'); c = rd('E2_K25_champroot.txt')
tasks = [l for l in s.split('\n') if l.startswith('TASK')]
w25 = int(re.search(r'^w 25 ints (\d+)', s, re.M).group(1))
chk('completed 422 listed 672' in s and len(tasks) == 422 and sum(int(t.split('|')[1].split()[1]) for t in tasks) == w25 and 'ABORT' not in s,
    f'E2: capped stem run (700 s start-deadline, 4 threads): 422 of 672 stem roots complete, TASK lines sum to the weight-25 row ({w25:,}), no depth abort')
chk('TASK 0 2 4 5 24 37 61 70 | 156852781 470511601 1411590358 279 ' in c and 'ABORT' not in c,
    'E2: the champions\' own root 0 2 4 5 24 37 61 70 exhausted at K = 25: its subtree maximum is exactly 279 (the beam witness)')
mx = max(int(t.split('|')[1].split()[3]) for t in tasks)
chk(mx == 252, f'E2: the 422 other stem roots top out at {mx}')
cov = (w25 + 470511601) / 557408600212
chk(abs(cov - 0.0909) < 0.0005, f'E2: covered share of the weight-25 tree {cov:.4f} (of 557,408,600,212 = 505\'s weight-24 node count)')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build536.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build536.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.normpath(os.path.join(dp, f_)) for b_ in ('halfk25stem_536', 'halfk24close_505', 'halfk24prune_493', 'halfk23full_464', 'halfk24_438', 'halfsteer388') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f_ in fs if f_.endswith('.pyc')]
bad = [x for x in pyc if '/halfk25stem_536/' in x or os.path.getmtime(x) >= CUT]
chk(not bad, f'no .pyc in halfk25stem_536 and none written into the read-only deps ({len(pyc)} pre-existing archive .pyc)')
L.append(f'\nverify536: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
