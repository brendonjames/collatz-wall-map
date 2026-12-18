# Build 517 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify517.py
import os, sys, json, subprocess, re, random
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
P = [ln.split() for ln in open(os.path.join(RAW, 'P0_period_checks.txt')) if ln.startswith('PERIOD')]
chk(f'P0: period theorem D(u; h + s 2^(3+3j)) = D(u; h): 0 violations on {len(P)} (machine, j) runs x 3000 samples, j = 2..6', len(P) == 15 and all(t[8] == '0' for t in P))
chk('P0: halving identity D(u;h) + D(u; h + 2^(2+3j)) = 2 D^(mod 16)(u;h): 0 violations, same runs', all(t[11] == '0' for t in P))
C = {}
for ln in open(os.path.join(RAW, 'P0_calsums.txt')):
    t = ln.split(); m, j = t[1], int(t[3]); C[(m, j)] = [int(x) for x in re.findall(r'b=\d: (-?\d+)', ln)]
chk('P0: exact calendar sums vanish at every modulus 2^b, b = 1..5, for j = 2, 3, 4 on all three machines', all(C[(m, j)] == [0]*5 for m in ('B32', 'B52', 'B32P') for j in (2, 3, 4)))
chk('P0: reduction lemma consistent: sum at b = 3, 4, 5 equals the sum at b = 2 for every (machine, j) including j = 1', all(C[k][1] == C[k][2] == C[k][3] == C[k][4] for k in C))
chk('P0: j = 1 is the exception: b = 2 sum = +800 (B32, B52) and -800 (B32P), b = 1 sum = 0', C[('B32', 1)][1] == 800 and C[('B52', 1)][1] == 800 and C[('B32P', 1)][1] == -800 and all(C[(m, 1)][0] == 0 for m in ('B32', 'B52', 'B32P')))
# fresh pure-Python check of the period theorem and halving at j = 2 on B32 (independent of the C kernel)
def stepm(y): return (9*y + 5) >> 3 if y & 7 == 3 else (9*y + 9) >> 3
def D(j, u, h, b):
    K = 5 + 3*j; mk = (1 << K) - 1; c = (3 - (u & 3)) & 3; s = [[0]*(1 << b) for _ in range(2)]; tot = [0, 0]
    for q in range(2):
        t = c + 4*q; lev = [((stepm((u + t*h) & mk) & mk), bin(t).count('1'))]; hh = (h*9) & mk
        for i in range(1, j):
            nl = []
            for z, S in lev:
                cc = (3 - (z & 3)) & 3
                for tt in (cc, cc + 4): nl.append((stepm((z + tt*hh) & mk) & mk, S + bin(tt).count('1')))
            lev = nl; hh = (hh*9) & mk
        for z, S in lev: w = 1 << (3*j - S); s[q][z & ((1 << b) - 1)] += w; tot[q] += w
    return (1 << b) * sum(a*b_ for a, b_ in zip(s[0], s[1])) - tot[0]*tot[1]
random.seed(5170); ok1 = ok2 = True
for _ in range(300):
    j = random.choice((2, 3)); u = random.randrange(1 << (3*j)); h = pow(9, random.randrange(1 << 12), 1 << (5 + 3*j))
    d0 = D(j, u, h, 5)
    ok1 &= all(D(j, u, (h + (s << (3 + 3*j))) % (1 << (5 + 3*j)), 5) == d0 for s in (1, 2, 3))
    for b in (3, 4, 5):
        ok2 &= D(j, u, h, b) + D(j, u, (h + (1 << (3*j + b - 3))) % (1 << (5 + 3*j)), b) == 2 * D(j, u, h, b - 1)
chk('P0: fresh pure-Python check (j = 2, 3; 300 samples): period theorem holds per u', ok1)
chk('P0: fresh pure-Python check: general halving D^(b)(h) + D^(b)(h + 2^(3j+b-3)) = 2 D^(b-1)(h) for b = 3, 4, 5', ok2)
# fresh full-period sum at j = 2, b = 2 and b = 5 in Python
tot2 = tot5 = 0
for d in range(64):
    h = pow(9, d, 1 << 11)
    for u in range(64): tot2 += D(2, u, h, 2); tot5 += D(2, u, h, 5)
chk(f'P0: fresh Python full-period calendar sums at j = 2: b = 2 -> {tot2}, b = 5 -> {tot5} (both 0)', tot2 == 0 and tot5 == 0)
R = json.load(open(os.path.join(RAW, 'E1_E2_shell.json')))
chk(f'E1: {len(R)} (machine, j, m) points; kernel maxdev matches 477 at every one', len(R) >= 240 and all(r['devmatch'] for r in R))
chk('E1: stratified bound is a valid upper bound at every point (both machines)', all(r['strat'] >= r['shot'] * (1 - 1e-9) for r in R))
import statistics as st
def med(m, j, key): return st.median([r[key]/r['shot'] for r in R if r['m'] == m and r['j'] == j and r['shot'] > 0])
chk(f"E2: B32 j = 6 looseness cut from {med('B32', 6, 'bound'):.0f}x (max) to {med('B32', 6, 'strat'):.0f}x (stratified): >= 3x gain", med('B32', 6, 'bound') / med('B32', 6, 'strat') >= 3)
chk('E2: uniform RMS within 3.5x of the true shot on B32 for every j <= 6 (median)', all(med('B32', j, 'rms') <= 3.5 for j in range(1, 7)))
chk('E2 lethal control: on B32P the uniform RMS UNDER-states the shot (median <= 0.62): it is not a bound there', all(med('B32P', j, 'rms') <= 0.62 for j in range(1, 7)))
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build517.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build517.md: 0 hits', 'NAME SCAN CLEAN' in ns)
L.append(f'\nverify517: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
