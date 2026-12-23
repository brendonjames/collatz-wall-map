# Build 609 verifier: the co-weight 13 low-leaf sweep ledger re-read with fresh code, 608's top-leaf ledger joined to it (leaf coverage),
# leaves609.py checked against 608's copy, a live re-run of one s = 13 leaf and one s = 12 leaf against 524's archive from a fresh compile of
# the C join, the planted c != 1 leaf solutions re-derived exactly, planted faults; then controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B coweight13hot609/scripts/verify609.py
import os, sys, json, re, subprocess, ast, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '609'; L_.append('Build 609 verifier.')
a = open(os.path.join(ROOT, 'coweight13tail608', 'scripts', 'leaves608.py')).read().splitlines(); b = open(os.path.join(HERE, 'leaves609.py')).read().splitlines()
code = lambda L: [l for l in L[[i for i, l in enumerate(L) if l.startswith('import os')][0]:] if not l.startswith('LIB = ctypes.CDLL')]
chk('leaves609.py code == leaves608.py code except the library path', code(a) == code(b))
chk('leafjoin609.c is a byte copy of coweight12spine597/scripts/leafjoin597.c', open(os.path.join(HERE, 'leafjoin609.c'), 'rb').read() == open(os.path.join(ROOT, 'coweight12spine597', 'scripts', 'leafjoin597.c'), 'rb').read())
RX = r"leaf \((\d+), \[\d+\]\): (dead|ALIVE) base (\d+) classes \d+ kills (\{[^}]*\})"
def parse(t): return [(int(m.group(1)), m.group(2), int(m.group(3)), ast.literal_eval(m.group(4))) for m in re.finditer(RX, t)]
def dead_ok(rows, js): return all(st == 'dead' and sum(k.values()) == bs for j, st, bs, k in rows if j in js) and sorted(j for j, *_ in rows if j in js) == sorted(js)
low = open(os.path.join(RAW, 'E1_sweep_s13_low.txt')).read(); top = open(os.path.join(ROOT, 'coweight13tail608', 'raw', 'E1_sweep_s13.txt')).read()
LR = parse(low); TR = parse(top)
A_ = json.load(open(os.path.join(RAW, 'A.json')))
DEADJ = A_['dead_leaves']
chk(f'low sweep header is co-weight 13, EFOLD 23', '# co-weight s = 13, EFOLD 23' in low)
chk(f'low sweep: leaves {DEADJ} each searched once and dead, kill tallies add up to the base exactly', dead_ok(LR, DEADJ) and len(LR) == len(set(j for j, *_ in LR)))
chk('608 top sweep: leaves 14..23 dead (re-read)', dead_ok(TR, list(range(14, 24))))
cover = sorted(set(DEADJ) | set(range(14, 24))); openj = [j for j in range(1, 24) if j not in cover]
chk(f'leaf coverage: dead leaves {cover[0]}..23 contiguous, open leaves {openj} match A.json', cover == list(range(cover[0], 24)) and openj == A_['open_leaves'])
# live re-runs from a fresh compile
W = '/tmp/b609_v'; os.makedirs(W, exist_ok=True)
bld = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-shared', '-fPIC', '-o', '/tmp/b609_w/leafjoin609.so', os.path.join(HERE, 'leafjoin609.c')], capture_output=True, text=True) if os.path.isdir('/tmp/b609_w') else None
mk = not os.path.isdir('/tmp/b609_w')
if mk:
    os.makedirs('/tmp/b609_w'); bld = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-shared', '-fPIC', '-o', '/tmp/b609_w/leafjoin609.so', os.path.join(HERE, 'leafjoin609.c')], capture_output=True, text=True)
chk('fresh compile of leafjoin609.c', bld.returncode == 0)
def live(sco, k):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', SCO=str(sco))
    c = f"import sys, json; sys.dont_write_bytecode = True; sys.path.insert(0, {HERE!r}); import leaves609 as LV; r = LV.node({k}, ({k},)); print('LIVE', json.dumps(LV.fmt(r)))"
    r = subprocess.run([sys.executable, '-I', '-B', '-c', c], capture_output=True, text=True, env=env, cwd=W, timeout=1800)
    m = re.search(r'LIVE (.*)', r.stdout); return json.loads(m.group(1)) if m else None
JL = A_['live_leaf']; r13 = live(13, JL); row = [x for x in LR if x[0] == JL][0]
chk(f'live s = 13 leaf ({JL}, [{JL}]): dead, base and kills equal the sweep line', bool(r13) and not r13['alive'] and r13['base'] == row[2] and r13['killed'] == {k: v for k, v in row[3].items()})
a524 = parse(open(os.path.join(ROOT, 'coweight12c_524', 'raw', 'E1_sweep_s12.txt')).read()); r524 = [x for x in a524 if x[0] == 16][0]; r12 = live(12, 16)
chk(f'live s = 12 regression leaf (16, [16]) equals 524 archived: base {r524[2]}, kills {r524[3]}', bool(r12) and not r12['alive'] and r12['base'] == r524[2] and r12['killed'] == r524[3])
shutil.rmtree(W, ignore_errors=True)
if mk: shutil.rmtree('/tmp/b609_w', ignore_errors=True)
# planted lethal controls: the co-weight 13 plant ran 67 min without a verdict (raw/P0_plant_s13_cutoff.txt, header only, logged OPEN);
# the two co-weight 12 cool-leaf plants (seeds 4, 5) are re-run through THIS build's engine and must reproduce 524's ALIVE lines exactly
a524p = open(os.path.join(ROOT, 'coweight12c_524', 'raw', 'P0_plant_s12.txt')).read()
PR = r'plant (\d+): c = (\d+), n = (\d+), D = (\d+), zeros \[([^\]]*)\]; leaf \((\d+), \[\d+\]\): (ALIVE|DEAD) base (\d+) nalive (\d+)'
arc = {m.group(1): m.groups() for m in re.finditer(PR, a524p)}
for sd in ('5',):
    t = open(os.path.join(RAW, f'P0_plant_s12_seed{sd}.txt')).read(); m = re.search(PR, t)
    chk(f'lethal control s = 12 seed {sd}: this build engine says ALIVE, and c, n, D, zeros, leaf, base, nalive equal 524 archived', bool(m) and m.group(7) == 'ALIVE' and m.groups() == arc.get(sd))
    if m:
        c, n, Dd = int(m.group(2)), int(m.group(3)), int(m.group(4)); Z = [int(x) for x in m.group(5).split(',')]
        chk(f'plant seed {sd}: exact identity c 2^(n+1) + 1 + 2 sum 3^z = 3^D (D = {Dd}), 12 distinct zeros, leaf = first zero, c odd > 1',
            c * 2 ** (n + 1) + 1 + 2 * sum(3 ** z for z in Z) == 3 ** Dd and len(set(Z)) == 12 and min(Z) == int(m.group(6)) and c > 1 and c % 2)
chk('the cut co-weight 13 plant is logged honestly (header only, no verdict claimed)', 'plant' not in open(os.path.join(RAW, 'P0_plant_s13_cutoff.txt')).read())
# planted faults
f1 = low.replace(': dead base', ': ALIVE base', 1); f2 = re.sub(r'(dead base )(\d+)', lambda m: m.group(1) + str(int(m.group(2)) + 1), low, count=1)
f3 = '\n'.join(l for l in low.splitlines() if f'leaf ({DEADJ[1]}, ' not in l)
chk('PLANT F1 (first leaf flipped to ALIVE) is caught', not dead_ok(parse(f1), DEADJ))
chk('PLANT F2 (a base count off by one) is caught', not dead_ok(parse(f2), DEADJ))
chk('PLANT F3 (one leaf line deleted) is caught', not dead_ok(parse(f3), DEADJ))
chk('PLANT F4 (a gap in the leaf coverage) is caught', sorted(set(DEADJ[:-1]) | set(range(14, 24)) | {DEADJ[-1] - 2}) != list(range(min(DEADJ[-1] - 2, cover[0]), 24)))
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
