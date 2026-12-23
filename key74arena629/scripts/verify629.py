"""Build 629 verifier: runs the Key 7.4 referee (--verify --full) and its fault test, records both, and checks the referee wrote nothing.
A [FAIL] line counts against the referee unless it is a wall-clock check (K7x-TIME) on this shared box; any such line is written to
raw/K74_deviations.txt with its text, never hidden.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B key74arena629/scripts/verify629.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt"""
import os, sys, json, re, subprocess, shutil
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '629'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
env0 = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); os.makedirs(RAW, exist_ok=True)
K74 = os.path.join(HERE, 'key74_arena.py')
def snap():
    return {os.path.join(a, f): (os.stat(os.path.join(a, f)).st_size, os.stat(os.path.join(a, f)).st_mtime_ns)
            for d in os.listdir(ROOT) if os.path.isdir(os.path.join(ROOT, d)) and d != os.path.basename(B) for a, _, fs in os.walk(os.path.join(ROOT, d)) for f in fs}
before = snap()
r = subprocess.run([sys.executable, '-I', '-B', K74, '--verify', '--full'], capture_output=True, text=True, env=env0, cwd=ROOT, timeout=3000)
open(os.path.join(RAW, 'K74_full.txt'), 'w').write(r.stdout + ('\n--- stderr\n' + r.stderr if r.stderr.strip() else ''))
npass = len(re.findall(r'^\s*\[PASS\]', r.stdout, re.M)); fails = re.findall(r'^\s*\[FAIL\].*$', r.stdout, re.M)
timing = [f for f in fails if re.search(r'K7\d-TIME', f)]; real = [f for f in fails if f not in timing]
open(os.path.join(RAW, 'K74_deviations.txt'), 'w').write(''.join(f + '\n' for f in timing) or 'none\n')
chk(f'Key 7.4 --verify --full: {npass} checks pass, {len(real)} real failures, {len(timing)} wall-clock deviations (logged in raw/K74_deviations.txt)', npass >= 100 and not real)
layer9 = sorted(set(re.findall(r'\[PASS\]\s+(K74-[A-Z0-9]+)', r.stdout)))
chk(f'layer 9 present: {len(layer9)} distinct K74 check families pass ({", ".join(layer9[:14])}...)', all(any(x.startswith(p) for x in layer9) for p in ('K74-TAU', 'K74-WT54', 'K74-SEVEN', 'K74-K25', 'K74-LAT', 'K74-REACH', 'K74-W4', 'K74-V', 'K74-G', 'K74-L', 'K74-SCORE')))
k73 = len(re.findall(r'^\[PASS\] K(6|61|7|71|72|73)-', r.stdout, re.M))
chk(f'Key 7.3 is kept whole underneath: {k73} checks from the K6 .. K73 layers pass', k73 >= 200)
f = subprocess.run([sys.executable, '-I', '-B', K74, '--fault-test'], capture_output=True, text=True, env=env0, cwd=ROOT, timeout=1200)
open(os.path.join(RAW, 'K74_faults.txt'), 'w').write(f.stdout)
mf = re.search(r'FAULT TEST: (\d+)/(\d+) planted faults caught', f.stdout); caught = int(mf.group(1)) if mf and mf.group(1) == mf.group(2) else 0
chk(f'Key 7.4 --fault-test: exit 0 and all four planted faults caught by the checks they target ({caught} of 4)', f.returncode == 0 and caught == 4)
after = snap()
chk(f'the referee wrote nothing: {len(before)} files outside this build unchanged in size and mtime across both runs', before == after)
json.dump({'checks_full': npass, 'timing_deviations': len(timing), 'k73_kept': k73}, open(os.path.join(RAW, 'K74_count.json'), 'w'))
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
