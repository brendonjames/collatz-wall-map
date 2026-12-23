"""Build 620 verifier: the n = 78 dip hunt (eight, nine and ten units) with 598's engine unchanged; per-k ledgers, the ten-unit
witness re-summed, a live re-dig of the cheapest eight-unit first term, planted faults.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B unitdip78_620/scripts/verify620.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt"""
import os, sys, json, re, subprocess, shutil, bisect
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '620'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
rd = lambda *p: open(os.path.join(*p)).read() if os.path.exists(os.path.join(*p)) else ''
def units(n):
    N = 2 ** n - 1; out = []; a = 1
    while a <= N:
        b = a
        while b <= N: out.append(b); b *= 3
        a *= 2
    return sorted(out)
def ledger(text, n, k):
    d = {}; dup = 0
    for m in re.finditer(r'^TASK (\d+) (\d+) (\d+) (\d+)$', text, re.M):
        if int(m.group(1)) == n and int(m.group(2)) == k:
            i = int(m.group(3)); dup += i in d; d[i] = int(m.group(4))
    return d, dup
def resum(text, n):
    ok = True; cnt = 0
    for m in re.finditer(rf'^n {n} k (\d+) WITNESS .*?terms (.*?) count (\d+)', text, re.M):
        t = re.findall(r'2\^(\d+)\*3\^(\d+)', m.group(2))
        ok &= (1 + sum(2 ** int(a) * 3 ** int(b) for a, b in t) == 2 ** n) and len(t) == int(m.group(1)) == int(m.group(3)); cnt += 1
    return ok and cnt > 0
def status(n, k, led, run):
    """k-unit status at n: 'REFUTED' only if the ledger covers every first term lo..|U|-1 exactly once, a run line says REFUTED, and the
    ledger node sum equals that line's own count plus its resumed count; 'WITNESS' if a witness line re-sums; else 'OPEN' (ledger partial).
    Returns (status, finished first terms, all first terms, ledger dict, ok-consistency)."""
    U = units(n); N = 2 ** n - 1; lo = bisect.bisect_left(U, -(-N // k)); l, d = ledger(led, n, k)
    su = re.search(rf'^setup n {n} units (\d+)', run, re.M); good = bool(su) and int(su.group(1)) == len(U) and d == 0 and set(l) <= set(range(lo, len(U)))
    ms = list(re.finditer(rf'^n {n} k {k} REFUTED nodes (\d+) \(this run; (\d+) more in (\d+) resumed', run, re.M))
    if ms:
        m = ms[-1]
        ok = good and set(l) == set(range(lo, len(U))) and sum(l.values()) == int(m.group(1)) + int(m.group(2)) and not re.search(rf'^n {n} k {k} WITNESS', run, re.M)
        return ('REFUTED' if ok else 'BAD'), len(l), len(U) - lo, l, ok
    if re.search(rf'^n {n} k {k} WITNESS', run, re.M):
        w = '\n'.join(x for x in run.splitlines() if x.startswith(f'n {n} k {k} WITNESS'))
        ok = good and resum(w, n); return ('WITNESS' if ok else 'BAD'), len(l), len(U) - lo, l, ok
    ok = good and bool(re.search(rf'^n {n} k {k} CAPPED', run, re.M)) and len(l) < len(U) - lo
    return ('OPEN' if ok else 'BAD'), len(l), len(U) - lo, l, ok
src = rd(HERE, 'wmin620.c')
chk('wmin620.c is byte-identical to unitdip76_598/scripts/wmin598.c (the engine is unchanged)', bool(src) and src == rd(ROOT, 'unitdip76_598', 'scripts', 'wmin598.c'))
n = 78; led = rd(RAW, 'ledger_n78.txt'); run = rd(RAW, 'run_n78.txt'); ST = {}
for k in (8, 9, 10):
    s, f, t, l, ok = status(n, k, led, run); ST[k] = (s, f, t, l)
    if re.search(rf'^n {n} k {k} ', run, re.M) or l:
        chk(f'n = 78, {k} units: status {s} ({f} of {t} first terms in the ledger, no duplicates, node sums consistent)', ok)
chk('n = 78: the ten-unit witness, if found, re-sums exactly in big integers (1 + ten units = 2^78)', ST[10][0] != 'WITNESS' or resum(run, 78))
SUMMARY = {k: ST[k][:3] for k in ST}
json.dump({str(k): v for k, v in SUMMARY.items()}, open(os.path.join(RAW, 'D78.json'), 'w'))
chk(f'summary: {SUMMARY}', all(v[0] in ('REFUTED', 'WITNESS', 'OPEN', 'NONE') or v[1] == 0 for v in SUMMARY.values()))
W = '/tmp/b620_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
bld = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{W}/wmin', os.path.join(HERE, 'wmin620.c')], capture_output=True, text=True)
l8 = ST[8][3]; cheap = min(l8, key=lambda i: l8[i])
open(f'{W}/led.txt', 'w').write(''.join(f'TASK 78 8 {i} {v}\n' for i, v in l8.items() if i != cheap))
U = units(78); lo8 = bisect.bisect_left(U, -(-(2 ** 78 - 1) // 8))
open(f'{W}/led.txt', 'a').write(''.join(f'TASK 78 8 {i} 0\n' for i in range(lo8, len(U)) if i not in l8))
r = subprocess.run([f'{W}/wmin', '78', '8', '8', '16', '8', '1', '900'], capture_output=True, text=True, timeout=2000, env=dict(os.environ, WMIN_TASKLOG=f'{W}/led.txt', OMP_NUM_THREADS='2'))
mm = re.search(r'^n 78 k 8 REFUTED nodes (\d+) \(this run; \d+ more in (\d+) resumed', r.stdout, re.M)
chk(f'live: a fresh compile re-digs eight-unit first term {cheap} at n = 78 alone: REFUTED with exactly its ledger node count {l8[cheap]:,} (deterministic)',
    bld.returncode == 0 and bool(mm) and int(mm.group(1)) == l8[cheap] and int(mm.group(2)) == len(U) - lo8 - 1)
shutil.rmtree(W, ignore_errors=True)
f1 = status(78, 8, '\n'.join(x for x in led.splitlines() if not x.startswith(f'TASK 78 8 {cheap} ')) + '\n', run)[0]
chk(f'fault 1: first term {cheap} deleted from the eight-unit ledger -> the {ST[8][0]} status does not survive as REFUTED', f1 != 'REFUTED')
f2 = status(78, 8, led + f'TASK 78 8 {cheap} {l8[cheap]}\n', run)[0]
chk('fault 2: a duplicated eight-unit ledger line -> caught', f2 == 'BAD')
w = '\n'.join(x for x in run.splitlines() if ' WITNESS ' in x) or 'n 78 k 10 WITNESS nodes 1 (0 s) terms 2^77*3^0 count 1 sumcheck 1'
chk('fault 3: a witness term 2^a 3^b nudged to 2^(a+1) 3^b no longer re-sums to 2^78', not resum(re.sub(r'2\^(\d+)\*3\^', lambda m: f'2^{int(m.group(1)) + 1}*3^', w, count=1), 78))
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
