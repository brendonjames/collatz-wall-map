"""Build 414 E3 verifier:  python3 key3_round3.py --verify
Recomputes the sibling algebra, the kernel invariance, the engine-vs-brute-force check, the step-law algebra, the landing
tables, the growth threshold and the closure fixed point from scratch; re-reads this build's exact JSON / raw tables for the
tree facts.  Needs /tmp/k414 dumps (rebuilt by run_e1.sh if missing, about 35 s)."""
import sys, os, json, math, subprocess, random; sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import lib414 as L
checks = []
def chk(name, ok, info=''):
    checks.append((name, bool(ok))); print(f'[{"ok" if ok else "FAIL"}] {name}' + (f': {info}' if info else ''))
if not all(os.path.exists(f'{L.TMP}/o_{m}_28.txt') for m in L.MS) or not os.path.exists(f'{L.TMP}/lca414'):
    subprocess.run(['sh', f'{HERE}/run_e1.sh'], check=True)
P0 = json.load(open(f'{L.RAW}/P0.json')); E1 = json.load(open(f'{L.RAW}/E1.json')); E2 = json.load(open(f'{L.RAW}/E2.json'))
LCA = {m: L.read_lca(m) for m in L.MS}; TAB = {m: {M: L.split_table(LCA[m][M]) for M in range(1, 29)} for m in L.MS}
# ---------------------------------------------------------------- P0.1 sibling algebra
FORM = {('B32', 3): (9, 1), ('B32', 7): (9, -1), ('B32P', 3): (9, -3), ('B32P', 7): (9, 3), ('B52', 3): (25, -1), ('B52', 7): (25, 1)}
bad = 0; coll = {m: set() for m in L.MS}
for m in L.MS:
    for d in range(64):
        h = L.MACH[m] ** d
        for z in range(256):
            c = (3 - z) % 4; y0 = z + c * h; a, b = FORM[(m, y0 % 8)]; df = L.step(m, y0 + 4 * h) - L.step(m, y0)
            bad += 2 * df != a * h + b
            if df % 32 == 0: coll[m].add((y0 % 8, d % 8))
chk('V01 sibling difference z\'_1 - z\'_0 = (a h + b)/2 on all 6 (machine, branch) cases, z < 256, d < 64', bad == 0)
chk('V02 B32: branch y0 = 3 gives (9h+1)/2 = 1 mod 4 (odd); branch y0 = 7 gives (9h-1)/2 = 0 mod 4 (even)',
    all((9 * 9 ** d + 1) // 2 % 4 == 1 and (9 * 9 ** d - 1) // 2 % 4 == 0 for d in range(64)))
chk('V03 B32 siblings collide mod 32 exactly when y0 = 7 mod 8 and d = 7 mod 8 (9^(d+1) = 1 mod 64); B52 mirror at y0 = 3',
    coll['B32'] == {(7, 7)} and coll['B52'] == {(3, 7)})
chk('V04 B32P siblings never collide mod 32 (differences 3 mod 4 and 2 mod 4)', coll['B32P'] == set())
ok5 = all(TAB[m][M][2][1] == -1 for m in L.MS for M in range(1, 29) if (M - 1) % 8 != 7 or m == 'B32P')
chk('V05 tree: Delta5(M, 1) = -1 exactly at every M with M - 1 != 7 mod 8 (and every M on B32P)', ok5)
chk('V06 tree: Delta5(M, 1) > 0 at M = 8, 16, 24 on B32 and B52 (the resonance depths)',
    all(TAB[m][M][2][1] > 0 for m in ('B32', 'B52') for M in (8, 16, 24)),
    ', '.join(f'{m} {M}: {float(TAB[m][M][2][1]):+.2f}' for m in ('B32', 'B52') for M in (8, 16, 24)))
chk('V07 Pi_M(1) N_eff(M) = 4/5 exactly (84/84)', all(TAB[m][M][1][1] * TAB[m][M][0] == Fr(4, 5) for m in L.MS for M in range(1, 29)))
chk('V08 j = 1 net contribution lies in [-4/5, 124/5] at every M (from V07 and -1 <= Delta5 <= 31)',
    all(-Fr(4, 5) <= TAB[m][M][1][1] * TAB[m][M][0] * TAB[m][M][2][1] <= Fr(124, 5) for m in L.MS for M in range(1, 29)))
# ---------------------------------------------------------------- P0.2 kernels
rng = random.Random(7); viol = 0
for m in L.MS:
    for j in (1, 2, 3):
        K = 5 + 3 * j; u = np.arange(1 << (3 * j), dtype=np.int64)
        for d in rng.sample(range(1 << (2 + 3 * j)), 3):
            h = pow(L.MACH[m], d, 1 << K); t0, c0 = L.kernel_fast(m, j, h, u)
            t1, c1 = L.kernel_fast(m, j, h, u + (rng.randrange(1, 32) << (3 * j))); viol += int((t0 != t1).sum() + (c0 != c1).sum())
chk('V09 fresh: sibling kernel depends only on u mod 2^(3j) (j = 1..3, 3 random phases, 3 machines)', viol == 0)
sh = 0
for j in (2, 3, 4):
    u = np.arange(1 << (3 * j), dtype=np.int64)
    for d in range(0, 40, 3):
        h = pow(9, d, 1 << (5 + 3 * j)); t0, c0 = L.kernel_fast('B32', j, h, u); t1, c1 = L.kernel_fast('B32', j, h, u ^ (1 << (3 * j - 1)))
        sh += int(((t0 != t1) | (c0 != c1)).sum())
chk('V10 fresh: the modulus 2^(3j) is sharp (bit 3j - 1 changes kernel entries, B32, j = 2..4)', sh > 0, f'{sh} entries')
avg = {}
for m in L.MS:
    for j in (1, 2):
        u = np.arange(1 << (3 * j), dtype=np.int64); T_ = C_ = 0
        for d in range(1 << (2 + 3 * j)):
            t, c = L.kernel_fast(m, j, pow(L.MACH[m], d, 1 << (5 + 3 * j)), u); T_ += int(t.sum()); C_ += int(c.sum())
        avg[(m, j)] = Fr(32 * C_, T_) - 1
chk('V11 fresh: full-phase-period uniform-ancestor excess: j = 1 is +1 (B32, B52) and -1 (B32P); j = 2 is exactly 0',
    avg[('B32', 1)] == 1 and avg[('B52', 1)] == 1 and avg[('B32P', 1)] == -1 and all(avg[(m, 2)] == 0 for m in L.MS))
chk('V12 j = 3 full-period average exactly 0 on all machines (P0.json)', all(Fr(P0['Dbar'][m]['3']['avg']) == 0 for m in L.MS))
chk('V13 tree Delta5(m, j) = kernel x rho = 1/4 ancestor law mod 2^(3j): 318/318 exact (j = 1..4, P0.json)',
    sum(P0['P03'][m]['ok'] for m in L.MS) == 318 and sum(P0['P03'][m]['bad'] for m in L.MS) == 0)
# fresh spot check of V13 on B32, j = 2, all M
R2, R4, CNT = L.read_full('B32'); good = 0
for M in range(2, 29):
    d = M - 2; u = np.arange(64, dtype=np.int64); t, c = L.kernel_fast('B32', 2, pow(9, d, 1 << 11), u); r4 = L.fold(R4[d], 6)
    good += Fr(LCA['B32'][M]['coll'][2], 1 << (6 * M)) == Fr(sum(int(a) * b for a, b in zip(c, r4)), (1 << 12) << 168)
chk('V14 fresh: colliding pair mass at split age 2 from the kernel and the squared-tilt ancestor law, B32, M = 2..28', good == 27)
# ---------------------------------------------------------------- E1
# engine vs brute force
def brute(m, M):
    lv = []
    def rec(d, S, z, path):
        if d == M: lv.append((path, S, z)); return
        c = (3 - z) % 4
        for q in (0, 1): t = c + 4 * q; rec(d + 1, S + L.pop(t), L.step(m, z + t * L.MACH[m] ** d), path + (q,))
    rec(0, 0, 0, ()); tot = [0] * (M + 1); col = [0] * (M + 1)
    for a in range(len(lv)):
        for b in range(a + 1, len(lv)):
            pa, Sa, za = lv[a]; pb, Sb, zb = lv[b]; j = M - next(i for i in range(M) if pa[i] != pb[i])
            w = 1 << (6 * M - Sa - Sb); tot[j] += w; col[j] += w * ((za - zb) % 32 == 0)
    return tot, col
okb = all(brute(m, M) == ([0] + [LCA[m][M]['tot'][j] for j in range(1, M + 1)], [0] + [LCA[m][M]['coll'][j] for j in range(1, M + 1)])
          for m in L.MS for M in range(1, 9))
chk('V15 fresh brute-force pair enumeration equals the depth-first engine, M = 1..8, all machines', okb)
chk('V16 exact split-age identity 31/N_eff + sum_j Pi Delta5 = C5 and 1/N_eff + sum Pi = 1: 84/84',
    sum(E1[m]['checks']['id'] for m in L.MS) == 84)
chk('V17 C5 and N_eff equal key3wave413 exactly: 84/84 each', sum(E1[m]['checks']['C5'] for m in L.MS) == 84 and sum(E1[m]['checks']['Neff'] for m in L.MS) == 84)
chk('V18 mean C5 N_eff/31 over M = 16..28 on B32 is 0.7425 (the 0.74 of key3wave413), split-age bands sum to it',
    abs(E1['B32']['R5mean'] - 0.7425) < 1e-4 and abs(sum(np.mean(v) for v in E1['B32']['band'].values()) - (31 * E1['B32']['R5mean'] - 31)) < 1e-9)
chk('V19 B32: ancient splits (j >= 13) carry most of the off-diagonal deficit; j = 1 band is net positive on average',
    np.mean(E1['B32']['band']['13-28']) < -7 and np.mean(E1['B32']['band']['1-1']) > 0)
chk('V20 per-age decay of |Delta5| on B32, B52 is x0.66-0.68 and cancels the growth of N_eff Pi to within 5% (MEASURED)',
    all(0.65 < E1[m]['decay'] < 0.69 and 0.95 < E1[m]['decay'] * E1[m]['growth'] < 1.06 for m in ('B32', 'B52')))
chk('V21 N_eff sum_j Pi |Delta5| <= 102 for M = 10..28 (B32, B52) and <= 15 on B32P (MEASURED envelope)',
    max(max(E1[m]['absS'][9:]) for m in ('B32', 'B52')) < 102 and max(E1['B32P']['absS'][9:]) < 15)
# ---------------------------------------------------------------- E2
H, Q = Fr(1, 2), Fr(1, 4)
alg = all((1 + r) * (p0 + r * (1 - p0 - p3) + r * r * p3) == a0 + a1 * (k * p0 - p3)
          for r, a0, a1, k in ((Q, Fr(5, 16), Fr(15, 64), 4), (H, Fr(3, 4), Fr(3, 8), 2)) for p0 in (Fr(0), Fr(1, 3), Fr(1, 2)) for p3 in (Fr(0), Fr(1, 5), Fr(1, 4)))
chk('V22 step law (1 + rho)(p0 + rho(p1 + p2) + rho^2 p3) = 5/16 + 15/64(4p0 - p3) at rho = 1/4 and 3/4 + 3/8(2p0 - p3) at 1/2', alg)
chk('V23 step law and landing-table identity exact on every tree step: 168/168 and 168/168',
    sum(E2[m]['nstep'] for m in L.MS) == 168 and sum(E2[m]['nland'] for m in L.MS) == 168)
ok = True
for m in L.MS:
    cp = [((3 - L.step(m, 3 + 4 * b)) % 4) for b in range(8)]
    y = [Fr(4 * (cp[b] == 0) - (cp[b] == 3) + Q * (4 * (cp[(b + 1) % 8] == 0) - (cp[(b + 1) % 8] == 3)), 1 + Q) for b in range(8)]
    ok &= sorted(cp) == [0, 0, 1, 1, 2, 2, 3, 3] and sum(y) / 8 == Fr(3, 4) and [str(t) for t in y] == E2[m]['y']
chk('V24 fresh: 3-bit landing tables y(b) reproduce, each child coin appears exactly twice, uniform mean 3/4', ok)
def worst(d, xr=3, yr=5): return (Fr(3, 4) + Fr(3, 8) * (Fr(1, 4) - d * xr)) ** 2 / (Fr(5, 16) + Fr(15, 64) * (Fr(3, 4) + d * yr))
chk('V25 growth threshold B32/B52: worst ratio > 1 at TV 0.07516, < 1 at 0.07517; = 729/500 at TV 0',
    worst(Fr(7516, 100000)) > 1 > worst(Fr(7517, 100000)) and worst(Fr(0)) == Fr(729, 500))
N = 1 << 5; N8 = N << 3; zt = np.arange(N8, dtype=np.int64); okc = True
for m in L.MS:
    for rho in (H, Q):
        for n in range(4):
            out = [Fr(0)] * N; h = pow(L.MACH[m], n, N8)
            for zz in range(N8):
                c = (3 - zz) % 4
                for q in (0, 1): t = c + 4 * q; out[L.step(m, (zz + t * h) % N8) % N] += rho ** L.pop(t)
            okc &= len(set(out)) == 1
chk('V26 fresh: the uniform residue law (5 bits, 8 lifted) is an exact fixed point of the tilted transfer, both tilts, all machines', okc)
x = 0.25; f = 3 * math.log(1 + x) - math.log(4) + 3 * 2 * math.log(2) * x / (1 + x)
chk('V27 fair-coin cascade at rho = 1/4 is in the non-degenerate regime: f - beta f\' = 0.115 > 0', f > 0.1, f'{f:.4f}')
chk('V28 B32P control: N_eff < 11 at every depth, squared-tilt coin statistic Y sits near 3 (mean 2.92), 0 growth steps certified',
    all(TAB['B32P'][M][0] < 11 for M in range(1, 29)) and 2.8 < E2['B32P']['Ymean'] < 3.05 and E2['B32P']['cert'] == 0)
# ---------------------------------------------------------------- harness + names
r = subprocess.run([sys.executable, '-I', f'{L.PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True)
chk('V29 blindspot_harness.py --selftest', r.returncode == 0 and 'SELFTEST PASSED' in r.stdout)
open(f'{L.RAW}/harness.txt', 'w').write(r.stdout + r.stderr)
if os.path.exists(f'{L.ROOT}/build414.md'):
    r = subprocess.run([sys.executable, '-I', f'{L.PF}/reposync411/scripts/namescan411.py', f'{L.ROOT}/build414.md'], capture_output=True, text=True)
    open(f'{L.RAW}/namescan.txt', 'w').write(r.stdout)
    chk('V30 namescan411 on build414.md: 0 hits', 'NAME SCAN CLEAN' in r.stdout, r.stdout.strip().splitlines()[-1])
n_ok = sum(o for _, o in checks)
print(f'\nKEY 3.2 VERIFY: {n_ok}/{len(checks)} passed')
sys.exit(0 if n_ok == len(checks) else 1)
