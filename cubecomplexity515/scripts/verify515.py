# Build 515 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify515.py
import os, json, math, random, subprocess, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
J = json.load(open(os.path.join(RAW, 'all.json')))
def step(y, e7=9): return (9*y + 5)//8 if y % 8 == 3 else (9*y + e7)//8
def word(y, e7=9, cap=4000):
    w = []
    while len(w) < cap and y % 4 == 3: w.append(1 if y % 8 == 7 else 0); y = step(y, e7)
    return w
rows = J['P0']['rows']
chk('P0: 43 records K = 20..62 analysed', len(rows) == 43 and rows[0]['K'] == 20 and rows[-1]['K'] == 62)
chk('P0: three-place product <= 1 on every record (log2 product <= 0)', all(r['prodlog2'] <= 1e-9 for r in rows))
chk('P0: 2-adic agreement is at least 3M bits on every record (v2 >= 3M)', all(r['v2'] >= 3*r['M'] for r in rows))
# fresh recomputation on 5 records: phi_M + N == 0 mod 8^M exactly, and min-denominator fraction against brute force at small M
REC = {}
for fn in ('cubemitm508/raw/P0_ladder_B32.txt',):
    for ln in open(os.path.join(ROOT, fn)):
        p = ln.split(); REC[int(p[1])] = int(p[3])
ok = True
for K in (20, 25, 30, 35, 40):
    y0 = REC[K]; w = word(y0); M = len(w) - 1; N = 9*(y0 + 5)//4
    A = sum(w[t] * 8**t * 9**(M-1-t) for t in range(M)); ok &= (A + N * 9**(M-1)) % 8**M == 0
chk('P0: fresh replay, A_M + N 9^(M-1) == 0 mod 8^M on 5 records', ok)
# brute-force check of the minimal-denominator rule on small synthetic cases (B32 words from small y0)
def simplest(a, b):
    fl = a.numerator // a.denominator
    if fl == a: return (fl, 1)
    if fl + 1 <= b: return (fl + 1, 1)
    p, q = simplest(1 / (b - fl), 1 / (a - fl)); return (fl * p + q, p)
ok = True; tested = 0
for y0 in range(3, 60000, 4):
    w = word(y0); M = len(w) - 1
    if M < 3 or M > 7: continue
    N = 9*(y0 + 5)//4; phi = sum(Fr(w[t]) * Fr(8, 9)**t for t in range(M)); eps = 9 * Fr(8, 9)**M
    lo = (N + phi - eps) / 8**M; hi = (N + phi + eps) / 8**M
    j, q = simplest(lo, hi)
    bq = None; Q = 0
    while bq is None:
        Q += 1
        for jj in range(max(1, math.floor(Q*lo)), math.ceil(Q*hi) + 1):
            if lo <= Fr(jj, Q) <= hi: bq = Q; break
    ok &= (bq == q); tested += 1
    if tested >= 200: break
chk(f'P0: least-denominator window rule agrees with brute force on {tested} small free words (M = 3..6)', ok and tested > 20)
chk('P0: the lemma floor Q >= 8^M/(N + phi + eps) holds on every record (Q * N / 8^M >= 1 up to phi)', all(r['QN_over_8M'] >= 0.9 for r in rows))
d = J['P0']['dstar']; chk('P0: compression wall delta* = 1 - log 8/log 9 = 0.05360', abs(d - (1 - math.log(8)/math.log(9))) < 1e-12 and abs(d - 0.0536) < 1e-4)
chk('P0: records evade compression only through large N: log9 Q_min / M in [0.3, 0.6] on every record', all(0.3 < r['log9Q_over_M'] < 0.6 for r in rows))
chk('P0 lethal control (B32P): N = -9 and P/Q = 9/1 meets both places at every depth 1..60', J['P0']['ctrl_all'])
# B32P ghost replay
chk('P0 lethal control (B32P): 7 free-runs 1000 steps on the all-L-prime word', word(7, e7=-7, cap=1000) == [1]*1000)
e1 = J['E1b']
chk('E1: 43 records scanned for powers and phrase counts', len(e1) == 43)
chk('E1: record phrase counts sit within 1 phrase of fair coins on average', abs(sum(r['phrases'] - r['coin_phrases'] for r in e1)/len(e1)) < 1.0)
E1 = J['E1']; rows = E1['rows']
chk('E1: entropy-gate grid complete (M = 12..26 even, 7 values of c)', len(rows) == 56)
chk('E1: no start below 2^(1.5 M) free-runs M steps for any M = 12..26 (deficit >= M/2 bits)', all(r['count'] == 0 for r in rows if r['c'] <= 1.5))
chk('E1: at c = 2.2 the exact count tracks the forecast 2^(0.2 M) within a factor 2.1 (M = 14..26)', all(r['forecast']/2.1 <= r['count'] <= 2.1*r['forecast'] for r in rows if r['c'] == 2.2 and r['M'] >= 14))
chk('E1: at c = 2.0 the count stays in [0, 3] for every M (the slope-2 knife edge)', all(0 <= r['count'] <= 3 for r in rows if r['c'] == 2.0))
G = E1['gate']
chk('E1: exactly 2^m starts below 8^m free-run m steps, m = 8..14, both machines (2 per corner class)', all(G[f'{mc}|{m}']['n'] == 2**m and G[f'{mc}|{m}']['corners'] == 2**(m-1) for mc in ('B32', 'B32P') for m in (8, 10, 12, 14)))
chk('E1: B32 gate pass rate 4^j G(14, j) within [0.95, 1.3] for j = 1..6 (each gate costs 2 bits)', all(0.95 <= G['B32|14']['rate'][j] * 4**j <= 1.3 for j in range(1, 7)))
chk('E1: B32 runs out of survivors by j = (m+2)/2 + 1 at every m (no start below 8^m reaches 1.5 m + 2)', all(G[f'B32|{m}']['rate'][min(12, m//2 + 2)] == 0 for m in (8, 10, 12, 14)))
chk('E1 lethal control (B32P): the ghost never fails a gate, so G(m, j) >= 2^-m for every j <= 12', all(G[f'B32P|{m}']['rate'][12] >= 2.0**-m for m in (8, 10, 12, 14)))
# fresh exact recount of one grid cell: M = 14, c = 1.8 -> 2
cnt = 0; B = 1 << round(1.8 * 14)
for y in range(3, B, 4):
    if len(word(y, cap=14)) >= 14: cnt += 1
chk(f'E1: fresh brute-force recount of N(14, 1.8) = {cnt} matches the lifting engine', cnt == [r['count'] for r in rows if r['M'] == 14 and r['c'] == 1.8][0])
e2 = J['E2']
chk('E2: structured family has >= 4,500 distinct words and coin control 10,000', e2['all structured']['distinct'] >= 4500 and e2['fair coin (control)']['distinct'] == 10000)
def fc(n, K): return (3*K - 1 - math.log2(min(n, 2**(K-1))))/K
dev = max(abs(e2['all structured']['minbits'][str(K)] - fc(e2['all structured']['distinct'], K)) for K in range(25, 61, 5))
chk(f'E2: structured minima sit on the order-statistic forecast (max |dev| = {dev:.3f} bits/step <= 0.12 for K >= 25)', dev <= 0.12)
devc = max(abs(e2['fair coin (control)']['minbits'][str(K)] - fc(10000, K)) for K in range(25, 61, 5))
chk(f'E2: coin control sits on the same forecast (max |dev| = {devc:.3f})', devc <= 0.12)
# replay one structured corner: the least corner at K = 40 must free-run >= 40 steps with its word
MM = 1 << (3*40 - 1); D = [(-4 * 8**t * pow(9, -(t + 1), MM)) % MM for t in range(39)]
rng = random.Random(1); ok = True
for _ in range(50):
    th = rng.random(); w = [math.floor((t+1)*th) - math.floor(t*th) for t in range(39)]
    r = (-5 + sum(D[t] for t in range(39) if w[t])) % MM
    ok &= word(r)[:39] == w and len(word(r)) >= 40
chk('E2: 50 fresh balanced-word corners replay (word and >= 40 free steps)', ok)
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build515.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build515.md: 0 hits', 'NAME SCAN CLEAN' in ns)
L.append(f'\nverify515: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
