# Build 568 verifier: a fresh Python walk of both trees to depth 15 against the C tables, 2^d sanity at every depth, exact free runs of the
# stored smallest deep images, R_max(37)/R_max(38) against octalwedge554, exact recomputation of the (H1')/(H2') verdicts and of C_2, N_eff
# at the deepest depth from the mod-32 histogram; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B deepdrain568/scripts/verify568.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '568'
import gzip, glob
A = json.load(open(os.path.join(RAW, 'A.json'))); L_.append('Build 568 verifier (exact integers / Fractions).')
def stp(y, P): return (9*y + 5) >> 3 if y & 7 == 3 else ((9*y - 7) >> 3 if P else (9*y + 9) >> 3)
def fr(z, P):
    k = 0
    while k < 64 and z & 3 == 3: z = stp(z, P); k += 1
    return k
def brute(P, D):
    C = {}; I = {}; H = {}; MZ = {}
    st = [(0, 0, 0, 0)]
    while st:
        d, S, z, paid = st.pop(); r = fr(z, P)
        C[(d, r, S)] = C.get((d, r, S), 0) + 1; H[(d, z & 31, S)] = H.get((d, z & 31, S), 0) + 1
        if paid: I[(d, r, S)] = I.get((d, r, S), 0) + 1
        if z < MZ.get((d, r), 1 << 200): MZ[(d, r)] = z
        if d == D: continue
        c = (3 - z) & 3
        for t in (c, c + 4): st.append((d + 1, S + pop(t), stp(z + t * 9**d, P), int(t != 0)))
    return C, I, H, MZ
def load(fn):
    C = {}; I = {}; H = {}; MZ = {}; head = None
    for ln in gzip.open(fn, 'rt'):
        p = ln.split()
        if p[0] == 'MACHINE': head = p
        elif p[0] in 'CIH': {'C': C, 'I': I, 'H': H}[p[0]][(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
        elif p[0] == 'MINZ': MZ[(int(p[1]), int(p[2]))] = (int(p[3], 16) << 64) | int(p[4], 16)
    return head, C, I, H, MZ
DB = 15
for m, P in (('B32', 0), ('B32P', 1)):
    fs = sorted(glob.glob(os.path.join(RAW, f'tree_{m}_D*.txt.gz')))
    if not fs: L_.append(f'{m}: no merged tree in this build (OPEN)'); continue
    head, C, I, H, MZ = load(fs[-1]); D = int(head[3]); nch = head[head.index('chunks') + 1]
    chk(f'{m}: merged table is complete (chunks {nch}, depth {D})', nch == '64/64')
    bC, bI, bH, bMZ = brute(P, DB); f = lambda T: {k: v for k, v in T.items() if k[0] <= DB}
    chk(f'{m}: fresh Python walk of all 2^{DB + 1} - 1 nodes to depth {DB} equals the C table (counts, paid counts, mod-32 histogram, min images)',
        f(C) == bC and f(I) == bI and f(H) == bH and {k: v for k, v in MZ.items() if k[0] <= DB} == bMZ)
    chk(f'{m}: every depth d = 0..{D} carries exactly 2^d nodes in the count table and in the mod-32 histogram',
        all(sum(v for k, v in C.items() if k[0] == d) == 2**d == sum(v for k, v in H.items() if k[0] == d) for d in range(D + 1)))
    ok = True; nck = 0
    for (d, r), z in MZ.items():
        if d >= D - 1 and r >= 8: ok &= fr(z, P) == r and z % 4 == 3; nck += 1
    chk(f'{m}: the stored smallest image of every deep class (d >= {D - 1}, r >= 8; {nck} classes) has exactly that free run (exact big-int walk)', ok and nck > 0)
    chk(f'{m}: analysis matches 553 exhaustive counts on the overlap and 2^d sanity (A.json)', A[m]['sanity']['pow2'] and A[m]['sanity']['match553'])
    Rm = lambda d: max((r for (dd, r, s), v in I.items() if dd == d and v), default=None)
    if m == 'B32':
        want = {37: 17, 38: 19}; got = {d: Rm(d) for d in want if d <= D}
        chk(f'B32: R_max(37) = 17 and R_max(38) = 19 as tabulated in octalwedge554/build554.md (got {got})', got == {d: want[d] for d in got} and len(got) >= 1)
    CS = F(12016698667, 625000000000); rows = [r for r in A[m]['rows'] if r['rho'] == '4/7']; Ne16 = F(A[m]['Neff16'])
    ok = all(F(r['allow']) == CS * Ne16 * F(6, 5)**(r['d'] - 16) - 3 and r['H2'] == (F(r['Om2']) <= F(r['allow'])) and r['H1'] == (F(r['C2x']) <= F(1, 75)) for r in rows)
    chk(f'{m}: (H1\')/(H2\') verdicts recomputed exactly from the stored Fractions at d = 16..{D}', ok and A[m]['Neff16_traj_match'])
    # independent recomputation of C_2 at the deepest depth straight from the histogram
    d = D; rho = F(4, 7); lr = [F(0)]*4; lr2 = [F(0)]*4
    for (dd, u, s), v in H.items():
        if dd == d: lr[u % 4] += v * rho**s; lr2[u % 4] += v * rho**(2*s)
    Z1, Z2 = sum(lr), sum(lr2); C2 = 4*sum((v/Z1)**2 for v in lr) - 1; r = [r for r in rows if r['d'] == d][0]
    chk(f'{m}: C_2 and N_eff at d = {D} recomputed from the mod-32 histogram equal the stored values', C2 == F(r['C2']) and Z1*Z1/Z2 == F(r['Neff']))
chk('checkpoints: raw/chunks holds 64 per-chunk summaries for B32 depth 38 and 64 for B32P depth 37', len(glob.glob(os.path.join(RAW, 'chunks', 'B32_D38_c*.txt'))) == 64 == len(glob.glob(os.path.join(RAW, 'chunks', 'B32P_D37_c*.txt'))))
chk('B32P control rejected: (H1\') fails at every depth 16..37 on B32P (the trap machine cannot pass the two-scalar gate)', not any(r['H1'] for r in A['B32P']['rows'] if r['rho'] == '4/7'))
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
