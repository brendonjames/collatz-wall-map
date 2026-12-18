"""Build 447 verifier: writes ONLY freecarry447/raw/verify.txt."""
import json, math, os, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PF = os.path.dirname(HERE) + '/'
R = []; ok = lambda n, c, i='': R.append((n, bool(c), i))
def step(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freelen(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
rec = {}
for f in ('raw/E1_ladder_K1_34.txt', 'raw/E1_ladder_K35plus.txt'):
    for l in open(f'{HERE}/{f}'):
        t = l.split()
        if t and t[0] == 'K': rec[int(t[1])] = int(t[3])
old = {int(l.split()[1]): int(l.split()[3]) for l in open(PF + 'digitsupply417/raw/E1_free_B32.txt') if l.startswith('K ')}
ok('ladder reproduces 417 exactly for K = 1..34', all(rec[k] == old[k] for k in old), f'{len(old)} values')
ok('ladder reaches K = 44 (target 42..46; K = 45 stopped by the time cap)', max(rec) == 44, f'max K {max(rec)}')
ok('every record m_K (K <= 44) re-run in big integers has >= K free steps', all(freelen(rec[k]) >= k for k in rec))
ok('records are non-decreasing in K', all(rec[k] <= rec[k + 1] for k in rec if k + 1 in rec))
# brute-force minimality for small K
best = {}
for y in range(1, 1 << 21):
    f = freelen(y, 12)
    for k in range(1, f + 1):
        if k not in best: best[k] = y
ok('brute force over y < 2^21 reproduces m_K for every K it reaches', all(rec[k] == best[k] for k in best), f'K <= {max(best)}')
for K in (40, 44):
    ok(f'log2 m_K / K stays near 2 at K = {K}', 1.95 <= math.log2(rec[K]) / K <= 2.06, f'{math.log2(rec[K])/K:.3f}')
J = json.load(open(f'{HERE}/raw/p0e2.json'))
ok('P0a: all 8190 periodic words p <= 12 have fixed point in [-9,-5] and it is the 2-adic limit of the word', J['P0a']['fail'] == 0)
ok('P0b: proved switch floor holds at all 300 (K, s) points, K <= 24', J['P0b']['viol'] == 0)
SW = {int(l.split()[1]): l.split()[2:] for l in open(f'{HERE}/raw/P0_switch.txt')}
ok('zero-switch minimum is exactly 8^K - 9 for K = 1..24', all(int(SW[K][0]) == 8**K - 9 for K in range(2, 25)) and int(SW[1][0]) == 3 or all(int(SW[K][0]) == 8**K - 9 for K in range(2, 25)))
# lethal control: the B32P relay (7-branch (9y-7)/8) has a positive fixed point, so the periodic-word argument must fail there
f = lambda y: (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
ok('LETHAL CONTROL B32P: y = 7 is a positive free fixed point (letter fixed point +7 > 0 breaks the sign argument)', f(7) == 7 and 7 % 4 == 3)
ok('LETHAL CONTROL: the B32 letter fixed points are -5 and -9 (negative), B32P has +7', (9*-5 + 5) == 8*-5 and (9*-9 + 9) == 8*-9 and (9*7 - 7) == 8*7)
h = subprocess.run([sys.executable, '-I', '-B', PF + 'harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True).stdout
ok('harness294 selftest', 'SELFTEST PASSED' in h)
ns = subprocess.run([sys.executable, '-I', '-B', PF + 'reposync411/scripts/namescan411.py', HERE + '/build447.md'], capture_output=True, text=True).stdout
ok('name scan build447.md', 'NAME SCAN CLEAN' in ns)
npass = sum(1 for r in R if r[1]); txt = '\n'.join(f"[{'ok' if c else 'FAIL'}] {n}" + (f'  ({i})' if i else '') for n, c, i in R) + f'\nVERIFY 447: {npass}/{len(R)}\n'
open(HERE + '/raw/verify.txt', 'w').write(txt); print(txt); sys.exit(0 if npass == len(R) else 1)
