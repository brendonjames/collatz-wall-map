"""Build 598 verifier: the nine-unit ledgers at n = 74, 75, 76 (resumed from 586), the ten-unit witnesses, a live re-dig of the cheapest
first term at n = 74 from a fresh compile, planted faults, and the standard exit-gate tail.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B unitdip76_598/scripts/verify598.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt"""
import os, sys, json, re, subprocess, shutil, bisect
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '598'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
rd = lambda *p: open(os.path.join(*p)).read() if os.path.exists(os.path.join(*p)) else ''
O586 = os.path.join(ROOT, 'unitmin75_586')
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
def verdict(n, led, run, old):
    """the nine-unit verdict at n: REFUTED only if the ledger covers every first term lo9..|U|-1 exactly once, the final run resumed at
    least 586's finished first terms, and the node sum of the whole ledger equals that run's own total plus the resumed total."""
    U = units(n); N = 2 ** n - 1; lo9 = bisect.bisect_left(U, -(-N // 9))
    l9, d9 = ledger(led, n, 9); o9, _ = ledger(old, n, 9)
    m = re.search(rf'^n {n} k 9 REFUTED nodes (\d+) \(this run; (\d+) more in (\d+) resumed', run, re.M)
    su = re.search(rf'^setup n {n} units (\d+)', run, re.M)
    ok = (bool(m) and bool(su) and int(su.group(1)) == len(U) and d9 == 0 and set(l9) == set(range(lo9, len(U)))
          and len(o9) <= int(m.group(3)) < len(l9) and sum(l9.values()) == int(m.group(1)) + int(m.group(2))
          and not re.search(rf'^n {n} k 9 WITNESS', run, re.M))
    return ok, len(o9), len(U) - lo9, (int(m.group(1)) + int(m.group(2))) if m else 0, l9, lo9
src = rd(HERE, 'wmin598.c')
chk('wmin598.c is byte-identical to unitmin75_586/scripts/wmin586.c (the engine is unchanged)', src and src == rd(O586, 'scripts', 'wmin586.c'))
old_out = rd(O586, 'raw', 'E1_n73_76.txt'); VER = {}
for n in (74, 75, 76):
    led = rd(RAW, f'ledger_n{n}.txt'); old = rd(O586, 'raw', f'E1_n{n}_tasks.txt'); run = rd(RAW, f'run_n{n}.txt')
    chk(f'n = {n}: the ledger starts with 586\'s ledger byte for byte ({len(old.splitlines())} lines) and only appends', bool(old) and led.startswith(old))
    U = units(n); N = 2 ** n - 1; lo8 = bisect.bisect_left(U, -(-N // 8)); l8, d8 = ledger(led, n, 8)
    chk(f'n = {n}: eight units stay REFUTED (586): the 8-unit ledger covers first terms {lo8}..{len(U) - 1} exactly once', d8 == 0 and set(l8) == set(range(lo8, len(U))) and re.search(rf'^n {n} k 8 REFUTED', old_out, re.M) is not None)
    w = '\n'.join(l for l in old_out.splitlines() if l.startswith(f'n {n} k 10 WITNESS'))
    chk(f'n = {n}: 586\'s ten-unit witness re-sums exactly (1 + ten units = 2^{n}), so w_min(2^{n}) <= 11', resum(w, n))
    ok, no, tot, nodes, l9, lo9 = verdict(n, led, run, old); VER[n] = ok
    chk(f'n = {n}: nine units REFUTED: all {tot} first terms dug clean ({no} carried from 586, {tot - no} here), no duplicates, node sum {nodes:,} = this run + resumed; so w_min(2^{n}) = 11', ok)
chk('dip table: w_min(2^n) = 11 at n = 74, 75, 76 (nine units refuted at each, ten-unit witness at each): no third dip in 73..76', all(VER.values()))
# live: re-dig the cheapest first term at n = 74 from a fresh compile (every other first term marked done in a scratch ledger)
W = '/tmp/b598_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
bld = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{W}/wmin', os.path.join(HERE, 'wmin598.c')], capture_output=True, text=True)
led74 = rd(RAW, 'ledger_n74.txt'); l9, _ = ledger(led74, 74, 9); cheap = min(l9, key=lambda i: l9[i])
open(f'{W}/led.txt', 'w').write(''.join(f'TASK 74 9 {i} {v}\n' for i, v in l9.items() if i != cheap))
r = subprocess.run([f'{W}/wmin', '74', '9', '9', '16', '8', '1', '900'], capture_output=True, text=True, timeout=2000, env=dict(os.environ, WMIN_TASKLOG=f'{W}/led.txt'))
mm = re.search(r'^n 74 k 9 REFUTED nodes (\d+) \(this run; \d+ more in (\d+) resumed', r.stdout, re.M)
chk(f'live: a fresh compile re-digs first term {cheap} at n = 74 alone: REFUTED with exactly its ledger node count {l9[cheap]:,} (the dig is deterministic)',
    bld.returncode == 0 and bool(mm) and int(mm.group(1)) == l9[cheap] and int(mm.group(2)) == len(l9) - 1)
shutil.rmtree(W, ignore_errors=True)
# planted faults
ok_f1 = verdict(74, '\n'.join(l for l in led74.splitlines() if not l.startswith(f'TASK 74 9 {cheap} ')) + '\n', rd(RAW, 'run_n74.txt'), rd(O586, 'raw', 'E1_n74_tasks.txt'))[0]
chk('fault 1: one first term deleted from the n = 74 ledger -> the REFUTED verdict is withdrawn (coverage gap caught)', not ok_f1)
ok_f2 = verdict(75, rd(RAW, 'ledger_n75.txt').replace('TASK 75 9 ', 'TASK 75 9 1', 1), rd(RAW, 'run_n75.txt'), rd(O586, 'raw', 'E1_n75_tasks.txt'))[0]
chk('fault 2: one n = 75 ledger index corrupted -> caught (coverage or node sum breaks)', not ok_f2)
w74 = '\n'.join(l for l in old_out.splitlines() if l.startswith('n 74 k 10 WITNESS'))
chk('fault 3: a witness term 2^a 3^b nudged to 2^(a+1) 3^b no longer re-sums to 2^74', not resum(re.sub(r'2\^(\d+)\*3\^', lambda m: f'2^{int(m.group(1)) + 1}*3^', w74, count=1), 74))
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
