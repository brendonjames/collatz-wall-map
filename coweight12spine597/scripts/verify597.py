"""Build 597 verifier: the covering walk of (3, [3]) from 575's checkpoint plus this build's spine run (the leaf must now be closed with no
open node), the covering walks of the two children of leaf (2, [2]), an engine regression against 575's archived node, a live re-run of the
quickest closed sub-cone of this build, planted faults, and the standard exit-gate tail.
    SCO=12 PYTHONDONTWRITEBYTECODE=1 python3 -I -B coweight12spine597/scripts/verify597.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt"""
import os, sys, json, re, subprocess, shutil
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '597'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
os.environ['SCO'] = '12'; os.environ.setdefault('OMP_NUM_THREADS', '4'); sys.path.insert(0, HERE)
S = 12
def kids(k, E): return [(k + 1, E)] + ([(k + 1, E + (k + 1,))] if len(E) < S else [])
def rows(path): return [json.loads(l) for l in open(path) if l.strip()] if os.path.exists(path) else []
def walk(starts, done, openset):
    """every node is closed dead, or split / alive with both children walked, or on the open list; returns (ok, closed, leftover)."""
    ok = True; stack = list(starts); closed = 0; left = []
    while stack:
        n = stack.pop()
        if n in done and not done[n].get('split') and not done[n]['alive']: closed += 1; continue
        if n in done: stack.extend(kids(*n)); continue
        left.append(n); ok &= n in openset
    return ok, closed, left
r575 = rows(os.path.join(ROOT, 'coweight12_575', 'raw', 'hot3_s12.jsonl')); s575 = json.load(open(os.path.join(ROOT, 'coweight12_575', 'raw', 'hot3_s12_summary.json')))
rsp = rows(os.path.join(RAW, 'spine597.jsonl')); ssp = json.load(open(os.path.join(RAW, 'spine597_summary.json')))
chk('575 left exactly one open node, (7, [3, 4]), and this build\'s spine run started there and ended with an empty open frontier',
    s575['open'] == [[7, [3, 4]]] and ssp['start'] == [7, [3, 4]] and ssp['open'] == [])
sub = {(r['k'], tuple(r['E'])): r for r in rsp}
chk('every spine node file in raw/subcones/ equals its line in spine597.jsonl', all(sub.get((json.load(open(os.path.join(RAW, 'subcones', f)))['k'], tuple(json.load(open(os.path.join(RAW, 'subcones', f)))['E']))) == json.load(open(os.path.join(RAW, 'subcones', f))) for f in os.listdir(os.path.join(RAW, 'subcones')) if f.startswith('spine597__')) and len(sub) == len(rsp))
w0, c0, l0 = walk([(7, (3, 4))], sub, set())
chk(f'covering below (7, [3, 4]): {c0} sub-cones closed dead, every other node split with both children walked, nothing left open', w0 and not l0 and c0 == ssp['closed'])
done = {(r['k'], tuple(r['E'])): r for r in r575}; done.update(sub)
w1, c1, l1 = walk(kids(3, (3,)), done, set())
chk(f'covering of the whole hot leaf (3, [3]) from 575 + 597: {c1} sub-cones closed dead, 0 open: leaf (3, [3]) is CLOSED', w1 and not l1 and c1 == s575['closed'] + ssp['closed'])
LEAF2 = {}
for tag, st in (('leaf2a', (3, (2,))), ('leaf2b', (3, (2, 3))), ('leaf1a', (2, (1,))), ('leaf1b', (2, (1, 2)))):
    rr = rows(os.path.join(RAW, f'{tag}.jsonl')); ss = json.load(open(os.path.join(RAW, f'{tag}_summary.json')))
    dd = {(r['k'], tuple(r['E'])): r for r in rr}; op = {(k, tuple(E)) for k, E in ss['open']}
    w, c, l = walk([st], dd, op); LEAF2[tag] = (c, sorted(op), w and c == ss['closed'] and ss['start'] == [st[0], list(st[1])])
    chk(f'covering below {(st[0], list(st[1]))}: {c} sub-cones closed dead, open frontier {len(op)} = exactly the walk\'s leftover', LEAF2[tag][2] and set(l) == op)
# engine: build the library where leaves597.py loads it, regression + live re-run, then remove it
W = '/tmp/b597_w'; mine = not os.path.exists(W)
os.makedirs(W, exist_ok=True)
bld = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-shared', '-fPIC', '-o', f'{W}/leafjoin597.so', os.path.join(HERE, 'leafjoin597.c')], capture_output=True, text=True)
src = open(os.path.join(HERE, 'leafjoin597.c')).read()
chk('leafjoin597.c is byte-identical to coweight12_575/scripts/leafjoin575.c, and compiles', src == open(os.path.join(ROOT, 'coweight12_575', 'scripts', 'leafjoin575.c')).read() and bld.returncode == 0)
import leaves597 as LV
r = LV.node(4, (3,))
chk('engine regression: node (4, [3]) reproduces 575\'s archived verdict (dead, base 4555)', not r['alive'] and r['base'] == 4555 and done[(4, (3,))]['base'] == 4555)
allmine = list(rsp) + [x for t in ('leaf2a', 'leaf2b', 'leaf1a', 'leaf1b') for x in rows(os.path.join(RAW, f'{t}.jsonl'))]
fast = sorted((x['t'], x['k'], tuple(x['E'])) for x in allmine if not x.get('split') and not x['alive'])[0]
r = LV.node(fast[1], fast[2]); ref = [x for x in allmine if (x['k'], tuple(x['E'])) == fast[1:]][0]
chk(f'live re-run of this build\'s quickest closed sub-cone ({fast[1]}, {list(fast[2])}): dead again with the same base count {ref["base"]}', not r['alive'] and r['base'] == ref['base'])
if mine: shutil.rmtree(W, ignore_errors=True)
# planted faults
d2 = dict(done); d2.pop((9, (3, 4)))
chk('fault 1: deleting the closed node (9, [3, 4]) leaves a hole in the (3, [3]) cover', walk(kids(3, (3,)), d2, set())[2] != [])
d3 = dict(done); d3[(8, (3, 4, 8))] = dict(d3[(8, (3, 4, 8))], alive=True)
chk('fault 2: marking (8, [3, 4, 8]) alive makes the walk demand its children, which were never searched', walk(kids(3, (3,)), d3, set())[2] != [])
d4 = dict(done); d4[(7, (3, 4))] = dict(k=7, E=[3, 4], split=True, t=0.0); d4.pop((8, (3, 4, 8)))
chk('fault 3: a split node whose zero-adding child is missing is caught', not walk([(7, (3, 4))], d4, set())[0] or walk([(7, (3, 4))], d4, set())[2] != [])
# ---------------- standard exit-gate tail (controls C1-C4, harness, name scan, hygiene, archive diff)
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
for _f in ['build%s.md' % BN] + sorted(os.path.join('raw', f) for f in os.listdir(RAW) if f.endswith('.txt') and f[:1] in 'AB'):
    _p = os.path.join(B, _f)
    if os.path.exists(_p):
        _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {_f}: 0 hits', 'CLEAN' in _s.stdout.upper())
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    _d = json.load(open(sys.argv[1]))
    chk(f'archive diff ({_d["files_before"]} files present at queue start): 0 new, 0 missing, 0 changed (size + mtime)', not _d['new'] and not _d['missing'] and not _d['changed'] and not _d.get('sealed_mutated'))
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
