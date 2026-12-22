# Build 575 verifier: the covering walk of the sub-cone tree below (3, [3]) from the checkpoint, an engine regression against 524's archived
# nodes, and a live re-run of the quickest closed sub-cone; then controls, harness, name scan, hygiene, archive diff.
#   SCO=12 PYTHONDONTWRITEBYTECODE=1 python3 -I -B coweight12_575/scripts/verify575.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '575'
os.environ['SCO'] = '12'; os.environ.setdefault('OMP_NUM_THREADS', '4'); sys.path.insert(0, HERE)
L_.append('Build 575 verifier (exact integers; engine = 524 node search, read-only copy).')
rows = [json.loads(l) for l in open(os.path.join(RAW, 'hot3_s12.jsonl')) if l.strip()]; summ = json.load(open(os.path.join(RAW, 'hot3_s12_summary.json')))
done = {(r['k'], tuple(r['E'])): r for r in rows}; S = 12
def kids(k, E): return [(k + 1, E)] + ([(k + 1, E + (k + 1,))] if len(E) < S else [])
openset = {(k, tuple(E)) for k, E in summ['open']}
# covering: walk from the root's children; every node is dead (closed), or split/alive with children walked, or open
ok = True; stack = kids(3, (3,)); closed = 0; seen = 0
while stack:
    n = stack.pop(); seen += 1
    if n in done and not done[n].get('split') and not done[n]['alive']: closed += 1; continue
    if n in done: stack.extend(kids(*n)); continue
    ok &= n in openset
chk(f'covering: the sub-cone tree below (3, [3]) is accounted for: {closed} sub-cones closed dead, every other node split or alive with both children walked, leftover = the open list ({len(openset)})', ok and closed == summ['closed'])
import leaves575 as LV
reg = {(6, (4, 5, 6)): 289, (7, (4, 5, 7)): 584}
ok = True
for (k, E), base in reg.items():
    r = LV.node(k, E); ok &= (not r['alive']) and r['base'] == base
chk('engine regression: nodes (6, [4, 5, 6]) and (7, [4, 5, 7]) reproduce coweight12c_524\'s archived verdicts (dead, base 289 / 584)', ok)
fast = sorted((r['t'], r['k'], tuple(r['E'])) for r in rows if not r.get('split') and not r['alive'])[:1]
ok = True
for t, k, E in fast:
    r = LV.node(k, E); ok &= (not r['alive']) and r['base'] == done[(k, E)]['base']
chk(f'live re-run of the quickest closed sub-cone {[(k, list(E)) for t, k, E in fast]}: dead again with the same base count', ok and len(fast) == 1)
# ---------------- standard exit-gate tail (shared text across builds 565..594): controls C1-C4, harness, name scan, hygiene, archive diff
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
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    _d = json.load(open(sys.argv[1]))
    chk(f'archive diff ({_d["files_before"]} files outside this build): 0 new, 0 missing, 0 changed (size + mtime)', not _d['new'] and not _d['missing'] and not _d['changed'])
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
