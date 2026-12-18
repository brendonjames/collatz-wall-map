# Build 508 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify508.py   (run from anywhere; reads ../raw and sibling read-only deps)
import os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
def step(y, e3=5, e7=9): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freerun(y, e3=5, e7=9, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, e3, e7); k += 1
    return k
def ladder(fn):
    d = {}
    for l in open(fn):
        if l.startswith('K '): t = l.split(); d[int(t[1])] = (int(t[3]), int(t[9]), int(t[11]), t[19])
    return d
P0 = ladder(os.path.join(RAW, 'P0_ladder_B32.txt')); E1 = ladder(os.path.join(RAW, 'E1_ladder_B32.txt')); CT = ladder(os.path.join(RAW, 'P0_ladder_B32P.txt'))
ref = {}
for fn in ('E1_ladder_K1_34.txt', 'E1_ladder_K35plus.txt'):
    for l in open(os.path.join(ROOT, 'freecarry447', 'raw', fn)):
        if l.startswith('K '): t = l.split(); ref[int(t[1])] = int(t[3])
chk('P0: join ladder equals freecarry447 m_K on every K = 20..44 (25/25)', all(P0[K][0] == ref[K] for K in range(20, 45)))
chk('lethal control B32P (+5,-7): join returns m_K = 7 for every K = 20..36', all(CT[K][0] == 7 for K in range(20, 37)))
chk('lethal control: 7 free-runs 500 steps on B32P (positive fixed point) and is the all-L\' corner', freerun(7, 5, -7, 500) == 500 and step(7, 5, -7) == 7)
LAD = {**P0, **E1}
ok = True
for K, (m, r2, r3, w) in LAD.items():
    n = 3*K - 1; M = 1 << n
    D = [(-4 * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
    mask = [c == '1' for c in w]
    ok &= (-5 + sum(D[t] for t in range(K - 1) if mask[t])) % M == m
    ok &= freerun(m) >= K and freerun(r2) >= K and freerun(r3) >= K and m < r2 < r3
    y = m
    for t in range(K - 1): ok &= ((y % 8 == 7) == mask[t]); y = step(y)
chk(f'every record m_K (K = 20..{max(LAD)}) re-run in big integers: free for K steps, equals the cube corner of its switch word; r_(2), r_(3) also free', ok)
chk('E1 reaches K = 60 (target 52..58 met) and records the cap honestly', max(E1) == 60 and 'CAP' in open(os.path.join(RAW, 'E1_ladder_B32.txt')).read())
chk('ladder is non-decreasing in K', all(LAD[K][0] <= LAD[K + 1][0] for K in range(20, max(LAD))))
# independent full enumeration at K = 20 (2^19 corners): lowest three corners
K = 20; n = 3*K - 1; M = 1 << n; D = [(-4 * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
cur = (-5) % M; low = [cur]
for g in range(1, 1 << (K - 1)):
    j = (g & -g).bit_length() - 1
    cur = (cur + D[j]) % M if ((g ^ (g >> 1)) >> j) & 1 else (cur - D[j]) % M
    if cur < 2**44: low.append(cur)
low.sort()
chk('independent Python enumeration of all 2^19 corners at K = 20: (m_K, r_(2), r_(3)) match the join exactly', tuple(low[:3]) == LAD[20][:3])
# brute force minimum over small y for K <= 10 (independent of the cube)
bf = {}
for y in range(3, 1 << 21, 4):
    f = freerun(y, cap=40)
    for K in range(1, min(f, 10) + 1):
        if K not in bf: bf[K] = y
chk('brute force over y < 2^21 gives m_K for K <= 10 equal to freecarry447 (sanity of the relay code)', all(bf[K] == ref[K] for K in range(1, 11)))
T = json.load(open(os.path.join(RAW, 'E1_table.json')))
chk(f'slope of log2 m_K over K = 20..60 is {T["slope"]:.4f}, inside [1.9, 2.1]', 1.9 <= T['slope'] <= 2.1)
over = [r for r in T['rows'] if r['fr'] >= r['K'] + 1]
chk(f'over-delivery shadow: r_(2) = step(m_K) on {sum(r["shadow"] for r in over)}/{len(over)} over-delivering records (>= 7)', sum(r['shadow'] for r in over) >= 7)
J = json.load(open(os.path.join(RAW, 'p0e2.json')))
for nm in ('B32', 'B32P'):
    chk(f'{nm}: 2^(3t+2) exactly divides D_t, and the triangular split identity holds on {J[nm]["tri"][0]}/{J[nm]["tri"][1]} random corners', J[nm]['div'] and J[nm]['tri'][0] == J[nm]['tri'][1] and J[nm]['tri'][1] > 2000)
    chk(f'{nm}: 3-adic mirror |G_n| = 2^n and G_n is a projected cube (n <= 6)', all(v['count'] == 2**int(k) and v['cube'] for k, v in J[nm]['mirror'].items()))
    chk(f'{nm}: the smallest endpoint y_(K-1) comes from the m_K run at every K = 4..17, and the backward walk recovers y_0', all(r['same'] and r['backok'] for r in J[nm]['ends']))
E2 = open(os.path.join(RAW, 'E2.txt')).read()
chk('E2: bi-base identity and both modular ends hold on every sampled survivor (both relays)', E2.count('C_w mod 8^m by the first m letters (all m): True') == 2 and '/0' not in E2)
chk('E2: backward step has at most one predecessor and its letter is automatic (both relays)', E2.count('(True); the predecessor automatically has the right letter mod 8 and is free (True)') == 2)
H = open(os.path.join(RAW, 'harness.txt')).read(); chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in H)
N = open(os.path.join(RAW, 'namescan.txt')).read(); chk('namescan411 on build508.md: 0 hits', 'NAME SCAN CLEAN' in N and ': 0 hits' in N)
L.append(f'\nverify508: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
