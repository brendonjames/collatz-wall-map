# Build 569 verifier: walker sanity (2^d nodes, no overflow), a fresh Python walk of every root to depth 11 against the C rows, and an exact
# recomputation of every root's free run and entry depth m* from the stored rows; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B subtreedelay569/scripts/verify569.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '569'
import gzip, glob
Bj = json.load(open(os.path.join(RAW, 'B.json'))); L_.append('Build 569 verifier (exact integers / Fractions).')
Cs = F(json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'P3.json')))['theorem']['Cstar']); rho = F(4, 7); yy = rho*rho
def stp(y, P): return (9*y + 5) >> 3 if y & 7 == 3 else ((9*y - 7) >> 3 if P else (9*y + 9) >> 3)
def fr(z, P):
    k = 0
    while k < 500 and z & 3 == 3: z = stp(z, P); k += 1
    return k
def walk(z0, P, E0, D):
    out = {}; st = [(z0, 0, 0)]
    while st:
        z, s, S = st.pop()
        if s == D: continue
        c = (3 - z) & 3
        for t in (c, c + 4):
            z2 = stp(z + t * 9**(E0 + s), P); S2 = S + pop(t); k = (s + 1, z2 & 3, S2); out[k] = out.get(k, 0) + 1; st.append((z2, s + 1, S2))
    return out
DW = 11
for fn in sorted(glob.glob(os.path.join(RAW, 'walk_*.txt.gz'))):
    tag = os.path.basename(fn)[5:-7]; P = 1 if tag.startswith('B32P') else 0; E0 = 8 if '_E8' in tag else 0
    roots = [ln.split() for ln in open(os.path.join(RAW, f'roots_{tag.split("_E")[0]}.txt'))]
    W = {}; end = None
    for ln in gzip.open(fn, 'rt'):
        p = ln.split()
        if p[0] == 'END': end = p; continue
        i, d, u, S, c = map(int, p[1:]); W.setdefault(i, {})[(d, u, S)] = c
    D = int(end[4]); ok = end[-1] == '0' and int(end[2]) == len(roots)
    ok &= all(sum(v for (d, u, S), v in W[i].items() if d == dd) == 2**dd for i in W for dd in (1, D // 2, D))
    chk(f'{tag}: walker finished all {len(roots)} roots to depth {D} without overflow, and depths 1, {D // 2}, {D} carry exactly 2^d nodes per root', ok)
    ok = True
    for i, (nm, z) in enumerate(roots):
        ref = walk(int(z), P, E0, DW); ok &= {k: v for k, v in W[i].items() if k[0] <= DW} == ref
    chk(f'{tag}: fresh Python walk of every root to depth {DW} equals the C histogram rows', ok)
    rows = Bj[tag]['rows']; ok = True
    for i, (nm, z) in enumerate(roots):
        b = [r for r in rows if r['name'] == nm and r['z'] == z][0]; ok &= b['r'] == fr(int(z), P)
        c1 = {}; c2 = {}
        for d in range(1, D + 1):
            m1 = [F(0)]*4; m2 = [F(0)]*4
            for (dd, u, S), v in W[i].items():
                if dd == d: m1[u] += v * rho**S; m2[u] += v * yy**S
            c1[d] = 4*sum((v/sum(m1))**2 for v in m1) - 1; c2[d] = 4*sum((v/sum(m2))**2 for v in m2) - 1
        g = [m for m in range(1, D + 1) if all(c1[j] <= Cs and c2[j] <= F(1, 75) for j in range(m, D + 1))]
        ok &= b['mstar'] == (g[0] if g else None)
    chk(f'{tag}: free run r and entry depth m* of every root recomputed exactly from the walker rows', ok)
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
