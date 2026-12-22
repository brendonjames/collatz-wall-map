# Build 566 verifier: fresh code for the 9-adic low-column register, the ghost values, the borrow tables R_k, the uniform energies, the exact weighted
# laws at d = 12, and the C column audit file (mismatch flag, agreement with 563 at d <= 28, the energy table); controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B switchreg566/scripts/verify566.py [ARCHIVE_DIFF_JSON]
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '566'
A = json.load(open(os.path.join(RAW, 'A.json'))); Bj = json.load(open(os.path.join(RAW, 'B.json'))) if os.path.exists(os.path.join(RAW, 'B.json')) else None
L_.append('Build 566 verifier (exact integers / Fractions; Stage B numbers are MEASURED doubles from the C engine).')
def tr(bits, P=False):
    Bv = 0; out = [0]
    for s, e in enumerate(bits, 1):
        Q = ((3*e - Bv) if P else (-Bv - e)) % 8; Bv = ((9*Bv - 3*e) if P else (9*Bv + e)) + 9**s * Q; assert Bv % 8 == 0; Bv //= 8; out.append(Bv)
    return out
rng = random.Random(566); ok = True
for _ in range(400):
    d = rng.randrange(8, 41); bits = [rng.randrange(2) for _ in range(d - 1)]; Bd = tr(bits)[-1]; s = d - 1
    for k in range(1, min(s, 10) + 1):
        v = sum(bits[s - t] * 9**(t - 1) * pow(8, -t, 9**k) for t in range(1, k + 1)) % 9**k; ok &= v == Bd % 9**k
chk('low-column register: B_(s+1) mod 9^k = sum_t e_(s+1-t) 9^(t-1) 8^-t mod 9^k (400 random words, d up to 40, k up to 10)', ok and A['A1']['bad'] == {'closed': 0, 'binom': 0})
d9 = lambda n, L: [(n // 9**j) % 9 for j in range(L)]
chk('lag-1 impulse is 8^-1 = (8, 7, 7, ...)_9 and lag-2 is (0, 1, 2, 3, ...)_9', d9(pow(8, -1, 9**8), 8) == [8] + [7]*7 and d9(9 * pow(8, -2, 9**8) % 9**8, 8) == [0, 1, 2, 3, 4, 5, 6, 7])
ok = all(tr([1]*(d - 1))[-1] % 9**k == 9**k - 1 for d in range(3, 30) for k in range(1, d)) and all(tr([1]*(d - 1), True)[-1] == 3 for d in range(3, 30))
chk('ghosts in the register: B32 all-ones carry = -1 mod 9^k (W = -1, y = -9) for every k <= s; B32P all-ones carry = 3 (W = 3, y = 7), d = 3..29', ok and A['A2'])
okR = True
for _ in range(300):
    d = rng.randrange(8, 30); bits = [rng.randrange(2) for _ in range(d - 1)]; Bs = tr(bits); s = d - 1; Bp = Bs[s - 1]; e = bits[s - 1]
    dg = [e] + d9(Bp, s - 1); r = 0; rs = []
    for j in range(s): r = (r - dg[j]) % 8; rs.append(r)
    for k in range(1, 7):
        w = ''.join(str(bits[s - 1 - i]) for i in range(k)); okR &= A['A3']['tables'][str(k)][w] == rs[k - 1]
chk('borrow states r_1..r_6 of the last step = stored tables R_k(last k switches) (300 random words, fresh borrow wave)', okR and A['A3']['bad'] == 0)
chk('complement symmetry r_k(1 - w) = 7 - r_k(w) for every stored table', all(A['A3']['tables'][str(k)][''.join('1' if c == '0' else '0' for c in w)] == 7 - v for k in range(1, 7) for w, v in A['A3']['tables'][str(k)].items()))
UE = {}
for k in range(1, 11):
    cnt = [0]*8
    for m in range(2**k):
        w = [(m >> i) & 1 for i in range(k)]
        low = sum(w[t] * 9**(t - 1) * pow(8, -t, 9**(k - 1)) for t in range(1, k)) % 9**(k - 1) if k > 1 else 0
        cnt[(-(w[0] + low)) % 8] += 1
    UE[k] = F(8*sum(c*c for c in cnt), 4**k) - 1
chk('uniform-switch energies E_1..E_10 recomputed = stored; E_k = (3/2) 4^-(k-3) exactly for k = 3..5 and not for k = 6', all(str(UE[k]) == A['A3']['uniformE'][str(k)] for k in UE) and all(UE[k] == F(3, 2) * F(1, 4**(k - 3)) for k in range(3, 6)) and UE[6] != F(3, 2*4**3))
x = F(16, 49); acc = {}
def dfs(s, Bv, had, S, hist, D):
    if s == D: return
    for e in (0, 1):
        Q = (-Bv - e) % 8; Bn = (9*Bv + e + 9**s * Q)//8; nh = had or e; nS = S + pop(Q) if had else ((2 if s == 1 else 3*s - 2) if e else 0); h2 = (e,) + hist[:5]
        if nh and s + 1 == D:
            for k in range(1, 7):
                if k <= s and len(h2) >= k:
                    r = A['A3']['tables'][str(k)][''.join(map(str, h2[:k]))]; acc.setdefault(k, [F(0)]*8)[r] += x**nS
        dfs(s + 1, Bn, nh, nS, h2, D)
dfs(1, 0, False, 0, (), 12)
okE = all(str(8*sum((v/sum(acc[k]))**2 for v in acc[k]) - 1) == A['A4']['law']['12'][str(k)]['E'] for k in range(1, 7))
chk('exact rho^2-weighted energies E_k(12), k = 1..6, recomputed by a fresh depth-first walk = stored', okE)
if Bj:
    head = open([os.path.join(RAW, f) for f in os.listdir(RAW) if f.startswith('colmix_D')][0]).readline()
    chk(f'column engine: {head.strip()} (automaton cross-check 0 mismatches at every node)', 'automaton_mismatch 0' in head)
    chk(f'column audit rows d <= 28 agree with bibase563/raw/colmix_D28.txt to relative {Bj["crosscheck_rel"]:.1e} (summation order only)', Bj['crosscheck_rel'] < 1e-9)
    D = max(int(d) for d in Bj['E']); ok = True
    lines = open([os.path.join(RAW, f) for f in os.listdir(RAW) if f.startswith('colmix_D')][0]).read().split('\n')
    for ln in lines:
        p = ln.split()
        if p and p[0] == 'H' and int(p[1]) == D:
            h = list(map(float, p[3:])); s = sum(h); E = 8*sum((v/s)**2 for v in h) - 1; ok &= abs(E - Bj['E'][str(D)][int(p[2]) - 1]) < 1e-12
    chk(f'energy row d = {D} recomputed from the raw column file = stored table', ok)
    chk(f'low columns at d = {D} within 0.05 of the exact uniform-switch values for j = 1..3 (MEASURED agreement)', all(abs(Bj['E'][str(D)][j - 1] - float(F(A['A3']['uniformE'][str(j)]))) < 0.05 for j in (1, 2, 3)))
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
