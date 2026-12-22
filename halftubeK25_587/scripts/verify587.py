"""Build 587 verify: rebuilds raw/verify.txt.  usage: PYTHONDONTWRITEBYTECODE=1 python3 -I -B halftubeK25_587/scripts/verify587.py"""
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '587'
env0 = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='4')
A505 = os.path.join(ROOT, 'halfk24close_505'); A536 = os.path.join(ROOT, 'halfk25stem_536')
def tasks(path):
    d = {}
    for l in open(path):
        if l.startswith('TASK'):
            a, b = l[5:].split('|'); x = b.split(); d[a.strip()] = (list(map(int, x[:4])), list(map(int, x[4:])))
    return d
def tagged(path, tag): return [l[len(tag):].strip() for l in open(path) if l.startswith(tag)]
from fractions import Fraction as Fr
def T_of(n):                        # fresh exact walk (same rule as 536's E1, rewritten): x = B/D from 1/2
    k, x, t = n, Fr(1, 2), 0
    while True:
        e = k & 1
        if e:
            if 3 * x <= 1: return t + 1
            x = (3 * x - 1) / 2
        else: x = min(3 * x, Fr(1)) / 2
        k = (3 * k + e) // 2; t += 1
src = open(os.path.join(HERE, 'k25rest587.c')).read(); old = open(os.path.join(A505, 'scripts', 'k24close505.c')).read()
f1, rest = src.split('\n', 1)
chk('k25rest587.c = one marker line + halfk24close_505/scripts/k24close505.c byte for byte', f1.startswith('/* Build 587: copied verbatim') and rest.startswith('   Build 505:') and rest[3:] == old[3:])
allr = [l.split('|')[0][5:].strip() for l in open(os.path.join(A505, 'raw', 'P0_regress_K18.txt')) if l.startswith('TASK')]
done536 = set(tasks(os.path.join(A536, 'raw', 'E2_K25_stem.txt'))) | set(tasks(os.path.join(A536, 'raw', 'E2_K25_champroot.txt')))
runl = tagged(os.path.join(RAW, 'R0_runlist_rest.txt'), 'SKIPPED')
chk(f'run list = all {len(set(allr))} weight-8 roots (505) minus the {len(done536)} that 536 finished, exactly ({len(runl)} lines, no repeats)',
    len(allr) == 4255 == len(set(allr)) and set(runl) == set(allr) - done536 and len(runl) == len(set(runl)) == 3832)
S = os.path.join(RAW, 'E1_K25_slice2.txt'); T2 = tasks(S); sk = tagged(S, 'SKIPPED'); nr = tagged(S, 'NOTRUN')
row = re.search(r'^w 25 ints (\d+) nodes (\d+) Hcell (\d+)', open(S).read(), re.M)
chk(f'slice 2 bookkeeping: {len(T2)} roots finished + {len(sk)} listed-but-not-reached = 3832; NOTRUN = the 423 from 536; all three sets disjoint and together all 4255 roots',
    len(T2) + len(sk) == 3832 and set(T2) | set(sk) == set(runl) and not (set(T2) & set(sk)) and set(nr) == done536)
s25 = sum(v[0][1] for v in T2.values()); h25 = max(v[0][3] for v in T2.values())
chk(f'slice 2: the per-root TASK lines add up exactly to the weight-25 row ({s25:,} integers) and the row maximum equals the best root (H = {h25})',
    row and int(row.group(1)) == s25 and int(row.group(3)) == h25 == 264)
nxt = tagged(os.path.join(RAW, 'R1_runlist_next.txt'), 'SKIPPED')
chk(f'checkpoint: R1_runlist_next.txt lists exactly the {len(nxt)} roots still to dig (resume = rerun with this list)', set(nxt) == set(sk) and len(nxt) == 2645)
best = max(T2.items(), key=lambda kv: kv[1][0][3]); bits = best[1][1]; n = sum(1 << b for b in bits)
legal = all(T_of(sum(1 << b for b in bits[:j])) - 1 >= bits[j] for j in range(1, len(bits)))
chk(f'slice-2 best (root {best[0]}): fresh exact Fraction walk gives T = {T_of(n)} = 264, weight {bin(n).count("1")}, and every prefix outlives its next bit (a true tree member)',
    T_of(n) == 264 and bin(n).count('1') == 25 and legal)
inc = [0, 2, 4, 5, 24, 37, 61, 70, 75, 90, 93, 106, 115, 121, 126, 159, 164, 179, 201, 211, 213, 216, 218, 222, 273]
chk('the incumbent 279 (536) re-walks to T = 279 exactly; slice 2 has nothing above 264, so 279 stands', T_of(sum(1 << b for b in inc)) == 279 and h25 < 279)
TOT = 557408600212; c536 = sum(v[0][1] for k, v in tasks(os.path.join(A536, 'raw', 'E2_K25_stem.txt')).items()) + sum(v[0][1] for v in tasks(os.path.join(A536, 'raw', 'E2_K25_champroot.txt')).values())
cov = Fr(c536 + s25, TOT)
chk(f'coverage: 536 walked {c536:,}, this build {s25:,}; together {c536 + s25:,} of the exact weight-25 total 557,408,600,212 (505) = {float(cov) * 100:.4f}%; exact max over that share = 279',
    'nodes(24) = 557,408,600,212' in open(os.path.join(A505, 'build505.md')).read() and c536 == 50661246071 and abs(float(cov) - 0.36165664) < 1e-7)
# live: rerun the three cheapest finished roots and match their TASK lines exactly
cheap = sorted((k for k in T2 if T2[k][0][1] >= 10 ** 6), key=lambda k: T2[k][0][1])[:3]
os.makedirs('/tmp/b587_v', exist_ok=True)
open('/tmp/b587_v/list.txt', 'w').write(''.join('SKIPPED ' + c + '\n' for c in cheap))
b = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/b587_v/k25', os.path.join(HERE, 'k25rest587.c')], capture_output=True, text=True)
lv = subprocess.run(['/tmp/b587_v/k25', '25', '8', '0', '/tmp/b587_v/list.txt'], capture_output=True, text=True, timeout=900, env=env0).stdout if b.returncode == 0 else ''
open('/tmp/b587_v/live.txt', 'w').write(lv); L2 = tasks('/tmp/b587_v/live.txt')
chk(f'live: the engine recompiled and rerun on the 3 cheapest finished roots with >= 10^6 leaves reproduces their TASK lines exactly ({", ".join(str(T2[c][0][1]) for c in cheap)} integers)',
    b.returncode == 0 and all(L2.get(c) == T2[c] for c in cheap))
subprocess.run(['rm', '-rf', '/tmp/b587_v'])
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
