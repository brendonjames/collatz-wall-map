"""Build 627 verifier (fresh code): the (92, 56) search resumed from 602's checkpoint with 602's certifier unchanged.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B tau92surge627/scripts/verify627.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt"""
import os, sys, re, json, subprocess, shutil, random
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '627'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
rd = lambda *p: open(os.path.join(*p)).read() if os.path.exists(os.path.join(*p)) else ''
A602 = os.path.join(ROOT, 'tau90close602'); NC = 262140
chk("freecap627.c and run_tau627.py are byte-identical to 602's freecap602.c and run_tau602.py",
    rd(HERE, 'freecap627.c') == rd(A602, 'scripts', 'freecap602.c') != '' and rd(HERE, 'run_tau627.py') == rd(A602, 'scripts', 'run_tau602.py') != '')
old = rd(A602, 'raw', 'cones', 'cones_m92_K56.txt').splitlines(); new = rd(RAW, 'cones', 'cones_m92_K56.txt').splitlines()
pat = re.compile(r'^cone 92 56 (\d+)/262140 nodes (\d+)$')
def ckp(lines):
    mm = [pat.match(l) for l in lines]
    if not all(mm): return None
    ids = [int(m.group(1)) for m in mm]
    if len(set(ids)) != len(ids) or max(ids, default=0) >= NC: return None
    return {int(m.group(1)): int(m.group(2)) for m in mm}
C = ckp(new)
chk(f"(92, 56) checkpoint: 602's {len(old)} lines kept byte for byte at the head, {len(new) - len(old):,} appended, every line well formed, no cone twice",
    len(old) == 34 and new[:len(old)] == old and C is not None)
log = rd(RAW, 'tau_surge627.txt')
runs = re.findall(r'^m 92 K 56 want SAT found (\w+) cones (\d+)/262140 \(resumed (\d+)\) nodes (\d+) \(\+(\d+) before resume\)', log, re.M)
def chain_ok(runs, C, nold):
    if not runs or C is None: return False
    prev = nold
    for f, c, r, n, b in runs:
        if int(r) != prev or int(c) < int(r): return False
        prev = int(c)
    f, c = runs[-1][0], int(runs[-1][1])
    if f == 'open': return c == len(C) < NC
    if f == 'no': return c == len(C) == NC and set(C) == set(range(NC))
    return f == 'yes'
chk(f"run log: {len(runs)} run(s) chained (each resumes exactly where the last stopped: {[(int(r), int(c)) for _, c, r, _, _ in runs]}); last verdict '{runs[-1][0] if runs else '?'}' matches the checkpoint ({len(C or {}):,} cones)",
    chain_ok(runs, C, len(old)))
tot = sum(C.values()) if C else 0
chk(f'node bookkeeping: the checkpoint sums to {tot:,} nodes; this build added {tot - sum(ckp(old).values()):,} over {len(C or {}) - len(old):,} cones', C is not None and tot > 0)
def step(y): return (9 * y + 5) >> 3 if y & 7 == 3 else (9 * y + 9) >> 3
def fr(y):
    k = 0
    while y & 3 == 3: y = step(y); k += 1
    return k
def wit_ok(m, K, w, dg):
    d = [int(v) for v in dg.split()]; y = 0
    for j in reversed(range(len(d))): y = 8 * y + d[j]
    z = 0
    for j, t in enumerate(d):
        if t % 4 != (3 - z) % 4 or t > 7: return False
        z = step(z + t * pow(9, j))
    return len(d) == m and bin(y).count('1') == w == K and fr(y) >= m
wits = re.findall(r'^m (\d+) K (\d+) want SAT found yes .* weight (\d+) digits ([\d ]+)$', log, re.M)
for m, K, w, dg in wits:
    chk(f'witness ({m}, {K}): legal relay digits, weight {w}, exact free run >= {m} (fresh big integers)', wit_ok(int(m), int(K), int(w), dg))
L602 = rd(A602, 'raw', 'tau_close602_run1.txt') + rd(A602, 'raw', 'tau_probe602.txt')
w91 = re.search(r'^m 91 K 56 want SAT found yes .* weight (\d+) digits ([\d ]+)$', L602, re.M)
chk("control: 602's (91, 56) witness re-derives with this verifier's own coin-rule code (weight 56, free run >= 91)", bool(w91) and wit_ok(91, 56, int(w91.group(1)), w91.group(2)))
# live: fresh compile; three of this build's cheap cones removed from a scratch checkpoint and re-searched; each must come back with the same node count
W = '/tmp/b627_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
b = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{W}/c', os.path.join(HERE, 'freecap627.c')], capture_output=True, text=True)
rnd = random.Random(627); mine = [int(pat.match(l).group(1)) for l in new[len(old):]]
lo = sorted(mine)[:2000]; cand = sorted((i for i in lo if C[i] < 2 * 10 ** 7), key=lambda i: rnd.random())[:3]
open(f'{W}/ck.txt', 'w').write(''.join(l + '\n' for l in new if int(pat.match(l).group(1)) not in cand))
r = subprocess.run([f'{W}/c', 'cert6', '0', '90', f'{W}/ck.txt', '92', '56'], capture_output=True, text=True, timeout=600, env=dict(os.environ, OMP_NUM_THREADS='2')) if b.returncode == 0 else None
back = ckp(open(f'{W}/ck.txt').read().splitlines()) or {}
chk(f'live: a fresh compile re-searches cones {cand} (everything else resumed): each comes back with exactly its stored node count, and no path of cost 56',
    bool(r) and len(cand) == 3 and all(back.get(i) == C[i] for i in cand) and ' found yes ' not in (r.stdout if r else ''))
shutil.rmtree(W, ignore_errors=True)
# planted faults
chk('fault 1: one checkpoint line duplicated -> rejected', ckp(new + [new[-1]]) is None)
chk('fault 2: a log claiming one more finished cone than the checkpoint holds -> the chain check rejects it', not chain_ok(runs[:-1] + [(runs[-1][0], str(int(runs[-1][1]) + 1), runs[-1][2], runs[-1][3], runs[-1][4])], C, len(old)) if runs else False)
chk("fault 3: a 'found no' verdict on this partial checkpoint (claiming tau_92 >= 57) -> rejected by the full-cover rule", not chain_ok(runs[:-1] + [('no',) + tuple(runs[-1][1:])], C, len(old)) if runs else False)
if w91:
    d0 = w91.group(2).split(); d0[10] = str(int(d0[10]) ^ 4)
    chk("fault 4: one digit of 602's (91, 56) witness flipped t -> t xor 4 -> rejected (weight or free run breaks)", not wit_ok(91, 56, 56, ' '.join(d0)))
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
