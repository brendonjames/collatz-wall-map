# Build 475 verifier: independent re-checks of everything the report claims. Writes raw/verify.txt.
# Run from anywhere: python3 -I -B scripts/verify475.py   (reads only this folder and freecarry447/raw read-only)
import os, re, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'harness294')): ARCH = '/mnt/project-files'
lines = []; npass = 0; nfail = 0
def chk(name, cond):
    global npass, nfail
    lines.append(f"[{'PASS' if cond else 'FAIL'}] {name}"); npass += bool(cond); nfail += (not cond)
def step(y, e3, e7): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freelen(y, e3, e7, cap):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, e3, e7); k += 1
    return k
def classes(e3, e7, K):
    lev = [3]
    for k in range(1, K):
        mod = 1 << (3*k - 1); nxt = []
        for r in lev:
            for a in range(8):
                y = r + a*mod
                if freelen(y, e3, e7, k + 1) == k + 1: nxt.append((y, a))
        lev = [y for y, a in nxt]; yield k + 1, nxt
def load(p):
    d = {}
    for line in open(p):
        m = re.match(r'K (\d+) m_K (\d+)', line)
        if m: d[int(m.group(1))] = int(m.group(2))
    return d
# 1. sibling-digit law on all nine (++) relays of the 448 grid
ok = tot = 0
for e3 in (5, 13, 21):
    for e7 in (1, 9, 17):
        d = ((e7 - e3)//4) % 8
        for K, nxt in classes(e3, e7, 11):
            for i in range(0, len(nxt), 2):
                tot += 1; ok += ((nxt[i + 1][1] - nxt[i][1]) % 8) in (d, (-d) % 8)
chk(f'sibling digits differ by +-(e7-e3)/4 mod 8 on all 9 (++) relays, K<=11 ({ok}/{tot})', ok == tot)
# 2. two children per class, exactly 2^(K-1) classes
cnt = [len(n) for K, n in classes(5, 17, 13)]
chk('gap12 relay: |F_K| = 2^(K-1) for K=2..13', cnt == [2**(K - 1) for K in range(2, 14)])
# 3. ladder records on gap12 relay re-run exactly, and brute-force minimum agrees for small K
L = load(os.path.join(RAW, 'E2_ladder_517.txt'))
chk(f'gap12 ladder reaches K = {max(L)} >= 36', max(L) >= 36)
chk('every gap12 record free-runs >= K steps in exact integers', all(freelen(m, 5, 17, K + 2) >= K for K, m in L.items()))
chk('gap12 records nondecreasing in K', all(L[k] <= L[k + 1] for k in L if k + 1 in L))
bf = {}
for y in range(1, 1 << 21):
    f = freelen(y, 5, 17, 20)
    for K in range(1, f + 1):
        if K not in bf: bf[K] = y
chk('gap12 brute force y < 2^21 matches ladder minima for every K it reaches', all(L[K] == bf[K] for K in bf))
# 4. tree minima agree with ladders
def treemin(p):
    d = {}
    for line in open(p):
        t = line.split(); d[int(t[1])] = int(t[5])
    return d
T59 = treemin(os.path.join(RAW, 'E1_tree_59.txt')); T517 = treemin(os.path.join(RAW, 'E1_tree_517.txt'))
L59 = {}; L59.update(load(os.path.join(ARCH, 'freecarry447', 'raw', 'E1_ladder_K1_34.txt')))
chk('B32 tree minima = freecarry447 ladder for K = 1..23', all(T59[K] == L59[K] for K in range(1, 24)))
chk('gap12 tree minima = this ladder for K = 1..23', all(T517[K] == L[K] for K in range(1, 24)))
# 5. slope of the gap12 ladder settles at 2 (MEASURED claim): least squares K=20..max
ks = [k for k in sorted(L) if k >= 20]; xs = ks; ys = [math.log2(L[k]) for k in ks]
n = len(xs); mx = sum(xs)/n; my = sum(ys)/n
sl = sum((x - mx)*(y - my) for x, y in zip(xs, ys)) / sum((x - mx)**2 for x in xs)
chk(f'gap12 fit slope K=20..{max(L)} = {sl:.3f} within [1.9, 2.15]', 1.9 <= sl <= 2.15)
chk(f'gap12 log2 m_20 / 20 = {math.log2(L[20])/20:.3f} (the 448 "1.66" point) is a low outlier: m_20 = m_17', L[20] == L[17])
# 6. P0/E1 file says all exact checks pass, and the zero-digit coin is within 3 sigma of 1/4
r = json.load(open(os.path.join(RAW, 'P0_E1.json')))
chk('P0/E1 exact checks all pass', 'ALL EXACT CHECKS PASS' in open(os.path.join(RAW, 'P0_E1.txt')).read())
for name, v in r.items():
    zz, zp, p = v['Pzz']; se = math.sqrt(3/16/zp)
    chk(f'{name}: P(zero | zero) = {p:.5f} within 3 sigma of 1/4', abs(p - 0.25) < 3*se)
# 7. lethal control: on the ghost relay B32P (+5,-7) the max refund grows 3 bits per level (ghost 7 is its own class forever)
c = {}
for line in open(os.path.join(RAW, 'CTRL_tree_B32P.txt')):
    t = line.split(); c[int(t[1])] = (int(t[5]), float(t[7]))
chk('lethal control B32P: m_K = 7 for all K = 3..18', all(c[k][0] == 7 for k in range(3, 19)))
chk('lethal control B32P: max refund grows by exactly 3 bits per level (k = 4..18)', all(abs(c[k + 1][1] - c[k][1] - 3) < 1e-9 for k in range(4, 18)))
chk('lethal control separates: honest max refund at K = 23 < 26 bits on both relays, ghost relay already > 49 bits at K = 18',
    all(v['refmax']['23'] < 26 for v in r.values()) and c[18][1] > 49)
lines.append(f'\nverify475: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
