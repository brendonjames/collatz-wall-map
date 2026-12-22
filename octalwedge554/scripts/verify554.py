# Build 554 verifier. Writes raw/verify.txt, raw/harness.txt, raw/namescan.txt.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/verify554.py
# Re-derives the small cases from scratch (own step functions, own brute force), re-reads the stored checkpoints,
# and recomputes the depth-36 ratios from Build 553's counts (independent of the new histogram engine).
import os, sys, json, gzip, math, subprocess, random
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L_ = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L_.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
A = json.load(open(os.path.join(RAW, 'A.json'))); B = json.load(open(os.path.join(RAW, 'B.json')))
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
def fr(m, y, cap=10**5):
    k = 0
    while k < cap and y % 4 == 3: y = step(m, y); k += 1
    return k
# ---- Part A checkpoints
chk('A P0.1 induction identity: 1200 random paths, 0 failures', A['P0.1']['bad'] == 0 and A['P0.1']['n'] == 1200)
chk('A P0.2 tree leaves = survivors below 8^e (lifting), e = 1..14, three machines', A['P0.2']['ok'] and A['P0.2']['n'] == 42)
chk('A P0.3 I_e and Z_d against 553 counts', A['P0.3']['ok'])
chk('A P0.4 brute force over [1, 8^11) equals 553 INJ on B32, B32P, B52', A['P0.4']['ok'])
# fresh: the octal bijection at e = 1..6 by plain brute force
ok = True
for m in ('B32', 'B32P', 'B52'):
    P = 25 if m == 'B52' else 9
    for e in range(1, 7):
        lev = [(0, 0)]
        for s in range(e):
            nl = []
            for z, T in lev:
                c = (3 - z) % 4
                for t in (c, c + 4): nl.append((step(m, z + t*P**s), T + t*8**s))
            lev = nl
        Ts = sorted(T for _, T in lev); Bf = [T for T in range(0, 8**e) if T % 4 == 3 and fr(m, T, e + 1) >= e]
        ok &= Ts == Bf
chk('fresh brute force: the 2^e tree leaves are exactly the T in [0, 8^e) with >= e free steps (e = 1..6, B32, B32P, B52)', ok)
rows = A['E1']
chk('A E1: R_max(e) known for every e = 1..49', len(rows) == 49 and all(r['R_max'] is not None for r in rows))
chk('A E1: R_max(e) = 553 exhaustive value for e = 1..36', all(r['R_max'] == r['R553'] for r in rows if r['e'] <= 36))
chk('A E1: R_oct - R_max = 0 except e = 10 (1), 12 (2), 37 (1)', {r['e']: r['slack'] for r in rows if r['slack']} == {10: 1, 12: 2, 37: 1})
# fresh R_max(e) for e <= 7 by brute force over the shell
ok = True
for e in range(1, 8):
    best = max(fr('B32', T) for T in range(8**(e - 1) + (3 - 8**(e - 1)) % 4, 8**e, 4))
    ok &= best - e == rows[e - 1]['R_max']
chk('fresh: R_max(e) = max over the shell [8^(e-1), 8^e) of freerun - e, e = 1..7, by brute force', ok)
# e = 37 shell from the window listing
sh = [json.loads(l) for l in open(os.path.join(RAW, 'shell37.jsonl'))]
lst = {}
for s in sh:
    for K, v in s['ladder'].items():
        if int(K) == s['K']: lst[int(K)] = (s['y_window_log2'], [int(x) for x in v['all_below']])
w55, l55 = lst[55]; w54, l54 = lst[54]
lo, hi = 8**36, 8**37
chk('e = 37: every y < 2^111 with free run >= 55 is listed and none lies in [2^108, 2^111), so R_max(37) < 18',
    w55 >= 111 and all(fr('B32', y) >= 55 for y in l55) and not any(lo <= y < hi for y in l55))
chk('e = 37: a start with free run >= 54 lies in [2^108, 2^111), so R_max(37) = 17', any(lo <= y < hi and fr('B32', y) >= 54 for y in l54))
chk('e = 37: m_55 < 8^36 so R_oct(37) = 18 (slack 1 is real)', min(l55) < lo)
# ---- Part B checkpoints
chk('B P0: histogram sums equal 553 Z_d coefficients at every depth (B32, B32P)', B['P0|B32'] and B['P0|B32P'])
chk('B P1: multi-step identity, k = 1..5, d + k <= 36, both machines (340 cases: d = 0..36-k)', B['identity']['ok'] and B['identity']['n'] == 340)
# independent: exact N_eff ratios straight from 553 counts
def cnt553(m):
    C = {}
    with gzip.open(os.path.join(ROOT, 'drainbridge553', 'raw', f'counts_{m}.txt.gz'), 'rt') as g:
        for ln in g:
            t = ln.split()
            if t[0] in ('MAXZ', 'MINZ'): continue
            d, r, S, c, i = map(int, t); C[(d, S)] = C.get((d, S), 0) + c
    return C
def ev(C, d, w, strip):
    s = F(0)
    for (dd, S), c in C.items():
        if dd == d: s += (c - (1 if strip and d >= 1 and S == 3 else 0)) * w**S
    return s
ok = True; worst = 0.0
for v, m, strip in (('B32', 'B32', False), ('B32P', 'B32P', False), ('B32P-stripped', 'B32P', True)):
    C = cnt553(m)
    for rn, r in (('4/7', F(4, 7)), ('23/40', F(23, 40))):
        ne = [ev(C, d, r, strip)**2 / ev(C, d, r*r, strip) for d in range(37)]
        for k in (1, 3, 5):
            rs = [ne[d + k] / ne[d] for d in range(1, 37 - k)]
            e1 = B['E1'][f'{v}|{rn}|{k}']
            ok &= abs(float(min(rs)) - e1['min']) < 1e-12 and abs(float(rs[-1]) - e1['last']) < 1e-12
chk('independent exact N_eff ratios from 553 counts agree with B.json (3 variants, 2 rho, k = 1, 3, 5)', ok)
chk('rho = 11/19 and rho = 33/57 are the same number (33/57 = 11/19), so their rows must coincide', F(33, 57) == F(11, 19) and all(B['E1'][f'{v}|11/19|{k}'] == B['E1'][f'{v}|33/57|{k}'] for v in ('B32', 'B32P') for k in range(1, 6)))
chk('B32 k-step ratios exceed 1 at every d (k = 1..5, all rho)', all(B['E1'][f'B32|{rn}|{k}']['all_above_1'] for rn in ('4/7', '23/40', '11/19') for k in range(1, 6)))
# delta* re-certified independently for k = 2, a few depths: rebuild M_2 tables and cells, check the closed-form dual bound
def tab(m, k, h):
    a = 9; e7 = 9 if m == 'B32' else -7
    def st(y): return (a*y + (5 if y & 7 == 3 else e7)) >> 3
    def sub(u, hh, kk):
        if kk == 0: return [1]
        msk = (1 << (3*kk - 1)) - 1; u &= msk; hh &= msk
        c = (3 - (u & 3)) & 3; out = [0]*(3*kk + 1)
        for t in (c, c + 4):
            ch = sub(st((u + t*hh) & msk), hh*a, kk - 1); pc = bin(t).count('1')
            for i, x in enumerate(ch): out[pc + i] += x
        return out
    return [sub(u, h, k) for u in range(1 << (3*k - 1))]
def pe(c, w): return sum(x * w**i for i, x in enumerate(c))
ok = True; n = 0
for m in ('B32',):
    for d in (16, 26, 36):
        k = 2; nn = 32; T = tab(m, k, pow(9, d, nn)); r = F(4, 7)
        Mr = [pe(c, r) for c in T]; Mr2 = [pe(c, r*r) for c in T]
        order = sorted(range(nn), key=lambda u: (Mr2[u], u)); cell = [0]*nn
        for i, u in enumerate(order): cell[u] = i * 8 // nn
        aB = [min(Mr[u] for u in range(nn) if cell[u] == b) for b in range(8)]; bB = [max(Mr2[u] for u in range(nn) if cell[u] == b) for b in range(8)]
        row = [x for x in B['E2'][f'{m}|2|4/7|8']['rows'] if x['d'] == d][0]
        ds = F(row['dstar']).limit_denominator(1 << 24) - F(1, 1 << 22)
        lo_ = sum(aB)/8 - (max(aB) - min(aB))*ds; hi_ = sum(bB)/8 + (max(bB) - min(bB))*ds
        ok &= ds <= F(1, 8) and lo_ > 0 and lo_*lo_ > hi_; n += 1
chk(f'independent: delta* (k = 2, rho = 4/7, 8 cells, B32, d = 16, 26, 36) re-certified by the exact dual bound (abar - delta Da)^2 > bbar + delta Db ({n} cases)', ok)
# raw files present
need = ['A.txt', 'A.json', 'B.txt', 'B.json', 'hist_sha256.txt', 'hist_mod32_B32.txt.gz', 'hist_mod32_B32P.txt.gz', 'brute_B32.txt', 'shell37.jsonl']
chk('raw checkpoints present', all(os.path.exists(os.path.join(RAW, f)) for f in need))
# reduced histogram consistent with 553 totals at depth 36
tot = {}
with gzip.open(os.path.join(RAW, 'hist_mod32_B32.txt.gz'), 'rt') as g:
    for ln in g:
        d, u, S, c = map(int, ln.split()); tot[d] = tot.get(d, 0) + c
chk('hist_mod32_B32: depth totals 2^d for d = 0..36', all(tot.get(d) == 2**d for d in range(37)))
# harness + name scan
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout + h.stderr)
chk('harness294 --selftest', 'SELFTEST PASSED' in h.stdout)
md = os.path.join(HERE, '..', 'build554.md')
if os.path.exists(md):
    ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), md], capture_output=True, text=True)
    open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns.stdout + ns.stderr)
    import re
    mm = re.search(r'(\d+) hit', ns.stdout)
    chk('namescan411 build554.md: 0 hits', ns.returncode == 0 and (mm is None or mm.group(1) == '0'))
else:
    chk('build554.md exists', False)
L_.append(f'{npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n'); print('\n'.join(L_))
sys.exit(1 if nfail else 0)
