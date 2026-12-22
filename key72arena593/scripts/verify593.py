"""Build 593 verifier: runs the Key 7.2 referee in fast, full and fault-test modes, checks counts, timing, the kept Key 7.1 checks, the score line, and one independent mutation; then the shared gate tail."""
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '593'
L_.append('Build 593 verifier: runs the Key 7.2 referee in all three modes and checks what it reports.')
_k = os.path.join(HERE, 'key72_arena.py'); _env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def _run(*a):
    r = subprocess.run([sys.executable, '-I', '-B', _k] + list(a), capture_output=True, text=True, env=_env, timeout=600); return r.returncode, r.stdout
rc1, o1 = _run('--verify'); rc2, o2 = _run('--verify', '--full'); rc3, o3 = _run('--fault-test')
open(os.path.join(RAW, 'arena_fast.txt'), 'w').write(o1); open(os.path.join(RAW, 'arena_full.txt'), 'w').write(o2); open(os.path.join(RAW, 'fault_test.txt'), 'w').write(o3)
m1 = re.search(r'KEY 7\.2 ARENA: (\d+)/(\d+) passed', o1); m2 = re.search(r'KEY 7\.2 ARENA: (\d+)/(\d+) passed', o2)
chk(f'fast mode: exit 0 and {m1.group(0) if m1 else "no summary"}', rc1 == 0 and m1 is not None and m1.group(1) == m1.group(2))
chk(f'full mode: exit 0 and {m2.group(0) if m2 else "no summary"}', rc2 == 0 and m2 is not None and m2.group(1) == m2.group(2))
_k1 = re.search(r'KEY 7\.1 CHECKS KEPT: (\d+)/(\d+) passed', o1); _k2 = re.search(r'KEY 7\.1 CHECKS KEPT: (\d+)/(\d+) passed', o2)
chk(f'all of Key 7.1\'s checks are kept and pass: fast {_k1.group(1) if _k1 else "?"}/{_k1.group(2) if _k1 else "?"} (216 expected), full {_k2.group(1) if _k2 else "?"}/{_k2.group(2) if _k2 else "?"} (222 expected)', _k1 is not None and _k2 is not None and _k1.groups() == ('216', '216') and _k2.groups() == ('222', '222'))
k72 = [l for l in o2.splitlines() if re.match(r'\[(PASS|FAIL)\] K72-', l)]
chk(f'layer 7 adds {len(k72)} new checks in full mode (need 40+), all PASS', len(k72) >= 40 and all(l.startswith('[PASS]') for l in k72))
chk('every build 552..592 has its K72-V ledger check, all PASS', all(f'[PASS] K72-V-{n} ' in o1 for n in range(552, 593)))
chk('--fault-test: exit 0 and "FAULT TEST: 4/4 planted faults caught"', rc3 == 0 and 'FAULT TEST: 4/4 planted faults caught' in o3)
_t1 = re.search(r'K72-TIME referee CPU time ([\d.]+) s < 3 s', o1); _t2 = re.search(r'K72-TIME referee CPU time incl\. children ([\d.]+) s < 8 s', o2)
chk(f'CPU time: fast {_t1.group(1) if _t1 else "?"} s < 3.0 s, full (incl. child processes) {_t2.group(1) if _t2 else "?"} s < 8.0 s', _t1 is not None and _t2 is not None and float(_t1.group(1)) < 3.0 and float(_t2.group(1)) < 8.0)
chk('score line: Key 7.2 strict 5/7, workshop 6/7, the same as Key 7.1 (no 6/7 claim)', re.search(r'Key 7\.2 +locks 1-4 4/4 +5a 1/2 5b 1/2 6 1 +strict 5/7 +workshop 6/7', o1) is not None and '[PASS] K72-SCORE' in o1)
_src = open(_k).read()
chk('the referee imports Key 7.1 read-only (sys.dont_write_bytecode before the import) and writes nothing (no open(..., "w"))', _src.index('sys.dont_write_bytecode = True') < _src.index('import key71_arena') and not re.search(r"open\([^)]*['\"][wa]['\"]", _src))
# an independent mutation, done here without the referee's own fault code: a doctored copy of the 590 table must fail the referee's check function
sys.path.insert(0, HERE); sys.dont_write_bytecode = True
_argv = sys.argv; sys.argv = [sys.argv[0]]
import key72_arena as K72
sys.argv = _argv
_tab = json.load(open(os.path.join(ROOT, 'rung3amoment590', 'raw', 'E1_moments.json')))['3']
_bad = json.loads(json.dumps(_tab)); _bad['7']['b'] += 3
chk('independent mutation: b_7 + 3 in a copy of the 590 table is rejected by moments_ok, the true table accepted', K72.moments_ok(_tab)[0] and not K72.moments_ok(_bad)[0])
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
