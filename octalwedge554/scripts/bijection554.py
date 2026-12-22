# Build 554 Part A: the input-octal bijection and the zero-slack support law.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/bijection554.py BRUTE_DIR SHELL_JSONL
# BRUTE_DIR holds brute554 outputs (brute_<machine>.txt); SHELL_JSONL is the W-chart window listing for the e = 37 shell (Build 555 engine).
# Writes raw/A.txt, raw/A.json.
import os, sys, json, gzip, random, math, re, time
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
BR = sys.argv[1]; SHELL = sys.argv[2]
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
RC = 64
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    if m == 'B52': return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
PP = {'B32': 9, 'B32P': 9, 'B52': 25, 'TWIN98': 9}
def fr(m, y, cap=10**5):
    k = 0
    while k < cap and y % 4 == 3: y = step(m, y); k += 1
    return k
pop = lambda n: bin(n).count('1')
# ---------------- P0.1 the induction identity on random tree paths (big integers, depth up to 60)
random.seed(554); bad = 0; n = 0
for m in ('B32', 'B32P', 'B52', 'TWIN98'):
    P = PP[m]
    for _ in range(300):
        e = random.randint(1, 60); z = 0; ts = []; zs = [0]
        for s in range(e):
            c = (3 - z) % 4; t = c + 4*random.getrandbits(1); ts.append(t); z = step(m, z + t*P**s); zs.append(z)
        T = sum(t * 8**s for s, t in enumerate(ts)); y = T; n += 1
        for s in range(e):
            if y != zs[s] + P**s * sum(ts[j] * 8**(j - s) for j in range(s, e)) or y % 8 != (zs[s] + ts[s]) % 8 or y % 4 != 3: bad += 1; break
            y = step(m, y)
        if y != zs[e] or pop(T) != sum(pop(t) for t in ts) or T % 4 != 3 or (ts[-1] != 0) != (T >= 8**(e - 1)): bad += 1
rec(f'P0.1 induction y^(s)(T_e) = z_s + P^s sum_(j>=s) t_j 8^(j-s), same letter at every step (P^s = 1 mod 8), z_e = y^(e)(T_e), S_2(T_e) = popcount sum, T_e = 3 mod 4, paid <=> top octal digit nonzero: '
    f'{n} random paths (B32, B32P, B52, TWIN98; depth 1..60), failures {bad}')
OUT['P0.1'] = dict(n=n, bad=bad)
# ---------------- P0.2 bijection: tree leaves vs survivors below 8^e found by residue lifting (no tree)
def tree_T(m, e):
    P = PP[m]; lev = [(0, 0)]
    for s in range(e):
        nl = []
        for z, T in lev:
            c = (3 - z) % 4
            for t in (c, c + 4): nl.append((step(m, z + t*P**s), T + t*8**s))
        lev = nl
    return lev
def lift(m, e):
    """all T in [0, 8^e) surviving e free steps, by lifting residues mod 2^(3k-1) one free step at a time (independent of the tree)."""
    S = [3]; mod = 4
    for k in range(1, e):
        S = [c + j*mod for c in S for j in range(8) if fr(m, c + j*mod, k + 1) >= k + 1]; mod *= 8
    return sorted(set([c for c in S] + [c + mod for c in S]))   # two representatives below 8^e = 2 * 2^(3e-1)
okb = True; nb = 0
for m in ('B32', 'B32P', 'B52'):
    for e in range(1, 15):
        lv = tree_T(m, e); Ts = sorted(T for _, T in lv); L = lift(m, e)
        nb += 1
        # z_e = y^(e)(T): run each T e steps
        for z, T in lv:
            y = T
            for _ in range(e): y = step(m, y)
            if y != z: okb = False
        okb &= Ts == L and len(Ts) == 2**e and all(T < 8**e for T in Ts)
rec(f'P0.2 bijection: for B32, B32P, B52 and e = 1..14 ({nb} cases) the 2^e tree leaves map onto exactly the survivors of e free steps below 8^e found by residue lifting, and y^(e)(T_e) = z_e on every leaf: {okb}')
OUT['P0.2'] = dict(n=nb, ok=okb)
# ---------------- P0.3 the polynomial identities against Build 553's exact counts
def load553(m):
    cnt = {}; inj = {}
    with gzip.open(os.path.join(ROOT, 'drainbridge553', 'raw', f'counts_{m}.txt.gz'), 'rt') as g:
        for ln in g:
            t = ln.split()
            if t[0] in ('MAXZ', 'MINZ'): continue
            d, r, S, c, i = map(int, t)
            if c: cnt[(d, r, S)] = c
            if i: inj[(d, r, S)] = i
    return cnt, inj
C553 = {m: load553(m) for m in ('B32', 'B32P', 'B52')}
okp = True; nz = 0; ni = 0
for m in ('B32', 'B32P', 'B52'):
    cnt, inj = C553[m]
    Emax = 13
    surv = lift(m, Emax)              # every survivor of Emax steps below 8^Emax; survivors of e steps below 8^e come from lift(m, e)
    for e in range(1, Emax + 1):
        L = lift(m, e) if e < Emax else surv
        mine = {}
        for T in L:
            if T < 8**(e - 1): continue
            r = min(fr(m, T, e + RC) - e, RC); mine[(e, r, pop(T))] = mine.get((e, r, pop(T)), 0) + 1
        theirs = {k: v for k, v in inj.items() if k[0] == e}
        okp &= mine == theirs; ni += 1
    # Z_d(x; F_r) = sum over T in S_(d+r) cap [1, 8^d) of x^S2(T): compare coefficientwise with the depth-d counts of free run >= r
    for d in range(1, Emax + 1):
        L = lift(m, d)
        for r in range(0, 6):
            mine = {}
            for T in L:
                if fr(m, T, d + r + 1) >= d + r: mine[pop(T)] = mine.get(pop(T), 0) + 1
            theirs = {}
            for (dd, rr, S), c in cnt.items():
                if dd == d and rr >= r: theirs[S] = theirs.get(S, 0) + c
            okp &= mine == theirs; nz += 1
rec(f'P0.3 I_e(x; F_R) = sum over T in S_(e+R) cap [8^(e-1), 8^e) of x^S2(T), coefficient by coefficient against 553 INJ (e = 1..13, every R): {ni} depth tables; '
    f'Z_d(x; F_r) = sum over T in S_(d+r) cap [1, 8^d) against 553 CNT (d = 1..13, r = 0..5): {nz} polynomials; all equal: {okp}')
OUT['P0.3'] = dict(ok=okp, ni=ni, nz=nz)
# ---------------- P0.4 brute force over every T in [1, 8^E) (no lifting, no tree)
okbr = True; Eb = {}
for m in ('B32', 'B32P', 'B52'):
    p = os.path.join(BR, f'brute_{m}.txt'); got = {}
    for ln in open(p):
        e, r, S, c = map(int, ln.split()); got[(e, r, S)] = c
    E = max(k[0] for k in got); Eb[m] = E
    theirs = {k: v for k, v in C553[m][1].items() if k[0] <= E}
    okbr &= got == theirs
rec(f'P0.4 brute force over every start T in [1, 8^E) (E = {Eb}; no tree, no lifting): the shell counts by (free run - e, popcount) equal 553 INJ exactly on all three machines: {okbr}')
OUT['P0.4'] = dict(ok=okbr, E=Eb)
# TWIN98: the same induction holds (its letter is read from y mod 8), but nothing ever halts
rec('P0.5 TWIN98: the induction holds verbatim (letters read from y mod 8 and 9^s = 1 mod 8), so tree leaves are the starts below 8^e whose first e iterates are 3 mod 4; '
    'but TWIN98 never halts, so F_R is everything and I_e(F_R) is the whole paid weight for every R (553: R_max = cap at every depth)')
# ---------------- E1: R_oct(e) vs R_max(e), e = 1..49
lad = {}; r2 = {}
for fn in ('cubemitm508/raw/P0_ladder_B32.txt', 'cubemitm508/raw/E1_ladder_B32.txt', 'hullseries511/raw/E1_ladder_K61_62.txt'):
    for ln in open(os.path.join(ROOT, fn)):
        mm = re.match(r'K (\d+) m_K (\d+) .* r2 (\d+)', ln)
        if mm: lad[int(mm.group(1))] = int(mm.group(2)); r2[int(mm.group(1))] = int(mm.group(3))
for ln in open(os.path.join(ROOT, 'calendarzero544/raw/E2_ladder_fixed.txt')):
    for K, v in json.loads(ln)['ladder'].items():
        lad[int(K)] = int(v['m'])
        if v['r2']: r2[int(K)] = int(v['r2'])
# small K by lifting (least positive survivor)
for K in range(1, 20):
    lad[K] = min(T for T in lift('B32', K) if T > 0)
assert all(fr('B32', lad[K]) >= K for K in lad)
M73 = 2**148
shells = [json.loads(l) for l in open(SHELL)]
listed = {}
for s in shells:
    for K, v in s['ladder'].items():
        if int(K) == s['K']: listed[int(K)] = (s['y_window_log2'], [int(x) for x in v['all_below']])
Rmax553 = json.load(open(os.path.join(ROOT, 'drainbridge553', 'raw', 'ana.json')))['matrix']['B32']['Rmax']
rows = []
for e in range(1, 50):
    lo, hi = 8**(e - 1), 8**e
    Kmax = max(K for K in lad if lad[K] < hi)
    assert Kmax <= 72 and hi <= M73
    Ro = Kmax - e
    how = None; Rm = None
    for K in range(Kmax, e - 1, -1):
        if lo <= lad[K] < hi: Rm = K - e; how = f'm_{K}'; break
        if K in r2 and lo <= r2[K] < hi and fr('B32', r2[K]) >= K: Rm = K - e; how = f'r2_{K}'; break
        if K in listed and 2**listed[K][0] >= hi:
            inn = [y for y in listed[K][1] if lo <= y < hi]
            if inn: Rm = K - e; how = f'list_{K}'; break
            continue                  # S_K cap shell certified empty by the window listing
        if lad[K] >= lo: Rm = K - e; how = f'm_{K}'; break
        break
    r553 = Rmax553[e - 1] if e <= 36 else None
    if Rm is None and r553 is not None:
        Rm = r553; how = '553 tree (exhaustive over all 2^e leaves)'
    elif r553 is not None and Rm != r553:
        how += ' DISAGREES with 553'
    rows.append(dict(e=e, R_oct=Ro, R_max=Rm, how=how, slack=None if Rm is None else Ro - Rm, R553=r553))
for r in rows:
    if r['e'] in (1, 2, 4, 8, 12, 16, 20, 24, 28, 32, 36, 37, 38, 40, 44, 45, 48, 49) or r['slack']:
        rec(f"  e {r['e']:2d}  R_oct {r['R_oct']:2d}  R_max {r['R_max']}  ({r['how']})  553 exhaustive {r['R553']}")
ok36 = all(r['R_max'] == r['R553'] for r in rows if r['e'] <= 36)
nlad = sum(1 for r in rows if r['e'] <= 36 and not r['how'].startswith('553'))
nslack = [r['e'] for r in rows if r['slack']]
rec(f'E1 R_max(e) exact for every e = 1..49: {all(r["R_max"] is not None for r in rows)}; equal to 553\'s exhaustive count for e = 1..36: {ok36}; ladder-side readings agreeing with 553 on e <= 36: {nlad}; R_max = R_oct except at e = {nslack} (slacks {[r["slack"] for r in rows if r["slack"]]})')
rec(f'E1 universal free-run ceiling: max_(1 <= y < 8^e) freerun(y) = e + R_oct(e): ' + ', '.join(f'2^{3*r["e"]}: {r["e"] + r["R_oct"]}' for r in rows if r['e'] % 4 == 0 or r['e'] == 49))
rec(f'E1 (d, r) = (36, 1): m_37 = 2^{math.log2(lad[37]):.2f} >= 8^24 = 2^72 certifies I_e(F_(37-e)) = 0 for e = 1..24 (and m_37 < 8^25): {lad[37] >= 8**24 and lad[37] < 8**25}; 553 exhaustive: shallowest nonzero term e = 25')
OUT['E1'] = rows
# slope formula
for beta in (1.5, 1.9, 2.0, 2.5, 3.0):
    rec(f'E1 slope law: log2 m_K >= beta K - C0 and m_(e+R) < 8^e give R < (3/beta - 1) e + C0/beta; beta = {beta}: coefficient {3/beta - 1:.4f}')
fitC = max(2*K - math.log2(lad[K]) for K in range(1, 73))
rec(f'E1 with beta = 2 the ladder needs C0 = {fitC:.3f} (max of 2K - log2 m_K over K <= 72), so R_max(e) < e/2 + {fitC/2:.3f}; the measured excess max(R_max - e/2) over e <= 49 is {max(r["R_max"] - r["e"]/2 for r in rows):.1f}')
OUT['C0_beta2'] = fitC
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
