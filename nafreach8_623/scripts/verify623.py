# Build 623 verifier: all eleven r = 8 rows proved, polynomials vs counts, brute force at n = 8, 10, 12, mirror law, live re-proof of row any,
# planted faults; then controls, harness, name scan, hygiene, archive diff.   PYTHONDONTWRITEBYTECODE=1 python3 -I -B nafreach8_623/scripts/verify623.py
import os, sys, json, re, math, subprocess, random, itertools, shutil
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '623'
L_.append('Build 623 verifier.')
J = json.load(open(os.path.join(RAW, 'E1_reach8.json')))
rows = [str(o) for o in range(9)] + ['any', 'mod3']
chk(f'all 11 rows at r = 8 (o = 0..8, any, mod3) are PROVED for all even n >= n0: {dict((k, J[k]["n0"]) for k in rows)}', all(J[k]['proved'] for k in rows))
Pv = lambda J, k, n: 1 + Fr(sum(c * n ** e for e, c in enumerate(J[k]['num'])), J[k]['den'])
chk('each stored polynomial reproduces the stored automaton counts at every even n from n0 to 40', all(Pv(J, k, n) == J[k]['vals'][str(n)] for k in rows for n in range(J[k]['n0'], 41, 2)))
def brute(n):
    F = 2 ** n + 1; reach = {o: set() for o in range(9)}
    pw = [pow(2, x, F) for x in range(2 * n)]; par = [(x % n) & 1 for x in range(2 * n)]
    for ms in itertools.combinations_with_replacement(range(2 * n), 8):
        reach[sum(par[x] for x in ms)].add(sum(pw[x] for x in ms) % F)
    out = {str(o): len(reach[o]) for o in range(9)}
    out['any'] = len(set().union(*reach.values())); out['mod3'] = len(reach[0] | reach[3] | reach[6]); return out
okb = True; shown = {}; BR = {}
for n in (8, 10, 12):
    b = brute(n); BR[n] = b; shown[n] = b['any']
    okb &= all(b[k] == J[k]['vals'][str(n)] for k in rows)
chk(f'independent brute force over every multiset of 8 exponents at n = 8, 10, 12 equals the automaton counts in all 11 rows (any: {shown})', okb)
chk('mirror law o <-> 8 - o: identical polynomials and starts (v -> 2v shifts every exponent by one and flips each parity, a bijection of reach sets)', all(J[str(o)]['num'] == J[str(8 - o)]['num'] and J[str(o)]['den'] == J[str(8 - o)]['den'] and J[str(o)]['n0'] == J[str(8 - o)]['n0'] for o in range(9)))
chk('mod3 row uses o in {0, 3, 6} (1 + (8 - o) - o = 9 - 2o = 0 mod 3) and any uses all nine counts', J['mod3']['mask'] == 1 + 8 + 64 and J['any']['mask'] == 511)
chk(f'R(16) for every row is at most 65537 (reach inside the 65537 ring); any, o = 4 and mod3 fill the whole ring at n = 16', all(J[k]['R16'] <= 65537 for k in rows) and J['any']['R16'] == J['4']['R16'] == J['mod3']['R16'] == 65537)
TMP = '/tmp/b623_verify'; shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'reach8_623.py'), f'{TMP}/o.txt', f'{TMP}/o.json', 'any'], capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
try: L2 = json.load(open(f'{TMP}/o.json'))
except Exception: L2 = {}
shutil.rmtree(TMP, ignore_errors=True)
chk('live re-proof of row any from a fresh run (machine rebuilt, minimised, window re-checked): same K, same start, same polynomial', bool(L2) and all(L2[k]['proved'] and L2[k]['num'] == J[k]['num'] and L2[k]['den'] == J[k]['den'] and L2[k]['K'] == J[k]['K'] and L2[k]['n0'] == J[k]['n0'] for k in ('any',)))
import copy
J1 = copy.deepcopy(J); J1['3']['num'][1] += 1
chk('PLANT 1: one polynomial coefficient nudged by 1 no longer matches the automaton counts', not all(Pv(J1, '3', n) == J1['3']['vals'][str(n)] for n in range(J1['3']['n0'], 41, 2)))
b2 = copy.deepcopy(BR[10]); b2['5'] -= 1
chk('PLANT 2: a brute count one short at n = 10 is caught by the cross-check', b2['5'] != J['5']['vals']['10'])
J3 = copy.deepcopy(J); J3['2']['num'], J3['6']['num'] = J['1']['num'], J['6']['num']
chk('PLANT 3: a swapped row breaks the mirror law', not all(J3[str(o)]['num'] == J3[str(8 - o)]['num'] for o in range(9)))
# ---------------- standard exit-gate tail (shared text across builds 565..623): controls C1-C4, harness, name scan, hygiene, archive diff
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
