# Build 567 verifier: fresh code for the binomial-moment identity, the 1/9 uniform-digit law, the one-step dilation of weighted laws, the block
# contraction values, the B32P ghost floor and the corner self-collision floor; then controls, harness, name scan, hygiene, archive diff.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B borrowwave567/scripts/verify567.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '567'
A = json.load(open(os.path.join(RAW, 'A.json'))); x = F(16, 49)
L_.append('Build 567 verifier (exact integers / Fractions).')
def dig9(n, L): return [(n // 9**j) % 9 for j in range(L)]
def tstep(B, s, e, P):
    Q = ((3*e - B) if P else (-B - e)) % 8
    return Q, ((9*B - 3*e) if P else (9*B + e)) // 1 + 9**s * Q
def corner_list(d, P):
    res = []
    for mask in range(1, 2**(d - 1)):
        Bv = 0; w = 0; s0 = None
        for s in range(1, d):
            e = (mask >> (s - 1)) & 1
            if e and s0 is None: s0 = s
            Q, num = tstep(Bv, s, e, P); assert num % 8 == 0; Bv = num // 8; w += Q << (3*(s - 1))
        res.append((bin(w - 2).count('1'), s0, Bv, mask))
    return res
rng = random.Random(567)
ok = True
for _ in range(3000):
    Bv = rng.randrange(9**12); b = dig9(Bv, 13); r = rng.randrange(1, 7)
    ok &= Bv % 8**r == sum(8**i * sum(math.comb(j, i) * b[j] for j in range(13)) for i in range(r)) % 8**r
chk('binomial-moment identity B = sum_i 8^i sum_j C(j,i) b_j mod 8^r (3000 random B < 9^12, r <= 6)', ok and A['A2'] == 0)
ok = True
for L in range(1, 5):
    cnt = [0]*8
    for t in itertools.product(range(9), repeat=L): cnt[sum(t) % 8] += 1
    ok &= F(8*sum(c*c for c in cnt), 81**L) - 1 == F(7, 81**L)
chk('L uniform base-9 digits: block-sum energy mod 8 = 7/81^L exactly (L = 1..4, full enumeration)', ok and A['A3'])
ok = True
for d in (7, 9, 11):
    C = corner_list(d, False); Cn = corner_list(d + 1, False)
    for r in (1, 2):
        lhs = {}; rhs = {}
        for S, s0, Bv, m in Cn:
            if s0 is not None and s0 <= d - 1: lhs[Bv % 8**r] = lhs.get(Bv % 8**r, 0) + x**S
        for S, s0, Bv, m in C:
            for e in (0, 1):
                Q = (-Bv - e) % 8; k = ((9*Bv + e + 9**d * Q) // 8) % 8**r; rhs[k] = rhs.get(k, 0) + x**(S + pop(Q))
        ok &= lhs == rhs
chk('one-step dilation: the depth-(d+1) weighted law mod 8^r equals the push-forward of the depth-d law mod 8^(r+1) (d = 7, 9, 11; r = 1, 2)', ok and A['A4'])
C16 = corner_list(16, False); P16 = corner_list(16, True)
def kap(C, i, L):
    law = {}
    for S, s0, Bv, m in C:
        if s0 is None or not s0 < 16 - (i + L) - 1: continue
        a = sum(dig9(Bv, i + L)[i:]) % 8; law[a] = law.get(a, 0) + x**S
    Z = sum(law.values()); return 8*sum((v/Z)**2 for v in law.values()) - 1
k1, k2 = kap(C16, 3, 3), kap(P16, 3, 3)
chk(f'block contraction kappa_3 at column 3, d = 16 recomputed: B32 {float(k1):.5f}, B32P {float(k2):.5f} (= stored)', str(k1) == A['A5']['3']['B32'] and str(k2) == A['A5']['3']['B32P'])
ok = True
for d in range(3, 41):
    Bv = 0; w = 0
    for s in range(1, d):
        Q, num = tstep(Bv, s, 1, True); Bv = num // 8; w += Q << (3*(s - 1))
    ok &= Bv == 3 and w == 3
chk('B32P ghost: the all-ones word has carry 3 = (3,0,0,...)_9 and corner w = 3 (weight x) at every depth 3..40', ok)
def cd(C, d):
    ws = [x**S for S, s0, Bv, m in C] + [x**(3*d - 4)]; Z = sum(ws); return sum((w/Z)**2 for w in ws)
c32, c32p = cd(C16, 16), cd(P16, 16)
chk(f'corner self-collision c_16: B32 {float(c32):.5f}, B32P {float(c32p):.5f} (= stored); floor kappa_L >= 8c - 1 holds for every stored kappa at d = 16',
    str(c32) == A['A8']['16']['B32']['c'] and str(c32p) == A['A8']['16']['B32P']['c'] and all(F(v['B32']) >= 8*c32 - 1 and F(v['B32P']) >= 8*c32p - 1 for v in A['A5'].values()))
chk('B32P floor 8 c_d - 1 > 4 at every stored depth d = 8..16 (no contraction possible), B32 floor < 0 at every stored depth d >= 8',
    all(8*F(A['A8'][str(d)]['B32P']['c']) - 1 > 4 and 8*F(A['A8'][str(d)]['B32']['c']) - 1 < 0 for d in range(8, 17, 2)))
chk('B32 all-ones share decays strictly d = 6..16 while the B32P ghost share stays above 3/4', all(F(A['A6']['B32'][str(d)]) > F(A['A6']['B32'][str(d + 2)]) for d in range(6, 15, 2)) and all(F(v['share']) > F(3, 4) for v in A['A6']['B32P'].values()))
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
