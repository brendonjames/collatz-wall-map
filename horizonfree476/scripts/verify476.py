# Build 476 verifier. Writes raw/verify.txt. python3 -I -B scripts/verify476.py
import os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'harness294')): ARCH = '/mnt/project-files'
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
def readQ(path, ours):
    Q = {}; root = {}
    for l in open(path):
        t = l.split()
        if ours and t[0] == 'Q': Q[(int(t[1]), int(t[2]), int(t[3]), int(t[4]))] = float(t[5])
        if (not ours) and t[0] == 'Q': Q[(int(t[1]), int(t[2]), int(t[3]))] = float(t[4])
        if ours and t[0] == 'ROOTZ': root[int(t[1])] = float(t[30])
        if (not ours) and t[0] == 'ROOT': root[int(t[1])] = float(t[4])
    return Q, root
# 1. full-horizon slices reproduce masssplit445 exactly
for m in ('B32', 'B52', 'B32P'):
    mine, r1 = readQ(os.path.join(RAW, f'tree_{m}.txt'), True)
    old, r0 = readQ(os.path.join(ARCH, 'masssplit445', 'raw', f'tree_{m}.txt'), False)
    n = ok = 0
    for (d, k, H, r), v in mine.items():
        if d + H == 28:
            n += 1; ok += abs(v - old[(d, k, r)]) <= 1e-12 * max(1, abs(v))
    chk(f'{m}: Q_k(v; H = 28 - d) = masssplit445 Q_k at depth d ({ok}/{n} slices)', ok == n and n >= 16)
    chk(f'{m}: root mass Z_28 matches masssplit445 (both rho)', all(abs(r1[i] - r0[i]) <= 1e-12 * r0[i] for i in (0, 1)))
# 2. independent float re-implementation on shallow nodes
RHO = (0.5, 4/7)
def mk(m):
    P = 25 if m == 'B52' else 9
    def step(y):
        if m == 'B32': return (9*y + 5) >> 3 if y & 7 == 3 else (9*y + 9) >> 3
        if m == 'B32P': return (9*y + 5) >> 3 if y & 7 == 3 else (9*y - 7) >> 3
        return (25*y + 5) >> 3 if y & 7 == 3 else (25*y + 1) >> 3
    return P, step
def kids(m, d, z):
    P, step = mk(m); c = (3 - (z & 3)) & 3
    return [(bin(c).count('1'), step(z + c*P**d)), (bin(c + 4).count('1'), step(z + (c + 4)*P**d))]
def Zh(m, d, z, h, rho):
    if h == 0: return 1.0
    return sum(rho**p * Zh(m, d + 1, zz, h - 1, rho) for p, zz in kids(m, d, z))
def desc(m, d, z, j):
    if j == 0: return [(0, d, z)]
    out = []
    for p, zz in kids(m, d, z):
        out += [(p + s, dd, w) for s, dd, w in desc(m, d + 1, zz, j - 1)]
    return out
def Qk(m, d, z, k, H, rho):
    ZH = Zh(m, d, z, H, rho)
    return sum((rho**s * Zh(m, dd, w, H - k, rho) / ZH)**2 for s, dd, w in desc(m, d, z, k))
mine = {m: readQ(os.path.join(RAW, f'tree_{m}.txt'), True)[0] for m in ('B32', 'B32P')}
ok = n = 0
for m in ('B32', 'B32P'):
    for d in range(0, 3):
        nodes = [(0, 0)]
        for dd in range(d):
            nodes = [(s + p, zz) for s, z in nodes for p, zz in kids(m, dd, z)]
        for k, H in ((6, 8), (8, 10)):
            for r in (0, 1):
                v = max(Qk(m, d, z, k, H, RHO[r]) for s, z in nodes); n += 1
                ok += abs(v - mine[m][(d, k, H, r)]) <= 1e-9
chk(f'independent Python Q_k(v;H) (H = 8, 10; d = 0..2) matches the C tree ({ok}/{n})', ok == n)
A = json.load(open(os.path.join(RAW, 'ana.json')))
# 3. ghost machine flat in depth once H is fixed
fl = []
for k, H in ((6, 12), (6, 16), (6, 18), (8, 12), (8, 16), (8, 18)):
    v = A['B32P'][f'{k},{H},0']['max']; fl.append((max(v) - min(v)) / (sum(v) / len(v)))
chk(f'B32P, rho = 1/2: Q_k(.;H) flat in depth for every (k,H) with H >= 12 (max spread {max(fl):.3f} < 0.25)', max(fl) < 0.25)
chk('B32P rises with H at fixed depth: Q_8 at d = 8 is 0.15 / 0.51 / 0.78 / 0.83 for H = 8 / 12 / 16 / 18 (monotone)',
    all(A['B32P'][f'8,{a},0']['max'][8] < A['B32P'][f'8,{b},0']['max'][8] for a, b in ((8, 10), (10, 12), (12, 16), (16, 18))))
# 4. honest machines drift up with depth (the extreme-value artifact)
v = A['B32']['8,12,0']['max']
chk(f'B32, k = 8, H = 12, rho = 1/2: max at d = 16 ({v[16]:.3f}) > 4x max at d <= 4 ({max(v[:5]):.3f})', v[16] > 4 * max(v[:5]))
chk('B32 beats the ghost machine at short height: k = 6, H = 8, d = 20, rho = 1/2', A['B32']['6,8,0']['max'][20] > A['B32P']['6,8,0']['max'][20])
# 5. separation at tall height (the queue's thresholds), on the depths reachable
chk('H = 18, k = 6, rho = 1/2: B32P >= 0.85 at every depth', min(A['B32P']['6,18,0']['max']) >= 0.85)
chk('H = 18, k = 8: B32 < 0.55 (rho 1/2) and < 0.25 (rho 4/7) at every depth', max(A['B32']['8,18,0']['max']) < 0.55 and max(A['B32']['8,18,1']['max']) < 0.25)
chk('H = 18, k = 8, rho = 1/2: B32P does NOT stay >= 0.85 everywhere (min 0.81): queue threshold only met at k = 6', min(A['B32P']['8,18,0']['max']) < 0.85)
# 6. transfer bound valid and sharper than memoryless
ok = n = 0; sh = 0
for m in A:
    for key, v in A[m].items():
        if key.startswith('bound'):
            n += 1; ok += v['transfer'] >= v['exact'] - 1e-12; sh += v['transfer'] <= v['memoryless'] + 1e-12
chk(f'run-conditioned transfer bound >= exact tree max in every case ({ok}/{n})', ok == n)
chk(f'run-conditioned bound <= memoryless product in every case ({sh}/{n})', sh == n)
b = A['B32']['bound8,18,0']
chk(f'B32 k=8 H=18 rho=1/2: transfer bound {b["transfer"]:.3f} < 1 (per-level {b["transfer"]**(1/8):.4f}) but loose vs exact {b["exact"]:.3f}', b['transfer'] < 0.8 and b['exact'] < 0.55)
L.append(f'\nverify476: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
