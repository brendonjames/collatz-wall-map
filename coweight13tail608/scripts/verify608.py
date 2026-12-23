# Build 608 verifier: the co-weight 13 tail ledger (36 class representatives j = 432 + rho through stage 36 only) re-read with fresh code,
# the batching lemma re-checked live at s = 13, kill accounting per class, the planted c != 1 thirteen-zero solutions re-derived exactly,
# a live s = 12 regression of class 0 against 453/422's archived base 12,682,504, planted faults; then controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B coweight13tail608/scripts/verify608.py
import os, sys, json, re, subprocess, filecmp, ast
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '608'; L_.append('Build 608 verifier.')
# 1. script provenance: tail608 = tailbatch453 with only RAW and the SCO default changed
a = open(os.path.join(ROOT, 'coweight12full_453', 'scripts', 'tailbatch453.py')).read().splitlines(); b = open(os.path.join(HERE, 'tail608.py')).read().splitlines()
body = lambda L: [l for l in L if not l.startswith(('RAW =', "os.environ.setdefault('SCO'"))]
a_code = a[[i for i, l in enumerate(a) if l.startswith('import os')][0]:]; b_code = b[[i for i, l in enumerate(b) if l.startswith('import os')][0]:]
chk('tail608.py code == tailbatch453.py code except the RAW line and the SCO default', body(a_code) == body(b_code))
# 2. ledger parse
def ledger(t):
    H = re.search(r'# co-weight s = (\d+), EFOLD (\d+); batching lemma: (\d+) base primes \[([^\]]*)\] \+ (\d+) stage-36 lens primes', t)
    R = {}
    for m in re.finditer(r"rho = +(\d+) \(class of 12 tail residues\): stage-36 (all dead|SURVIVORS \d+); base (\d+) kills (\{[^}]*\})", t):
        R.setdefault(int(m.group(1)), []).append((m.group(2), int(m.group(3)), ast.literal_eval(m.group(4))))
    D = re.search(r'DONE: (\d+)/36 classes dead at stage 36 => (\d+)/432 tail residues dead', t)
    return H, R, D
def judge(t):
    H, R, D = ledger(t)
    if not (H and D): return False
    if (int(H.group(1)), int(H.group(2))) != (13, 23): return False
    if sorted(R) != list(range(36)) or any(len(v) != 1 for v in R.values()): return False
    if any(v[0][0] != 'all dead' or v[0][1] <= 0 or sum(v[0][2].values()) != v[0][1] for v in R.values()): return False
    return D.group(1) == '36' and D.group(2) == '432' and 'SURVIVORS' not in t
rep = open(os.path.join(RAW, 'E2_REP.txt')).read(); H, R, D = ledger(rep)
chk('header: s = 13, EFOLD 23 (tail j >= 24), lemma moduli listed', bool(H) and H.group(1) == '13' and H.group(2) == '23')
chk('every rho in 0..35 appears exactly once', sorted(R) == list(range(36)) and all(len(v) == 1 for v in R.values()))
chk('every class: stage-36 all dead, base > 0, and the kill tallies add up to the base exactly', all(v[0][0] == 'all dead' and v[0][1] > 0 and sum(v[0][2].values()) == v[0][1] for v in R.values()),
    ) if R else chk('ledger parsed', False)
chk('DONE line 36/36 => 432/432 and no SURVIVORS anywhere', judge(rep))
tot = sum(v[0][1] for v in R.values()); kp = {}
for v in R.values():
    for k, n in v[0][2].items(): kp[k] = kp.get(k, 0) + n
L_.append(f'   total stage-36 base rows {tot}; killers {kp}')
chk('every killer is a stage-36 lens prime with 3-clock | 36', all(pow(3, 36, int(k)) == 1 for k in kp))
# 3. live batching lemma at s = 13 (engine imported read-only from shadowray399)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', SCO='13')
code = f"import sys; sys.dont_write_bytecode = True; sys.path.insert(0, {HERE!r}); import tail608 as T; print('LEMMA', T.check_lemma(), T.O.S, T.O.EFOLD)"
r = subprocess.run([sys.executable, '-I', '-B', '-c', code], capture_output=True, text=True, env=env, cwd='/tmp', timeout=900)
lm = re.search(r'LEMMA \((\d+), (\d+), \[([^\]]*)\]\) (\d+) (\d+)', r.stdout)
chk('live: batching lemma asserts at s = 13 (every base and lens modulus has 3-clock | 36), same moduli as the ledger header',
    bool(lm) and lm.group(4) == '13' and lm.group(5) == '23' and lm.group(3).replace(' ', '') == H.group(4).replace(' ', '') and lm.group(1) == H.group(3))
# 4. live s = 12 regression of class 0 (453/422 archived base 12,682,504) through the very same code path
env12 = dict(env, SCO='12')
code = f"import sys; sys.dont_write_bytecode = True; sys.path.insert(0, {HERE!r}); import tail608 as T; r = T.repjob(0); print('REG', r['alive36'], r['base'], sorted(r['killed'].items()))"
r = subprocess.run([sys.executable, '-I', '-B', '-c', code], capture_output=True, text=True, env=env12, cwd='/tmp', timeout=1800)
a453 = open(os.path.join(ROOT, 'coweight12full_453', 'raw', 'E2_REP.txt')).read()
m453 = re.search(r"rho =  0 .*? base (\d+) kills (\{[^}]*\})", a453)
rg = re.search(r"REG (\w+) (\d+) (.*)", r.stdout)
chk('live s = 12 regression: class 0 dead at stage 36 with base 12682504 and the same kills as 453 archived',
    bool(rg) and rg.group(1) == 'False' and rg.group(2) == '12682504' == m453.group(1) and dict(ast.literal_eval(rg.group(3))) == ast.literal_eval(m453.group(2)))
# 5. planted lethal controls
pl = open(os.path.join(RAW, 'E2_PLANT.txt')).read(); P = list(re.finditer(r'plant (\d+): c = (\d+), n = (\d+), D = (\d+), zeros \[([^\]]*)\]: stage-36 (ALIVE|DEAD)', pl))
chk('lethal control: 4/4 planted c != 1 thirteen-zero tail solutions ALIVE through the stage-36-only engine', len(P) == 4 and all(m.group(6) == 'ALIVE' for m in P))
for m in P:
    c, n, Dd = int(m.group(2)), int(m.group(3)), int(m.group(4)); Z = [int(x) for x in m.group(5).split(',')]
    chk(f'plant {m.group(1)}: exact identity c 2^(n+1) + 1 + 2 sum 3^z = 3^D (D = {Dd}), 13 distinct zeros, first zero >= 24, c odd > 1',
        c * 2 ** (n + 1) + 1 + 2 * sum(3 ** z for z in Z) == 3 ** Dd and len(set(Z)) == 13 and min(Z) >= 24 and c > 1 and c % 2)
# 5b. top-leaf sweep ledger
sw = open(os.path.join(RAW, 'E1_sweep_s13.txt')).read(); LF = {int(m.group(1)): (m.group(2), int(m.group(3)), ast.literal_eval(m.group(4))) for m in re.finditer(r"leaf \((\d+), \[\d+\]\): (dead|ALIVE) base (\d+) classes \d+ kills (\{[^}]*\})", sw)}
chk('top-leaf sweep: leaves j = 14..23 each searched once, all dead, kills add up to the base, only 6481 kills', sorted(LF) == list(range(14, 24)) and all(v[0] == 'dead' and sum(v[2].values()) == v[1] and set(v[2]) <= {'6481'} for v in LF.values())
    and sw.count('leaf (') == 10 and 'DEADLINE before leaf 13' in sw and json.load(open(os.path.join(RAW, 'E1_sweep_s13.json'))) is not None)
# 6. planted faults on the ledger judge
f1 = rep.replace('rho = 17 (class of 12 tail residues): stage-36 all dead', 'rho = 17 (class of 12 tail residues): stage-36 SURVIVORS 3', 1)
f2 = re.sub(r'(rho = 20 .*? base )(\d+)', lambda m: m.group(1) + str(int(m.group(2)) + 1), rep, count=1)
f3 = '\n'.join(l for l in rep.splitlines() if 'rho =  9 ' not in l)
f4 = rep.replace('co-weight s = 13, EFOLD 23', 'co-weight s = 12, EFOLD 22', 1)
chk('PLANT F1 (one class flipped to SURVIVORS) is caught', not judge(f1))
chk('PLANT F2 (one base count off by one, kills no longer add up) is caught', not judge(f2))
chk('PLANT F3 (class rho = 9 deleted) is caught', not judge(f3))
chk('PLANT F4 (ledger relabelled as co-weight 12) is caught', not judge(f4))
chk('PLANT F5 (a forged plant identity, c + 2) is caught', not (lambda m: (int(m.group(2)) + 2) * 2 ** (int(m.group(3)) + 1) + 1 + 2 * sum(3 ** int(z) for z in m.group(5).split(',')) == 3 ** int(m.group(4)))(P[0]) if P else False)
# ---------------- standard exit-gate tail (shared text across builds 565..606): controls C1-C4, harness, name scan, hygiene
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def _st(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
_hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', _hr.returncode == 0 and 'SELFTEST PASSED' in _hr.stdout)
_c = 13; _orb = [_c]
for _ in range(10): _c = _c // 2 if _c % 2 == 0 else 5*_c + 1; _orb.append(_c)
chk('C4 5x+1: 13 lies on a genuine positive cycle (13 -> ... -> 13 in 10 steps)', 13 in _orb[1:])
chk('C2 TWIN98: 3 is a positive fixed point of the twin relay', _st('TWIN98', 3) == 3)
chk('C3 ghosts: -5 and -9 are fixed points of B32 (outside every positive object); C4 B32P: 7 is a positive fixed point', _st('B32', -5) == -5 and _st('B32', -9) == -9 and _st('B32P', 7) == 7)
for _f in ['build%s.md' % BN] + sorted(os.path.join('raw', f) for f in os.listdir(os.path.join(B, 'raw')) if f.endswith('.txt') and f[:1] in 'ABCDE'):
    _p = os.path.join(B, _f)
    if os.path.exists(_p):
        _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {_f}: 0 hits', 'CLEAN' in _s.stdout.upper())
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
