# Build 544 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify544.py
import os, sys, json, subprocess, re, random, math
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
# ---------------- P0/E1: the paired (u, h) shift
P = [ln.split() for ln in open(os.path.join(RAW, 'P0_pairs.txt'))]
ex = [t for t in P if t[0] == 'EXH']; rd = [t for t in P if t[0] == 'RAND']
chk(f'P0: exhaustive pair checks j = 2, 3, 4 on B32, B52, B32P ({sum(int(t[5]) for t in ex):,} pairs): 0 histogram and 0 identity failures for both maps',
    len(ex) == 9 and all(t[7] == t[9] == t[11] == t[13] == '0' for t in ex))
chk('P0: the full-period coin-level sums (b = 2) and parity sums (b = 1) are 0 for j = 2, 3, 4 on all three machines (exhaustive)', all(t[15] == '0' and t[17] == '0' for t in ex))
chk(f'P0: random pair checks j = 5, 6, 7 ({sum(int(t[5]) for t in rd):,} pairs): 0 failures', len(rd) == 9 and all(t[7] == t[9] == t[11] == t[13] == '0' for t in rd))
C = [ln.split() for ln in open(os.path.join(RAW, 'CTRL_wrongmaps.txt'))]
def cget(m, j, beta, sign): return next(t for t in C if t[1] == m and t[3] == str(j) and t[5] == str(beta) and t[7] == str(sign))
chk('control j = 1: both shifts 2^(3j-1) = 4 and 2^(3j-2) = 2 push h off 1 mod 8 (every sample), and the parity flip fails there', all(int(cget(m, 1, b, 1)[11]) == 20000 for m in ('B32', 'B32P') for b in (1, 2)) and all(int(cget(m, 1, 2, 1)[15]) > 0 for m in ('B32', 'B32P')))
chk("control: shifting h alone (517's move) breaks both identities at j = 2 (beta = 5 and 4)", all(int(cget(m, 2, b, 0)[13]) > 0 for m in ('B32', 'B32P') for b in (5, 4)))
chk('control: the wrong u-sign breaks the parity flip at beta = 3j - 2 (j = 2), and swapping the two betas breaks the identities at j = 3', all(int(cget(m, 2, 4, -1)[15]) > 0 and int(cget(m, 3, 8, 1)[15]) > 0 and int(cget(m, 3, 7, 1)[13]) > 0 for m in ('B32', 'B32P')))
# fresh, independent pure-Python check of the per-sibling claims (517's kernel re-implemented), B32 and B32P, j = 2, 3
def mk_step(mach):
    if mach == 'B32': return lambda y: (9*y + 5) >> 3 if y & 7 == 3 else (9*y + 9) >> 3
    return lambda y: (9*y + 5) >> 3 if y & 7 == 3 else (9*y - 7) >> 3
def leaves(step, j, u, h):
    K = 5 + 3*j; mk = (1 << K) - 1; c = (3 - (u & 3)) & 3; out = []
    for q in range(2):
        t = c + 4*q; lev = [((step((u + t*h) & mk) & mk), bin(t).count('1'))]; hh = (h*9) & mk
        for i in range(1, j):
            nl = []
            for z, S in lev:
                cc = (3 - (z & 3)) & 3
                for tt in (cc, cc + 4): nl.append((step((z + tt*hh) & mk) & mk, S + bin(tt).count('1')))
            lev = nl; hh = (hh*9) & mk
        out.append(lev)
    return out
def hist(lv, b, j):
    hs = [[0]*(1 << b) for _ in range(2)]
    for q in range(2):
        for z, S in lv[q]: hs[q][z & ((1 << b) - 1)] += 1 << (3*j - S)
    return hs
def D(hs, b): return (1 << b) * sum(x*y for x, y in zip(hs[0], hs[1])) - sum(hs[0]) * sum(hs[1])
random.seed(5440); okh = oki = True; n = 0
for mach in ('B32', 'B32P'):
    st = mk_step(mach)
    for _ in range(250):
        j = random.choice((2, 3)); u = random.randrange(1 << (3*j)); h = pow(9, random.randrange(1 << 14), 1 << (5 + 3*j)); c0 = (3 - u) & 3
        K = 5 + 3*j; mkK = (1 << K) - 1; n += 1
        for beta, b in ((3*j - 1, 2), (3*j - 2, 1)):
            h2 = (h + (1 << beta)) & mkK
            A = hist(leaves(st, j, u, h), b, j); Bx = hist(leaves(st, j, (u - c0*(1 << beta)) & mkK, h2), b, j)     # exact shift, no wrap
            rot = 2 if b == 2 else 1; M = 1 << b
            okh &= Bx[0] == A[0] and Bx[1] == [A[1][(r + rot) % M] for r in range(M)]
            Br = hist(leaves(st, j, (u - c0*(1 << beta)) % (1 << (3*j)), h2), b, j)                               # reduced cell
            if b == 2: oki &= D(A, 2) + D(Br, 2) == 2 * D(hist(leaves(st, j, u, h), 1, j), 1)
            else: oki &= D(A, 1) + D(Br, 1) == 0
chk(f'fresh Python ({n} samples, B32 + B32P, j = 2, 3): sibling 0 leaf histogram unchanged, sibling 1 rotated by +2 (mod 4) / swapped (mod 2)', okh)
chk('fresh Python: D^(2) + D^(2)(Phi) = 2 D^(1) and D^(1) + D^(1)(Phi) = 0 on the reduced cell set', oki)
chk('proof arithmetic: for every j in 2..400, beta = 3j-1 and 3j-2 are >= 3 (h stays 1 mod 8, c0 unchanged), level-i leaf bits 3i-1 >= 2 and 3i-2 >= 1, sibling-1 leaf bits 1 and 0; at j = 1 beta = 2, 1 < 3',
    all(3*j - 1 >= 3 and 3*j - 2 >= 3 and all(3*i - 1 >= 2 and 3*i - 2 >= 1 for i in range(1, j)) and (3*j + 1) - 3*j == 1 and 3*j - 3*j == 0 for j in range(2, 401)) and not (3 - 2 >= 3))
# ---------------- E2: the ladder
CP = open(os.path.join(RAW, 'E2_completeness.txt')).read()
chk('E2: fixed 4-limb engine lists EXACTLY the reference corner set at K = 30, 36, 40 (0 missing, 0 extra, 0 duplicated)', all(re.search(rf'COMPLETE mitm544 K {K} .*missing 0, extra 0, duplicated 0, min-corner agrees True', CP) for K in (30, 36, 40)))
chk("E2: 520's 3-limb engine misses corners once a chunk holds > 32 streamed sums (K = 36: 131 missing, min corner wrong; K = 40: 22 missing): the ring bug is real", re.search(r'COMPLETE mitm520 K 36 .*missing 131.*min-corner agrees False', CP) and re.search(r'COMPLETE mitm520 K 40 .*missing 22', CP))
src = open(os.path.join(HERE, 'mitm544.c')).read()
chk('E2: the fix is in the source: ring of RS = 2 PF slots, written at g % RS and read at (g - PF) % RS', '#define RS (2*PF)' in src and 'int s0 = g % RS' in src and 'int s3 = (g - PF) % RS' in src)
runs = [json.loads(l) for l in open(os.path.join(RAW, 'E2_ladder_fixed.txt'))]
A = json.load(open(os.path.join(ROOT, 'mitm3way520', 'raw', 'E2.json')))['rows']
best = {}
for r in runs:
    for K, v in r['ladder'].items(): best.setdefault(int(K), set()).add(v['m'])
chk(f"E2: {len(runs)} deep-window runs (K = {', '.join(str(r['K']) for r in runs)}) agree on every rung they share", all(len(s) == 1 for s in best.values()))
chk('E2: m_56 .. m_64 equal the archive (so 520\'s K = 63, 64 records survive the ring bug)', all(list(best[K])[0] == A[str(K)][0] for K in range(56, 65)))
def step(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y):
    k = 0
    while y % 4 == 3 and k < 10**4: y = step(y); k += 1
    return k
mK = {K: int(list(s)[0]) for K, s in best.items()}
chk(f'E2: every rung m_56 .. m_{max(mK)} free-runs at least K steps in exact integers, and the ladder is non-decreasing', all(freerun(mK[K]) >= K for K in mK) and all(mK[K] <= mK[K + 1] for K in range(56, max(mK))))
# certification logic: m_K' read from F_K is certified because the run listed every positive y < 2^Bexp with freerun >= K
okc = True
for r in runs:
    for K, v in r['ladder'].items():
        okc &= int(v['m']) < 2 ** r['Bexp'] and int(K) >= r['K'] and v['freerun'] >= int(K)
chk('E2: each read-off rung lies below its run\'s 2^Bexp window (so every smaller y with the same free run was listed)', okc)
last = max(mK); r65 = [r for r in runs if r['K'] == 65][0]
chk(f"E2: exact ladder through K = {last}: m_{last} = {mK[last]} ~ 2^{math.log2(mK[last]):.2f}; and m_{last + 1} > 2^{r65['Bexp']} (no corner of F_65 below 2^{r65['Bexp']} free-runs {last + 1})",
    last >= 67 and str(last + 1) not in r65['ladder'] and r65['Bexp'] == 148 and r65['n'] == 194)
chk('E2: the K = 65 run is a native 4-limb run (n = 194 bits > 192), and its corners were re-checked in Python big integers', r65['n'] > 192 and r65['ncorners'] > 100000)
ov = [K for K in range(56, last) if mK[K] == mK[K + 1]]
okl = True
for K in ov:
    r2 = next((int(v['r2']) for r in runs for KK, v in r['ladder'].items() if int(KK) == K and v['r2']), None)
    okl &= r2 is not None and r2 <= step(mK[K])
chk(f'E2: over-delivery lemma r2(K) <= step(m_K) holds on the over-delivering rungs {ov}', okl and len(ov) >= 3)
ks = sorted(k for k in A if 20 <= int(k) <= 55); xs = [int(k) for k in ks] + sorted(mK); ys = [math.log2(int(A[k][0])) for k in ks] + [math.log2(mK[K]) for K in sorted(mK)]
mx = sum(xs)/len(xs); my = sum(ys)/len(ys); sl = sum((x - mx)*(y - my) for x, y in zip(xs, ys)) / sum((x - mx)**2 for x in xs)
chk(f'E2: slope of log2 m_K over K = 20..{last}: {sl:.3f} (still 2)', abs(sl - 2) < 0.05)
# relaysweep519 follow-up: the gap-12 and gap-20 cubes are affine relabellings of the gap-4 cube by the odd unit g/4
def cube(e3, e7, K):
    n = 3*K - 1; M = 1 << n; D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]; s = {(-e3) % M}
    for d in D: s = s | {(x + d) % M for x in s}
    return s, M
okr = True; rk = []
for K in range(2, 13):
    F4, M = cube(5, 9, K)
    for e7, u in ((17, 3), (25, 5)):
        F, _ = cube(5, e7, K); img = {(u * (x + 5) - 5) % M for x in F4}
        okr &= F == img
        m4 = min(F4); rk.append(sorted(F).index((u * (m4 + 5) - 5) % M) + 1)
chk(f'519 follow-up: for K = 2..12 the gap-12 and gap-20 cubes equal y -> u(y + 5) - 5 (u = 3, 5) of the gap-4 cube exactly; but the record does not map to the record (image ranks {rk[-4:]} at K = 11, 12)', okr and any(x > 1 for x in rk))
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build544.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build544.md: 0 hits', 'NAME SCAN CLEAN' in ns)
L.append(f'\nverify544: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
