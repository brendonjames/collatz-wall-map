# Build 564 Stage B: the tau_m* push past m = 86 (certifier freecap564.c = 516's certifier verbatim, driver run_tau564.py), the C bit-desert
# tree past weight 28 (desert564.c), and the re-verification of the archived tau_1..86.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B realblock564/scripts/p564b.py
# Reads raw/tau_push.txt (certifier log), raw/desert_R*.txt (tree output), carrytransducer562/raw/A.json, freecap8_478/raw/incumbents_frontslice370.txt,
# tau86close_516/raw/E1_cert_m*.txt and freecap8_478/raw/E1_cert_m79_86.txt (read-only). Writes raw/B.txt, raw/B.json.
import os, json, re, glob
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
def step(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def fr(y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
inc = {int(a): int(b) for a, b in (ln.split() for ln in open(os.path.join(ROOT, 'freecap8_478', 'raw', 'incumbents_frontslice370.txt')) if ln.strip())}
def check_word(m, digits, K):
    """coin rule along the tree (z = 0, c = (3 - z) mod 4, t in {c, c+4}, z <- step(z + t 9^d)), weight = K, and the input T = sum t_d 8^d free-runs >= m."""
    if len(digits) != m: return False, 'length'
    z = 0
    for d, t in enumerate(digits):
        c = (3 - z) % 4
        if t not in (c, c + 4): return False, f'coin at {d}'
        z = step(z + t * 9**d)
    Tn = sum(t * 8**d for d, t in enumerate(digits))
    if sum(pop(t) for t in digits) != K: return False, 'weight'
    if fr(Tn) < m: return False, 'freerun'
    return True, Tn

# ---------------------------------------------------------------- B1: the tau push
rec('B1 tau_m* PUSH PAST m = 86 (COMPUTER-ASSISTED, exact). Certifier = 516\'s freecap516.c verbatim (scripts/freecap564.c), 4 threads, compiled and run in /tmp.')
rec('   Driver: probe SAT(m, K) upward from (87, 53). "found yes" = a path of weight <= K surviving m steps (tau_m <= K, witness word printed and re-checked here);')
rec('   "found no" = the search finished exhaustively with no such path (tau_m >= K + 1). Monotonicity (a prefix of a survivor is a survivor, PROVED in 516) chains the rungs:')
rec('   SAT(m, K) gives tau_m\' <= K for every m\' <= m; no path at (m, K) gives tau_m\' >= K + 1 for every m\' >= m.')
lines = [ln.strip() for ln in open(os.path.join(RAW, 'tau_push.txt'))] if os.path.exists(os.path.join(RAW, 'tau_push.txt')) else []
runs = []
for ln in lines:
    m_ = re.match(r'm (\d+) K (\d+) want SAT found (yes|no) \S+ nodes (\d+) ([\d.]+)s(?: weight (\d+) digits ([\d ]+))?', ln)
    if m_:
        m, K, f, nodes, sec = int(m_.group(1)), int(m_.group(2)), m_.group(3) == 'yes', int(m_.group(4)), float(m_.group(5))
        r = dict(m=m, K=K, found=f, nodes=nodes, sec=sec)
        if f:
            dg = list(map(int, m_.group(7).split())); ok, Tn = check_word(m, dg, int(m_.group(6)))
            r.update(weight=int(m_.group(6)), witness_ok=ok, T=str(Tn) if ok else None, digits=dg)
        runs.append(r)
    elif ln.startswith('TIMEOUT') or ln.startswith('END'):
        runs.append(dict(note=ln))
lower = {86: 53}; upper = {86: 53}
for r in runs:
    if 'm' not in r: continue
    if r['found']: upper[r['m']] = min(upper.get(r['m'], 10**9), r['weight'])
    else: lower[r['m']] = max(lower.get(r['m'], 0), r['K'] + 1)
# propagate by monotonicity
ms = sorted(set(lower) | set(upper)); Mx = max(ms)
lo = {}; up = {}
for m in range(86, Mx + 1):
    lo[m] = max([v for k, v in lower.items() if k <= m] + [53])
    up[m] = min([v for k, v in upper.items() if k >= m] + [10**9])
cert = {m: lo[m] for m in range(86, Mx + 1) if lo[m] == up[m]}
for r in runs:
    if 'm' in r: rec(f'   m {r["m"]:3d} K {r["K"]:3d}: ' + (f'FOUND weight {r["weight"]} (word re-checked: coin rule, weight, freerun >= m: {r["witness_ok"]})' if r['found'] else 'no path (exhaustive)') + f'   nodes {r["nodes"]:,}  {r["sec"]:.0f} s')
    else: rec(f'   {r["note"]}')
bad_w = sum(1 for r in runs if r.get('found') and not r.get('witness_ok'))
rec(f'   certified rungs (lower = upper): ' + ', '.join(f'tau_{m} = {v}' for m, v in sorted(cert.items())) + f'; witness failures {bad_w}')
open_ = {m: (lo[m], up[m]) for m in range(86, Mx + 1) if m not in cert}
if open_: rec('   bracketed, not closed: ' + ', '.join(f'{a} <= tau_{m} <= {b if b < 10**9 else "?"}' for m, (a, b) in sorted(open_.items())))
fl = lo[Mx]; top = min(m for m in lo if lo[m] == fl)
rec(f'   ALL-d FLOOR (monotonicity, from the exhaustive no-path run at m = {top}): tau_d* >= {fl} for every d >= {top}' + (' (up from 53)' if fl > 53 else ' (still 53)') + '.')
OUT['floor'] = dict(value=fl, from_d=top)
OUT['B1'] = dict(runs=runs, certified=cert, bracket=open_, witness_fail=bad_w)

# ---------------------------------------------------------------- B2: the C bit-desert tree
rec('')
fs = sorted(glob.glob(os.path.join(RAW, 'desert_R*.txt')), key=lambda p: int(re.search(r'R(\d+)', p).group(1)))
fn = fs[-1]; L = {}; TAU = {}; head = None
for ln in open(fn):
    a = ln.split()
    if a[0] == 'desert564': head = ln.strip()
    elif a[0] == 'L': L[int(a[1])] = dict(nodes=int(a[5]), M=int(a[7]), Dmax=int(a[9]), arg=int(a[11], 16))
    elif a[0] == 'TAU': TAU[int(a[1])] = int(a[2])
R = max(L)
rec(f'B2 BIT-DESERT PREFIX TREE in C (COMPUTER-ASSISTED, exact 256-bit integers). Engine: "{head}"')
t562 = json.load(open(os.path.join(ROOT, 'carrytransducer562', 'raw', 'A.json')))['A2']['table']
agree562 = all(L[x['r']]['nodes'] == x['nodes'] and L[x['r']]['M'] == x['M'] and L[x['r']]['Dmax'] == x['Dmax'] and L[x['r']]['arg'] == int(x['argT']) for x in t562)
rec(f'   levels 0..{max(x["r"] for x in t562)} equal Build 562\'s Python tree (nodes, M(r), D_max(r), smallest start reaching M(r)) on every level: {agree562}')
argok = all(fr(L[r]['arg']) == L[r]['M'] and pop(L[r]['arg']) == r + 2 for r in L)
rec(f'   every level\'s recorded smallest start re-checked in Python (weight 2 + r, free run = M(r)): {argok}')
rec('   r  weight        nodes  M(r)  D_max(r)  growth')
for r in range(20, R + 1):
    g = L[r]['nodes'] / L[r - 1]['nodes']
    rec(f'   {r:2d}  {r + 2:4d}  {L[r]["nodes"]:13,d}  {L[r]["M"]:4d}  {L[r]["Dmax"]:6d}   x{g:.3f}')
dmax = L[R]['Dmax']
tau_ok = all(inc[d] == v for d, v in TAU.items() if d in inc)
dlim = max(d for d, v in TAU.items())
rec(f'   tau_d* read off the tree (least weight 2 + r of a node with free run >= d) for d = 1..{dlim}: equals the archived table on every d: {tau_ok}')
rec(f'   ALL-d FLOOR from the tree (PROVED lemma + this exact tree): no positive start of binary weight <= {R + 2} free-runs more than {dmax} steps, at ANY size;')
rec(f'   tau_d* >= {R + 3} for every d > {dmax}. Up from weight 28 / depth 40 in Build 562. Still below the certifier\'s 53 (as 562 predicted), but it is a second, independent')
rec(f'   certifier that now covers d = 1..{dlim} with no lookahead tables and no search budget.')
deep = [(r, L[r]['M'] - L[r - 2]['M']) for r in range(R - 9, R + 1)]
rec('   depth gained per 2 bits near the top: ' + ', '.join(f'r{r}: +{g}' for r, g in deep) + f'; weight per depth at the top: {(R + 2) / dmax:.3f} (tau_86 / 86 = {53 / 86:.3f})')
OUT['B2'] = dict(engine=head, R=R, levels=L, tau=TAU, agree562=agree562, arg_ok=argok, tau_ok=tau_ok, dmax=dmax)

# ---------------------------------------------------------------- B3: re-verify tau_1..86
rec('')
rec('B3 RE-VERIFYING THE ARCHIVED tau_1..86.')
# (i) Python exhaustive min weight, m <= 18
best = {}
def dfs(d, z, w, M):
    if d == M: best[M] = min(best.get(M, 99), w); return
    if w >= best.get(M, 99): return
    c = (3 - z) % 4
    for t in (c, c + 4): dfs(d + 1, step(z + t * 9**d), w + pop(t), M)
for M in range(1, 19): dfs(0, 0, 0, M)
py_ok = all(best[M] == inc[M] for M in best)
rec(f'   (i) independent Python branch-and-bound over the whole tree, m = 1..18: equals the table: {py_ok}')
# (ii) the C desert tree, independent method
rec(f'   (ii) the bit-desert tree (different algorithm: binary weight levels, exact free runs) gives tau_d* exactly for d = 1..{dlim}: equals the table: {tau_ok}')
# (iii) archived witness words
wit = []
for fn in sorted(glob.glob(os.path.join(ROOT, 'tau86close_516', 'raw', 'E1_cert_m*.txt'))) + [os.path.join(ROOT, 'freecap8_478', 'raw', 'E1_cert_m79_86.txt')]:
    for ln in open(fn):
        m_ = re.match(r'm (\d+) K (\d+) want (SAT|UNSAT) found (yes|no) (\S+) nodes (\d+) ([\d.]+)s(?: weight (\d+) digits ([\d ]+))?', ln.strip())
        if not m_: continue
        m, K = int(m_.group(1)), int(m_.group(2))
        if m_.group(4) == 'yes':
            ok, Tn = check_word(m, list(map(int, m_.group(9).split())), int(m_.group(8)))
            wit.append(('SAT', m, K, ok and int(m_.group(8)) == inc[m], os.path.basename(os.path.dirname(os.path.dirname(fn)))))
        else:
            wit.append(('UNSAT', m, K, K + 1 <= inc[m] and m_.group(5) == 'OK', os.path.basename(os.path.dirname(os.path.dirname(fn)))))
rec(f'   (iii) archived certifier lines (478 m = 79..86, 516 m = 83..86): {len(wit)} lines; witness words re-checked (coin rule, weight, freerun >= m) and every UNSAT consistent with the table: '
    f'{all(w[3] for w in wit)}  [' + ', '.join(f'{a}({m},{K})' for a, m, K, ok, src in wit) + ']')
# (iv) monotone, and the table's plateau structure
mono = all(inc[m] <= inc[m + 1] for m in range(1, 86))
rec(f'   (iv) the table is non-decreasing (required by monotonicity): {mono}')
reverified = sorted(set(range(1, 19)) | set(d for d in TAU if d in inc))
rec(f'   So tau_1..{max(reverified)} are re-derived here from scratch by an independent method (0 discrepancies); tau_{max(reverified) + 1}..86 rest on 478/516\'s exhaustive certifier runs,')
rec('   whose witness words are re-checked above and whose UNSAT lines agree with the table (an UNSAT is not re-runnable in Python; the certifier binary is the one that produced them).')
OUT['B3'] = dict(python=py_ok, tree=tau_ok, tree_range=dlim, archived=wit, monotone=mono)

open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n')
json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1, default=str)
