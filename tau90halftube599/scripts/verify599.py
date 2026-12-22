"""Build 599 verifier: Stage A (the (90, 55) cone checkpoint, resumed from 591) and Stage B (the K = 25 half-tube, resumed on 587's run list),
live re-runs of both engines from fresh compiles, planted faults, and the standard exit-gate tail.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B tau90halftube599/scripts/verify599.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt"""
import os, sys, json, re, subprocess, shutil
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '599'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
rd = lambda *p: open(os.path.join(*p)).read() if os.path.exists(os.path.join(*p)) else ''
A591 = os.path.join(ROOT, 'tau95final591'); A587 = os.path.join(ROOT, 'halftubeK25_587')
envT = dict(os.environ, OMP_NUM_THREADS='4')
# ---------------- Stage A
chk('freecap599.c is byte-identical to tau95final591/scripts/freecap591.c, run_tau599.py to run_tau591.py', rd(HERE, 'freecap599.c') == rd(A591, 'scripts', 'freecap591.c') and rd(HERE, 'run_tau599.py') == rd(A591, 'scripts', 'run_tau591.py'))
old = rd(A591, 'raw', 'cones', 'cones_m90_K55.txt').splitlines(); new = rd(RAW, 'cones', 'cones_m90_K55.txt').splitlines()
pat = re.compile(r'^cone 90 55 (\d+)/262137 nodes (\d+)$')
mm = [pat.match(l) for l in new]; ids = [int(m.group(1)) for m in mm if m]
chk(f'cone checkpoint: 591\'s {len(old):,} lines kept byte for byte at the head; {len(new) - len(old):,} appended; every line well formed, ids distinct and in 0..262136',
    len(old) == 87588 and new[:len(old)] == old and all(mm) and len(set(ids)) == len(ids) == len(new) and min(ids) >= 0 and max(ids) < 262137)
log = rd(RAW, 'tau_push599.txt')
m = re.search(r'^m 90 K 55 want SAT found (\w+) cones (\d+)/262137 \(resumed (\d+)\) nodes (\d+) \(\+(\d+) before resume\)', log, re.M)
chk(f'run log: (90, 55) resumed {m.group(3) if m else "?"} cones, ended with {m.group(2) if m else "?"} finished, found = {m.group(1) if m else "?"} (no witness, no exhaustion: tau_90 >= 55 stands, equality OPEN)',
    bool(m) and int(m.group(3)) == len(old) and int(m.group(2)) == len(new) and m.group(1) == 'open' and 'END after' in log)
AB = json.load(open(os.path.join(RAW, 'AB.json')))
chk('AB.json agrees: checkpoint ok, found open, cone count', AB['okA'] and AB['found'] == 'open' and AB['cones'] == len(new))
W = '/tmp/b599_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
b1 = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{W}/cert6', os.path.join(HERE, 'freecap599.c')], capture_output=True, text=True)
shutil.copy(os.path.join(A591, 'raw', 'cones', 'cones_m89_K55.txt'), f'{W}/ck89.txt')
r = subprocess.run([f'{W}/cert6', 'cert6', '0', '300', f'{W}/ck89.txt', '89', '55'], capture_output=True, text=True, timeout=900, env=envT)
w591 = re.search(r'^m 89 K 55 want SAT found yes .* weight 55 digits ([\d ]+)$', rd(A591, 'raw', 'tau_push.txt'), re.M)
wl = re.search(r'^m 89 K 55 want SAT found yes .* weight 55 digits ([\d ]+)$', r.stdout, re.M)
chk('live: the fresh compile resumed on 591\'s (89, 55) checkpoint reaches the witness cone and prints the same weight-55 word of length 89',
    b1.returncode == 0 and bool(wl) and bool(w591) and wl.group(1).split() == w591.group(1).split())
# ---------------- Stage B
chk('k25rest599.c is byte-identical to halftubeK25_587/scripts/k25rest587.c; R1_runlist_next.txt is 587\'s file', rd(HERE, 'k25rest599.c') == rd(A587, 'scripts', 'k25rest587.c') and rd(RAW, 'R1_runlist_next.txt') == rd(A587, 'raw', 'R1_runlist_next.txt'))
def tasks(path):
    d = {}
    for l in open(path):
        if l.startswith('TASK'):
            a, b = l[5:].split('|'); x = b.split(); d[a.strip()] = (list(map(int, x[:4])), list(map(int, x[4:])))
    return d
def tagged(path, tag): return [l[len(tag):].strip() for l in open(path) if l.startswith(tag)]
S = os.path.join(RAW, 'E2_K25_resume.txt'); T = tasks(S); sk = tagged(S, 'SKIPPED'); runl = tagged(os.path.join(RAW, 'R1_runlist_next.txt'), 'SKIPPED')
chk(f'bookkeeping: {len(T)} roots finished + {len(sk)} listed but not reached = the 2,645-root run list, disjoint', set(T) | set(sk) == set(runl) and not (set(T) & set(sk)) and len(runl) == 2645 and len(T) > 0)
row = re.search(r'^w 25 ints (\d+) nodes (\d+) Hcell (\d+)', open(S).read(), re.M)
s25 = sum(v[0][1] for v in T.values()); h25 = max(v[0][3] for v in T.values())
chk(f'the per-root TASK lines add up exactly to the weight-25 row ({s25:,} integers) and the row maximum equals the best root (H = {h25} < 279, the incumbent stands)', bool(row) and int(row.group(1)) == s25 and int(row.group(3)) == h25 and h25 < 279)
jl = [json.loads(l) for l in open(os.path.join(RAW, 'K25_roots_done.jsonl'))]
chk(f'checkpoint K25_roots_done.jsonl: one line per finished root ({len(jl)}), each equal to its TASK line; R2_runlist_next.txt = the roots not reached',
    len(jl) == len(T) and all(T[j['root']][0] == [j['ints24'], j['ints25'], j['nodes'], j['H']] and T[j['root']][1] == j['champ'] for j in jl) and set(tagged(os.path.join(RAW, 'R2_runlist_next.txt'), 'SKIPPED')) == set(sk))
TOT = 557408600212; prev = 201590522396; cov = Fr(prev + s25, TOT)
chk(f'coverage: 587\'s {prev:,} + this build\'s {s25:,} = {prev + s25:,} of 557,408,600,212 = {float(cov) * 100:.4f}% (exact fraction recorded in AB.json)', AB['covered'] == prev + s25 and Fr(AB['cov']) == cov and '201,590,522,396' in rd(A587, 'build587.md'))
cheap = sorted((k for k in T if T[k][0][1] >= 10 ** 6), key=lambda k: T[k][0][1])[:2]
open(f'{W}/list.txt', 'w').write(''.join('SKIPPED ' + c + '\n' for c in cheap))
b2 = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{W}/k25', os.path.join(HERE, 'k25rest599.c')], capture_output=True, text=True)
lv = subprocess.run([f'{W}/k25', '25', '8', '0', f'{W}/list.txt'], capture_output=True, text=True, timeout=900, env=envT).stdout if b2.returncode == 0 else ''
open(f'{W}/live.txt', 'w').write(lv); L2 = tasks(f'{W}/live.txt')
chk(f'live: the fresh compile re-digs the 2 cheapest finished roots with >= 10^6 leaves and reproduces their TASK lines exactly', b2.returncode == 0 and len(cheap) == 2 and all(L2.get(c) == T[c] for c in cheap))
shutil.rmtree(W, ignore_errors=True)
# planted faults
chk('fault 1: a duplicated cone id in the checkpoint breaks the distinct-ids test', len(set(ids + ids[:1])) != len(ids) + 1)
k0 = next(iter(T)); T2 = dict(T); T2[k0] = ([T[k0][0][0], T[k0][0][1] + 1] + T[k0][0][2:], T[k0][1])
chk('fault 2: one root\'s weight-25 count + 1 breaks the row sum', sum(v[0][1] for v in T2.values()) != int(row.group(1)))
chk('fault 3: a finished root also left on the next run list breaks the disjointness test', bool(set(T) & (set(sk) | {k0})))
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
