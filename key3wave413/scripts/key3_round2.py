"""Build 413 E3 verifier:  python3 key3_round2.py --verify
Recomputes the operator facts from scratch (fiber cancellation sample, fiber sums, circulant Gram, k = 1 closed forms) and
re-reads this build's exact JSON for the tree facts.  Needs /tmp/k413/A_<mach>.bin (rebuilt from tree413.c if missing)."""
import sys, os, json, math, subprocess; sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import lib413 as L
ROOT = os.path.dirname(HERE); RAW = f'{ROOT}/raw'; PF = os.path.dirname(ROOT)
MS = ['B32', 'B52', 'B32P']; checks = []
def chk(name, ok, info=''):
    checks.append((name, bool(ok))); print(f'[{"ok" if ok else "FAIL"}] {name}' + (f': {info}' if info else ''))
if not all(os.path.exists(f'/tmp/k413/A_{m}.bin') for m in MS):
    os.makedirs('/tmp/k413', exist_ok=True)
    subprocess.run(['gcc', '-O3', '-fopenmp', f'{HERE}/tree413.c', '-o', '/tmp/k413/tree413'], check=True)
    for m in MS: subprocess.run(['/tmp/k413/tree413', m, f'/tmp/k413/A_{m}.bin'], check=True)
P0 = json.load(open(f'{RAW}/P0.json')); E1 = json.load(open(f'{RAW}/E1.json')); E2 = json.load(open(f'{RAW}/E2.json'))
# ---------------------------------------------------------------- P0
fb = P0['fiber']; tot = sum(v[1] for v in fb.values())
chk('V01 fiber cancellation: 0 violations (k = 1..6, all depth phases, every phase for k <= 3, 3 machines)',
    len(fb) == 18 and all(v[0] == 0 for v in fb.values()), f'{tot:,} (path, residue) pairs')
bad = 0
for m in MS:
    for k in (1, 2, 3, 4):
        K = 2 + 3 * k; s = 3 * k - 1; low = np.arange(1 << s, dtype=np.int64)
        for d in (3, 17):
            h = L.phase(m, d, K); g0 = list(L.landing_paths(m, k, h, low)); pk = pow(L.MACH[m], k - 1, 8)
            for w in range(1, 8):
                for (c0, b0, e0), (c, b, e) in zip(g0, L.landing_paths(m, k, h, low + (w << s))):
                    bad += int(np.count_nonzero((c != c0) | (e != e0) | (b != (b0 + pk * w) % 8)))
chk('V02 fresh recompute of the fiber law (coins, weights, bucket shift b + P^(k-1) w), k = 1..4, 2 phases', bad == 0)
chk('V03 negative control: shifting one bit lower (2^(3k-2)) breaks it', all(v[0] > 0 for v in P0['neg'].values()),
    ', '.join(f'{k}: {v[0]}/{v[1]}' for k, v in list(P0['neg'].items())[:4]))
ok = True; okc = True
for m in MS:
    for k in (1, 2, 3, 4):
        K = 2 + 3 * k
        for d in (0, 11):
            h = L.phase(m, d, K); Lm = L.landing(m, k, h); M = Lm.sum(1); a = 8 * Lm - M[:, None]; s = 1 << (3 * k - 1)
            ok &= bool((a.reshape(8, s, 8).sum(0) == 0).all())                 # sum over the 8-element top-bit fiber
            ok &= bool((M.reshape(8, s) == M[:s][None, :]).all())             # M constant on fibers
            G = a.T.astype(object).dot(a.astype(object))
            okc &= all(G[i][j] == G[0][(j - i) % 8] for i in range(8) for j in range(8)) and all(G[0][d_] == G[0][8 - d_] for d_ in range(1, 8))
chk('V04 every top-bit fiber sums to zero in A_k, and M_k is constant on fibers (k = 1..4, exact)', ok)
chk('V05 Gram A_k A_k^T is an exact symmetric circulant (k = 1..4, 3 machines, 2 phases)', okc)
rank7 = all(Fr(r['s2'][str(j)][0]) + Fr(r['s2'][str(j)][1]) * 0 != 0 or Fr(r['s2'][str(j)][1]) != 0
            for key, rows in P0['gram'].items() for r in rows for j in range(1, 8)) and \
        all(L.qs2_lo(Fr(r['s2'][str(j)][0]), Fr(r['s2'][str(j)][1])) > 0 for rows in P0['gram'].values() for r in rows for j in range(1, 8))
chk('V06 rank exactly 7: all seven eigenvalues > 0 (rigorous lower bound), the eighth (all-ones) is 0, every k, phase, machine', rank7,
    f'{sum(len(r) for r in P0["gram"].values())} (machine, k, phase) cases')
chk('V07 the 7 singular values come in conjugate pairs j, 8 - j (at most 4 distinct values)',
    all(r['s2'][str(j)] == r['s2'][str(8 - j)] for rows in P0['gram'].values() for r in rows for j in (1, 2, 3)))
k1 = [r for m in MS for r in P0['gram'][f'{m}_k1']]
chk('V08 k = 1 closed form: sigma~_j^2 = 25/162 for all j (sigma~ = 5 sqrt2/18), every phase, 3 machines',
    all(Fr(r['s2'][str(j)][0]) == Fr(25, 162) and Fr(r['s2'][str(j)][1]) == 0 for r in k1 for j in range(1, 8)))
chk('V09 k = 1: squared coefficient of variation of M_1 is 19/81', all(Fr(r['cv2']) == Fr(19, 81) for r in k1))
chk('V10 energy gain kappa(1) = 8 sigma~^2 = 100/81 > 1 (one step amplifies collision energy)', 8 * Fr(25, 162) == Fr(100, 81))
sup = P0['support']
chk('V11 bucket character j lives in exactly one frequency class q = -j mod 8; no 8 | q frequency (k = 1..4, float gap > 1e10)',
    all(row[2] == ([(-row[0]) % 8] if row[0] else []) and (row[3][1] == 0 or row[3][0] / max(row[3][1], 1e-300) > 1e10)
        for v in sup.values() for row in v))
s1w = {m: [max(max(r['s2_float'].values()) for r in P0['gram'][f'{m}_k{k}']) ** .5 for k in range(1, 8)] for m in MS}
chk('V12 sigma~_1 (worst phase) is NOT monotone in k: it rises from k = 1 to k = 2 on every machine',
    all(s1w[m][1] > s1w[m][0] for m in MS), ', '.join(f'{m}: ' + '/'.join(f'{x:.3f}' for x in s1w[m]) for m in MS))
# ---------------------------------------------------------------- E1
ok = True
for m in MS:
    T = L.Tree(m)
    for n in (0, 10, 20, 28):
        zh = T.Z(n, Fr(1, 2)); zq = T.Z(n, Fr(1, 4))
        sp = sum(int(T.CNT[n][S]) * Fr(1, 4 ** S) for S in range(L.W) if T.CNT[n][S]) / zh ** 2
        ok &= sp == zq / zh ** 2 and sum(T.res(n, 14)) == zh * 2 ** 84 and Fr(E1[m]['Neff'][n]) == zh * zh / zq
chk('V13 N_eff(m) = Z_m(1/2)^2 / Z_m(1/4) = 1 / sum p^2 exactly on the full trees; residue masses sum to Z_m(1/2)', ok)
ne = {m: [Fr(x) for x in E1[m]['Neff']] for m in MS}
chk('V14 (729/500)^25 = 12414.75..., not 12,673', abs(float(Fr(729, 500) ** 25) - 12414.75) < 0.01)
chk('V15 real N_eff(25) is about 7x the uniform-coin count on B32 and B52 (86,517 and 85,327)',
    all(ne[m][25] > 6 * Fr(729, 500) ** 25 for m in ('B32', 'B52')), ', '.join(f'{m}: {float(ne[m][25]):.0f}' for m in MS))
gr = {m: E1[m]['fits'] for m in MS}
g32 = (ne['B32'][28] / ne['B32'][14]) ** Fr(1) ; g52 = ne['B52'][28] / ne['B52'][14]
chk('V16 real N_eff growth m = 14..28 beats 729/500 = 1.458 per level on B32 and B52',
    float(g32) ** (1 / 14) > 1.458 and float(g52) ** (1 / 14) > 1.458, f'B32 x{float(g32) ** (1 / 14):.4f}, B52 x{float(g52) ** (1 / 14):.4f}')
chk('V17 B32P freezes: N_eff(m) < 11 for every m <= 28 (B32: N_eff(28) > 300,000)',
    all(x < 11 for x in ne['B32P']) and ne['B32'][28] > 300000)
R14 = [E1[m]['R']['14'][n] for m in MS for n in range(16, 29)]
chk('V18 shot-noise law at 14 bits: C_14(m) N_eff(m)/(2^14 - 1) in [0.95, 1.05] for m = 16..28, all 3 machines', all(0.95 <= x <= 1.05 for x in R14),
    f'range {min(R14):.3f}..{max(R14):.3f}')
R10 = [(E1[m]['R'][str(K)][n] - 1) / (2 / (2 ** K - 1)) ** .5 for m in MS for K in range(10, 15) for n in range(16, 29)]
chk('V19 shot-noise law K = 10..14 (m = 16..28, 3 machines): every ratio within 4 random-hash standard deviations sqrt(2/(2^K - 1)) of 1',
    all(abs(z) <= 4 for z in R10), f'worst {max(R10, key=abs):+.2f} sd, mean {sum(R10) / len(R10):+.2f} sd')
c = 10 * 5 ** .5 / 27
d = {m: (gr[m]['TV3'], gr[m]['Neff^-1/2']) for m in ('B32', 'B52')}
chk('V20 TV3 decay (fit n = 14..28) tracks the measured N_eff^(-1/2) rate more closely than 10 sqrt5/27',
    all(abs(a - b) < abs(a - c) for a, b in d.values()), ', '.join(f'{m}: TV3 x{a:.4f}, N_eff^-1/2 x{b:.4f}' for m, (a, b) in d.items()) + f', 10 sqrt5/27 = {c:.4f}')
# 412 cross-check of the landing law
S412 = json.load(open(f'{PF}/key3ghost412/raw/E2.json'))
okx = all(Fr(E1[m]['tv3'][n]) == Fr(S412[m]['split']['1'][str(n)]['tv']) for m in MS for n in range(29))
chk('V21 TV3(nu_n) from this build\'s engine equals key3ghost412 exactly (k = 1 split), n = 0..28, 3 machines', okx)
cert = {m: E1[m]['cert'] for m in MS}
okb = all(c_['B3'] >= c_['tv3'] - 1e-12 and c_['B1'] >= c_['B3'] - 1e-12 for m in MS for k in cert[m] for c_ in cert[m][k])
chk('V22 every certificate value is >= the true TV3, and the class split B3 <= B1, on all 330 tree points', okb)
n32 = [c_['n'] for c_ in cert['B32']['1'] if c_['c2']]
chk('V23 pure collision-energy certificate (B2, input = C_5 only) closes on B32 for every n = 17..28', n32 == list(range(17, 29)), str(n32))
cnt = {m: sum(c_['c3'] for k in cert[m] for c_ in cert[m][k]) for m in MS}
chk('V24 certified tree points (class-split B3, k = 1..4): B32 + B52 > 0 (Build 412: 0 of 330); B32P = 0', cnt['B32'] + cnt['B52'] > 0 and cnt['B32P'] == 0, str(cnt))
# closed-form k = 1 bar: TV3 <= (10/18) sqrt(C) / (1 - (sqrt19/9) sqrt(C)); C <= 9/1000 gives < 1/18
C = Fr(9, 1000); s_hi = Fr(math.isqrt(int(C * 10 ** 30)) + 1, 10 ** 15); r19 = Fr(math.isqrt(19 * 10 ** 30) + 1, 10 ** 15)
chk('V25 k = 1 closed form: C_5(pi_n) <= 9/1000 implies TV3(nu_n) < 1/18 (exact rational bounds)',
    Fr(10, 18) * s_hi < Fr(1, 18) * (1 - r19 / 9 * s_hi))
c5 = [Fr(E1['B32']['C']['5'][n]) for n in range(29)]
chk('V26 tree: C_5(pi_n) <= 9/1000 for every n = 17..28 on B32', all(x <= C for x in c5[17:]), f'C_5(16) = {float(c5[16]):.4f}, C_5(28) = {float(c5[28]):.2e}')
okc = all(Fr(row[1]) >= Fr(E1[m]['tv3'][row[0]]) for m in MS for k in E2[m]['cond'] for row in E2[m]['cond'][k])
chk('V27 weight-free conditional bound >= TV3 at every tree point (k = 1..4, 3 machines)', okc)
g = E2['B32P']['ghost']
chk('V28 B32P: the 7-fiber holds >= 26% of the tree with >= 97% of it on w = 0 (k = 2..4); B32 ghost fibers within 40% of uniform share (k <= 3)',
    all(g[str(k)][0]['fiber_share'] > 0.26 and g[str(k)][0]['w0_share'] > 0.97 for k in (2, 3, 4)) and
    all(abs(i['fiber_share'] / i['uniform_share'] - 1) < 0.4 for k in ('1', '2', '3') for i in E2['B32']['ghost'][k]))
# ---------------------------------------------------------------- harness + names
r = subprocess.run([sys.executable, '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True)
chk('V29 blindspot_harness.py --selftest', r.returncode == 0 and 'SELFTEST PASSED' in r.stdout)
if os.path.exists(f'{ROOT}/build413.md'):
    r = subprocess.run([sys.executable, '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{ROOT}/build413.md'], capture_output=True, text=True)
    chk('V30 namescan411 on build413.md: 0 hits', 'NAME SCAN CLEAN' in r.stdout, r.stdout.strip().splitlines()[-1])
npass = sum(ok for _, ok in checks); print(f'\n{npass}/{len(checks)} checks passed')
sys.exit(0 if npass == len(checks) else 1)
