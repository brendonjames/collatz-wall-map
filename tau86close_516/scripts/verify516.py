# Build 516 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify516.py
import os, sys, json, subprocess, re
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
def step(y, e3=5, e7=9): return (9*y + e3) >> 3 if y & 7 == 3 else (9*y + e7) >> 3
def walk(dig, e3=5, e7=9):
    """the relay tree of freecap478/516: image z (root 0), phase 9^d, digit t must have t = (3 - z) mod 4 (t in {c, c+4});
       returns (valid, weight)"""
    z = 0; w = 0
    for d, t in enumerate(dig):
        if t not in (0, 1, 2, 3, 4, 5, 6, 7) or (z + t * 9**d) % 4 != 3: return False, w
        w += bin(t).count('1'); z = step(z + t * 9**d, e3, e7)
    return True, w
def certs(fn):
    out = []
    for ln in open(os.path.join(RAW, fn)):
        p = ln.split()
        if ln.startswith('m '):
            r = dict(m=int(p[1]), K=int(p[3]), want=p[5], found=p[7], ok=p[8], nodes=int(p[10]), sec=float(p[11][:-1]))
            if 'digits' in p: r['dig'] = [int(x) for x in p[p.index('digits') + 1:]]
            out.append(r)
    return out
C = certs('E1_cert_m83_85.txt') + certs('E1_cert_m86.txt')
want = {(83, 51, 'UNSAT'), (85, 52, 'SAT'), (86, 52, 'UNSAT'), (86, 53, 'SAT')}
got = {(r['m'], r['K'], r['want']) for r in C if r['ok'] == 'OK'}
chk(f'E1: the four certifier runs UNSAT(83,51), SAT(85,52), UNSAT(86,52), SAT(86,53) all report OK ({sum(r["nodes"] for r in C):,} nodes)', want <= got and all(r['ok'] == 'OK' for r in C))
W = {r['m']: r['dig'] for r in C if r['want'] == 'SAT'}
v85, w85 = walk(W[85]); v86, w86 = walk(W[86])
chk(f'E1 witness re-check (exact big integers): the m = 85 word is a valid depth-85 path of weight {w85} <= 52; the m = 86 word has weight {w86} <= 53',
    v85 and w85 <= 52 and len(W[85]) == 85 and v86 and w86 <= 53 and len(W[86]) == 86)
ok = True
for m in (83, 84):
    v, w = walk(W[85][:m]); ok &= v and w <= 52
chk('monotonicity: prefixes of the m = 85 witness give depth-83 and depth-84 paths of weight <= 52 (so tau_83, tau_84 <= 52)', ok)
inc = {int(a): int(b) for a, b in (ln.split()[:2] for ln in open(os.path.join(ROOT, 'freecap8_478', 'raw', 'incumbents_frontslice370.txt')) if ln.split() and ln.split()[0].isdigit())}
tau = {83: 52, 84: 52, 85: 52, 86: 53}
chk('closure: UNSAT(83,51) + prefix monotonicity => tau_83 = tau_84 = tau_85 = 52; UNSAT(86,52) + SAT(86,53) => tau_86 = 53; equal to the frontslice370 incumbents',
    all(inc[m] == tau[m] for m in tau))
c478 = json.load(open(os.path.join(ROOT, 'freecap8_478', 'raw', 'E1_certified.json')))
chk('478 had certified up to m = 82 (tau_82 = 51); with this build the independent certificate covers every m = 1..86', dict(c478).get(82) == 51 and max(dict(c478)) == 82)
# brute force small depths: tau_m by exhaustive enumeration of all 2^m paths, m <= 16
def brute(m, e3=5, e7=9):
    best = {}
    lvl = [(0, 0)]
    for d in range(m):
        nxt = {}
        for z, w in lvl:
            c = (3 - z) % 4
            for t in (c, c + 4):
                y = z + t * 9**d; z2 = step(y, e3, e7); w2 = w + bin(t).count('1')
                if nxt.get(z2, 99) > w2: nxt[z2] = w2
        lvl = list(nxt.items())
    return min(w for z, w in lvl)
bt = {m: brute(m) for m in range(1, 17)}
chk(f'P0 brute force: exhaustive tau_m for m = 1..16 equals the incumbents ({[bt[m] for m in range(1, 17)]})', all(bt[m] == inc[m] for m in bt))
# transposition table finding
tt = open(os.path.join(RAW, 'E1_tt_measure.txt')).read()
cuts = [int(x) for x in re.findall(r'tt_cuts (\d+)', tt)]; nodes = re.findall(r'm 67 K 41 want UNSAT found no OK nodes (\d+)', tt)
chk('TT measurement: the transposition table (512 MiB, k in 6..21 and in 2..40) made 0 cuts; UNSAT(67,41) explores exactly the same 398,654,730 nodes with and without it',
    len(cuts) == 4 and max(cuts) == 0 and len(nodes) == 3 and len(set(nodes)) == 1 and nodes[0] == '398654730')
# E2
rows = {}
for ln in open(os.path.join(RAW, 'E2_allsat_m35_70.txt')):
    p = ln.split()
    if p[0] != 'delta': continue
    d, m = int(p[1]), int(p[6])
    rows[(d, m)] = dict(tau=int(p[3]), K=int(p[8]), sol=int(p[10]), pre=int(p[12]), st=int(p[17].rstrip(')')), dig=[int(x) for x in p[p.index('digits') + 1:]])
chk('E2: all 108 survival-conditioned runs present (m = 35..70, delta = 0, 1, 2) with K = tau_m* + delta', all((d, m) in rows and rows[(d, m)]['K'] == inc[m] + d for d in range(3) for m in range(35, 71)))
P478 = {}
for ln in open(os.path.join(ROOT, 'freecap8_478', 'raw', 'P0_allsat.txt')):
    p = ln.split(); P478[int(p[2])] = (int(p[6]), int(p[8]))
chk('E2 regression: delta = 0 rows reproduce 478 P0_allsat (solution count and pre-seam max) on every m = 35..64',
    all((rows[(0, m)]['sol'], rows[(0, m)]['pre']) == P478[m] for m in range(35, 65)))
def prerun(dig):
    last = max(i for i, t in enumerate(dig) if t); best = run = 0
    for i in range(last):
        run = run + 1 if dig[i] == 0 else 0; best = max(best, run)
    return best
ok = True
for (d, m), r in rows.items():
    v, w = walk(r['dig']); ok &= v and w <= r['K'] and len(r['dig']) == m and prerun(r['dig']) == r['pre']
chk('E2 witnesses: every one of the 108 extremal words is a valid depth-m path, weight <= tau + delta, with the reported pre-seam run', ok)
mx = {d: max(rows[(d, m)]['pre'] for m in range(35, 71)) for d in range(3)}
chk(f'E2 headline: max pre-seam zero run over ALL survivors, m = 35..70: delta 0 -> {mx[0]}, delta 1 -> {mx[1]}, delta 2 -> {mx[2]}', (mx[0], mx[1], mx[2]) == (10, 10, 12))
caps = {}
for ln in open(os.path.join(ROOT, 'freecap8_478', 'raw', 'P0_caps.txt')):
    p = ln.split(); caps[int(p[2])] = int(p[8])
chk(f'E2 vs unconditioned cap: at budget 46 the full budget tree has a pre-seam run {caps[46]}, survivors of depth 70 only {rows[(2, 70)]["pre"]}: survival conditioning removes {caps[46] - rows[(2, 70)]["pre"]} zero digits',
    caps[46] == 16 and rows[(2, 70)]['pre'] == 12)
# lethal controls
bad = list(W[86]); i = next(i for i, t in enumerate(bad) if t in (0, 4)); bad[i] ^= 1
chk('LETHAL: flipping one bit of one digit of the m = 86 witness breaks the coin rule', not walk(bad)[0])
v, w = walk(W[86], 5, -7)
chk('LETHAL B32P: the B32 m = 86 witness is not a valid B32P path (the ghost relay sends it off the coin rule)', not v)
bp = [brute(m, 5, -7) for m in range(1, 13)]
chk(f'LETHAL B32P: brute-force tau_m on the ghost relay differs from B32 (B32P: {bp}); the certifier would not certify the ghost numbers', bp != [inc[m] for m in range(1, 13)])
bp_inc = [r for r in C if r['want'] == 'UNSAT']
chk('LETHAL: a fake SAT claim at (86, 52) is rejected — the log records found = no at K = 52', any(r['m'] == 86 and r['K'] == 52 and r['found'] == 'no' for r in bp_inc))
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build516.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build516.md: 0 hits', 'NAME SCAN CLEAN' in ns)
pyc = [os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(HERE, '..')) for f in fs if f.endswith('.pyc')]
chk('no .pyc anywhere in tau86close_516/', not pyc)
L.append(f'\nverify516: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
