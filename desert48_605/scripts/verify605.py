# Build 605 verifier: a fresh Python rebuild of the desert tree to level 18 WITH the free-run tallies NF / NS, shard completeness and overflow,
# shard-by-shard identity with Build 574, exact free run and weight of every level's argmax, tau_d* re-derived and witnessed, the full Z_d(16/49)
# for d <= (R+2)/3 recomputed by a separate relay-tree walk, planted faults; then controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B desert48_605/scripts/verify605.py
import os, sys, json, subprocess
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '605'
J = json.load(open(os.path.join(RAW, 'B.json'))); Bj = J['B1']; R = Bj['R']; L_.append('Build 605 verifier (exact integers and rationals).')
def fr(y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8; k += 1
    return k
import glob
NFt = {}; NSt = {}
for fn in sorted(glob.glob(os.path.join(RAW, f'dump_R{R}_*.txt'))):
    for ln in open(fn).read().split('\n')[1:]:
        p = ln.split()
        if p and p[0] in ('NF', 'NS'):
            t = NFt if p[0] == 'NF' else NSt; q = int(p[1]); v = [0] + list(map(int, p[2:]))
            t[q] = [a + b for a, b in zip(t[q], v)] if q in t else v
# 1. fresh rebuild to level RV, node counts / M / argmax and the two tallies for every d
RV = 18; lev = [(3, -1)]; ok = True
for q in range(RV + 1):
    L = Bj['levels'][str(q)]; fs = [fr(T) for T, a in lev]; Ms = max(fs); ag = min(T for (T, a), f in zip(lev, fs) if f == Ms)
    ok &= L['nodes'] == len(lev) and L['M'] == Ms and int(L['arg']) == ag
    df = [0] * 131; ds = [0] * 131
    for (T, a), f in zip(lev, fs):
        df[1] += 1; df[f + 1] -= 1; lo = (T.bit_length() + 2)//3        # T < 8^d  <=>  d >= ceil(bitlength / 3)
        if lo <= f: ds[lo] += 1; ds[f + 1] -= 1
    cf = cs = 0
    for d in range(1, 129):
        cf += df[d]; cs += ds[d]; ok &= NFt[q][d] == cf and NSt[q][d] == cs
    lev = [(T + (1 << (b + 2)), b) for (T, a), f in zip(lev, fs) for b in range(a + 1, 3*f)]
chk(f'fresh Python rebuild of the desert tree to level {RV}: node counts, M(r), smallest argmax, and NF[r][d], NS[r][d] for all d equal the C output', ok)
chk(f'all {Bj["NF"]} level-{Bj["FL"]} shards finished, no 256-bit overflow, tallies cover exactly those shards', Bj['complete'] and Bj['overflow'] == 0 and Bj['shards'] == Bj['NF'] and all(J['B2']['ok']))
chk(f'every shard identical to desert45_574 on levels 14..44 (node counts, M, argmax)', Bj['same574'] == Bj['NF'])
ok = True
for q in range(R + 1):
    T = int(Bj['levels'][str(q)]['arg']); ok &= pop(T) == q + 2 and fr(T) == Bj['levels'][str(q)]['M']
chk(f'every level 0..{R}: the stored argmax has binary weight r + 2 and exactly free run M(r) (big-integer walk)', ok and Bj['argok'])
tau = {int(k): v for k, v in Bj['tau'].items()}; Ms = {q: Bj['levels'][str(q)]['M'] for q in range(R + 1)}
ok = all(Ms[tau[d] - 2] >= d and all(Ms[q] < d for q in range(tau[d] - 2)) for d in tau)
chk(f'tau_d* for d = 1..{max(tau)}: level tau - 2 reaches free run d and no lower level does; d <= 75 equal desert45_574', ok and Bj['agree_tau'])
chk(f'D_max = {Bj["Dmax"]} is the largest M(r) over levels 0..{R}', Bj['Dmax'] == max(Ms.values()))
# 2. the partition function: separate walk (y digit by digit, exact y-chart images) for the complete d
x = Fr(16, 49); dfull = (R + 2)//3; Zf = {int(a): Fr(b) for a, b in (ln.split() for ln in open(os.path.join(RAW, 'B3_Zfull.txt')) if ln.strip())}
def zwalk(dmax):
    out = {}; front = [(0, 0)]
    for k in range(dmax):
        nf = []
        for y, I in front:
            for t in (0, 1, 2, 3, 4, 5, 6, 7):
                I2 = I + t * pow(9, k)
                if I2 & 3 == 3: nf.append((y | (t << (3*k)), (9*I2 + (5 if I2 & 7 == 3 else 9)) >> 3))
        front = nf; out[k + 1] = sum((x**pop(y) for y, _ in front), Fr(0))
    return out
DW = min(dfull, 15); Zw = zwalk(DW)
chk(f'Z_d(16/49) for d = 1..{DW} from a separate relay-tree walk equals the desert value exactly (the desert is complete for d <= {dfull})', all(Zw[d] == Zf[d] for d in range(1, DW + 1)) and sorted(Zf) == list(range(1, dfull + 1)))
chk(f'B3: the lightest leaf weight of every Z_d equals tau_d*', J['B3eq'] and all(J['B3'][str(d)]['Smin'] == tau[d] for d in tau if str(d) in J['B3']))
chk(f'B4: every coefficient up to weight {R + 2} of Z_d, d <= {J["B4"]["DV"]}, matches the tallies (separate walk in p605)', J['B4']['ok'])
# 3. planted faults
NS2 = {q: list(v) for q, v in NSt.items()}; NS2[10][DW] += 1
chk(f'PLANT 1: one extra leaf in NS[10][{DW}] changes Z_{DW}(16/49) away from the separate walk', sum(NS2[q][DW] * x**(q + 2) for q in range(R + 1)) != Zw[DW])
ln = [l for l in open(os.path.join(RAW, f'shards_R{R}.txt')) if l.startswith('S ')]
chk('PLANT 2: with one shard line removed the shard count no longer reaches the frontier size', len(ln[1:]) != Bj['NF'] and len(ln) == Bj['NF'])
d0 = max(tau); chk(f'PLANT 3: tau_{d0}* lowered by one is refuted (level tau - 3 never reaches free run {d0})', not Ms[tau[d0] - 3] >= d0)
# ---------------- standard exit-gate tail (shared text across builds 565..605): controls C1-C4, harness, name scan, hygiene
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
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
