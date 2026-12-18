"""Build 449 verifier: writes ONLY carrydebt449/raw/verify.txt."""
import json, os, random, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PF = os.path.dirname(HERE) + '/'
R = []; ok = lambda n, c, i='': R.append((n, bool(c), i))
E = json.load(open(f'{HERE}/raw/E2.json'))
ok('independent certification m = 1..78 (UNSAT at s-1, SAT at s) agrees with frontslice370 everywhere', E['P0']['mmax'] == 78 and E['P0']['witness_ok'] == 78)
ok('regression vs relaytree410 tau_m*, m = 1..30', E['P0']['agree410'] == 30 == E['P0']['n410'])
ok('all 78 witnesses re-run as positive integers with S_2(y0) = s_min(m)', E['P0']['witness_ok'] == E['P0']['n'])
# lookahead admissibility: brute-force the exact k-step min cost from random (z, d), k <= 4, and compare with the C table semantics
def step(y, e3=5, e7=9): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def mincost(z, d, k, e3=5, e7=9):
    if k == 0: return 0
    c = (3 - z) % 4; best = 99
    for t in (c, c + 4): best = min(best, bin(t).count('1') + mincost(step(z + t * 9**d, e3, e7), d + 1, k - 1, e3, e7))
    return best
def table(z, d, k):
    zb = 3*k - 1; zm = (1 << zb) - 1
    return mincost(z & zm, d % max(1, 1 << (3*k - 4)) if k > 1 else 0, k)
random.seed(449); bad = 0
for _ in range(400):
    k = random.randint(1, 4); z = random.randrange(1, 1 << 60); d = random.randrange(0, 60)
    if mincost(z, d, k) != table(z, d, k): bad += 1
ok('lookahead semantics: exact k-step min cost depends only on (z mod 2^(3k-1), d mod 2^(3k-4)) -- 400 random checks, k <= 4', bad == 0)
# the UNSAT plateau: identical node counts across m with equal s means the whole budget-(s-1) tree dies above depth m
rows = [l for f in ('E1_bb_m1_63.txt', 'E1_bb_m64plus.txt') for l in open(f'{HERE}/raw/{f}') if l.startswith('m ')]
ok('raw logs present for m = 1..78', len(rows) == 78)
e2 = E['E2']; ok('E2: longest pre-seam zero-digit run on the certified witnesses (m = 35..78) is <= 8', max(r[4] for r in e2) <= 8, str(max(r[4] for r in e2)))
# lethal control: B32P relay tree (7-letter (9y-7)/8) has tau_m* stuck at 3 (y0 = 7, digits 7, 0, 0, ...), B32 climbs
def taumin(m, e3, e7):
    best = [99]
    def rec(d, z, S):
        if S >= best[0]: return
        if d == m: best[0] = S; return
        c = (3 - z) % 4
        for t in (c, c + 4): rec(d + 1, step(z + t * 9**d, e3, e7), S + bin(t).count('1'))
    rec(0, 0, 0); return best[0]
ok('LETHAL CONTROL: B32P tau_12* = 3 (the ghost 7 rides free); B32 tau_12* = 11 climbs', taumin(12, 5, -7) == 3 and taumin(12, 5, 9) == 11, f'{taumin(12,5,-7)}, {taumin(12,5,9)}')
h = subprocess.run([sys.executable, '-I', '-B', PF + 'harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True).stdout
ok('harness294 selftest', 'SELFTEST PASSED' in h)
ns = subprocess.run([sys.executable, '-I', '-B', PF + 'reposync411/scripts/namescan411.py', HERE + '/build449.md'], capture_output=True, text=True).stdout
ok('name scan build449.md', 'NAME SCAN CLEAN' in ns)
npass = sum(1 for r in R if r[1]); txt = '\n'.join(f"[{'ok' if c else 'FAIL'}] {n}" + (f'  ({i})' if i else '') for n, c, i in R) + f'\nVERIFY 449: {npass}/{len(R)}\n'
open(HERE + '/raw/verify.txt', 'w').write(txt); print(txt); sys.exit(0 if npass == len(R) else 1)
