# Build 618 verifier: engine identity, run-list identity, bookkeeping (finished + unreached = 617's 946-root list), row sum, checkpoint,
# exact coverage, a live re-dig of the 2 cheapest finished roots (>= 10^6 leaves) from a fresh compile, planted faults; then the standard tail.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B halftubeK25_close618/scripts/verify618.py
import os, sys, json, re, subprocess, shutil
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '618'; L_.append('Build 618 verifier.')
rd = lambda *p: open(os.path.join(*p)).read() if os.path.exists(os.path.join(*p)) else ''
A599 = os.path.join(ROOT, 'halftubeK25_B_617')
envT = dict(os.environ, OMP_NUM_THREADS='4')
chk('k25rest618.c is byte-identical to halftubeK25_B_617/scripts/k25rest617.c (= 616 = 599 = 587 = 505 verbatim); R4_runlist_next.txt is 617\'s file', rd(HERE, 'k25rest618.c') == rd(A599, 'scripts', 'k25rest617.c') and rd(RAW, 'R4_runlist_next.txt') == rd(A599, 'raw', 'R4_runlist_next.txt'))
def tasks(path):
    d = {}
    for l in open(path):
        if l.startswith('TASK'):
            a, b = l[5:].split('|'); x = b.split(); d[a.strip()] = (list(map(int, x[:4])), list(map(int, x[4:])))
    return d
def tagged(path, tag): return [l[len(tag):].strip() for l in open(path) if l.startswith(tag)]
BJ = json.load(open(os.path.join(RAW, 'B.json')))
S = os.path.join(RAW, 'E2_K25_618.txt'); T = tasks(S); sk = tagged(S, 'SKIPPED'); runl = tagged(os.path.join(RAW, 'R4_runlist_next.txt'), 'SKIPPED')
chk(f'bookkeeping: {len(T)} roots finished + {len(sk)} listed but not reached = the 946-root run list, disjoint', set(T) | set(sk) == set(runl) and not (set(T) & set(sk)) and len(runl) == 946 and len(T) > 0)
row = re.search(r'^w 25 ints (\d+) nodes (\d+) Hcell (\d+)', open(S).read(), re.M)
s25 = sum(v[0][1] for v in T.values()); h25 = max(v[0][3] for v in T.values())
chk(f'the per-root TASK lines add up exactly to the weight-25 row ({s25:,} integers) and the row maximum equals the best root (H = {h25} < 279, the incumbent stands)', bool(row) and int(row.group(1)) == s25 and int(row.group(3)) == h25 and h25 < 279)
jl = [json.loads(l) for l in open(os.path.join(RAW, 'K25_roots_done618.jsonl'))]
chk(f'checkpoint K25_roots_done618.jsonl: one line per finished root ({len(jl)}), each equal to its TASK line; R5_runlist_next.txt = the roots not reached',
    len(jl) == len(T) and all(T[j['root']][0] == [j['ints24'], j['ints25'], j['nodes'], j['H']] and T[j['root']][1] == j['champ'] for j in jl) and set(tagged(os.path.join(RAW, 'R5_runlist_next.txt'), 'SKIPPED')) == set(sk))
TOT = 557408600212; prev = 429832612994; cov = Fr(prev + s25, TOT)
chk(f'coverage: 617\'s {prev:,} + this build\'s {s25:,} = {prev + s25:,} of 557,408,600,212 = {float(cov) * 100:.4f}% (exact fraction in B.json)', BJ['covered'] == prev + s25 and Fr(BJ['cov']) == cov and '429,832,612,994' in rd(A599, 'build617.md'))
# ---- the whole tree: every finished root across 536, 587, 599, 616, 617, 618 against the 4,255-root universe
SRC = [('536', os.path.join(ROOT, 'halfk25stem_536', 'raw', 'E2_K25_stem.txt')), ('536', os.path.join(ROOT, 'halfk25stem_536', 'raw', 'E2_K25_champroot.txt')),
       ('587', os.path.join(ROOT, 'halftubeK25_587', 'raw', 'E1_K25_slice2.txt')), ('599', os.path.join(ROOT, 'tau90halftube599', 'raw', 'E2_K25_resume.txt')),
       ('616', os.path.join(ROOT, 'halftubeK25_A_616', 'raw', 'E2_K25_616.txt')), ('617', os.path.join(ROOT, 'halftubeK25_B_617', 'raw', 'E2_K25_617.txt')), ('618', S)]
ALL = {}; dup = 0
for b, pth in SRC:
    for k, v in tasks(pth).items(): dup += k in ALL; ALL[k] = (b, v)
U = set(tasks(SRC[0][1])) | set(tasks(SRC[1][1])) | set(tagged(os.path.join(ROOT, 'halftubeK25_587', 'raw', 'R0_runlist_rest.txt'), 'SKIPPED'))
tot = sum(v[1][0][1] for v in ALL.values()); hmax = max(v[1][0][3] for v in ALL.values()); arg = [k for k, v in ALL.items() if v[1][0][3] == hmax]
closed = set(ALL) == U
chk(f'whole tree: {len(ALL)} distinct finished roots across 536 + 587 + 599 + 616 + 617 + 618, 0 duplicates, all inside the {len(U)}-root universe (536\'s roots + 587\'s exact rest list); '
    f'weight-25 total {tot:,} of 557,408,600,212; max H = {hmax} at root {arg}; ' + ('CLOSED: every root dug, the total is exact' if closed else f'{len(U) - len(ALL)} roots OPEN'),
    dup == 0 and len(U) == 4255 and set(ALL) <= U and tot == prev + s25 and (not closed or tot == TOT) and hmax == 279)
W = '/tmp/b618_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
cheap = sorted((k for k in T if T[k][0][1] >= 10 ** 6), key=lambda k: T[k][0][1])[:2]
open(f'{W}/list.txt', 'w').write(''.join('SKIPPED ' + c + '\n' for c in cheap))
b2 = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', f'{W}/k25', os.path.join(HERE, 'k25rest618.c')], capture_output=True, text=True)
lv = subprocess.run([f'{W}/k25', '25', '8', '0', f'{W}/list.txt'], capture_output=True, text=True, timeout=1800, env=envT).stdout if b2.returncode == 0 else ''
open(f'{W}/live.txt', 'w').write(lv); L2 = tasks(f'{W}/live.txt')
chk(f'live: the fresh compile re-digs the 2 cheapest finished roots with >= 10^6 leaves and reproduces their TASK lines exactly', b2.returncode == 0 and len(cheap) == 2 and all(L2.get(c) == T[c] for c in cheap))
shutil.rmtree(W, ignore_errors=True)
k0 = next(iter(T)); T2 = dict(T); T2[k0] = ([T[k0][0][0], T[k0][0][1] + 1] + T[k0][0][2:], T[k0][1])
chk('fault 1: one root\'s weight-25 count + 1 breaks the row sum', sum(v[0][1] for v in T2.values()) != int(row.group(1)))
chk('fault 2: a finished root also left on the next run list breaks the disjointness test', bool(set(T) & (set(sk) | {k0})))
chk('fault 3: a root dropped from both lists breaks the run-list identity', (set(T) - {k0}) | set(sk) != set(runl))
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
