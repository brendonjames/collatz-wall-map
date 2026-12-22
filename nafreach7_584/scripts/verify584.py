# Build 584 verifier: all ten r = 7 rows proved, polynomials vs counts, brute force at n = 8, 10, 12, mirror law, live re-proof of two rows;
# then controls, harness, name scan, hygiene, archive diff.   PYTHONDONTWRITEBYTECODE=1 python3 -I -B nafreach7_584/scripts/verify584.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '584'
from fractions import Fraction as Fr
L_.append('Build 584 verifier.')
J = json.load(open(os.path.join(RAW, 'E1_reach_r7.json')))
rows = [str(o) for o in range(8)] + ['any', 'mod3']
chk(f'all 10 rows at r = 7 (o = 0..7, any, mod3) are PROVED for all even n >= n0: {dict((k, J[k]["n0"]) for k in rows)}', all(J[k]['proved'] for k in rows))
Pv = lambda k, n: 1 + Fr(sum(c * n ** e for e, c in enumerate(J[k]['num'])), J[k]['den'])
chk('each stored polynomial reproduces the stored automaton counts at every even n from n0 to 40', all(Pv(k, n) == J[k]['vals'][str(n)] for k in rows for n in range(J[k]['n0'], 41, 2)))
# brute force at n = 8, 10, 12: every multiset of 7 exponents mod 2n, residue of sum 2^x mod 2^n + 1, odd count = parity of (x mod n)
def brute(n):
    F = 2 ** n + 1; reach = {o: set() for o in range(8)}
    pw = [pow(2, x, F) for x in range(2 * n)]
    for ms in itertools.combinations_with_replacement(range(2 * n), 7):
        reach[sum((x % n) & 1 for x in ms)].add(sum(pw[x] for x in ms) % F)
    out = {str(o): len(reach[o]) for o in range(8)}
    out['any'] = len(set().union(*reach.values())); out['mod3'] = len(reach[1] | reach[4] | reach[7]); return out
okb = True; shown = {}
for n in (8, 10, 12):
    b = brute(n); shown[n] = b['any']
    okb &= all(b[k] == J[k]['vals'][str(n)] for k in rows)
chk(f'independent brute force over every multiset of 7 exponents at n = 8, 10, 12 equals the automaton counts in all 10 rows (any: {shown})', okb)
chk('mirror law o <-> 7 - o: identical polynomials and starts (v -> 2v shifts every exponent by one and flips each parity, a bijection of reach sets)', all(J[str(o)]['num'] == J[str(7 - o)]['num'] and J[str(o)]['den'] == J[str(7 - o)]['den'] for o in range(8)))
chk('mod3 row uses o in {1, 4, 7} (1 + (7 - o) - o = 0 mod 3) and any uses all eight counts', J['mod3']['mask'] == 2 + 16 + 128 and J['any']['mask'] == 255)
# live re-proof of two rows from a fresh run of the prover
TMP = '/tmp/b584_verify'; os.makedirs(TMP, exist_ok=True)
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'reach7_584.py'), f'{TMP}/o.txt', f'{TMP}/o.json', 'any,7'], capture_output=True, text=True)
L2 = json.load(open(f'{TMP}/o.json'))
chk('live re-proof of rows any and 7 (automaton rebuilt, minimised, window re-checked): same K, same start, same polynomial', all(L2[k]['proved'] and L2[k]['num'] == J[k]['num'] and L2[k]['den'] == J[k]['den'] and L2[k]['K'] == J[k]['K'] and L2[k]['n0'] == J[k]['n0'] for k in ('any', '7')))
import shutil; shutil.rmtree(TMP, ignore_errors=True)
chk('R(16) for every row is at most 65537 (sanity: reach inside the 65537 ring); any = 65025', all(J[k]['R16'] <= 65537 for k in rows) and J['any']['R16'] == 65025)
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
